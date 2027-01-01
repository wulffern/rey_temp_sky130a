#!/usr/bin/env python3
"""Does the clock move the oscillator? On the extracted tile.

    make lpe CELL=tt_um_rey_temp_analogicus     in work/, first
    python3 clock.py                            takes about 12 minutes

Three cases at the same time: the clock stands still, only the sampler runs, and
the state machine measures. There is a resistor in VDPWR and in VGND, so that the
digital part can disturb the supply of the oscillator.
"""
import re
import subprocess
from pathlib import Path

import click
import numpy as np

TOP = "tt_um_rey_temp_analogicus"
LPE = Path(__file__).resolve().parents[2] / f"work/lpe/{TOP}_lpe.spi"
OSC = "xdut.xtop.x1.xosc.osc"
CASES = {"stop": (0, 0, 0), "sampler": (0, 1, 1), "ctrl": (1, 1, 0)}


def netlist(out):
    """The extracted netlist, with the antenna diodes in um. Magic gives their
    area without a unit, and ngspice then makes them 1e12 times too large: they
    become a short to the inputs."""
    fix = lambda m: f"{m[1]}={float(m[2])*(1e-12 if m[1] == 'area' else 1e-6):g}"
    lines = [re.sub(r"\b(area|perim)=([\d.eE+-]+)", fix, x)
             if "diode_pw2nd" in x else x for x in open(LPE)]
    out.write_text("".join(lines))


def deck(name, auto, clk, sd, res, sel, temp, stop):
    bus = lambda b: " ".join(f"{b}{k}" for k in range(7, -1, -1))
    on = lambda v, t="0 0 10n 1.8": f"pwl {t}" if v else "dc 0"
    clock = "pulse 0 1.8 0.5u 1n 1n 30.25n 62.5n" if clk else "dc 0"
    return f"""* {TOP}, {name}
.lib "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice" tt
.include tile.spi
.option TNOM=27 GMIN=1e-12 reltol=1e-4 method=gear cshunt=1e-16
.options klu
.temp {temp}
VDD vext 0 pwl 0 0 10n 1.8
RD vext vdd {res}
RS vss 0 {res}
VRST rst 0 pwl 0 0 0.3u 0 0.301u 1.8
VCK clk 0 {clock}
VP ui0 0 {on(not auto, "0 0 1u 0 1.001u 1.8")}
VS ui1 0 {on(sel)}
VC ui2 0 dc 0
VW ui3 0 dc 0
VSD ui4 0 {on(sd)}
VA ui5 0 {on(auto)}
VST ui6 0 {on(auto, "0 0 0.8u 0 0.801u 1.8")}
VL ui7 0 dc 0
XDUT {bus("uio_oe")} vdd vss {bus("ui")} {bus("uio_in")} ena rst clk
+ {bus("uo")} {bus("uio_out")} {TOP}
.save v({OSC}) v(vdd) v(vss) v(uo2) i(vdd)
.control
unset askquit
tran 1n {stop}
write {name}.raw
quit
.endc
.end
"""


def read(name):
    b = Path(f"{name}.raw").read_bytes()
    i = b.index(b"Binary:\n")
    head = b[:i].decode()
    n, m = (int(re.search(rf"No\. {k}: +(\d+)", head)[1])
            for k in ("Points", "Variables"))
    names = [x.split()[1] for x in head.split("Variables:\n")[1].splitlines()]
    d = np.frombuffer(b[i + 8:], count=n*m).reshape(n, m)
    return dict(zip(names, d.T))


@click.command()
@click.option("--res", default=5.0, show_default=True, help="Ohm in each supply")
@click.option("--sel", default=0, show_default=True, help="SEL_REF")
@click.option("--temp", default=25, show_default=True, help="Celsius")
@click.option("--stop", default="10.5u", show_default=True)
def main(res, sel, temp, stop):
    netlist(Path("tile.spi"))
    jobs = []
    for name, case in CASES.items():
        Path(f"{name}.spi").write_text(deck(name, *case, res, sel, temp, stop))
        jobs.append(subprocess.Popen(["ngspice", "-b", f"{name}.spi"],
                                     stdout=open(f"{name}.log", "w"),
                                     stderr=subprocess.STDOUT))
    for j in jobs:
        j.wait()
    ref = None
    for name in CASES:
        d = read(name)
        t, o = d["time"], d[f"v({OSC})"]
        i = np.where((o[:-1] < .9) & (o[1:] >= .9))[0]
        e = t[i] + (.9 - o[i])*(t[i + 1] - t[i])/(o[i + 1] - o[i])
        p = np.diff(e[e > 6e-6])
        f = 1/p.mean()
        ref = ref or f
        u = np.linspace(6e-6, t[-1], 100000)
        idd = -np.interp(u, t, d["i(vdd)"]).mean()
        dip = (1.8 - np.interp(u, t, d["v(vdd)"] - d["v(vss)"])).max()
        print(f"{name:8s} {f/1e6:.4f} MHz  {100*(f/ref - 1):+.3f} %  "
              f"rms {p.std()*1e12:4.0f} ps  {idd*1e6:5.1f} uA  "
              f"dip {dip*1e3:4.1f} mV  BUSY {d['v(uo2)'][-1]:.1f} V")


if __name__ == "__main__":
    main()

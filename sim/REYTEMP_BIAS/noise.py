#!/usr/bin/env python3
"""Flicker noise of REY_TEMP, and what is left of it after averaging.

1. ngspice gives the noise of each transistor in ln(f), at 25 C, with SEL_REF
   low (a) and high (b), and the noise of the comparator at its input.
2. The devices are put in groups by what removes their noise: CHOP, SWAP, or
   the ratio a/b.
3. A measurement is a sequence of states. Its weight in time, with the sign
   CHOP and SWAP give each group, is Fourier transformed and multiplied with
   the noise. That gives the noise of the temperature for any sequence.

Not in it: noise on the supply, and coupling from the clock.
Writes noise.md and noise.svg.
"""
import logging
import os
import re
import subprocess
from pathlib import Path

import click
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

log = logging.getLogger("noise")
OUT = Path("output_noise")
NET = Path("../../work/xsch/REY_TEMP.spice").resolve()
PDK = os.environ["PDK_ROOT"]

#- Change of ln(fa/fb) for one kelvin at 25 C, see tran_Sch_typical
SLOPE = 0.0056
VC25 = 0.742            # V_C at 25 C
IDD = {"a": 86e-6, "b": 127e-6}    # A at 25 C, see tran_Sch_typical
FMIN = 1e-4             # Hz, the time since calibration: about three hours
GROUPS = [("swap", r"xp_(src|cas)_m|xn_swp"),
          ("chop", r"xota0\.(xp_in_[ab]|xn_mir|xp_out|xn_out|xn_ch|xn_off[12])"),
          ("rest", r".")]
HEAD = f"""* noise
.lib "{PDK}/sky130A/libs.tech/ngspice/sky130.lib.spice" tt
.include {NET.name}
.option TNOM=27 GMIN=1e-12 reltol=1e-5
.temp 25
VSS VSS 0 0
VDD VDD 0 1.8
VPW PW 0 1.8
VPN PWN 0 0
"""


def ngspice(name, deck):
    #- the netlist ends in .end, which would end the deck
    (OUT / NET.name).write_text(re.sub(r"(?m)^\.end\s*$", "", NET.read_text()))
    (OUT / f"{name}.cir").write_text(deck)
    #- or a run that fails would leave the results of the last one
    for old in (OUT / f"{name}.raw", OUT / f"{name}.dat"):
        old.unlink(missing_ok=True)
    r = subprocess.run(["ngspice", "-b", f"{name}.cir"], cwd=OUT,
                       capture_output=True, text=True)
    (OUT / f"{name}.log").write_text(r.stdout + r.stderr)


def raw(path):
    head, body = path.read_text().split("Values:\n", 1)
    n = int(re.search(r"No\. Variables: (\d+)", head).group(1))
    names = [l.split()[1] for l in
             head.split("Variables:\n", 1)[1].strip().split("\n")[:n]]
    v = np.array(body.split(), float).reshape(-1, n + 1)[:, 1:]
    return dict(zip(names, v.T))


def core(sel):
    """{group: k} with flicker noise k/f in ln(f), and the white noise."""
    name = f"core{sel}"
    on, off = ("1.8", "0") if sel else ("0", "1.8")
    ngspice(name, HEAD + f"""VS SEL 0 {on}
VSN SELN 0 {off}
VC CH 0 0
VCN CHN 0 1.8
VW SW 0 0
VWN SWN 0 1.8
VT IT 0 0.4
V0 I0 0 0.6
V1 I1 0 0.6
XB PW PWN SEL SELN CH CHN SW SWN VDD VSS LPI IT I1 I0 VCX LPI REYTEMP_BIAS
.nodeset v(vcx)=0.7 v(xb.vr1)=0.7 v(lpi)=0.7
Bx nx 0 V = ln(abs(i(VT))*1e6+1e-6)-ln(abs(v(vcx))+1e-6)
VAC dum 0 dc 0 ac 1
RAC dum 0 1
.control
op
noise v(nx) VAC dec 5 1 10meg 1
setplot noise1
set filetype=ascii
write {name}.raw
.endc
.end
""")
    d = raw(OUT / f"{name}.raw")
    f = d["frequency"]
    j = np.argmin(abs(f - 1e5))
    k, white, check = {g: 0.0 for g, _ in GROUPS}, 0.0, 0.0
    for n, v in d.items():
        #- a device has one entry for its sum and one for each source
        if n in ("frequency", "onoise_spectrum", "inoise_spectrum"):
            continue
        if n.startswith("onoise_r"):
            if not re.search(r"_(1overf|thermal)$", n):
                continue
        elif re.search(r"sky130_fd_pr__\w+$", n) and not re.search(
                r"_(1overf|ib|ic|rb|rc|re)$", n):
            continue
        check += v[j]**2
        if re.search(r"[._]1overf$", n):
            g = next(g for g, r in GROUPS if re.search(r, n))
            k[g] += v[0]**2*f[0]
        else:
            white += v[j]**2
    ratio = check/d["onoise_spectrum"][j]**2
    if abs(ratio - 1) > 0.02:
        raise RuntimeError(f"the parts are {ratio:.3f} of the total noise")
    return k, white


def comparator():
    """Flicker k/f relative to V_C, and the rms noise of one decision. START
    is high, which turns the switch off, and the sources are on the nodes
    inside the cell."""
    ngspice("cmp", HEAD + f"""VCC VC 0 {VC25}
VT xc.vt VC dc 0 ac 1
IB 0 IBC 1.18u
VO xc.cmpo 0 0.9
HN no 0 VO 1e6
XC VC VSS VSS VDD IBC PW PWN VDD VSS RSTN Q REYTEMP_CMP
.control
op
noise v(no) VT dec 10 1 1g
setplot noise1
set wr_singlescale
wrdata cmp.dat inoise_spectrum onoise_spectrum
.endc
.end
""")
    f, i, o = np.loadtxt(OUT / "cmp.dat").T
    gain = o[0]/i[0]
    m = f > 1e5
    return (i[0]/VC25)**2*f[0], np.sqrt(np.trapezoid(o[m]**2, f[m]))/gain/VC25


def triangle(n):
    w = np.minimum(np.arange(1, n + 1), np.arange(n, 0, -1)).astype(float)
    return w/w.sum()


class Noise:
    def __init__(self):
        self.a, self.wa = core(0)
        self.b, self.wb = core(1)
        self.kc, self.jit = comparator()

    def error(self, states, n, loops):
        """mK rms, for loops times the states, each n microseconds long.
        A state is (mode, sign from CHOP, sign from SWAP)."""
        dt = 1e-6
        size = len(states)*n*loops
        w = {g: np.zeros(size) for g in ("chop", "swap", "rest", "cmp")}
        plain = {"a": np.zeros(size), "b": np.zeros(size)}
        #- without a b state, fb is a number the MCU has kept
        count = {m: loops*sum(s[0] == m for s in states) for m in "ab"}
        for i, (m, c, s) in enumerate(list(states)*loops):
            q = slice(i*n, (i + 1)*n)
            tri = triangle(n)/count[m]*(1 if m == "a" else -1)
            k = self.a if m == "a" else self.b
            w["chop"][q] = tri*c*np.sqrt(k["chop"])
            w["swap"][q] = tri*s*np.sqrt(k["swap"])
            w["rest"][q] = tri*np.sqrt(k["rest"])
            w["cmp"][q] = tri*np.sqrt(self.kc)
            plain[m][q] = tri
        size2 = 2**int(np.ceil(np.log2(8*size)))
        f = np.fft.rfftfreq(size2, dt)
        low = np.logspace(np.log10(FMIN), np.log10(f[8]), 60)
        t = np.arange(size)*dt
        var = {}
        for g, x in w.items():
            h = np.abs(np.fft.rfft(x, size2))**2
            v = (h[8:]/f[8:]).sum()*f[1]
            y = [abs((x*np.exp(-2j*np.pi*z*t)).sum())**2 for z in low]
            var[g] = v + np.trapezoid(y, np.log(low))
        var["white"] = (self.wa*(plain["a"]**2).sum()
                        + self.wb*(plain["b"]**2).sum())/2/dt
        #- a decision every half period, at 2.5 and 4.2 MHz
        for m, fo in (("a", 2.49e6), ("b", 4.23e6)):
            var["white"] += self.jit**2*(plain[m]**2).sum()/(2*fo*dt)
        return (np.sqrt(sum(var.values()))/SLOPE*1e3,
                {g: np.sqrt(v)/SLOPE*1e3 for g, v in var.items()})


@click.command()
def main():
    """Run ngspice, then write noise.md and noise.svg."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    OUT.mkdir(exist_ok=True)
    x = Noise()
    pairs = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    full = [("a", *p) for p in pairs] + [("b", *p) for p in pairs[::-1]]
    chop = [("a", 1, 1), ("a", -1, 1), ("b", -1, 1), ("b", 1, 1)]
    rows, parts = [], []
    for i in range(0, 10):
        t = 256*2**i
        last = x.error(full, 32, 2**i)
        rows.append([t/1e3, x.error([("a", 1, 1), ("b", 1, 1)], t//2, 1)[0],
                     x.error(chop, 32, 2*2**i)[0], x.error(full, t//8, 1)[0],
                     last[0]])
        parts.append(last[1])

    L = ["# Flicker noise of REY_TEMP, schematic, typical, 25 C", "",
         "Made by `make noise`.", "", "## Where the flicker noise comes from",
         "", "| Removed by | SEL_REF low | SEL_REF high |",
         "|:--|--:|--:|"]
    for g, _ in GROUPS:
        L.append(f"| {dict(chop='CHOP', swap='SWAP', rest='nothing')[g]} | "
                 f"{100*x.a[g]/sum(x.a.values()):.1f} % | "
                 f"{100*x.b[g]/sum(x.b.values()):.1f} % |")
    L += ["", f"The corner between flicker and white noise is at "
          f"{sum(x.a.values())/x.wa/1e3:.0f} kHz with SEL_REF low and "
          f"{sum(x.b.values())/x.wb/1e3:.0f} kHz with SEL_REF high.", "",
          "The comparator is the same in both, so the ratio removes most of "
          f"its noise. Alone it has {1e6*np.sqrt(x.kc)*VC25:.0f} uV rms for "
          "each factor e in frequency.", "", "## Error against time", "",
          "mK rms, from "
          f"{FMIN:g} Hz (about three hours after calibration) and up.", "",
          "| Total time [ms] | No chop | CHOP, 32 us states | CHOP and SWAP, "
          "once | CHOP and SWAP, 32 us states |", "|--:|--:|--:|--:|--:|"]
    L += ["| " + " | ".join([f"{r[0]:.2f}"] + [f"{v:.0f}" for v in r[1:]])
          + " |" for r in rows]
    #- one state of 32 us, then full measurements, 1.8 V
    L += ["", "The two ends of the range, at 1.8 V:", "",
          "| Measurement | States | Time [ms] | Energy [nJ] | Noise [mK] |",
          "|:--|--:|--:|--:|--:|"]
    for name, st, n in (("One state, SEL_REF low, fb kept", full[:1], 1),
                        ("CHOP and SWAP, SEL_REF low, fb kept", full[:4], 1),
                        ("All eight states", full, 1),
                        ("All eight states, 16 times", full, 16)):
        t = 32e-6*n
        e = 1.8*t*sum(IDD[s[0]] for s in st)
        L.append(f"| {name} | {len(st)*n} | {t*len(st)*1e3:.3g} | "
                 f"{e*1e9:.0f} | {x.error(st, 32, n)[0]:.0f} |")
    L += ["", "What is left in the last column, mK rms:", "",
          "| Total time [ms] | OTA | Swapped mirror | Bipolars, 8x mirror | "
          "Comparator | White |", "|--:|--:|--:|--:|--:|--:|"]
    L += [f"| {r[0]:.2f} | " + " | ".join(
        f"{p[g]:.1f}" for g in ("chop", "swap", "rest", "cmp", "white")) + " |"
        for r, p in zip(rows, parts)]
    Path("noise.md").write_text("\n".join(L) + "\n")
    log.info("\n".join(L))

    r = np.array(rows).T
    plt.figure(figsize=(6, 3.6))
    for y, m, n in ((r[1], "^--", "no chopping"),
                    (r[2], "v-", "CHOP every 32 us"),
                    (r[3], "o--", "CHOP and SWAP, one time through"),
                    (r[4], "s-", "CHOP and SWAP every 32 us")):
        plt.loglog(r[0], y, m, label=n)
    plt.loglog(r[0], [p["rest"] for p in parts], "k:",
               label="bipolars and 8x mirror")
    plt.xlabel("Total measurement time [ms]")
    plt.ylabel("Temperature noise [mK rms]")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig("noise.svg")


if __name__ == "__main__":
    main()

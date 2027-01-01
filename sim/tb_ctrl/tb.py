#!/usr/bin/env python3
"""The temperature error through the state machine, against the model alone."""
import sys
import click
import numpy as np

sys.path.append("../../py")
import rey_temp as rt

R1, R2, CAP, KQ = 15.3e3*6, 15.3e3*18, 317.6e-15, 8.617333262145179e-05


def model(celsius, sel, chop=0, swap=0, offset=0.0, mismatch=0.0):
    """The frequency of design/REY_TEMP_SKY130A/REY_TEMP.v."""
    t = celsius + 273.15
    vc = KQ*t*(2.35 - 3*np.log(t)) + 1.12
    vos = -offset if chop else offset
    i = (vc + vos)/(R1 + R2) if sel else (KQ*t*np.log(64) + vos)/R1
    err = 1 + mismatch*np.sqrt(1.2e-6/i)
    i = i/err if swap else i*err
    return i/(2*CAP*vc)


@click.command()
@click.option("--fs", default=16e6, show_default=True, help="Clock frequency")
@click.option("--limit", default=0.3, show_default=True,
              help="Largest error allowed, in kelvin")
def main(fs, limit):
    d = np.loadtxt("tb.csv", delimiter=",")
    worst = 0
    for lng in (0, 1):
        t, _, fa, fb, ns = d[d[:, 1] == lng].T
        fa, fb = (rt.from_ctrl(x, fs, lng) for x in (fa, fb))
        ideal = [np.array([rt.combine([[model(c, s, ch, sw, 5e-3, 0.04)
                                       for sw in (0, 1)] for ch in (0, 1)])
                           for c in t]) for s in (0, 1)]
        e = rt.temperature(fa, fb) - rt.temperature(*ideal)
        worst = max(worst, np.abs(e).max())
        print(f"LONG {lng}: {ns.mean()/1e3:.1f} us each, error {e.min():+.3f} to "
              f"{e.max():+.3f} C, fa {100*np.abs(fa/ideal[0] - 1).max():.3f} %, "
              f"fb {100*np.abs(fb/ideal[1] - 1).max():.3f} %")
    sys.exit(int(worst > limit))


if __name__ == "__main__":
    main()

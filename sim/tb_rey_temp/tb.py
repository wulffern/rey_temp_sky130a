#!/usr/bin/env python3
"""Temperature error against measurement time, from the Verilog model."""
import logging
import sys

import click
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.append("../../py")
import rey_temp

log = logging.getLogger("tb")
FS = 16e6


def read(name):
    """bits[sel][chop][swap][temperature][time], and the temperatures"""
    d, ts = {}, []
    for line in open(name):
        t, s, c, w, h = line.strip().split(",")
        if float(t) not in ts:
            ts.append(float(t))
        d[int(s), int(c), int(w), float(t)] = np.unpackbits(
            np.frombuffer(bytes.fromhex(h), np.uint8))
    return np.array([[[[d[s, c, w, t] for t in ts] for w in (0, 1)]
                      for c in (0, 1)] for s in (0, 1)]), np.array(ts)


def measure(d, i, n, how, chops, swaps):
    """fa/fb at every temperature, from the n bits that start at i"""
    f = np.apply_along_axis(how, -1, d[..., i:i + n])
    return [rey_temp.combine(f[s][np.ix_(chops, swaps)]) for s in (0, 1)]


@click.command()
def main():
    """Write the table and rey_temp_resolution.svg."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    d, ts = read("tb.csv")

    def tri(b):
        return rey_temp.frequency(b, FS)

    def count(b):
        return b.mean()*FS/2

    #- the constants of the model itself, from all the bits
    both = (0, 1)
    full = d.shape[-1]
    a, b = measure(d, 0, full, tri, both, both)
    k, p, _ = rey_temp.fit(a, b, ts)

    def temp(a, b):
        return np.polyval(p, rey_temp.mu(a, b, k))

    ref = temp(a, b)

    def worst(n, how, chops, swaps):
        step = max(1, min(97, (full - n)//24))
        return max(np.abs(temp(*measure(d, i, n, how, chops, swaps)) - ref).max()
                   for i in range(0, min(full - n, 24*step) + 1, step))

    rows = [(n/FS*1e6, worst(n, count, both, both), worst(n, tri, both, both),
             worst(n, tri, both, (0,)), worst(n, tri, (0,), (0,)))
            for n in (128, 256, 512, 1024, 2048, 4096, 8192)]
    log.info("worst error in kelvin, 5 mV offset and 4 % mirror mismatch")
    log.info("each state [us] | count | triangle | no SWAP | no CHOP, no SWAP")
    for r in rows:
        log.info("%8.0f %8.3f %8.3f %8.2f %8.2f", *r)
    r = np.array(rows).T
    plt.figure(figsize=(6, 3.6))
    plt.loglog(r[0], r[1], "o-", label="plain count")
    plt.loglog(r[0], r[2], "s-", label="triangular window")
    plt.loglog(r[0], r[3], "v--", label="triangular window, no SWAP")
    plt.loglog(r[0], r[4], "^--", label="triangular window, no CHOP or SWAP")
    plt.xlabel("Time in each state [us]")
    plt.ylabel("Worst error [K]")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig("rey_temp_resolution.svg")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cells for the outer edge of the tile, with a narrower guard ring there.

    python3 py/gen_edge.py

The oscillator and its amplifier fill the width of a Tiny Tapeout tile, and no
layer may go past it. These are the transistors and tap cells of the outer
column of the oscillator, with 0.22 um less of the guard ring to the left. The
contacts are where they were.
"""
import logging
import re
from pathlib import Path

import click

log = logging.getLogger("gen_edge")
IP = Path(__file__).resolve().parents[1]
ATR = IP / "design/REY_ATR_SKY130A"
OUT = IP / "design/REY_TEMP_SKY130A"
CELLS = ["2C5F0", "2C5F0D", "2CTAPBOTS", "2CTAPTOPS"]
#- the edge of the ring, in units of 5 nm, before and after
WAS, IS = -96, -52


@click.command()
def main():
    """Write the cells REYTEMP_EDGE_*."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    for c in CELLS:
        layer, out = "", []
        for line in (ATR / f"REYATR_NCH_{c}.mag").read_text().splitlines():
            if line.startswith("<<"):
                layer = line.split()[1]
            if layer in ("locali", "ptap", "labels"):
                line = re.sub(rf"^((?:rect|flabel locali s)) {WAS} ",
                              rf"\1 {IS} ", line)
            out.append(line)
        (OUT / f"REYTEMP_EDGE_{c}.mag").write_text("\n".join(out) + "\n")
        log.info(f"wrote REYTEMP_EDGE_{c}")


if __name__ == "__main__":
    main()

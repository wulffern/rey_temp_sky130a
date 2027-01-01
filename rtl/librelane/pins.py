#!/usr/bin/env python3
"""The outline and the pins of REYTEMP_CTRL, as a DEF template for LibreLane.

The pins at the top stand right below those of the Tiny Tapeout tile, and the ones
to the right are for the sensor and for the inputs of the tile.
"""
import click

#- where the left edge of the block is in the tile, its width, and its bottom and
#- top in its own coordinates, in um
X0, WIDTH, BOTTOM, TOP_EDGE = 0.7, 88.32, 2.04, 38.42
#- pins of the tile from the right, see tt_um_rey_temp_analogicus.py
UO, UIO_OUT, UIO_OE = 19, 27, 35

TOP = ([(f"data[{k}]", UIO_OUT + k) for k in range(8)]
       + [(f"oe[{k}]", UIO_OE + k) for k in range(8)]
       + [("busy", UO + 2), ("done", UO + 3)]
       + [(f"mon[{k}]", UO + 4 + k) for k in range(4)])
#- from the top down
RIGHT = ["long_i", "start_i", "auto_i", "sd_i", "swap_i", "chop_i", "pwrup_i",
         "rst_n", "pwrup", "chop", "swap", "clk", "bs", "sd"]
OUT = {"busy", "done", "swap", "chop", "pwrup", "sd"}


@click.command()
@click.argument("out", type=click.Path())
def main(out):
    nm = lambda v: round(v*1000/5)*5
    pins = []
    for name, k in TOP:
        x = nm(146.74 - 2.76*k - X0)
        pins.append((name, "OUTPUT", "met4", x, nm(TOP_EDGE - 0.5), 150, 500))
    for k, name in enumerate(RIGHT):
        #- on the tracks of met3, 0.68 um with 0.34 um to the first
        y = nm(0.34 + 0.68*(50 - 3*k))
        pins.append((name, "OUTPUT" if name in OUT else "INPUT", "met3",
                     nm(WIDTH - 0.5), y, 500, 150))
    lines = ["VERSION 5.8 ;", 'DIVIDERCHAR "/" ;', 'BUSBITCHARS "[]" ;',
             "DESIGN REYTEMP_CTRL ;", "UNITS DISTANCE MICRONS 1000 ;",
             f"DIEAREA ( 0 {nm(BOTTOM)} ) ( {nm(WIDTH)} {nm(TOP_EDGE)} ) ;",
             f"PINS {len(pins)} ;"]
    for name, way, layer, x, y, w, h in pins:
        lines += [f"- {name} + NET {name} + DIRECTION {way} + USE SIGNAL",
                  f"  + PORT + LAYER {layer} ( {-w} {-h} ) ( {w} {h} )",
                  f"  + PLACED ( {x} {y} ) N ;"]
    lines += ["END PINS", "END DESIGN", ""]
    with open(out, "w") as fo:
        fo.write("\n".join(lines))


if __name__ == "__main__":
    main()

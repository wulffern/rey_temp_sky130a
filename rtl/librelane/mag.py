#!/usr/bin/env python3
"""The layout of a LibreLane block for use in magic: the .mag and the .gds.

The .mag finds its standard cells in the PDK, and magic copies the block from the
.gds when it writes one. Magic would else add small shapes of its own between the
cells, and some of those break the rules.
"""
import re
import shutil
import struct
from pathlib import Path

import click

CELLS = "$PDKPATH/libs.ref/sky130_fd_sc_hd/mag"


def structure(gds, name):
    """Where the cell `name` is in a GDS file: after its name, and its end."""
    b, i, at = gds.read_bytes(), 0, None
    while i < len(b):
        n, record = struct.unpack(">HH", b[i:i + 4])
        if n == 0:
            break
        if record == 0x0606:
            at = b[i + 4:i + n].rstrip(b"\0").decode(), i + n
        if record == 0x0700 and at[0] == name:
            return at[1], i + n
        i += n
    raise click.ClickException(f"no cell {name} in {gds}")


@click.command()
@click.argument("final", type=click.Path(exists=True, path_type=Path))
@click.argument("name")
@click.argument("out", type=click.Path(exists=True, path_type=Path))
def main(final, name, out):
    """Copy the cell NAME from the directory FINAL of a run to the library OUT."""
    gds = out / f"{name}.gds"
    shutil.copy(final / "gds" / gds.name, gds)
    start, end = structure(gds, name)
    mag = (final / "mag" / f"{name}.mag").read_text()
    mag = re.sub(r"^(use sky130_\S+ +\S+) *$", lambda m: f"{m[1]} {CELLS}", mag,
                 flags=re.M)
    mag = mag.replace("<< properties >>\n", f"<< properties >>\n"
                      f"string GDS_END {end}\n"
                      f"string GDS_FILE ../design/{out.name}/{gds.name}\n"
                      f"string GDS_START {start}\n")
    (out / f"{name}.mag").write_text(mag)


if __name__ == "__main__":
    main()

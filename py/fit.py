#!/usr/bin/env python3
"""Fit K and POLY in rey_temp.py to a typical run.

    python3 py/fit.py sim/REY_TEMP/output_tran/tran_SchGtKttTtVt.yaml
"""
import logging
import re
from pathlib import Path

import click
import yaml

import rey_temp

log = logging.getLogger("fit")


@click.command()
@click.argument("result", type=click.Path(exists=True))
def main(result):
    """Write the constants that give the straightest line in RESULT."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    obj = yaml.safe_load(Path(result).read_text())
    k, p, err = rey_temp.fit(obj["fa"], obj["fb"], obj["temperature"])
    path = Path(__file__).with_name("rey_temp.py")
    path.write_text(re.sub(
        r"(?m)^K = .*\nPOLY = .*$",
        f"K = {k:.3f}\nPOLY = [{p[0]:.3f}, {p[1]:.3f}]", path.read_text()))
    log.info(f"K {k:.3f}, POLY {p[0]:.3f} {p[1]:.3f}, worst error {err:.2f} K")


if __name__ == "__main__":
    main()

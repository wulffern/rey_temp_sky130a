#!/usr/bin/env python3
"""Read the bitstream like the MCU does, and compare with the oscillator."""
import sys
import yaml
import numpy as np

sys.path.append("../../py")
import rey_temp

FS = 16e6


def main(name):
  yamlfile = name + ".yaml"
  with open(yamlfile) as fi:
    obj = yaml.safe_load(fi)
  t, bs, ck, _ = np.loadtxt(name + ".dat").T
  high = ck > ck.max()/2
  #- the MCU samples on the falling edge, half a period after the flip flops
  fall = np.where(high[:-1] & ~high[1:])[0]
  bits = (bs[fall] > ck.max()/2)[t[fall] > 2.5e-6].astype(int)
  f = 70/(float(obj["oe"]) - float(obj["os"]))
  obj["bits"] = len(bits)
  obj["f_osc"] = f
  for tag, x in (("tri", rey_temp.frequency(bits, FS)), ("count", bits.mean()*FS/2)):
    obj["f_" + tag] = float(x)
    obj["ferr_" + tag] = float(x/f - 1)
  with open(yamlfile, "w") as fo:
    yaml.dump(obj, fo)


if __name__ == "__main__":
  main(sys.argv[1])

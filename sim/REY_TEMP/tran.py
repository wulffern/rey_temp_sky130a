#!/usr/bin/env python3
"""From the four frequencies at each temperature to the temperature error."""
import sys
import yaml
import numpy as np

sys.path.append("../../py")
import rey_temp


def main(name):
  yamlfile = name + ".yaml"
  with open(yamlfile) as fi:
    obj = yaml.safe_load(fi)
  with open("replace.yaml") as fi:
    temps = [int(t) for t in yaml.safe_load(fi)["temperatures"].split()]

  names = [s + c + w for s in "ab" for c in "01" for w in "01"]
  f = {n: np.array([4/(float(obj[f"{n}e_{t}"]) - float(obj[f"{n}s_{t}"]))
                    for t in temps]) for n in names}
  t = np.array(temps, float)
  i25 = temps.index(25)
  mean = rey_temp.combine

  def pick(s, chops, swaps):
    return mean([[f[s + c + w] for w in swaps] for c in chops])

  fa, fb = pick("a", "01", "01"), pick("b", "01", "01")
  for tag, chops, swaps in (("none", "0", "0"), ("chop", "01", "0"),
                            ("swap", "0", "01"), ("both", "01", "01")):
    a, b = pick("a", chops, swaps), pick("b", chops, swaps)
    raw = rey_temp.temperature(a, b) - t
    gain = rey_temp.calibrate(a[i25], b[i25], 25)
    cal = rey_temp.temperature(a, b, gain) - t
    for kind, e in (("raw", raw), ("1p", cal)):
      obj[f"err_{tag}_{kind}_max"] = float(e.max())
      obj[f"err_{tag}_{kind}_min"] = float(e.min())
      obj[f"err_{tag}_{kind}"] = [float(x) for x in e]
  obj["fa_min"], obj["fa_max"] = float(fa.min()), float(fa.max())
  obj["fb_min"], obj["fb_max"] = float(fb.min()), float(fb.max())
  obj["temperature"] = temps
  obj["fa"] = [float(x) for x in fa]
  obj["fb"] = [float(x) for x in fb]

  with open(yamlfile, "w") as fo:
    yaml.dump(obj, fo)


if __name__ == "__main__":
  main(sys.argv[1])

"""Turns two recorded Spatial Foraging Game sessions into the deck's arena
   drawing. Source: the NetLogo logs of 29 Dec 2025, one participant per
   condition, first scored round. Every point on screen is a recorded sample;
   nothing here is drawn by hand."""
import json, math, pathlib, re

here = pathlib.Path(__file__).parent.parent
S = 760                     # the deck's arena box
W = 200.0                   # the NetLogo world runs -100..100 on both axes

def parse(p):
    rows = re.findall(r'\[([^\[\]]+)\]', pathlib.Path(p).read_text())
    out = []
    for r in rows:
        f = r.split()
        if f[0].startswith('"'):
            continue
        try:
            out.append((float(f[0]), float(f[1]), f[2] == 'true', int(float(f[4]))))
        except Exception:
            pass
    rnd = sorted({q[3] for q in out})[0]          # the first scored round
    return [q for q in out if q[3] == rnd]

def xy(p):
    return ((p[0] + W/2) / W * S, (W/2 - p[1]) / W * S)

def resources(pts, grain=4.0):
    """one dot per resource: consecutive samples sit on the same item"""
    seen, out = set(), []
    for q in pts:
        if not q[2]:
            continue
        k = (round(q[0]/grain), round(q[1]/grain))
        if k in seen:
            continue
        seen.add(k)
        out.append([round(v, 1) for v in xy(q)])
    return out

data = {}
for key, src in (("C", "assets/sfg/clumpy_raw.txt"), ("D", "assets/sfg/diffuse_raw.txt")):
    pts = parse(here/src)
    path = "M " + " L ".join("%.1f %.1f" % xy(q) for q in pts)
    data[key] = {"p": path, "f": resources(pts)}
    print(key, "samples", len(pts), "resources", len(data[key]["f"]))

out = here/"assets/sfg_real.json"
out.write_text(json.dumps(data, separators=(",", ":")))
print(out.name, out.stat().st_size//1024, "KB")

"""Turns the two recorded sessions into the pixel picture the task actually
   shows: the forager sweeps a disc, and every resource cell under it lights up
   and stays lit. Source: the NetLogo logs of 29 Dec 2025, first scored round."""
import json, math, pathlib, re

here = pathlib.Path(__file__).parent.parent
S, W = 760.0, 200.0          # deck box, NetLogo world (-100..100)
GRID  = 120                  # cells across, read off the recording
CELL  = S / GRID
R     = 9.0                  # the forager's reach, in deck units
BUCK  = 120                  # reveal steps over the loop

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
    rnd = sorted({q[3] for q in out})[0]
    return [q for q in out if q[3] == rnd]

def xy(p):
    return ((p[0] + W/2) / W * S, (W/2 - p[1]) / W * S)

data = {}
for key, src in (("C", "assets/sfg/clumpy_raw.txt"), ("D", "assets/sfg/diffuse_raw.txt")):
    pts = parse(here/src)
    n = len(pts)
    path = "M " + " L ".join("%.1f %.1f" % xy(q) for q in pts)
    cells = {}
    rad = int(math.ceil(R / CELL))
    for i, q in enumerate(pts):
        if not q[2]:
            continue
        cx, cy = xy(q)
        gx, gy = int(cx // CELL), int(cy // CELL)
        for a in range(gx - rad, gx + rad + 1):
            for b in range(gy - rad, gy + rad + 1):
                if a < 0 or b < 0 or a >= GRID or b >= GRID:
                    continue
                dx = (a + 0.5) * CELL - cx
                dy = (b + 0.5) * CELL - cy
                if dx*dx + dy*dy > R*R:
                    continue
                k = (a, b)
                bk = min(BUCK - 1, int(i / n * BUCK))
                if k not in cells or bk < cells[k]:
                    cells[k] = bk
    # how many resources the recording says were collected by each reveal step
    cum, c = [], 0
    for bk in range(BUCK):
        lo, hi = int(bk/BUCK*n), int((bk+1)/BUCK*n)
        c += sum(1 for q in pts[lo:hi] if q[2])
        cum.append(c)
    data[key] = {"p": path, "g": round(CELL, 2), "n": n, "t": cum[-1], "k": cum,
                 "c": [[a, b, v] for (a, b), v in sorted(cells.items())]}
    print(key, "samples", n, "lit cells", len(cells), "collected", cum[-1])

out = here/"assets/sfg_px.json"
out.write_text(json.dumps(data, separators=(",", ":")))
print(out.name, out.stat().st_size//1024, "KB")

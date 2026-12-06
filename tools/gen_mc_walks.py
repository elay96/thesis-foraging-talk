"""Generates the two walks for the manipulation-check slide, in the shape the
   original figure shows: in the clumpy arena a long travel leg into a tight
   scribble on each patch, and in the diffuse arena one meander that keeps
   covering new ground. Deterministic, seeded. Output is a 760-box SVG path."""
import json, math, pathlib, random

here = pathlib.Path(__file__).parent.parent
A = json.loads((here/"assets/arena.json").read_text())
S = 760

def kmeans(pts, k, seed=3, iters=40):
    rnd = random.Random(seed)
    cs = [list(p) for p in rnd.sample(pts, k)]
    for _ in range(iters):
        groups = [[] for _ in range(k)]
        for p in pts:
            i = min(range(k), key=lambda j: (p[0]-cs[j][0])**2 + (p[1]-cs[j][1])**2)
            groups[i].append(p)
        for i, g in enumerate(groups):
            if g:
                cs[i] = [sum(q[0] for q in g)/len(g), sum(q[1] for q in g)/len(g)]
    return cs

def clamp(v, lo, hi):
    return lo if v < lo else (hi if v > hi else v)

def clumpy_walk(seed=11):
    rnd = random.Random(seed)
    cs = kmeans([tuple(p) for p in A["C_PTS"]], 3, seed=5)
    cs.sort(key=lambda c: c[1])                      # top patch first
    pts = [(74.0, 700.0)]
    heading = math.atan2(cs[0][1]-700, cs[0][0]-74)
    for ci, c in enumerate(cs):
        # travel: long steps, almost straight, aimed at the patch
        while math.hypot(pts[-1][0]-c[0], pts[-1][1]-c[1]) > 52:
            want = math.atan2(c[1]-pts[-1][1], c[0]-pts[-1][0])
            d = (want - heading + math.pi) % (2*math.pi) - math.pi
            heading += clamp(d, -0.22, 0.22) + rnd.gauss(0, 0.09)
            step = 21
            pts.append((pts[-1][0] + math.cos(heading)*step,
                        pts[-1][1] + math.sin(heading)*step))
        # the patch: small steps, hard turns, held near the centre
        n = 150 if ci < 2 else 120
        for _ in range(n):
            heading += rnd.gauss(0, 1.15)
            step = 9.5
            nx = pts[-1][0] + math.cos(heading)*step
            ny = pts[-1][1] + math.sin(heading)*step
            dx, dy = nx-c[0], ny-c[1]
            r = math.hypot(dx, dy)
            if r > 58:                                # pulled back into the patch
                nx, ny = c[0] + dx/r*58, c[1] + dy/r*58
                heading = math.atan2(c[1]-ny, c[0]-nx) + rnd.gauss(0, 0.8)
            pts.append((nx, ny))
    return pts

def diffuse_walk(seed=29, n=1150):
    rnd = random.Random(seed)
    pts = [(96.0, 120.0)]
    heading = 0.55
    for _ in range(n):
        heading += rnd.gauss(0, 0.33)
        step = 15.5
        nx = pts[-1][0] + math.cos(heading)*step
        ny = pts[-1][1] + math.sin(heading)*step
        if nx < 46 or nx > S-46 or ny < 46 or ny > S-46:   # turn in at the wall
            cx, cy = S/2, S/2
            heading = math.atan2(cy-pts[-1][1], cx-pts[-1][0]) + rnd.gauss(0, 0.5)
            nx = pts[-1][0] + math.cos(heading)*step
            ny = pts[-1][1] + math.sin(heading)*step
        pts.append((clamp(nx, 40, S-40), clamp(ny, 40, S-40)))
    return pts

def path(pts):
    return "M " + " L ".join("%.1f %.1f" % (x, y) for x, y in pts)

out = {"C": path(clumpy_walk()), "D": path(diffuse_walk())}
p = here/"assets/mc_walks.json"
p.write_text(json.dumps(out, separators=(",", ":")))
print(p.name, p.stat().st_size//1024, "KB",
      "| clumpy pts", out["C"].count("L"), "| diffuse pts", out["D"].count("L"))

"""Slide 8's arenas, from Elay's own two recorded rounds.

The rounds were played in the Spatial Search Recorder artifact, which runs the
task's own loop: the constants, the physics and the drawing come straight out
of spatial_search/gameConfig.js and GameBoard.js, and the maps are the task's
own csv_resources. Each round logs what the task logs, a Movement_sample every
100 ms carrying x, y and heading, plus every resource collected and which turn
key was down. So nothing here is inferred: the heading is the heading the game
held, and the key caps are the keys that were actually pressed.

Drawing, as GameBoard.js draws it: black 600 px canvas, a collected resource as
a filled circle of VISUALS.RESOURCE_RADIUS in #7B96F9, the agent as a triangle
of VISUALS.AGENT_SIZE in #FFFF00 with its tip at (0, -10), and no trail.
"""
import json, math, pathlib

here   = pathlib.Path(__file__).parent.parent
CANVAS = 600.0
WRAP   = CANVAS/2        # a step longer than this crossed the toroidal seam

RUNS = {"C": "clumpy", "D": "diffuse"}

OFF = ("background:var(--capbg);color:var(--capfg);"
       "box-shadow:0 3px 0 var(--capedge);transform:translateY(0)")
ON  = ("background:var(--capon);color:var(--capink);"
       "box-shadow:0 0 0 var(--capedge);transform:translateY(3px)")

runs = {}
for f in sorted((here/"assets/sfg/runs/runs").glob("*.json")):
    d = json.loads(f.read_text())
    runs.setdefault(d["cond"], d)

data = {}
for key, cond in RUNS.items():
    d    = runs[cond]
    s    = d["samples"]                      # [x, y, heading, t, key]
    span = s[-1][3] - s[0][3]
    pc   = lambda t: (t - s[0][3]) / span * 100

    dots = [[x, y, round(pc(t), 3)] for x, y, t in d["marks"]]

    # the walk itself, drawn once the round is over. the world wraps, so the
    # line is broken at every seam crossing instead of being dragged across
    segs, cur, prev = [], [], None
    for x, y, h, t, k in s:
        if prev is not None and (abs(x - prev[0]) > WRAP or abs(y - prev[1]) > WRAP):
            segs.append(cur); cur = []
        cur.append((x, y)); prev = (x, y)
    segs.append(cur)
    trail = " ".join("M " + " L ".join("%d %d" % q for q in g)
                     for g in segs if len(g) > 1)

    # the line is drawn by the clock, not by its own length: one dashoffset
    # stop every few samples, each at the same moment the sprite reaches it,
    # so the pen stays under the sprite even though the task moves it slower
    # over a resource than over open ground
    walk, run_len, prev = [], 0.0, None
    for i, (x, y, h, t, k) in enumerate(s):
        if prev is not None and abs(x - prev[0]) <= WRAP and abs(y - prev[1]) <= WRAP:
            run_len += math.hypot(x - prev[0], y - prev[1])
        walk.append((pc(t), run_len))
        prev = (x, y)
    total = run_len or 1.0
    wl = "".join("%g%%{stroke-dashoffset:%.0f}" % (round(q, 4), total - L)
                 for i, (q, L) in enumerate(walk)
                 if i % 3 == 0 or i == len(walk) - 1)

    # the sprite. GameBoard.js draws it rotated by (90 - heading); the heading
    # itself is unrolled first so a step from 359 to 1 degrees is two degrees
    # and not a lap of the arena
    stops, prev, acc = [], None, float(s[0][2])
    for x, y, h, t, _ in s:
        p = pc(t)
        if prev is not None:
            if abs(x - prev[0]) > WRAP or abs(y - prev[1]) > WRAP:
                stops.append((round(p - 0.001, 4), prev[0], prev[1], acc))
            acc += (h - prev[2] + 540) % 360 - 180
        stops.append((round(p, 4), x, y, acc))
        prev = (x, y, h)
    kf = "".join("%g%%{transform:translate(%dpx,%dpx) rotate(%.0fdeg)}"
                 % (p, x, y, 90 - a) for p, x, y, a in stops)

    keys, held = {}, {}
    for nm, code in (("l", 1), ("r", 2)):
        on, out, n = False, [], 0
        for x, y, h, t, k in s:
            v = (k == code)
            if v != on:
                out.append((round(pc(t), 4), v)); on = v
                n += 1 if v else 0
        if on:
            out.append((100.0, False))
        keys[nm] = "0%{" + OFF + "}" + "".join(
            "%g%%{%s}" % (p, ON if v else OFF) for p, v in out)
        held[nm] = n

    turn = sum(abs(stops[i][3] - stops[i-1][3]) for i in range(1, len(stops)))
    data[key] = {"d": dots, "k": kf, "kl": keys["l"], "kr": keys["r"], "w": trail, "wl": wl, "wt": round(total),
                 "dur": round(span, 1), "t": len(dots), "n": len(s),
                 "map": d["map"], "hl": held["l"], "hr": held["r"],
                 "turns": round(turn/360, 1)}
    print("%s  %s map %d  %4.1fs  %3d samples  collected %3d  keys L%d R%d  "
          "turning %.1f full turns"
          % (key, cond, d["map"], span, len(s), len(dots), held["l"], held["r"], turn/360))

out = here/"assets/sfg_x.json"
out.write_text(json.dumps(data, separators=(",", ":")))
print(out.name, out.stat().st_size//1024, "KB")

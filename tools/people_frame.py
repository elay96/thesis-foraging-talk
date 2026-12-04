"""Cuts the four portraits out of the grid the external tool returned and gives
   each one the same disc: same background, same head size, same head height.
   The returned background is already flat, so nothing is matted here."""
import cv2, numpy as np, pathlib
here = pathlib.Path(__file__).parent.parent
GRID = here/"assets/people/gemini_grid.jpg"
OUT  = here/"assets/people/final"; OUT.mkdir(parents=True, exist_ok=True)
BG   = (0xAC, 0xB5, 0xBE)              # the flat grey the grid came back on
Q    = {"peter": (0, 0), "tyler": (0, 1), "yoed": (1, 0), "yuval": (1, 1)}
HEADW = 0.520                          # head width as a share of the disc
CROWN = 0.165                          # space above the crown, same share

def measure(q):
    d = np.linalg.norm(q.astype(np.float32) - np.array(BG[::-1], np.float32), axis=2)
    fg = cv2.morphologyEx((d > 26).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, 8)
    fg = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    rows = np.nonzero(fg.sum(1) > 12)[0]
    crown = rows[0]
    cols = np.nonzero(fg[crown:crown + int(fg.shape[0]*0.42)].any(0))[0]
    return crown, cols[-1] - cols[0], (cols[0] + cols[-1])/2

grid = cv2.imread(str(GRID))
s = grid.shape[0]//2
for name, (qy, qx) in Q.items():
    q = grid[qy*s:(qy+1)*s, qx*s:(qx+1)*s]
    crown, hw, cx = measure(q)
    S  = int(round(hw/HEADW))
    cy = crown - CROWN*S + S/2
    x, y = int(round(cx - S/2)), int(round(cy - S/2))
    # the shoulders run off the bottom of the tile, so that edge is extended
    bot = max(0, y + S - q.shape[0]) + 2
    q = cv2.copyMakeBorder(q, 0, bot, 0, 0, cv2.BORDER_REPLICATE)
    pad = max(0, -x, -y, x + S - q.shape[1]) + 2
    q = cv2.copyMakeBorder(q, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=BG[::-1])
    crop = cv2.resize(q[y+pad:y+pad+S, x+pad:x+pad+S], (720, 720), interpolation=cv2.INTER_AREA)
    disc = np.zeros((720, 720), np.uint8); cv2.circle(disc, (360, 360), 360, 255, -1)
    disc = cv2.GaussianBlur(disc, (0, 0), 1.1)
    cv2.imwrite(str(OUT/(name+"_g.png")), np.dstack([crop, disc]))
    print("%-7s crown=%4d headwidth=%4d  disc=%4d" % (name, crown, hw, S))

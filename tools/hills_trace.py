"""Lifts the walk out of the published Hills figure and leaves it as ink on a
   transparent ground, so the deck can frame it the same way it frames its own
   arenas. Only the axes, tick labels and panel letter are dropped; the walk
   itself is untouched."""
import cv2, numpy as np, pathlib
here = pathlib.Path(__file__).parent.parent

def plot_box(g):
    """the axes rectangle: the longest dark horizontal and vertical rules"""
    dark = (g < 150).astype(np.uint8)
    h, w = dark.shape
    rows = dark.sum(1); cols = dark.sum(0)
    rcand = np.nonzero(rows > w*0.45)[0]
    ccand = np.nonzero(cols > h*0.45)[0]
    return ccand[0], ccand[-1], rcand[0], rcand[-1]

for name in ("clumpy", "diffuse"):
    src = here/("assets/lib/hills_%s.png" % name)
    im = cv2.imread(str(src))
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    x0, x1, y0, y1 = plot_box(g)
    pad = 4
    crop = g[y0+pad:y1-pad, x0+pad:x1-pad]
    # the walk is everything dark that is left once the frame is gone
    a = np.clip((235 - crop.astype(np.int16))*2.4, 0, 255).astype(np.uint8)
    rgba = np.dstack([np.zeros_like(a), np.zeros_like(a), np.zeros_like(a), a])
    out = here/("assets/lib/hills_%s_trace.png" % name)
    cv2.imwrite(str(out), rgba)
    print(name, "box", (x0, x1, y0, y1), "->", rgba.shape[1], "x", rgba.shape[0],
          "ink %.3f" % ((a > 60).mean()))

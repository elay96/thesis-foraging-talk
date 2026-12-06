"""Trims the published Hills, Todd & Goldstone Figure 1b panels for the
manipulation-check slide: drops the panel letter and the figure's own title
band, keeps the axes, the tick labels and the walk. The deck writes the
condition name itself, so the paper's caption typography stays out."""
import cv2, numpy as np, pathlib
here = pathlib.Path(__file__).parent.parent

def plot_box(g):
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
    top = max(0, y0 - 14)                 # just above the axes box
    crop = im[top:, :]
    # a little white breathing room on every side
    crop = cv2.copyMakeBorder(crop, 18, 18, 18, 18, cv2.BORDER_CONSTANT,
                              value=(255, 255, 255))
    out = here/("assets/lib/hills_%s_panel.png" % name)
    cv2.imwrite(str(out), crop)
    print(name, "axes top", y0, "->", crop.shape[1], "x", crop.shape[0])

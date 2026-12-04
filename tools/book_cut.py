"""Cuts the 3D book render out of the checkerboard the image generator drew
   instead of real transparency. The checkerboard is the only place in the
   picture where a window holds both #FFFFFF and #CDCDCD and nothing else."""
import cv2, numpy as np, pathlib, sys
here = pathlib.Path(__file__).parent.parent
src  = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here/"assets/lib/book3d_raw.jpg"
im = cv2.imread(str(src)); h, w = im.shape[:2]
f = im.astype(np.float32)
neutral = (f.max(2) - f.min(2)) < 14
v = f.mean(2)
isA = (np.abs(v-255) < 18) & neutral
isB = (np.abs(v-205) < 18) & neutral
K = (45, 45)
bg = ((cv2.blur((isA | isB).astype(np.float32), K) > 0.86) &
      (cv2.blur(isA.astype(np.float32), K) > 0.16) &
      (cv2.blur(isB.astype(np.float32), K) > 0.16)).astype(np.uint8)
bg = cv2.dilate(cv2.morphologyEx(bg, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)),
                np.ones((9, 9), np.uint8))
n, lab = cv2.connectedComponents(bg)
border = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
keep = np.zeros_like(bg)
for i in border:
    if i: keep[lab == i] = 1
fg = (1 - keep).astype(np.uint8)
# stray checker squares cling to the edges; they are thin, so open them away
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (55, 55)))
n2, lab2, st, _ = cv2.connectedComponentsWithStats(fg, 8)
fg = (lab2 == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
# a book is a convex slab: the hull gives back the corners the opening rounded,
# then a small erosion pulls the edge inside the checkerboard fringe
cnt, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
hull = cv2.convexHull(max(cnt, key=cv2.contourArea))
fg = np.zeros_like(fg); cv2.drawContours(fg, [hull], -1, 1, -1)
fg = cv2.erode(fg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (29, 29)))
# the hull's corners can still reach over a checker square: drop any pixel the
# two-tone test called background in the first place
fg = (fg & (1 - cv2.dilate(bg, np.ones((5, 5), np.uint8)))).astype(np.uint8)
n3, lab3, st3, _ = cv2.connectedComponentsWithStats(fg, 8)
fg = (lab3 == 1 + np.argmax(st3[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
x, y, bw, bh = cv2.boundingRect(fg)
a = cv2.GaussianBlur((fg[y:y+bh, x:x+bw]*255).astype(np.uint8), (0, 0), 1.2)
rgba = np.dstack([im[y:y+bh, x:x+bw], a])
MAXW = 760                      # it is drawn about 256px wide on the slide
if rgba.shape[1] > MAXW:
    rgba = cv2.resize(rgba, (MAXW, round(bh*MAXW/bw)), interpolation=cv2.INTER_AREA)
out = here/"assets/lib/book3d.png"
cv2.imwrite(str(out), rgba, [cv2.IMWRITE_PNG_COMPRESSION, 9])
print(out.name, rgba.shape[1], "x", rgba.shape[0], "%d KB"%(out.stat().st_size//1024))

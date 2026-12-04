"""Keys the 3D book render off its green screen and writes a straight RGBA PNG.

   Green is dominant only in the backdrop, so the key is G minus the larger of
   R and B. Edge pixels carry a little green spill, which is pulled back by
   clamping G to the larger of the other two channels."""
import cv2, numpy as np, pathlib, sys
here = pathlib.Path(__file__).parent.parent
src  = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here/"assets/lib/book3d_raw.jpg"
dst  = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else here/"assets/lib/book3d.png"
MAXW = 760                                   # it is drawn about 256px wide

im = cv2.imread(str(src)); h, w = im.shape[:2]
b, g, r = [im[:, :, i].astype(np.float32) for i in range(3)]
key = g - np.maximum(r, b)                   # how green a pixel is
alpha = np.clip((70 - key)/40, 0, 1)         # 1 = keep, 0 = backdrop

hard = (alpha > 0.5).astype(np.uint8)
hard = cv2.morphologyEx(hard, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(hard, 8)
hard = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
ff = hard.copy(); cv2.floodFill(ff, np.zeros((h+2, w+2), np.uint8), (0, 0), 1)
hard = np.where(ff == 0, 1, hard).astype(np.uint8)       # fill any hole
near = cv2.dilate(hard, np.ones((7, 7), np.uint8))
alpha = alpha*near                                        # nothing floats free
alpha = np.where(cv2.erode(hard, np.ones((7, 7), np.uint8)) > 0, 1.0, alpha)

# pull the green spill out of the edge pixels
despill = im.astype(np.float32).copy()
cap = np.maximum(r, b)
despill[:, :, 1] = np.minimum(g, cap)
mix = np.clip((key + 10)/30, 0, 1)[:, :, None]            # only where green crept in
rgb = (im.astype(np.float32)*(1-mix) + despill*mix)

x, y, bw, bh = cv2.boundingRect((alpha > 0.03).astype(np.uint8))
out = np.dstack([rgb[y:y+bh, x:x+bw].astype(np.uint8),
                 (alpha[y:y+bh, x:x+bw]*255).astype(np.uint8)])
if out.shape[1] > MAXW:
    out = cv2.resize(out, (MAXW, round(bh*MAXW/bw)), interpolation=cv2.INTER_AREA)
cv2.imwrite(str(dst), out, [cv2.IMWRITE_PNG_COMPRESSION, 9])
print(dst.name, out.shape[1], "x", out.shape[0], "%d KB" % (dst.stat().st_size//1024))

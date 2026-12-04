"""Cuts each portrait off its own background and leaves a straight RGBA file.

   Studio shots (a smooth backdrop) get a real matte: the backdrop is modelled
   as a quadratic surface fitted to the border ring, alpha comes from the
   colour distance to that surface, and the foreground colour is unmixed so no
   halo of the old grey survives. A file that already carries a good alpha
   channel is taken as it is.
"""
import cv2, numpy as np, pathlib, sys

here = pathlib.Path(__file__).parent.parent
SRC  = here/"assets/people"
OUT  = here/"assets/people/cut2"; OUT.mkdir(parents=True, exist_ok=True)

def bg_matte(bgr, ring=0.055, soft=30.0, lo_q=99.4, lo_floor=10.0):
    h, w = bgr.shape[:2]
    I = bgr.astype(np.float32)
    # a head-and-shoulders portrait always touches the bottom edge, so the
    # backdrop is sampled from the top and from the upper half of the sides only
    m = np.zeros((h, w), bool)
    r = max(3, int(min(h, w)*ring))
    m[:r, :] = True
    m[:int(h*0.58), :r] = True
    m[:int(h*0.58), -r:] = True
    ys, xs = np.nonzero(m)
    def basis(u, v):
        u = u.astype(np.float32)/w; v = v.astype(np.float32)/h
        return np.stack([np.ones_like(u), u, v, u*u, v*v, u*v,
                         u*u*u, v*v*v, u*u*v, u*v*v], -1)
    X = basis(xs, ys)
    gy, gx = np.mgrid[0:h, 0:w]
    G = basis(gx, gy)
    # two passes: fit, throw out the ring pixels the subject intrudes into
    # (hair reaching the top edge, a shoulder in a corner), then fit again
    good = np.ones(len(xs), bool)
    for _ in range(3):
        B = np.zeros_like(I); res = np.zeros(len(xs), np.float32)
        for c in range(3):
            coef, *_ = np.linalg.lstsq(X[good], I[ys[good], xs[good], c], rcond=None)
            B[:, :, c] = G @ coef
            res += (I[ys, xs, c] - X @ coef)**2
        res = np.sqrt(res)
        s = 1.4826*np.median(np.abs(res - np.median(res))) + 1e-3
        good = res < np.median(res) + 3.0*s
    d = np.linalg.norm(I - B, axis=2)
    dr = d[ys[good], xs[good]]
    lo = np.median(dr) + 4.0*(1.4826*np.median(np.abs(dr - np.median(dr))) + 0.4)
    lo = max(lo, lo_floor)        # a near-perfect fit would otherwise keep everything
    a = np.clip((d - lo)/soft, 0, 1)
    # the subject is one blob: drop specks, fill holes
    hard = (a > 0.55).astype(np.uint8)
    hard = cv2.morphologyEx(hard, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(hard, 8)
    if n > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        keep = (lab == big).astype(np.uint8)
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
        ff = keep.copy()
        cv2.floodFill(ff, np.zeros((h+2, w+2), np.uint8), (0, 0), 1)
        keep = np.where(ff == 0, 1, keep).astype(np.uint8)   # holes belong to the subject
        near = cv2.dilate(keep, np.ones((21, 21), np.uint8)).astype(np.float32)
        a = a*near                                   # no alpha far from the subject
        a = np.where(keep > 0, 1.0, a)
    a = cv2.ximgproc.guidedFilter(bgr, (a*255).astype(np.uint8), 5, 90).astype(np.float32)/255 \
        if hasattr(cv2, "ximgproc") else cv2.GaussianBlur(a, (0, 0), 0.9)
    a = np.clip(a, 0, 1)
    # unmix: what colour the subject would be without the old backdrop behind it
    aa = np.maximum(a, 0.08)[..., None]
    F = np.clip((I - (1-aa)*B)/aa, 0, 255).astype(np.uint8)
    F = np.where((a > 0.9)[..., None], bgr, F)
    return F, (a*255).astype(np.uint8)

JOBS = {"peter": ("PETER.jpg", dict(soft=22, lo_floor=26)),
        "yoed":  ("YOAD.jpg",  dict(soft=26, lo_floor=12)),
        "tyler": ("TYLER.png", dict(soft=34, lo_floor=20, ring=0.10)),
        "yuval": ("YUVAL.png", None)}          # None = the file already has alpha

for key, (fn, opt) in JOBS.items():
    im = cv2.imread(str(SRC/fn), cv2.IMREAD_UNCHANGED)
    if opt is None:
        rgba = im if im.shape[2] == 4 else np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    else:
        bgr = im[:, :, :3]
        if fn == "TYLER.png":                  # trim the printed black frame first
            g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
            ys, xs = np.nonzero(g > 40)
            bgr = bgr[ys.min()+4:ys.max()-3, xs.min()+4:xs.max()-3]
        F, A = bg_matte(bgr, **opt)
        rgba = np.dstack([F, A])
    cv2.imwrite(str(OUT/(key+".png")), rgba)
    print(key, rgba.shape, "transparent %.3f" % ((rgba[:, :, 3] < 16).mean()))

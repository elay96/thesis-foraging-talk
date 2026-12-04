"""Puts each cut-out portrait on one flat grey disc.
   Run after assets/people/cut/*.png changes. GREY is the deck's choice."""
import numpy as np, cv2, pathlib, sys
here = pathlib.Path(__file__).parent.parent
GREY = (0xAE, 0xB8, 0xC0)                      # one grey for everyone
NAMES = ["peter", "tyler", "yoed", "yuval", "kinneret", "elay"]
for n in NAMES:
    src = here/("assets/people/cut/%s.png" % n)
    if not src.exists():
        print("skip", n); continue
    a = cv2.imread(str(src), cv2.IMREAD_UNCHANGED)
    h, w = a.shape[:2]
    bg = np.zeros((h, w, 3), np.uint8); bg[:, :] = (GREY[2], GREY[1], GREY[0])
    al = a[:, :, 3:4].astype(np.float32)/255.0
    comp = (a[:, :, :3].astype(np.float32)*al + bg.astype(np.float32)*(1-al)).astype(np.uint8)
    disc = np.zeros((h, w), np.uint8)
    cv2.circle(disc, (w//2, h//2), min(w, h)//2, 255, -1)
    disc = cv2.GaussianBlur(disc, (0, 0), 1.1)
    cv2.imwrite(str(here/("assets/people/final/%s_g.png" % n)), np.dstack([comp, disc]))
    print("wrote", n)

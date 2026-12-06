"""Crop the Hills, Jones & Todd (2012) word-jump figure out of Kinneret's
slide (assets/kin/s13_src.png) and emit it as black ink on transparency,
upscaled so it stays sharp at deck size.

The figure sits at x 598..851, y 346..733 in the 1467x825 original.
"""
from PIL import Image, ImageOps
import numpy as np, pathlib

SRC = pathlib.Path("assets/kin/s13_src.png")
OUT = pathlib.Path("assets/kin/word_jumps.png")
BOX = (590, 338, 859, 741)          # a little padding around the ink
SCALE = 4

im = Image.open(SRC).convert("L").crop(BOX)
im = im.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)

a = np.asarray(im).astype(np.float32)
# white paper -> transparent, dark ink -> opaque black
alpha = np.clip((238.0 - a) / 150.0, 0.0, 1.0)
# firm up the mid tones the upscale softened
alpha = np.clip(alpha * 1.22, 0.0, 1.0) ** 0.88

rgba = np.zeros(a.shape + (4,), dtype=np.uint8)
rgba[..., 0:3] = 0x13
rgba[..., 3] = (alpha * 255).astype(np.uint8)

out = Image.fromarray(rgba, "RGBA")
# trim to the ink
bb = out.getbbox()
out = out.crop(bb)
out.save(OUT)
print(OUT, out.size)

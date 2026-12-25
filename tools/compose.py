#!/usr/bin/env python3
"""Compose the 600x800 entry image: add shop sign and door number."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

img = Image.open(ROOT / "assets" / "base.png").convert("RGB")
# Centre-crop to 3:4, then resize to the required 600x800.
w, h = img.size
target = 3 / 4
if w / h > target:
    nw = int(h * target)
    img = img.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
else:
    nh = int(w / target)
    img = img.crop((0, (h - nh) // 2, w, (h + nh) // 2))
img = img.resize((600, 800), Image.LANCZOS)
d = ImageDraw.Draw(img)

# Sign band across the blank board at the top (left of the lens window).
d.rounded_rectangle([66, 36, 438, 132], radius=26, fill=(43, 16, 101))
d.rounded_rectangle([66, 36, 438, 132], radius=26, outline=(255, 107, 107), width=5)
f1 = ImageFont.truetype(FONT, 29)
f2 = ImageFont.truetype(FONT, 40)
d.text((252, 64), "THE THUMB-STOPPER", font=f1, fill="white", anchor="mm")
d.text((252, 104), "STUDIO", font=f2, fill=(255, 209, 102), anchor="mm")

# Door-number plaque over the blank round plaque beside the door.
cx, cy, r = 432, 605, 58
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 243, 214),
          outline=(255, 107, 107), width=6)
fn = ImageFont.truetype(FONT, 30)
fnum = ImageFont.truetype(FONT, 46)
d.text((cx, cy - 24), "No.", font=fn, fill=(43, 16, 101), anchor="mm")
d.text((cx, cy + 20), "112", font=fnum, fill=(43, 16, 101), anchor="mm")

out = ROOT / "assets" / "entry.png"
img.save(out, optimize=True)
print(out, img.size, out.stat().st_size)

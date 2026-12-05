#!/usr/bin/env python3
"""Draw the Cutest Puppy (build-time renderer).

Renders the puppy once, with Pillow shapes, to entry.png next to this
file; the entrypoint main.py ships those bytes. Kept in the repository so
the image's provenance is visible: a golden head with floppy brown ears,
a white blaze and muzzle, big dark eyes with bright catchlights, a pink
nose, a little tongue out, blush cheeks, a red collar with a gold tag,
and two front paws. Everything is drawn at 2x and downscaled to
1024x1024 for smooth edges. No network, no randomness, no files besides
the one PNG it writes.
"""

import os
import sys

from PIL import Image, ImageDraw

S = 2  # supersampling factor
W = 1024 * S
H = 1024 * S

CREAM = (253, 235, 200, 255)
CREAM_DEEP = (250, 222, 178, 255)
TAN = (232, 185, 111, 255)
TAN_DARK = (214, 158, 82, 255)
BROWN = (139, 90, 43, 255)
BROWN_DARK = (110, 68, 30, 255)
OUTLINE = (96, 58, 26, 255)
WHITE = (255, 255, 255, 255)
EYE = (43, 29, 20, 255)
PINK = (244, 143, 152, 255)
PINK_DARK = (232, 110, 125, 255)
NOSE = (214, 92, 102, 255)
RED = (206, 74, 74, 255)
GOLD = (240, 196, 90, 255)


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def paste_rotated(base, item, angle, center):
    """Paste an RGBA layer rotated by angle (deg) around its own centre,
    positioned so that centre lands at `center` on the base."""
    rot = item.rotate(angle, resample=Image.BICUBIC, expand=False)
    x = int(center[0] - rot.width / 2)
    y = int(center[1] - rot.height / 2)
    base.alpha_composite(rot, (x, y))


def ear(angle, center):
    """One long floppy ear, drawn upright then rotated into place."""
    e = layer()
    d = ImageDraw.Draw(e)
    d.ellipse([760, 420, 1080, 1180], fill=BROWN, outline=OUTLINE, width=10)
    d.ellipse([800, 470, 1040, 1130], fill=BROWN_DARK)
    d.ellipse([830, 520, 1010, 1080], fill=(122, 78, 38, 255))
    return paste_rotated, e, angle, center


def heart(draw, cx, cy, r, color):
    draw.ellipse([cx - r, cy - r, cx, cy + r * 0.6], fill=color)
    draw.ellipse([cx, cy - r, cx + r, cy + r * 0.6], fill=color)
    draw.polygon([(cx - r, cy + r * 0.2), (cx + r, cy + r * 0.2),
                  (cx, cy + r * 1.5)], fill=color)


def draw_puppy():
    img = Image.new("RGBA", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # soft background dots
    for (x, y, r, a) in [(300, 300, 90, 26), (1750, 260, 110, 22),
                         (180, 1500, 120, 20), (1880, 1420, 100, 24),
                         (1024, 180, 70, 18), (420, 900, 60, 16),
                         (1650, 900, 60, 16)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(214, 158, 82, a))

    # ground shadow
    d.ellipse([560, 1620, 1490, 1800], fill=(214, 158, 82, 90))

    # body and front paws
    d.ellipse([640, 1420, 1410, 1830], fill=TAN, outline=OUTLINE, width=10)
    d.ellipse([700, 1500, 1000, 1790], fill=WHITE, outline=OUTLINE, width=8)
    d.ellipse([1050, 1500, 1350, 1790], fill=WHITE, outline=OUTLINE, width=8)
    for x in (800, 1150):
        d.line([x, 1640, x, 1760], fill=(200, 170, 140, 255), width=6)
    d.line([850, 1500, 850, 1560], fill=(200, 170, 140, 255), width=5)
    d.line([1200, 1500, 1200, 1560], fill=(200, 170, 140, 255), width=5)

    # floppy ears (behind the head)
    for angle, cx, cy in [(-24, 480, 760), (24, 1570, 760)]:
        _, e, a, c = ear(angle, (cx, cy))
        paste_rotated(img, e, a, c)

    # head
    d.ellipse([420, 480, 1630, 1520], fill=TAN, outline=OUTLINE, width=12)

    # forehead blaze
    d.ellipse([880, 540, 1170, 900], fill=WHITE)

    # eyes with catchlights
    for cx in (770, 1280):
        d.ellipse([cx - 105, 800, cx + 105, 1010], fill=EYE)
        d.ellipse([cx - 105, 800, cx + 105, 1010], outline=OUTLINE, width=6)
        d.ellipse([cx - 55, 830, cx + 5, 890], fill=WHITE)
        d.ellipse([cx + 30, 920, cx + 65, 955], fill=WHITE)
    # happy upper lash arcs
    for cx in (770, 1280):
        d.arc([cx - 115, 760, cx + 115, 990], 180, 360, fill=OUTLINE, width=8)

    # blush cheeks
    d.ellipse([520, 1120, 700, 1230], fill=(244, 160, 150, 110))
    d.ellipse([1350, 1120, 1530, 1230], fill=(244, 160, 150, 110))

    # muzzle
    d.ellipse([760, 1080, 1290, 1420], fill=WHITE, outline=OUTLINE, width=8)

    # nose
    d.ellipse([930, 1090, 1120, 1210], fill=NOSE, outline=OUTLINE, width=6)
    d.ellipse([965, 1110, 1010, 1140], fill=(255, 255, 255, 160))

    # mouth and tongue
    d.arc([880, 1180, 1024, 1330], 0, 180, fill=OUTLINE, width=8)
    d.arc([1024, 1180, 1170, 1330], 0, 180, fill=OUTLINE, width=8)
    d.rounded_rectangle([985, 1240, 1065, 1420], radius=40,
                        fill=PINK, outline=OUTLINE, width=6)
    d.line([1025, 1300, 1025, 1400], fill=PINK_DARK, width=6)

    # red collar with gold tag
    d.arc([560, 1330, 1490, 1700], 20, 160, fill=RED, width=90)
    d.ellipse([985, 1560, 1085, 1660], fill=GOLD, outline=OUTLINE, width=6)
    heart(d, 1035, 1612, 16, RED)

    # floating hearts
    heart(d, 330, 420, 42, (244, 143, 152, 220))
    heart(d, 1730, 480, 34, (244, 143, 152, 200))
    heart(d, 1650, 250, 26, (244, 143, 152, 180))

    return img.resize((1024, 1024), Image.LANCZOS)


def main() -> None:
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    img = draw_puppy()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    img.convert("RGB").save(dest, format="PNG", optimize=True)
    size = os.path.getsize(dest)
    if size > 1_048_576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    if img.size != (1024, 1024):
        raise SystemExit(f"entry.png is {img.size}, gate is 1024x1024")


if __name__ == "__main__":
    main()

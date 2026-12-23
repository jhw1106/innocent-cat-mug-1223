#!/usr/bin/env python3
"""Draw an orange cat sitting innocently beside a knocked-over mug.

Pure PIL vector-style illustration, rendered at double size and
downscaled for smooth edges. Writes a 1024x1024 PNG to
/output/entry.png (override with ENTRY_OUTPUT_DIR) and also
refreshes preview.png next to this script when run locally.
"""

import math
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024
SS = 2


def sc(value):
    return value * SS


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(coords):
    return [(sc(x), sc(y)) for x, y in coords]


class Canvas:
    """Thin wrapper so every coordinate is written in 1024-space."""

    def __init__(self):
        self.img = Image.new("RGB", (SIZE * SS, SIZE * SS), (250, 232, 205))
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ellipse(self, b, **kw):
        self.d.ellipse(box(*b), **kw)

    def circle(self, cx, cy, r, **kw):
        self.ellipse((cx - r, cy - r, cx + r, cy + r), **kw)

    def rounded(self, b, radius, **kw):
        self.d.rounded_rectangle(box(*b), radius=sc(radius), **kw)

    def polygon(self, coords, **kw):
        self.d.polygon(pts(coords), **kw)

    def line(self, coords, width=4, **kw):
        self.d.line(pts(coords), width=int(sc(width)), joint="curve", **kw)

    def arc(self, b, start, end, width=4, **kw):
        self.d.arc(box(*b), start, end, width=int(sc(width)), **kw)

    def pieslice(self, b, start, end, **kw):
        self.d.pieslice(box(*b), start, end, **kw)


ORANGE = (240, 150, 58)
ORANGE_LIGHT = (250, 178, 92)
ORANGE_DARK = (205, 110, 34)
CREAM = (255, 244, 224)
COFFEE = (96, 54, 32)
COFFEE_DARK = (66, 36, 22)
COFFEE_LIGHT = (150, 96, 58)
INK = (46, 32, 30)
TEAL = (46, 140, 150)
TEAL_DARK = (32, 106, 118)


def paint_room(c: Canvas):
    # Warm wall with a soft vertical gradient.
    top, bot = (252, 236, 208), (244, 210, 168)
    for y in range(700):
        t = y / 700
        colour = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        c.d.rectangle([0, sc(y), sc(SIZE), sc(y + 1)], fill=colour)
    # Window with morning light, top right.
    c.rounded((688, 64, 960, 404), 18, fill=(255, 252, 244, 255))
    c.rounded((708, 84, 940, 384), 12, fill=(186, 228, 248, 255))
    c.circle(872, 150, 38, fill=(255, 224, 120, 255))
    c.ellipse((724, 250, 852, 306), fill=(255, 255, 255, 235))
    c.ellipse((796, 226, 924, 288), fill=(255, 255, 255, 220))
    c.line([(824, 84), (824, 384)], width=14, fill=(255, 252, 244, 255))
    c.line([(708, 234), (940, 234)], width=14, fill=(255, 252, 244, 255))
    c.rounded((672, 396, 976, 428), 10, fill=(214, 170, 124, 255))
    # Little plant on the sill.
    c.polygon([(724, 396), (786, 396), (776, 350), (734, 350)], fill=(206, 96, 66, 255))
    for ang in (-50, -25, 0, 25, 50):
        rad = math.radians(ang - 90)
        tip = (755 + 62 * math.cos(rad), 352 + 62 * math.sin(rad))
        c.line([(755, 352), tip], width=9, fill=(70, 160, 92, 255))
        c.circle(tip[0], tip[1], 15, fill=(92, 186, 108, 255))
    # Framed picture of a fish, top left — motive, framed.
    c.rounded((72, 84, 356, 330), 14, fill=(146, 96, 60, 255))
    c.rounded((92, 104, 336, 310), 8, fill=(222, 242, 240, 255))
    c.ellipse((140, 168, 292, 252), fill=(96, 178, 200, 255))
    c.polygon([(282, 210), (330, 172), (330, 248)], fill=(70, 150, 178, 255))
    c.circle(178, 200, 10, fill=(255, 255, 255, 255))
    c.circle(180, 202, 5, fill=INK + (255,))
    c.arc((196, 206, 248, 244), 20, 160, width=6, fill=(70, 150, 178, 255))
    for bx, by, br in [(150, 140, 9), (186, 126, 7), (118, 158, 6)]:
        c.circle(bx, by, br, outline=(140, 200, 214, 255), width=int(sc(4)))
    # Shelf with jars under the picture.
    c.rounded((64, 392, 380, 418), 8, fill=(186, 134, 92, 255))
    for jx, jw, jh, col in [
        (92, 58, 84, (238, 180, 110, 255)),
        (168, 48, 66, (170, 214, 200, 255)),
        (232, 62, 92, (244, 200, 170, 255)),
        (310, 44, 58, (200, 186, 232, 255)),
    ]:
        c.rounded((jx, 392 - jh, jx + jw, 392), 12, fill=col)
        c.rounded((jx + 6, 392 - jh - 14, jx + jw - 6, 392 - jh + 4), 6, fill=(146, 96, 60, 255))
    # Wooden table surface filling the lower third.
    for y in range(688, SIZE):
        t = (y - 688) / (SIZE - 688)
        colour = tuple(
            int(a + (b - a) * t)
            for a, b in zip((196, 142, 96), (156, 106, 68))
        )
        c.d.rectangle([0, sc(y), sc(SIZE), sc(y + 1)], fill=colour)
    c.d.rectangle([0, sc(688), sc(SIZE), sc(702)], fill=(220, 172, 122))
    rng = random.Random(31)
    for _ in range(46):
        y = rng.uniform(716, 1008)
        x = rng.uniform(0, 760)
        length = rng.uniform(120, 300)
        c.line([(x, y), (x + length, y + rng.uniform(-3, 3))],
               width=rng.uniform(2, 4), fill=(140, 94, 58, 110))
    for x in (170, 512, 854):
        c.line([(x, 702), (x - 60, SIZE)], width=5, fill=(132, 88, 54, 160))


def draw_coffee_spill(c: Canvas):
    # Main puddle spreading from the mug toward the viewer.
    blobs = [
        (560, 856, 300, 92), (700, 884, 240, 74), (430, 892, 210, 66),
        (610, 820, 230, 70), (790, 840, 150, 52), (350, 850, 140, 50),
    ]
    for cx, cy, w, h in blobs:
        c.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=COFFEE + (255,))
    for cx, cy, w, h in blobs[:3]:
        c.ellipse((cx - w / 3, cy - h / 3, cx + w / 3, cy + h / 3), fill=COFFEE_LIGHT + (120,))
    # Glossy highlights on the puddle.
    c.arc((470, 818, 700, 902), 195, 300, width=9, fill=(255, 226, 190, 170))
    c.arc((620, 848, 820, 922), 200, 295, width=7, fill=(255, 226, 190, 140))
    # Splash droplets flung outward.
    rng = random.Random(9)
    for _ in range(34):
        ang = rng.uniform(0, math.tau)
        dist = rng.uniform(190, 360)
        x = 610 + dist * math.cos(ang)
        y = 856 + dist * 0.34 * math.sin(ang)
        if 40 < x < 984 and 700 < y < 990:
            r = rng.uniform(4, 12)
            c.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=COFFEE + (235,))
    # A drip trail wandering off to the right edge.
    for x, y, r in [(872, 902, 20), (916, 922, 15), (952, 946, 11), (980, 968, 8)]:
        c.ellipse((x - r, y - r * 0.55, x + r, y + r * 0.55), fill=COFFEE + (255,))


def paw_print(c: Canvas, cx, cy, scale, angle_deg, colour):
    """One incriminating coffee paw print, rotated by angle."""
    ang = math.radians(angle_deg)
    cos_a, sin_a = math.cos(ang), math.sin(ang)

    def place(dx, dy):
        return (cx + (dx * cos_a - dy * sin_a) * scale,
                cy + (dx * sin_a + dy * cos_a) * scale)

    pad_x, pad_y = place(0, 10)
    c.ellipse((pad_x - 26 * scale, pad_y - 20 * scale,
               pad_x + 26 * scale, pad_y + 20 * scale), fill=colour)
    for dx, dy in [(-30, -14), (-11, -26), (11, -26), (30, -14)]:
        tx, ty = place(dx, dy)
        c.circle(tx, ty, 10 * scale, fill=colour)


def draw_mug(c: Canvas):
    # Tipped-over teal mug lying on its side, mouth facing viewer-left.
    # Body: a slanted rounded slab.
    c.polygon([(612, 742), (806, 700), (848, 842), (654, 884)], fill=TEAL + (255,))
    c.polygon([(612, 742), (700, 724), (742, 864), (654, 884)], fill=TEAL_DARK + (255,))
    # Rim ellipse at the mouth with dark coffee still inside.
    c.ellipse((566, 724, 700, 902), fill=(240, 248, 248, 255))
    c.ellipse((580, 738, 686, 888), fill=COFFEE_DARK + (255,))
    c.ellipse((596, 762, 656, 864), fill=COFFEE + (255,))
    c.arc((592, 752, 676, 874), 120, 260, width=8, fill=(255, 226, 190, 180))
    # Coffee dribbling from the lip into the puddle.
    c.polygon([(596, 872), (640, 880), (652, 916), (590, 912)], fill=COFFEE + (255,))
    # Handle loop on the far side, half sunk in the spill.
    c.arc((756, 730, 908, 892), -78, 122, width=32, fill=TEAL + (255,))
    c.arc((756, 730, 908, 892), -78, 122, width=13, fill=(110, 196, 204, 255))
    c.circle(806, 716, 20, fill=TEAL + (255,))
    c.circle(838, 868, 20, fill=TEAL + (255,))
    # Painted paw motif on the mug — irony noted.
    paw_print(c, 748, 792, 0.85, 18, (255, 255, 255, 235))
    # Crack lines near the rim.
    c.line([(688, 760), (716, 786), (706, 812)], width=5, fill=TEAL_DARK + (255,))
    c.line([(716, 786), (744, 792)], width=5, fill=TEAL_DARK + (255,))


def draw_cat_body(c: Canvas):
    # Tail curled around the side, tip twitching up.
    tail = []
    for i in range(41):
        t = i / 40
        ang = math.radians(150 - 190 * t)
        x = 330 + 235 * math.cos(ang)
        y = 800 + 118 * math.sin(ang) - 130 * t * t
        tail.append((x, y))
    c.line(tail, width=64, fill=ORANGE + (255,))
    c.line(tail[30:], width=64, fill=CREAM + (255,))
    for i in (6, 13, 20):
        x, y = tail[i]
        c.circle(x, y, 33, fill=ORANGE_DARK + (160,))
    # Sitting loaf body, big and round.
    c.ellipse((150, 470, 560, 902), fill=ORANGE + (255,))
    c.ellipse((176, 496, 534, 884), fill=ORANGE_LIGHT + (255,))
    # Cream chest bib.
    c.ellipse((252, 580, 458, 884), fill=CREAM + (255,))
    c.polygon([(300, 560), (410, 560), (440, 700), (270, 700)], fill=CREAM + (255,))
    # Back stripes.
    for i, (x, y) in enumerate([(206, 560), (196, 640), (206, 720), (500, 560), (512, 648)]):
        c.arc((x - 46, y - 26, x + 46, y + 40), 300, 70, width=15, fill=ORANGE_DARK + (200,))
    # Haunches.
    c.ellipse((150, 712, 330, 902), fill=ORANGE + (255,))
    c.ellipse((392, 712, 562, 902), fill=ORANGE + (255,))
    c.arc((176, 742, 330, 896), 100, 250, width=10, fill=ORANGE_DARK + (170,))
    c.arc((398, 742, 540, 896), -70, 80, width=10, fill=ORANGE_DARK + (170,))
    # Front legs planted neatly together — picture of innocence.
    for cx in (308, 402):
        c.rounded((cx - 40, 700, cx + 40, 884), 38, fill=ORANGE_LIGHT + (255,))
        c.ellipse((cx - 48, 838, cx + 48, 902), fill=CREAM + (255,))
        for dx in (-24, 0, 24):
            c.line([(cx + dx, 862), (cx + dx, 890)], width=6, fill=(222, 192, 162, 255))
    # The right front paw is stained with coffee. Evidence.
    c.ellipse((360, 844, 454, 904), fill=(196, 138, 96, 255))
    c.ellipse((378, 860, 438, 900), fill=COFFEE_LIGHT + (220,))
    for dx in (-24, 0, 24):
        c.line([(402 + dx, 862), (402 + dx, 890)], width=6, fill=COFFEE_DARK + (220,))
    # Side paws peeking out.
    c.ellipse((158, 846, 268, 908), fill=CREAM + (255,))
    c.ellipse((452, 846, 562, 908), fill=CREAM + (255,))
    for cx in (213, 507):
        for dx in (-26, 0, 26):
            c.line([(cx + dx, 870), (cx + dx, 898)], width=6, fill=(222, 192, 162, 255))


def draw_cat_head(c: Canvas):
    # Ears, one slightly folded in fake nonchalance.
    c.polygon([(196, 330), (222, 128), (356, 252)], fill=ORANGE + (255,))
    c.polygon([(228, 300), (244, 178), (326, 252)], fill=(255, 172, 178, 255))
    c.polygon([(514, 330), (540, 150), (404, 244)], fill=ORANGE + (255,))
    c.polygon([(500, 298), (514, 196), (434, 250)], fill=(255, 172, 178, 255))
    c.polygon([(514, 330), (540, 150), (492, 262)], fill=ORANGE_DARK + (255,))
    # Big round head.
    c.ellipse((150, 196, 560, 612), fill=ORANGE + (255,))
    c.ellipse((176, 220, 534, 590), fill=ORANGE_LIGHT + (255,))
    # Cheek fluff.
    for sign in (-1, 1):
        for k in range(3):
            y = 428 + k * 46
            c.polygon(
                [(355 + sign * 168, y), (355 + sign * 242, y + 24), (355 + sign * 162, y + 50)],
                fill=ORANGE + (255,),
            )
    # Forehead tabby stripes.
    for dx, length in [(-72, 62), (-36, 84), (0, 92), (36, 84), (72, 62)]:
        c.line([(355 + dx, 224), (355 + dx * 0.9, 224 + length)], width=17,
               fill=ORANGE_DARK + (220,))
    # Cream muzzle.
    c.ellipse((238, 420, 472, 596), fill=CREAM + (255,))
    # Enormous eyes glancing up and away — anywhere but the mug.
    for cx in (272, 438):
        c.ellipse((cx - 58, 320, cx + 58, 472), fill=(255, 255, 255, 255))
        c.ellipse((cx - 44, 332, cx + 44, 460), fill=(88, 168, 92, 255))
        c.ellipse((cx - 30, 344, cx + 30, 448), fill=(52, 128, 70, 255))
        # Pupils pushed to the top corner, maximum innocence.
        c.ellipse((cx + 2, 338, cx + 34, 420), fill=(30, 24, 26, 255))
        c.circle(cx + 24, 358, 12, fill=(255, 255, 255, 255))
        c.circle(cx + 6, 396, 6, fill=(255, 255, 255, 230))
        c.arc((cx - 58, 320, cx + 58, 472), 180, 360, width=8, fill=INK + (255,))
    # Raised worried brows.
    c.arc((216, 292, 330, 352), 195, 320, width=10, fill=ORANGE_DARK + (255,))
    c.arc((382, 292, 496, 352), 220, 345, width=10, fill=ORANGE_DARK + (255,))
    # Blush and a coffee speckle on one cheek.
    c.ellipse((190, 452, 282, 502), fill=(255, 150, 145, 150))
    c.ellipse((430, 452, 522, 502), fill=(255, 150, 145, 150))
    c.circle(486, 486, 9, fill=COFFEE + (220,))
    c.circle(504, 468, 6, fill=COFFEE + (200,))
    # Tiny pink nose and a tight, silent mouth.
    c.polygon([(332, 472), (378, 472), (355, 498)], fill=(245, 130, 150, 255))
    c.line([(355, 498), (355, 516)], width=6, fill=INK + (255,))
    c.arc((318, 500, 355, 538), 300, 90, width=7, fill=INK + (255,))
    c.arc((355, 500, 392, 538), 90, 240, width=7, fill=INK + (255,))
    # One fang of denial.
    c.polygon([(374, 522), (390, 522), (382, 546)], fill=(255, 255, 255, 255))
    # Long whiskers, trembling slightly.
    for sign in (-1, 1):
        for k, dy in enumerate((-26, 0, 26)):
            start = (355 + sign * 74, 488 + dy // 2)
            end = (355 + sign * 252, 470 + dy + k * 6)
            mid = (355 + sign * 170, 478 + dy)
            c.line([start, mid, end], width=5, fill=(255, 255, 255, 235))


def draw_evidence(c: Canvas):
    # Coffee paw prints marching from the puddle straight to the cat.
    paw_print(c, 596, 938, 1.0, -24, COFFEE + (235,))
    paw_print(c, 512, 962, 0.95, 14, COFFEE + (220,))
    paw_print(c, 428, 940, 0.9, -18, COFFEE + (205,))
    # A spoon that also mysteriously fell.
    c.line([(150, 952), (300, 918)], width=13, fill=(196, 204, 214, 255))
    c.ellipse((282, 892, 352, 934), fill=(214, 222, 232, 255))
    c.ellipse((296, 900, 338, 926), fill=(240, 246, 252, 255))
    c.ellipse((300, 904, 330, 920), fill=COFFEE_LIGHT + (200,))
    # Question-mark sparkle of feigned confusion above the head.
    c.arc((566, 150, 646, 238), 140, 430, width=17, fill=(255, 196, 64, 255))
    c.line([(606, 226), (606, 262)], width=17, fill=(255, 196, 64, 255))
    c.circle(606, 296, 12, fill=(255, 196, 64, 255))
    # Small sweat drop of guilt, sliding past one ear.
    c.polygon([(128, 252), (156, 306), (100, 306)], fill=(140, 210, 250, 255))
    c.circle(128, 302, 28, fill=(140, 210, 250, 255))
    c.circle(117, 293, 8, fill=(255, 255, 255, 230))


def render() -> Image.Image:
    c = Canvas()
    paint_room(c)
    # Soft shadow under cat and mug.
    shadow = Image.new("RGBA", (SIZE * SS, SIZE * SS), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse(box(120, 856, 900, 962), fill=(90, 50, 30, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(sc(18)))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), shadow).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img, "RGBA")
    draw_coffee_spill(c)
    draw_cat_body(c)
    draw_mug(c)
    draw_cat_head(c)
    draw_evidence(c)
    return c.img.resize((SIZE, SIZE), Image.LANCZOS)


def main() -> None:
    image = render()
    override = os.environ.get("ENTRY_OUTPUT_DIR", "").strip()
    folder = Path(override) if override else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    image.save(folder / "entry.png")
    print(f"wrote {image.size[0]}x{image.size[1]} PNG to {folder / 'entry.png'}")
    preview = Path(__file__).resolve().parent / "preview.png"
    try:
        image.save(preview)
        print(f"wrote preview to {preview}")
    except OSError:
        pass


if __name__ == "__main__":
    main()

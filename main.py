#!/usr/bin/env python3
"""The Cat Is Innocent — one deterministic image, no caption needed.

An orange cat sits upright with its eyes serenely closed, front paws
neatly together, beside a tipped-over plant pot. A loop of muddy paw
prints leads from the spilled soil straight back to the cat's feet,
and one leaf is still stuck on its head. The joke must read at
thumbnail size: big shapes, flat colour, thick outlines, no text.
"""
import os

from PIL import Image, ImageDraw

W = H = 1600
OUTLINE = (59, 35, 20)
CREAM = (255, 243, 214)
FLOOR = (214, 232, 197)
ORANGE = (245, 140, 40)
ORANGE_DARK = (214, 102, 22)
CREAM_FUR = (255, 226, 178)
PINK = (244, 130, 140)
TERRA = (196, 84, 48)
TERRA_DARK = (158, 62, 34)
SOIL = (84, 52, 30)
SOIL_DARK = (62, 38, 20)
LEAF = (46, 160, 76)
LEAF_DARK = (30, 122, 54)


def leaf(d, cx, cy, length, width, angle_deg, fill=LEAF):
    """A smooth pointed leaf: width follows a sine profile base->tip."""
    import math

    a = math.radians(angle_deg)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    base = (cx - ux * length * 0.3, cy - uy * length * 0.3)
    tip = (cx + ux * length, cy + uy * length)
    pts = []
    steps = 14
    for side in (1, -1):
        rng = range(steps + 1) if side == 1 else range(steps, -1, -1)
        for i in rng:
            t = i / steps
            along = -0.3 + 1.3 * t
            w = width * math.sin(math.pi * min(t * 1.08, 1.0)) ** 0.8
            pts.append((cx + ux * length * along + side * vx * w,
                        cy + uy * length * along + side * vy * w))
    d.polygon(pts, fill=fill, outline=OUTLINE, width=8)
    d.line([base, tip], fill=LEAF_DARK, width=6)


def paw(d, cx, cy, scale=1.0, angle_deg=0):
    """One muddy paw print: a pad plus four toes, rotated as a group."""
    import math

    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def rot(x, y):
        return (cx + (x * ca - y * sa) * scale, cy + (x * sa + y * ca) * scale)

    # main pad: a rounded blob, wider than tall
    pts = []
    for i in range(20):
        t = 2 * math.pi * i / 20
        pts.append(rot(38 * math.cos(t), 4 + 30 * math.sin(t)))
    d.polygon(pts, fill=SOIL_DARK)
    # toes
    for tx, ty, r in [(-42, -34, 13), (-15, -50, 14), (15, -50, 14), (42, -34, 13)]:
        px, py = rot(tx, ty)
        rr = r * scale
        d.ellipse([px - rr, py - rr * 1.25, px + rr, py + rr * 1.25], fill=SOIL_DARK)


def draw():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # floor band + skirting line
    d.rectangle([0, 1180, W, H], fill=FLOOR)
    d.line([(0, 1180), (W, 1180)], fill=OUTLINE, width=10)

    # a picture frame hanging crooked on the wall (someone bumped it):
    # rotated rectangle, string to a nail, a little fish inside
    import math as _m

    def rot_pt(cx, cy, x, y, deg):
        a = _m.radians(deg)
        return (cx + x * _m.cos(a) - y * _m.sin(a),
                cy + x * _m.sin(a) + y * _m.cos(a))

    fcx, fcy, tilt = 1225, 330, 9
    frame = [rot_pt(fcx, fcy, x, y, tilt)
             for x, y in [(-190, -140), (190, -140), (190, 140), (-190, 140)]]
    inner = [rot_pt(fcx, fcy, x, y, tilt)
             for x, y in [(-150, -102), (150, -102), (150, 102), (-150, 102)]]
    nail = (fcx, fcy - 215)
    d.line([nail, frame[0]], fill=OUTLINE, width=7)
    d.line([nail, frame[1]], fill=OUTLINE, width=7)
    d.ellipse([nail[0] - 13, nail[1] - 13, nail[0] + 13, nail[1] + 13],
              fill=OUTLINE)
    d.polygon(frame, fill=(150, 96, 52), outline=OUTLINE, width=10)
    d.polygon(inner, fill=(214, 240, 248), outline=OUTLINE, width=8)
    # fish: body + tail, both rotated with the frame
    fish = [rot_pt(fcx, fcy, x, y, tilt) for x, y in
            [(-95, 0), (-40, -48), (45, -42), (95, 0), (45, 42), (-40, 48)]]
    d.polygon(fish, fill=(64, 170, 196), outline=OUTLINE, width=8)
    tail_f = [rot_pt(fcx, fcy, x, y, tilt) for x, y in
              [(88, 0), (138, -46), (138, 46)]]
    d.polygon(tail_f, fill=(64, 170, 196), outline=OUTLINE, width=8)
    eye = rot_pt(fcx, fcy, -58, -12, tilt)
    d.ellipse([eye[0] - 10, eye[1] - 10, eye[0] + 10, eye[1] + 10], fill=OUTLINE)

    # ---- spilled soil (right, under the pot) ----
    d.ellipse([880, 1160, 1560, 1400], fill=SOIL)
    d.ellipse([960, 1130, 1480, 1330], fill=SOIL)
    for x, y, r in [(1020, 1240, 26), (1180, 1300, 32), (1360, 1230, 24),
                    (1280, 1180, 20), (1100, 1185, 18), (1450, 1300, 26)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=SOIL_DARK)

    # ---- tipped terracotta pot, lying on its side, mouth facing left ----
    # body (trapezoid rotated: wide mouth left, narrow base right)
    d.polygon([(1010, 880), (1010, 1220), (1400, 1140), (1400, 960)],
              fill=TERRA, outline=OUTLINE, width=12)
    # rim at the mouth
    d.rounded_rectangle([950, 850, 1040, 1250], radius=36,
                        fill=TERRA_DARK, outline=OUTLINE, width=12)
    # dark opening
    d.ellipse([965, 900, 1025, 1200], fill=SOIL_DARK)
    # base ring
    d.rounded_rectangle([1370, 945, 1430, 1155], radius=24,
                        fill=TERRA_DARK, outline=OUTLINE, width=10)
    # stripe on the pot body
    d.line([(1120, 905), (1120, 1195)], fill=TERRA_DARK, width=22)

    # ---- plant sprawled out of the pot mouth (stems first, so no leaf floats) ----
    for x1, y1 in [(800, 930), (760, 1050), (820, 1160), (880, 850), (1010, 800)]:
        d.line([(985, 1050), (x1, y1)], fill=LEAF_DARK, width=14)
    leaf(d, 855, 925, 215, 60, 198)
    leaf(d, 830, 1045, 245, 66, 178)
    leaf(d, 875, 1155, 205, 56, 152)
    leaf(d, 915, 845, 195, 54, 232)
    leaf(d, 1025, 815, 175, 48, 262)

    # ---- the cat: sitting upright, eyes closed, paws together ----
    # golden halo behind the ears: innocence, advertised
    d.ellipse([345, 128, 615, 228], outline=OUTLINE, width=34)
    d.ellipse([345, 128, 615, 228], outline=(242, 183, 49), width=22)

    # haunches
    d.ellipse([215, 900, 745, 1370], fill=ORANGE, outline=OUTLINE, width=12)
    # torso
    d.ellipse([275, 620, 685, 1240], fill=ORANGE, outline=OUTLINE, width=12)
    # cream chest
    d.ellipse([375, 760, 585, 1180], fill=CREAM_FUR)
    # stripes on haunches
    for x0, y0, x1, y1 in [(270, 1010, 360, 1050), (265, 1100, 355, 1135),
                           (690, 1010, 600, 1050), (695, 1100, 605, 1135)]:
        d.line([(x0, y0), (x1, y1)], fill=ORANGE_DARK, width=20)

    # tail wrapped around the front of the haunches: a crescent band
    # (outer arc + inner arc) with round caps and stripes across it
    import math

    def arc_pts(rx, ry, a0, a1, n=40):
        return [(480 + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 1180 + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
                for i in range(n + 1)]

    band = arc_pts(322, 252, 12, 168) + arc_pts(244, 176, 168, 12)
    d.polygon(band, fill=ORANGE, outline=OUTLINE, width=11)
    for cx, cy in [(757, 1240), (203, 1240)]:
        d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38],
                  fill=ORANGE, outline=OUTLINE, width=10)
    for ang in (55, 90, 125):
        a = math.radians(ang)
        d.line([(480 + 300 * math.cos(a), 1180 + 232 * math.sin(a)),
                (480 + 258 * math.cos(a), 1180 + 188 * math.sin(a))],
               fill=ORANGE_DARK, width=20)

    # front legs straight down, paws neatly together (the innocent pose)
    d.rounded_rectangle([395, 900, 475, 1330], radius=40,
                        fill=ORANGE, outline=OUTLINE, width=10)
    d.rounded_rectangle([485, 900, 565, 1330], radius=40,
                        fill=ORANGE, outline=OUTLINE, width=10)
    d.ellipse([385, 1290, 485, 1375], fill=CREAM_FUR, outline=OUTLINE, width=10)
    d.ellipse([475, 1290, 575, 1375], fill=CREAM_FUR, outline=OUTLINE, width=10)
    # toe lines
    for x in (420, 450, 510, 540):
        d.line([(x, 1315), (x, 1355)], fill=OUTLINE, width=7)

    # ears
    d.polygon([(300, 430), (330, 215), (475, 345)], fill=ORANGE,
              outline=OUTLINE, width=12)
    d.polygon([(660, 430), (630, 215), (485, 345)], fill=ORANGE,
              outline=OUTLINE, width=12)
    d.polygon([(335, 395), (352, 275), (435, 350)], fill=PINK)
    d.polygon([(625, 395), (608, 275), (525, 350)], fill=PINK)

    # head
    d.ellipse([270, 300, 690, 720], fill=ORANGE, outline=OUTLINE, width=12)
    # forehead stripes
    for x in (415, 480, 545):
        d.line([(x, 330), (x, 405)], fill=ORANGE_DARK, width=18)
    # cheek stripes
    d.line([(300, 540), (375, 560)], fill=ORANGE_DARK, width=16)
    d.line([(660, 540), (585, 560)], fill=ORANGE_DARK, width=16)

    # closed, serene eyes (downward arcs = smug innocence)
    d.arc([345, 470, 445, 545], start=15, end=165, fill=OUTLINE, width=15)
    d.arc([515, 470, 615, 545], start=15, end=165, fill=OUTLINE, width=15)
    # raised innocent brows
    d.arc([350, 425, 440, 485], start=200, end=340, fill=OUTLINE, width=10)
    d.arc([520, 425, 610, 485], start=200, end=340, fill=OUTLINE, width=10)

    # muzzle: cream patch, tiny pink nose, small satisfied smile
    d.ellipse([405, 545, 555, 665], fill=CREAM_FUR)
    d.polygon([(455, 565), (505, 565), (480, 600)], fill=PINK,
              outline=OUTLINE, width=7)
    d.arc([430, 585, 480, 640], start=20, end=160, fill=OUTLINE, width=10)
    d.arc([480, 585, 530, 640], start=20, end=160, fill=OUTLINE, width=10)

    # whiskers
    for x0, y0, x1, y1 in [(395, 575, 255, 545), (395, 605, 260, 615),
                           (565, 575, 705, 545), (565, 605, 700, 615)]:
        d.line([(x0, y0), (x1, y1)], fill=OUTLINE, width=7)

    # blush cheeks: maximum cuteness, minimum credibility
    d.ellipse([315, 565, 395, 615], fill=(250, 160, 150))
    d.ellipse([565, 565, 645, 615], fill=(250, 160, 150))

    # one front paw is still muddy — nobody told the cat
    d.ellipse([498, 1322, 552, 1362], fill=SOIL)
    d.ellipse([488, 1308, 522, 1336], fill=SOIL_DARK)

    # ---- muddy paw-print trail, in the foreground so nothing hides it:
    # spilled soil -> arc across the floor -> right up to the cat's feet.
    # Toes stay roughly upright with a slight alternating tilt: that is
    # what makes each print read as a paw at thumbnail size.
    trail = [
        (930, 1425, 1.25, -18),
        (795, 1495, 1.3, 14),
        (650, 1515, 1.3, -14),
        (515, 1485, 1.25, 12),
    ]
    for x, y, s, ang in trail:
        paw(d, x, y, s, ang)

    # the one leaf stuck on its head — the tell
    leaf(d, 585, 300, 185, 56, -38)

    return img


def main():
    # Drawn on a 1600 canvas for smooth shapes, saved at 1024x1024:
    # the scorer caps entry.png at 1024 by 1024 pixels and 1 MiB.
    img = draw().resize((1024, 1024), Image.LANCZOS)
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "entry.png")
    img.save(local)
    print(f"wrote {local} ({img.width}x{img.height})")
    try:
        os.makedirs("/output", exist_ok=True)
        out = os.path.join("/output", "entry.png")
        img.save(out)
        print(f"wrote {out}")
    except OSError as exc:
        print(f"/output not writable ({exc}); local copy only")


if __name__ == "__main__":
    main()

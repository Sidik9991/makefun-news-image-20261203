# render03r.py — atlas page renderer for news-image-20261203 FULL-DAY
# REFRESH. Same layout as render03.py (morning), with: 34 digest lines
# (2 cols x 17 rows), dynamic badge/digest header, new "probe"
# pictogram for Europa Clipper, updated footer sources. Audit rules
# unchanged: warnings collected, never exit non-zero on content.
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import data03r as D

W, H = 1024, 1024
PAD = 16
INNER = W - 2 * PAD

INK = (20, 20, 22)
PAPER = (253, 252, 249)
RED = (178, 24, 24)
NAVY = (24, 38, 62)
GREY = (112, 110, 104)
RULE = (206, 201, 191)
KPI_BG = (239, 235, 227)
CARD = (255, 255, 255)
SEA = (216, 227, 233)
LAND = (233, 223, 201)
TAG_BG = {"CLAIM": (178, 24, 24), "REPORTED": (146, 96, 0),
          "OFFICIAL": (24, 90, 52)}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_fonts = {}
WARN = []


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def text_w(dr, s, f):
    return dr.textlength(s, font=f)


def wrap(dr, s, f, max_w):
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if text_w(dr, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_w(dr, word, f) > max_w:
                WARN.append(f"word wider than box: {word!r}")
                lines.append(word)
                cur = ""
            else:
                cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(dr, s, path, top, floor, max_w, max_lines):
    """Largest font in [floor, top] wrapping into max_lines; if none fits,
    use the floor font and warn instead of failing."""
    for size in range(top, floor - 1, -1):
        f = font(path, size)
        lines = wrap(dr, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
    f = font(path, floor)
    lines = wrap(dr, s, f, max_w)
    WARN.append(f"overflow {max_lines} lines at floor {floor}: {s!r} "
                f"-> {len(lines)} lines")
    return f, lines[:max_lines]


def put_wrapped(dr, x, y, s, path, top, floor, max_w, max_lines,
                fill=INK, leading=None):
    f, lines = fit(dr, s, path, top, floor, max_w, max_lines)
    step = leading or int(f.size * 1.18)
    for i, ln in enumerate(lines):
        dr.text((x, y + i * step), ln, font=f, fill=fill)
    return y + len(lines) * step


# ---------------------------------------------------------------- pictograms
def scene(kind, w, h):
    """One flat-vector scene per story kind, drawn at tile size."""
    tile = Image.new("RGB", (w, h), (233, 229, 221))
    dr = ImageDraw.Draw(tile)
    cx, cy = w // 2, h // 2
    if kind == "ballot":
        dr.rectangle([0, 0, w, h], fill=(30, 58, 96))
        dr.rectangle([cx - 30, cy - 26, cx + 30, cy + 26], fill=PAPER)
        dr.rectangle([cx - 30, cy - 26, cx + 30, cy - 14], fill=RED)
        dr.rectangle([cx - 22, cy - 4, cx + 22, cy + 16], fill=(238, 234, 226))
        dr.polygon([(cx - 16, cy + 6), (cx - 6, cy + 14), (cx + 18, cy - 8)],
                   fill=(24, 90, 52))
        dr.polygon([(cx - 14, cy - 34), (cx - 2, cy - 34), (cx - 8, cy - 28)],
                   fill=(240, 180, 60))
    elif kind == "tanker":
        dr.rectangle([0, 0, w, h], fill=(24, 48, 70))
        dr.ellipse([cx + 22, cy - 42, cx + 38, cy - 26], fill=(240, 190, 70))
        dr.polygon([(cx - 46, cy - 4), (cx + 46, cy - 4), (cx + 38, cy + 14),
                    (cx - 38, cy + 14)], fill=(176, 58, 38))
        dr.rectangle([cx - 18, cy - 22, cx + 10, cy - 4], fill=(226, 220, 206))
        dr.rectangle([cx + 16, cy - 30, cx + 20, cy - 4], fill=(226, 220, 206))
        for yy in (cy + 22, cy + 30):
            pts = [(x, yy + 3 * math.sin(x / 6.0)) for x in range(0, w + 4, 4)]
            pts += [(w, h), (0, h)]
            dr.polygon(pts, fill=(126, 182, 212))
        dr.ellipse([cx - 44, cy + 2, cx - 34, cy + 12], fill=(240, 120, 40))
    elif kind == "troops":
        dr.rectangle([0, 0, w, h], fill=(48, 62, 46))
        dr.polygon([(cx - 26, cy - 30), (cx + 26, cy - 30), (cx, cy - 2)],
                   fill=(92, 110, 82))
        dr.rectangle([cx - 30, cy - 4, cx + 30, cy + 2], fill=(60, 76, 56))
        dr.rectangle([cx - 24, cy + 2, cx + 24, cy + 36], fill=(118, 128, 98))
        dr.rectangle([cx - 4, cy + 2, cx + 4, cy + 36], fill=(178, 24, 24))
        dr.line([cx + 30, cy - 28, cx + 30, cy + 2], fill=(240, 180, 60),
                width=3)
        dr.polygon([(cx + 30, cy - 28), (cx + 46, cy - 22), (cx + 30, cy - 16)],
                   fill=(240, 180, 60))
    elif kind == "handshake":
        dr.rectangle([0, 0, w, h], fill=(36, 66, 58))
        dr.ellipse([cx - 38, cy - 14, cx - 4, cy + 16], fill=(238, 208, 178))
        dr.ellipse([cx + 4, cy - 14, cx + 38, cy + 16], fill=(208, 178, 148))
        dr.polygon([(cx - 10, cy - 6), (cx + 10, cy - 6), (cx, cy + 14)],
                   fill=PAPER)
        dr.rectangle([cx - 42, cy + 24, cx + 42, cy + 28], fill=RED)
        dr.ellipse([cx - 6, cy - 30, cx + 6, cy - 18], fill=(240, 180, 60))
    elif kind == "drone":
        dr.rectangle([0, 0, w, h], fill=(40, 48, 62))
        dr.ellipse([cx - 24, cy - 10, cx + 24, cy + 6], fill=(222, 222, 216))
        dr.ellipse([cx - 5, cy - 6, cx + 5, cy + 2], fill=RED)
        for sx in (-28, 28):
            dr.line([cx + sx - 15, cy - 16, cx + sx + 15, cy - 16],
                    fill=(242, 242, 236), width=3)
            dr.line([cx + sx, cy - 10, cx + sx, cy + 8], fill=(202, 202, 196),
                    width=3)
        dr.line([cx, cy + 6, cx, cy + 24], fill=(242, 242, 236), width=3)
        dr.polygon([(cx - 6, cy + 24), (cx + 6, cy + 24), (cx, cy + 34)],
                   fill=(240, 180, 60))
    elif kind == "blast":
        dr.rectangle([0, 0, w, h], fill=(62, 42, 28))
        for r, col in ((32, (240, 178, 58)), (22, (238, 118, 38)),
                       (12, (250, 240, 220))):
            pts = []
            for k in range(16):
                ang = math.pi * k / 8
                rr = r if k % 2 == 0 else r * 0.55
                pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
            dr.polygon(pts, fill=col)
        dr.ellipse([cx - 44, cy + 20, cx - 20, cy + 36], fill=(202, 197, 187))
        dr.ellipse([cx + 20, cy + 22, cx + 44, cy + 38], fill=(182, 177, 167))
    elif kind == "cross":
        dr.rectangle([0, 0, w, h], fill=(252, 252, 250))
        dr.rectangle([cx - 7, cy - 24, cx + 7, cy + 24], fill=RED)
        dr.rectangle([cx - 24, cy - 7, cx + 24, cy + 7], fill=RED)
        dr.rectangle([cx - 32, cy + 28, cx + 32, cy + 32], fill=GREY)
        dr.ellipse([cx - 30, cy - 34, cx - 14, cy - 18], fill=(240, 180, 60))
    elif kind == "hack":
        dr.rectangle([0, 0, w, h], fill=(28, 32, 42))
        dr.rectangle([cx - 32, cy - 22, cx + 32, cy + 16], fill=(222, 228, 234))
        dr.rectangle([cx - 38, cy + 16, cx + 38, cy + 22], fill=(152, 160, 168))
        dr.rectangle([cx - 20, cy - 12, cx + 20, cy - 2], fill=(24, 90, 52))
        dr.rectangle([cx - 20, cy + 4, cx + 8, cy + 10], fill=(24, 90, 52))
        dr.line([cx - 24, cy - 28, cx + 24, cy + 22], fill=RED, width=4)
    elif kind == "note":
        dr.rectangle([0, 0, w, h], fill=(24, 38, 62))
        for ox, top in ((-14, -24), (16, -30)):
            dr.ellipse([cx + ox - 8, cy + 12, cx + ox + 8, cy + 28],
                       fill=(240, 180, 60))
            dr.line([cx + ox + 8, cy + 18, cx + ox + 8, top], fill=(240, 180, 60),
                    width=4)
        dr.line([cx - 6, cy - 24, cx + 24, cy - 30], fill=(240, 180, 60),
                width=4)
    elif kind == "vote":
        dr.rectangle([0, 0, w, h], fill=(252, 250, 245))
        dr.rectangle([cx - 28, cy - 28, cx + 28, cy + 28], fill=CARD,
                     outline=NAVY, width=3)
        dr.rectangle([cx - 20, cy - 20, cx + 20, cy + 20], fill=(239, 235, 227))
        dr.polygon([(cx - 14, cy + 2), (cx - 4, cy + 12), (cx + 16, cy - 10)],
                   fill=(24, 90, 52))
        dr.rectangle([cx - 20, cy - 20, cx + 20, cy - 14], fill=RED)
    elif kind == "coin":
        dr.rectangle([0, 0, w, h], fill=(24, 38, 62))
        dr.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(240, 180, 60))
        dr.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=NAVY, width=2)
        dr.text((cx - 8, cy - 17), "$", font=font(SANS_B, 32), fill=NAVY)
        dr.line([cx - 26, cy + 30, cx + 26, cy + 30], fill=(240, 180, 60),
                width=3)
    elif kind == "oil":
        dr.rectangle([0, 0, w, h], fill=(38, 42, 50))
        dr.rectangle([cx - 24, cy - 26, cx + 24, cy + 28], fill=(62, 72, 86))
        dr.rectangle([cx - 24, cy - 26, cx + 24, cy - 18], fill=(92, 102, 118))
        dr.rectangle([cx - 24, cy - 2, cx + 24, cy + 4], fill=(92, 102, 118))
        dr.rectangle([cx - 24, cy + 18, cx + 24, cy + 24], fill=(92, 102, 118))
        dr.text((cx - 18, cy - 14), "OIL", font=font(SANS_B, 12),
                fill=(240, 180, 60))
    elif kind == "march":
        dr.rectangle([0, 0, w, h], fill=(92, 42, 42))
        for ox, col in ((-24, (252, 250, 245)), (0, (240, 180, 60)),
                        (24, (222, 216, 202))):
            dr.ellipse([cx + ox - 7, cy - 20, cx + ox + 7, cy - 6], fill=col)
            dr.polygon([(cx + ox - 9, cy - 2), (cx + ox + 9, cy - 2),
                        (cx + ox + 13, cy + 32), (cx + ox - 13, cy + 32)],
                       fill=col)
        dr.rectangle([cx - 38, cy - 32, cx + 38, cy + 26], fill=RED)
    elif kind == "boat":
        dr.rectangle([0, 0, w, h], fill=(28, 66, 92))
        dr.polygon([(cx - 34, cy - 2), (cx + 34, cy - 2), (cx + 24, cy + 14),
                    (cx - 24, cy + 14)], fill=(202, 142, 62))
        dr.polygon([(cx, cy - 2), (cx, cy - 28), (cx + 20, cy - 2)],
                   fill=(252, 250, 245))
        for yy in (cy + 22, cy + 30):
            pts = [(x, yy + 3 * math.sin(x / 7.0)) for x in range(0, w + 4, 4)]
            pts += [(w, h), (0, h)]
            dr.polygon(pts, fill=(162, 206, 231))
    elif kind == "ball":
        dr.rectangle([0, 0, w, h], fill=(36, 88, 50))
        dr.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(252, 252, 250))
        dr.polygon([(cx, cy - 11), (cx + 10, cy - 3), (cx + 6, cy + 9),
                    (cx - 6, cy + 9), (cx - 10, cy - 3)], fill=INK)
        for ang in (90, 210, 330):
            a = math.radians(ang)
            dr.line([cx, cy, cx + 24 * math.cos(a), cy + 24 * math.sin(a)],
                    fill=GREY, width=2)
        dr.ellipse([cx - 40, cy - 34, cx - 28, cy - 22], fill=(240, 180, 60))
    elif kind == "train":
        dr.rectangle([0, 0, w, h], fill=(24, 38, 62))
        dr.rectangle([cx - 34, cy - 26, cx + 34, cy + 22], fill=(202, 196, 182))
        dr.rectangle([cx - 34, cy - 26, cx + 34, cy - 14], fill=RED)
        dr.rectangle([cx - 26, cy - 8, cx - 4, cy + 8], fill=(24, 38, 62))
        dr.rectangle([cx + 4, cy - 8, cx + 26, cy + 8], fill=(24, 38, 62))
        dr.ellipse([cx - 26, cy + 12, cx - 10, cy + 28], fill=INK)
        dr.ellipse([cx + 10, cy + 12, cx + 26, cy + 28], fill=INK)
        dr.line([cx - 40, cy + 32, cx + 40, cy + 32], fill=(240, 180, 60),
                width=3)
    elif kind == "scales":
        dr.rectangle([0, 0, w, h], fill=(30, 58, 96))
        dr.line([cx, cy - 28, cx, cy + 28], fill=(240, 180, 60), width=4)
        dr.line([cx - 30, cy - 20, cx + 30, cy - 20], fill=(240, 180, 60),
                width=4)
        for sx in (-30, 30):
            dr.line([sx + cx, cy - 20, sx + cx, cy + 2], fill=(240, 180, 60),
                    width=2)
            dr.polygon([(cx + sx - 12, cy + 2), (cx + sx + 12, cy + 2),
                        (cx + sx, cy + 14)], fill=(238, 234, 226))
        dr.rectangle([cx - 24, cy + 28, cx + 24, cy + 32], fill=(240, 180, 60))
        dr.ellipse([cx - 6, cy - 34, cx + 6, cy - 22], fill=(240, 180, 60))
    elif kind == "church":
        dr.rectangle([0, 0, w, h], fill=(252, 250, 245))
        dr.rectangle([cx - 26, cy - 6, cx + 26, cy + 30], fill=(238, 234, 226),
                     outline=NAVY, width=2)
        dr.polygon([(cx - 30, cy - 6), (cx + 30, cy - 6), (cx, cy - 22)],
                   fill=RED)
        dr.rectangle([cx - 4, cy - 36, cx + 4, cy - 18], fill=NAVY)
        dr.rectangle([cx - 10, cy - 30, cx + 10, cy - 24], fill=NAVY)
        dr.polygon([(cx - 7, cy + 30), (cx - 7, cy + 12), (cx, cy + 6),
                    (cx + 7, cy + 12), (cx + 7, cy + 30)], fill=NAVY)
        dr.rectangle([cx - 20, cy + 2, cx - 12, cy + 10], fill=(24, 38, 62))
        dr.rectangle([cx + 12, cy + 2, cx + 20, cy + 10], fill=(24, 38, 62))
    elif kind == "droplet":
        dr.rectangle([0, 0, w, h], fill=(133, 206, 209))
        dr.polygon([(cx, cy - 34), (cx + 22, cy + 2), (cx - 22, cy + 2)],
                   fill=(255, 255, 255))
        dr.ellipse([cx - 22, cy - 6, cx + 22, cy + 32], fill=(255, 255, 255))
        dr.ellipse([cx - 12, cy + 2, cx + 12, cy + 26], fill=(24, 90, 120))
        dr.line([cx - 30, cy + 32, cx + 30, cy + 32], fill=(24, 90, 120),
                width=3)
    elif kind == "probe":
        dr.rectangle([0, 0, w, h], fill=(16, 22, 44))
        for sx, sy in ((10, 12), (26, 30), (52, 8), (70, 26), (84, 12),
                       (40, 44), (64, 48)):
            dr.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
        dr.ellipse([cx - 34, cy - 26, cx + 10, cy + 18], fill=(212, 164, 96))
        dr.ellipse([cx - 40, cy - 14, cx + 16, cy + 6], outline=(240, 200, 140),
                   width=3)
        dr.polygon([(cx + 12, cy - 6), (cx + 34, cy - 12), (cx + 30, cy + 2),
                    (cx + 12, cy + 4)], fill=(238, 234, 226))
        dr.rectangle([cx + 30, cy - 16, cx + 38, cy - 8], fill=(240, 180, 60))
        dr.polygon([(cx + 38, cy - 14), (cx + 48, cy - 11), (cx + 38, cy - 8)],
                   fill=(240, 180, 60))
    elif kind == "sun":
        dr.rectangle([0, 0, w, h], fill=(252, 244, 220))
        for k in range(8):
            a = math.pi * k / 4
            x1 = cx + 26 * math.cos(a)
            y1 = cy + 26 * math.sin(a)
            x2 = cx + 38 * math.cos(a)
            y2 = cy + 38 * math.sin(a)
            dr.line([x1, y1, x2, y2], fill=(240, 178, 58), width=4)
        dr.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(240, 178, 58))
        dr.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(250, 240, 220))
    else:
        WARN.append(f"unknown pictogram {kind!r}")
        dr.rectangle([0, 0, w, h], fill=(200, 200, 200))
    return tile


# ---------------------------------------------------------------------- map
# My own simplified continent outlines (equirectangular, lon/lat).
LAND_POLYS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-80, 73), (-65, 60),
     (-55, 47), (-65, 44), (-75, 35), (-81, 26), (-90, 21), (-97, 19),
     (-106, 21), (-112, 25), (-118, 33), (-125, 42), (-125, 49), (-138, 59),
     (-155, 58), (-165, 60)],
    [(-79, 9), (-77, 3), (-80, -4), (-77, -12), (-71, -18), (-70, -23),
     (-64, -29), (-58, -35), (-62, -39), (-66, -47), (-68, -54), (-71, -54),
     (-74, -44), (-73, -33), (-71, -20), (-76, -14), (-80, -6), (-81, 1)],
    [(-17, 15), (-16, 21), (-10, 31), (-5, 36), (10, 37), (20, 32),
     (30, 31), (35, 28), (39, 21), (43, 12), (48, 11), (51, 12), (45, 3),
     (41, -4), (39, -12), (36, -20), (33, -26), (28, -33), (19, -35),
     (16, -29), (13, -17), (12, -8), (9, 4), (4, 6), (-8, 5), (-14, 8)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (3, 52),
     (8, 55), (8, 58), (11, 60), (6, 62), (12, 66), (18, 70), (26, 71),
     (32, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (92, 75),
     (104, 76), (114, 74), (124, 73), (134, 72), (144, 72), (154, 70),
     (162, 68), (170, 67), (178, 65), (178, 62), (170, 60), (162, 56),
     (157, 52), (150, 59), (142, 54), (142, 45), (136, 43), (130, 42),
     (127, 40), (122, 38), (120, 32), (117, 24), (110, 20), (108, 12),
     (104, 8), (100, 7), (98, 12), (94, 17), (90, 22), (87, 21), (81, 15),
     (77, 8), (74, 14), (71, 20), (67, 23), (62, 25), (57, 26), (52, 28),
     (49, 30), (44, 29), (40, 32), (36, 36), (32, 36), (28, 37), (24, 36),
     (20, 40), (16, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-3, 37),
     (-7, 36), (-9, 38)],
    [(95, 5), (100, 1), (104, -4), (110, -7), (115, -8), (121, -10),
     (126, -9), (130, -4), (128, 0), (124, 2), (119, 0), (114, 2), (109, 1),
     (104, 2), (99, 6)],
    [(113, -22), (114, -31), (116, -35), (121, -34), (125, -33), (130, -32),
     (134, -33), (137, -35), (140, -38), (146, -39), (150, -37), (153, -31),
     (153, -26), (150, -22), (146, -19), (142, -14), (141, -12), (137, -13),
     (133, -12), (130, -13), (126, -14), (122, -17), (117, -20), (113, -21)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 57), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (136, 34), (139, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (141, 44), (140, 41), (138, 36), (134, 34),
     (131, 33)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -41), (172, -43), (168, -46)],
    [(120, 22), (121, 23), (122, 25), (121, 25), (120, 24)],
]


def project(lon, lat, box):
    mx, my, mw, mh = box
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (85.0 - lat) / 143.0 * mh
    return (int(round(x)), int(round(y)))


def repel(points, min_d, box, iters=400):
    mx, my, mw, mh = box
    pts = [[float(p[0]), float(p[1])] for p in points]
    for _ in range(iters):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if 0.01 < dist < min_d:
                    push = (min_d - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
                elif dist <= 0.01:
                    pts[j][0] += 1.0
                    moved = True
        for p in pts:
            p[0] = max(mx + 8, min(mx + mw - 8, p[0]))
            p[1] = max(my + 8, min(my + mh - 8, p[1]))
        if not moved:
            break
    return [(int(round(px)), int(round(py))) for px, py in pts]


def min_pair(pts):
    best = 1e9
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            best = min(best, math.hypot(pts[j][0] - pts[i][0],
                                        pts[j][1] - pts[i][1]))
    return best


# --------------------------------------------------------------------- page
def render(out_path):
    rcounts, fcounts = D.validate()
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)
    x0 = PAD

    # ---- masthead
    y = 8
    dr.text((x0, y), "THE WORLD IN ONE DAY  ·  MAKE.FUN NEWS ATLAS",
            font=font(SANS_B, 11), fill=GREY)
    y = 24
    f, lines = fit(dr, D.DATE_LINE, SERIF_B, 52, 40, INNER, 1)
    dr.text((x0, y), lines[0], font=f, fill=INK)
    y = 80
    f, lines = fit(dr, D.SUBHEAD, SANS_B, 15, 11, INNER, 1)
    dr.text((x0, y), lines[0], font=f, fill=RED)
    dr.line([x0, 104, x0 + INNER, 104], fill=INK, width=2)
    total = len(D.LEADS) + len(D.PANELS) + len(D.DIGEST)
    nreg = len([r for r, v in rcounts.items() if v])
    badge = (f"{total} STORIES · {nreg} REGIONS · {len(fcounts)} FIELDS "
             f"· 15 PICTURED")
    bw = int(text_w(dr, badge, font(SANS_B, 10))) + 16
    dr.rectangle([x0 + INNER - bw, 6, x0 + INNER, 22], fill=NAVY)
    dr.text((x0 + INNER - bw + 8, 8), badge, font=font(SANS_B, 10),
            fill=(255, 255, 255))

    # ---- KPI strip
    y = 110
    kw = (INNER - 5 * 6) // 6
    for i, (val, lab) in enumerate(D.KPI):
        bx = x0 + i * (kw + 6)
        dr.rectangle([bx, y, bx + kw, y + 30], fill=KPI_BG)
        vf, vl = fit(dr, val, SANS_B, 14, 10, kw - 10, 1)
        dr.text((bx + (kw - text_w(dr, vl[0], vf)) / 2, y + 2), vl[0],
                font=vf, fill=INK)
        lf = font(SANS, 8)
        dr.text((bx + (kw - text_w(dr, lab, lf)) / 2, y + 19), lab,
                font=lf, fill=GREY)

    # ---- leads
    y = 146
    lw = (INNER - 2 * 7) // 3
    lead_h = 290
    for i, L in enumerate(D.LEADS):
        lx = x0 + i * (lw + 7)
        dr.rectangle([lx, y, lx + lw, y + lead_h], fill=CARD,
                     outline=RULE, width=1)
        small = scene(L["art"], lw // 2, 66)
        img.paste(small.resize((lw, 132), Image.LANCZOS), (lx, y))
        ty = y + 138
        dr.text((lx + 8, ty), L["kicker"], font=font(SANS_B, 10), fill=RED)
        ty += 15
        ty = put_wrapped(dr, lx + 8, ty, L["headline"], SERIF_B, 20, 16,
                         lw - 16, 2, leading=23)
        ty = put_wrapped(dr, lx + 8, ty + 2, L["deck"], SANS, 12, 10,
                         lw - 16, 2, leading=14)
        by = y + lead_h - 38
        dr.rectangle([lx, by, lx + lw, by + 22], fill=RED)
        bf, bl = fit(dr, L["banner"], SANS_B, 12, 9, lw - 12, 1)
        dr.text((lx + (lw - text_w(dr, bl[0], bf)) / 2, by + 4), bl[0],
                font=bf, fill=(255, 255, 255))
        dr.text((lx + 8, by + 25), "Source: " + L["source"],
                font=font(SANS, 8), fill=GREY)
        dr.text((lx + lw - 14, by + 25), f"#{L['n']}",
                font=font(SANS_B, 9), fill=RED)

    # ---- panels: 4 columns x 3 rows
    y = 442
    pw = (INNER - 3 * 8) // 4
    ph, pgap = 82, 6
    for r in range(3):
        for c in range(4):
            p = D.PANELS[r * 4 + c]
            px = x0 + c * (pw + 8)
            py = y + r * (ph + pgap)
            dr.rectangle([px, py, px + pw, py + ph], fill=CARD,
                         outline=RULE, width=1)
            img.paste(scene(p["art"], 56, ph), (px, py))
            tx = px + 62
            tw = pw - 68
            tag = p["tag"]
            tf = font(SANS_B, 8)
            twd = int(text_w(dr, tag, tf)) + 8
            dr.rectangle([tx, py + 4, tx + twd, py + 15], fill=TAG_BG[tag])
            dr.text((tx + 4, py + 5), tag, font=tf, fill=(255, 255, 255))
            dr.text((tx + twd + 5, py + 5), f"#{p['n']}",
                    font=font(SANS_B, 9), fill=RED)
            ty = py + 18
            ty = put_wrapped(dr, tx, ty, p["headline"], SANS_B, 11, 9,
                             tw, 2, leading=12)
            ty = put_wrapped(dr, tx, ty + 1, p["line"], SANS, 9, 8, tw, 2,
                             leading=10)
            dr.text((tx, py + ph - 11), p["source"], font=font(SANS, 7),
                    fill=GREY)

    # ---- UTC timeline
    y = 706
    dr.rectangle([x0, y, x0 + INNER, y + 24], fill=NAVY)
    dr.text((x0 + 6, y + 6), "UTC", font=font(SANS_B, 9),
            fill=(240, 180, 60))
    tx = x0 + 40
    tw = (INNER - 40) // 7
    for t, ev in D.TIMELINE:
        s = f"{t}  {ev}"
        f, lines = fit(dr, s, SANS, 9, 8, tw - 6, 1)
        dr.text((tx, y + 6), lines[0], font=f, fill=(255, 255, 255))
        tx += tw

    # ---- map + digest
    y = 736
    map_w, map_h = 300, 214
    dr.rectangle([x0, y, x0 + map_w, y + map_h], fill=SEA, outline=RULE)
    dr.text((x0 + 6, y + 3), "WHERE IT HAPPENED — 15 PINNED",
            font=font(SANS_B, 9), fill=NAVY)
    box = (x0 + 4, y + 16, map_w - 8, map_h - 58)
    for poly in LAND_POLYS:
        dr.polygon([project(lon, lat, box) for lon, lat in poly], fill=LAND)
    raw = [project(s["pin"][0], s["pin"][1], box)
           for s in D.LEADS + D.PANELS]
    pts = repel(raw, 20, box)
    md = min_pair(pts)
    if md < 18:
        WARN.append(f"map pins too close after repulsion: {md:.1f}px")
    for (s, p) in zip(D.LEADS + D.PANELS, pts):
        dr.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=RED,
                   outline=(255, 255, 255), width=1)
        nf = font(SANS_B, 8)
        ns = str(s["n"])
        dr.text((p[0] - text_w(dr, ns, nf) / 2, p[1] - 6), ns, font=nf,
                fill=(255, 255, 255))
    present = [(r, rcounts[r]) for r in D.REGION_ORDER if rcounts[r]]
    chunks = (present[:4], present[4:7], present[7:])
    for li, chunk in enumerate(chunks):
        rb = "  ·  ".join(f"{r} {v}" for r, v in chunk)
        rf, rl = fit(dr, rb, SANS, 8, 7, map_w - 8, 1)
        dr.text((x0 + 4, y + map_h - 42 + li * 12), rl[0], font=rf, fill=NAVY)

    # digest, 2 columns x 17 rows
    dx = x0 + map_w + 12
    dw = (INNER - map_w - 12) // 2
    dr.text((dx, y), f"THE REST OF THE DAY — {len(D.DIGEST)} MORE STORIES",
            font=font(SANS_B, 10), fill=INK)
    dr.line([dx, y + 14, x0 + INNER, y + 14], fill=RULE, width=1)
    rows = 17
    rh = (map_h - 18) / rows
    for i, (t, src, _r, _f) in enumerate(D.DIGEST):
        col = i // rows
        row = i % rows
        ex = dx + col * dw
        ey = y + 18 + row * rh
        s = f"• {t} — {src}"
        f, lines = fit(dr, s, SANS, 9, 7, dw - 6, 1)
        dr.text((ex, ey), lines[0], font=f, fill=INK)

    # ---- DATE CHECK
    y = 956
    dr.rectangle([x0, y, x0 + INNER, y + 30], fill=(244, 238, 228),
                 outline=RULE)
    items = "   ·   ".join(t for t, _when in D.DATE_CHECK)
    s = "DATE CHECK — NOT 3 DEC:  " + items
    f, lines = fit(dr, s, SANS, 9, 8, INNER - 12, 2)
    if len(lines) != 2:
        WARN.append(f"DATE CHECK is {len(lines)} lines, want 2")
    for i, ln in enumerate(lines[:2]):
        dr.text((x0 + 6, y + 2 + i * 14), ln, font=f, fill=INK)

    # ---- footer
    y = 992
    ftr = ("KEY:  CLAIM = unverified claim  ·  REPORTED = reported, not "
           "independently confirmed  ·  OFFICIAL = official statement or "
           "court record")
    ff, fl = fit(dr, ftr, SANS, 9, 8, INNER, 1)
    dr.text((x0, y), fl[0], font=ff, fill=GREY)
    srcs = ("SOURCES: AP · REUTERS · BBC · COPERNICUS · WMO · NASA · "
            "XINHUA · AL JAZEERA · NBC · SBS · ERR · EFE · ASIA TODAY · "
            "DEMOCRACY DOCKET · PANTONE · BAHJOM · COLOSSAL · DISCLOSURE "
            "NEWS · INDIA ISSUE · BRAZIL ISSUE · SPOTIFY · JUST SECURITY")
    sf, sl = fit(dr, srcs, SANS, 8, 7, INNER, 1)
    dr.text((x0, y + 12), sl[0], font=sf, fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    size = os.path.getsize(out_path)
    if size > 1048576:
        WARN.append(f"PNG too big: {size} bytes")
    print(f"OK {out_path} {img.size} {size} bytes; "
          f"min pin distance {md:.1f}px; regions {rcounts}; "
          f"fields {len(fcounts)}")
    if WARN:
        print(f"AUDIT WARNINGS ({len(WARN)}):")
        for w in WARN:
            print(" - " + w)
    else:
        print("AUDIT CLEAN, zero defects")


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")

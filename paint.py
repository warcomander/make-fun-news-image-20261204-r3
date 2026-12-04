#!/usr/bin/env python3
"""news-image-20261204 r3 — front page painter, written fresh for this entry.

Draws a 1024x1024 illustrated world front page for Friday 4 December 2026
with PIL only: masthead, headline strip, numbers strip, 3 hero cards,
10 small cards (each with its own drawn scene), a pin-only world map,
an ALSO-in-brief section and a DATE CHECK footer. Deterministic output:
no randomness, no timestamps, no network. Run: python3 paint.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "stories.json").read_text())

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 175, 55)
CREAM = (248, 244, 233)
PAPER = (255, 252, 245)
INK = (18, 18, 18)
GREY = (90, 90, 90)
RED = (178, 34, 34)
LINE = (200, 192, 175)
SKY = (214, 232, 240)
LAND = (216, 203, 164)

BADGE = {
    "CONFIRMED": ((27, 120, 60), (255, 255, 255)),
    "OFFICIAL": ((30, 90, 170), (255, 255, 255)),
    "REPORTED": ((176, 128, 0), (255, 255, 255)),
    "TODAY": ((110, 60, 160), (255, 255, 255)),
    "CLAIM": ((200, 90, 10), (255, 255, 255)),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F = {
    "kicker": font("DejaVuSans-Bold.ttf", 13),
    "date": font("DejaVuSerif-Bold.ttf", 42),
    "strip": font("DejaVuSans-Bold.ttf", 13),
    "num_big": font("DejaVuSans-Bold.ttf", 25),
    "num_lab": font("DejaVuSans.ttf", 9),
    "num_head": font("DejaVuSans-Bold.ttf", 11),
    "hero_kick": font("DejaVuSans-Bold.ttf", 10),
    "hero_head": font("DejaVuSerif-Bold.ttf", 18),
    "hero_body": font("DejaVuSans.ttf", 11),
    "hero_why": font("DejaVuSans-Bold.ttf", 10),
    "hero_src": font("DejaVuSans.ttf", 9),
    "sm_kick": font("DejaVuSans-Bold.ttf", 8),
    "sm_head": font("DejaVuSans-Bold.ttf", 12),
    "sm_body": font("DejaVuSans.ttf", 9),
    "sm_src": font("DejaVuSans.ttf", 8),
    "badge": font("DejaVuSans-Bold.ttf", 8),
    "map_head": font("DejaVuSans-Bold.ttf", 11),
    "also_head": font("DejaVuSans-Bold.ttf", 11),
    "also": font("DejaVuSans.ttf", 10),
    "also_city": font("DejaVuSans-Bold.ttf", 10),
    "foot": font("DejaVuSans-Bold.ttf", 10),
    "foot_small": font("DejaVuSans.ttf", 9),
    "pin": font("DejaVuSans-Bold.ttf", 9),
    "scene_lab": font("DejaVuSans-Bold.ttf", 9),
}


def wrap(d, text, fnt, maxw):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= maxw:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, lines, fnt, fill, leading=None, max_lines=None):
    """Draw wrapped lines; returns y after the last line."""
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.25)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def badge(d, x_right, y, label):
    bg, fg = BADGE[label]
    w = d.textlength(label, font=F["badge"]) + 12
    h = 15
    d.rounded_rectangle([x_right - w, y, x_right, y + h], radius=3, fill=bg)
    d.text((x_right - w + 6, y + 3), label, font=F["badge"], fill=fg)
    return w


def num_badge(d, cx, cy, n, r=10):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    tw = d.textlength(t, font=F["pin"])
    d.text((cx - tw / 2, cy - 6), t, font=F["pin"], fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def scene_candles(d, x, y, w, h):
    _sky(d, x, y, w, h, (16, 24, 52), (52, 70, 110))
    d.polygon([(x, y + h), (x + w * 0.12, y + h * 0.42), (x + w * 0.2, y + h * 0.42),
               (x + w * 0.26, y + h * 0.6), (x + w * 0.36, y + h * 0.34),
               (x + w * 0.5, y + h * 0.55), (x + w * 0.66, y + h * 0.3),
               (x + w * 0.8, y + h * 0.52), (x + w * 0.92, y + h * 0.4),
               (x + w, y + h * 0.55), (x + w, y + h)], fill=(10, 16, 36))
    # half-mast flag pole + Ukrainian flag
    px = x + w * 0.14
    d.line([(px, y + h * 0.18), (px, y + h * 0.86)], fill=(220, 220, 220), width=3)
    d.rectangle([px, y + h * 0.2, px + w * 0.2, y + h * 0.32], fill=(0, 91, 187))
    d.rectangle([px, y + h * 0.32, px + w * 0.2, y + h * 0.44], fill=(255, 213, 0))
    # 13 candles along the bottom
    base = y + h * 0.88
    for i in range(13):
        cx = x + w * 0.3 + i * (w * 0.052)
        d.rectangle([cx, base - 14, cx + 4, base], fill=(240, 235, 220))
        d.ellipse([cx, base - 20, cx + 4, base - 14], fill=(255, 190, 60))
    d.text((x + w * 0.58, y + 6), "13 CANDLES · 13 LIVES",
           font=F["scene_lab"], fill=(255, 220, 120))


def scene_tanker(d, x, y, w, h):
    _sky(d, x, y, w, h, (30, 42, 66), (120, 80, 60))
    d.ellipse([x + w * 0.78, y + h * 0.08, x + w * 0.9, y + h * 0.2], fill=(255, 200, 90))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(24, 68, 110))
    for i in range(3):
        yy = y + h * (0.62 + i * 0.12)
        d.line([(x + 6, yy), (x + w - 6, yy)], fill=(120, 180, 220), width=2)
    # tanker hull + bridge
    d.polygon([(x + w * 0.08, y + h * 0.5), (x + w * 0.72, y + h * 0.5),
               (x + w * 0.66, y + h * 0.66), (x + w * 0.14, y + h * 0.66)], fill=(78, 78, 88))
    d.rectangle([x + w * 0.58, y + h * 0.34, x + w * 0.7, y + h * 0.5], fill=(200, 200, 205))
    d.rectangle([x + w * 0.6, y + h * 0.38, x + w * 0.68, y + h * 0.42], fill=(255, 200, 60))
    # flame + smoke
    d.polygon([(x + w * 0.3, y + h * 0.5), (x + w * 0.36, y + h * 0.28),
               (x + w * 0.42, y + h * 0.5)], fill=(255, 120, 20))
    d.polygon([(x + w * 0.34, y + h * 0.5), (x + w * 0.37, y + h * 0.36),
               (x + w * 0.4, y + h * 0.5)], fill=(255, 220, 80))
    # sea mine, spiked
    mx, my, r = x + w * 0.84, y + h * 0.72, 9
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([(mx + dx * r, my + dy * r), (mx + dx * (r + 6), my + dy * (r + 6))],
               fill=(20, 20, 20), width=2)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=(20, 20, 20))
    d.text((x + 30, y + 6), "UNVERIFIED CLAIM", font=F["scene_lab"], fill=(255, 190, 80))


def scene_train(d, x, y, w, h):
    _sky(d, x, y, w, h, (255, 170, 90), (140, 50, 70))
    d.ellipse([x + w * 0.72, y + h * 0.1, x + w * 0.88, y + h * 0.26], fill=(255, 230, 150))
    d.polygon([(x, y + h), (x + w * 0.1, y + h * 0.5), (x + w * 0.22, y + h * 0.55),
               (x + w * 0.3, y + h), (x, y + h)], fill=(70, 50, 60))
    d.polygon([(x + w * 0.82, y + h), (x + w * 0.9, y + h * 0.42),
               (x + w, y + h * 0.5), (x + w, y + h)], fill=(60, 45, 55))
    # green train, three cars
    ty = y + h * 0.5
    for i in range(3):
        cx = x + w * (0.16 + i * 0.24)
        d.rounded_rectangle([cx, ty, cx + w * 0.2, ty + h * 0.26], radius=5, fill=(30, 110, 70))
        for j in range(3):
            wx = cx + 8 + j * 16
            d.rectangle([wx, ty + 8, wx + 11, ty + 20], fill=(255, 220, 120))
    d.line([(x, ty + h * 0.3), (x + w, ty + h * 0.3)], fill=(30, 30, 30), width=3)
    d.text((x + 30, y + 6), "DAWN FRIDAY", font=F["scene_lab"], fill=(255, 255, 255))


def scene_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 248))
    vals = [0.45, 0.62, 0.5, 0.78, 0.66, 0.92]
    bw = w * 0.1
    for i, v in enumerate(vals):
        bx = x + w * 0.06 + i * (bw + 8)
        bh = h * 0.62 * v
        col = (240, 170, 40) if i == len(vals) - 1 else (70, 110, 180)
        d.rectangle([bx, y + h * 0.78 - bh, bx + bw, y + h * 0.78], fill=col)
    d.line([(x + 6, y + h * 0.78), (x + w - 6, y + h * 0.78)], fill=INK, width=2)
    # clock
    cx, cy, r = x + w * 0.82, y + h * 0.3, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=INK, width=2)
    d.line([(cx, cy), (cx, cy - 12)], fill=INK, width=2)
    d.line([(cx, cy), (cx + 9, cy + 4)], fill=INK, width=2)
    d.text((x + 30, y + 6), "13:30 UTC", font=F["scene_lab"], fill=RED)


def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 232))
    bx, by = x + w * 0.08, y + h * 0.22
    d.polygon([(bx, by + 16), (bx + w * 0.2, by), (bx + w * 0.4, by + 16)], fill=(30, 90, 60))
    for i in range(4):
        cx = bx + 8 + i * (w * 0.1)
        d.rectangle([cx, by + 20, cx + 10, by + h * 0.55], fill=(30, 90, 60))
    d.rectangle([bx, by + h * 0.55, bx + w * 0.4, by + h * 0.62], fill=(30, 90, 60))
    d.text((x + w * 0.52, y + h * 0.3), "6.00%", font=font("DejaVuSans-Bold.ttf", 30),
           fill=(178, 34, 34))
    d.text((x + w * 0.52, y + h * 0.62), "was 5.50%", font=F["scene_lab"], fill=GREY)


def scene_strike(d, x, y, w, h):
    _sky(d, x, y, w, h, (200, 210, 225), (240, 235, 220))
    ty = y + h * 0.45
    d.rounded_rectangle([x + w * 0.06, ty, x + w * 0.68, ty + h * 0.3], radius=6, fill=(200, 40, 40))
    for j in range(4):
        wx = x + w * 0.1 + j * (w * 0.13)
        d.rectangle([wx, ty + 8, wx + w * 0.08, ty + 22], fill=(255, 240, 200))
    d.line([(x, ty + h * 0.34), (x + w * 0.72, ty + h * 0.34)], fill=INK, width=3)
    # picket sign
    sx = x + w * 0.78
    d.line([(sx, y + h * 0.3), (sx, y + h * 0.85)], fill=(90, 60, 30), width=3)
    d.rectangle([sx - 26, y + h * 0.12, sx + 26, y + h * 0.32], fill=(255, 255, 255),
                outline=RED, width=2)
    d.text((sx - 20, y + h * 0.18), "STRIKE", font=F["scene_lab"], fill=RED)


def scene_heat(d, x, y, w, h):
    _sky(d, x, y, w, h, (255, 210, 120), (255, 140, 60))
    cx, cy, r = x + w * 0.3, y + h * 0.42, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 220, 40), outline=(230, 140, 0), width=3)
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([(cx + dx * (r + 4), cy + dy * (r + 4)),
                (cx + dx * (r + 12), cy + dy * (r + 12))], fill=(230, 140, 0), width=3)
    # thermometer
    tx = x + w * 0.68
    d.rounded_rectangle([tx, y + h * 0.12, tx + 14, y + h * 0.72], radius=7,
                        fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([tx + 3, y + h * 0.3, tx + 11, y + h * 0.7], fill=(220, 40, 40))
    d.ellipse([tx - 4, y + h * 0.66, tx + 18, y + h * 0.88], fill=(220, 40, 40))
    d.text((x + w * 0.62, y + h * 0.86), "40°C", font=F["scene_lab"], fill=(120, 20, 20))


def scene_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 228, 215))
    # courthouse pediment
    d.polygon([(x + w * 0.1, y + h * 0.32), (x + w * 0.5, y + h * 0.1),
               (x + w * 0.9, y + h * 0.32)], fill=(120, 100, 80))
    for i in range(4):
        cx = x + w * (0.16 + i * 0.18)
        d.rectangle([cx, y + h * 0.34, cx + 10, y + h * 0.72], fill=(150, 130, 105))
    d.rectangle([x + w * 0.1, y + h * 0.72, x + w * 0.9, y + h * 0.8], fill=(120, 100, 80))
    # gavel
    d.line([(x + w * 0.62, y + h * 0.55), (x + w * 0.86, y + h * 0.3)],
           fill=(90, 55, 25), width=5)
    d.rectangle([x + w * 0.78, y + h * 0.22, x + w * 0.92, y + h * 0.36], fill=(120, 75, 30))


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 232, 240))
    d.polygon([(x + w * 0.12, y + h * 0.3), (x + w * 0.5, y + h * 0.08),
               (x + w * 0.88, y + h * 0.3)], fill=(70, 90, 120))
    d.ellipse([x + w * 0.46, y + h * 0.16, x + w * 0.54, y + h * 0.28], fill=(255, 255, 255))
    for i in range(4):
        cx = x + w * (0.18 + i * 0.17)
        d.rectangle([cx, y + h * 0.32, cx + 9, y + h * 0.74], fill=(90, 110, 140))
    d.rectangle([x + w * 0.12, y + h * 0.74, x + w * 0.88, y + h * 0.82], fill=(70, 90, 120))
    d.text((x + 30, y + 6), "14:30 GMT", font=F["scene_lab"], fill=NAVY)


def scene_pricetag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    # shelf with tags
    d.rectangle([x + w * 0.08, y + h * 0.6, x + w * 0.92, y + h * 0.68], fill=(150, 110, 70))
    for i, price in enumerate(["$4.20", "$3.10", "$5.00"]):
        tx = x + w * (0.1 + i * 0.3)
        d.rounded_rectangle([tx, y + h * 0.22, tx + w * 0.24, y + h * 0.58], radius=4,
                            fill=(255, 255, 255), outline=(180, 180, 180), width=1)
        d.text((tx + 6, y + h * 0.3), price, font=F["scene_lab"], fill=INK)
        d.line([(tx + 4, y + h * 0.44), (tx + w * 0.24 - 4, y + h * 0.32)],
               fill=RED, width=3)
    d.text((x + 6, y + h * 0.72), "PRICES DROPPED?", font=F["scene_lab"], fill=RED)


def scene_tents(d, x, y, w, h):
    _sky(d, x, y, w, h, (90, 110, 140), (160, 170, 180))
    for i in range(14):
        rx = x + (i * 23) % w
        ry = y + h * 0.1 + (i % 3) * 8
        d.line([(rx, ry), (rx + 4, ry + 14)], fill=(200, 220, 240), width=2)
    gy = y + h * 0.62
    d.rectangle([x, gy, x + w, y + h], fill=(150, 130, 100))
    for i, cx in enumerate([0.14, 0.42, 0.7]):
        px = x + w * cx
        d.polygon([(px, gy - 26), (px + w * 0.16, gy), (px - w * 0.02, gy)],
                  fill=(230, 225, 205) if i % 2 == 0 else (200, 195, 175))
        d.line([(px, gy - 26), (px, gy)], fill=(120, 110, 90), width=1)
    d.ellipse([x + w * 0.05, gy + 8, x + w * 0.3, gy + 18], fill=(110, 140, 180))
    d.ellipse([x + w * 0.55, gy + 10, x + w * 0.85, gy + 20], fill=(110, 140, 180))


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    cs = min(w, h) / 4.4
    ox, oy = x + (w - cs * 4) / 2, y + (h - cs * 4) / 2
    for r in range(4):
        for c in range(4):
            col = (60, 45, 35) if (r + c) % 2 else (240, 225, 200)
            d.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs, oy + (r + 1) * cs],
                        fill=col)
    # pieces: white king, black queen
    for (pc, pr, colr) in [(1, 0, (255, 255, 255)), (2, 3, (20, 20, 20))]:
        px, py = ox + pc * cs + cs / 2, oy + pr * cs + cs / 2
        d.ellipse([px - 7, py - 9, px + 7, py + 9], fill=colr, outline=(120, 90, 40), width=1)
        d.rectangle([px - 9, py + 6, px + 9, py + 10], fill=colr)
    d.text((x + 30, y + 4), "GAME 9", font=F["scene_lab"], fill=INK)


def scene_fab(d, x, y, w, h):
    _sky(d, x, y, w, h, (180, 200, 220), (235, 230, 215))
    d.ellipse([x + w * 0.8, y + h * 0.08, x + w * 0.92, y + h * 0.2], fill=(255, 210, 90))
    # fab building
    d.rectangle([x + w * 0.1, y + h * 0.3, x + w * 0.7, y + h * 0.78], fill=(90, 110, 140))
    for r in range(3):
        for c in range(5):
            wx = x + w * (0.14 + c * 0.11)
            wy = y + h * (0.36 + r * 0.14)
            d.rectangle([wx, wy, wx + w * 0.07, wy + h * 0.07], fill=(190, 220, 240))
    # crane
    d.line([(x + w * 0.78, y + h * 0.1), (x + w * 0.78, y + h * 0.78)], fill=(220, 60, 40), width=3)
    d.line([(x + w * 0.62, y + h * 0.14), (x + w * 0.94, y + h * 0.14)], fill=(220, 60, 40), width=3)
    d.line([(x + w * 0.88, y + h * 0.14), (x + w * 0.88, y + h * 0.34)], fill=(60, 60, 60), width=2)
    d.rectangle([x + w * 0.84, y + h * 0.34, x + w * 0.92, y + h * 0.44], fill=(60, 60, 60))
    d.text((x + 30, y + 6), "$265BN", font=F["scene_lab"], fill=RED)


SCENES = {
    "candles": scene_candles, "tanker": scene_tanker, "train": scene_train,
    "jobs": scene_jobs, "bank": scene_bank, "strike": scene_strike,
    "heat": scene_heat, "gavel": scene_gavel, "court": scene_court,
    "pricetag": scene_pricetag, "tents": scene_tents, "chess": scene_chess,
    "fab": scene_fab,
}


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-150, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30),
     (-60, -35), (-70, -40), (-70, -55), (-75, -40), (-80, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -30), (12, -18), (9, 0), (9, 4), (-8, 4), (-15, 10)],
    [(0, 36), (10, 38), (20, 40), (30, 36), (36, 36), (40, 42), (50, 47), (60, 55),
     (70, 60), (80, 68), (100, 72), (120, 72), (140, 72), (160, 70), (170, 66),
     (162, 60), (158, 52), (142, 45), (135, 40), (128, 38), (120, 32), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25),
     (55, 27), (48, 30), (40, 30), (35, 36), (30, 36), (20, 40), (10, 44), (0, 44),
     (-10, 36)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (147, -39),
     (150, -37), (153, -27), (146, -19), (142, -11), (135, -12), (130, -13),
     (122, -14), (114, -20)],
]


def project(mx, my, mw, mh, lon, lat):
    return (mx + (lon + 170) / 360 * mw, my + (75 - lat) / 130 * mh)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    feats = DATA["featured"]

    # --- masthead
    d.rectangle([0, 0, W, 78], fill=NAVY)
    d.text((10, 8), DATA["kicker"], font=F["kicker"], fill=GOLD)
    rt = DATA["masthead_right"]
    d.text((W - 10 - d.textlength(rt, font=F["kicker"]), 8), rt, font=F["kicker"],
           fill=(200, 210, 230))
    d.text((10, 26), "FRIDAY 4 DECEMBER 2026", font=F["date"], fill=(255, 255, 255))
    d.rectangle([0, 78, W, 81], fill=GOLD)

    # --- headline strip
    d.rectangle([0, 81, W, 103], fill=CREAM)
    d.text((10, 86), DATA["headline_strip"], font=F["strip"], fill=NAVY)

    # --- numbers strip
    y0 = 103
    d.rectangle([0, y0, W, y0 + 52], fill=(255, 255, 255))
    d.line([(0, y0 + 52), (W, y0 + 52)], fill=LINE, width=1)
    d.text((10, y0 + 8), "FRIDAY", font=F["num_head"], fill=RED)
    d.text((10, y0 + 24), "IN NUMBERS", font=F["num_head"], fill=RED)
    sx, sw = 108, (W - 108 - 10) / 6
    for i, st in enumerate(DATA["numbers"]):
        cx = sx + i * sw
        if i:
            d.line([(cx - 4, y0 + 6), (cx - 4, y0 + 46)], fill=LINE, width=1)
        d.text((cx, y0 + 4), st["value"], font=F["num_big"], fill=NAVY)
        para(d, cx, y0 + 32, wrap(d, st["label"], F["num_lab"], sw - 8),
             F["num_lab"], GREY, leading=11, max_lines=2)

    # --- heroes
    hy, hh = 161, 240
    hw = (W - 16 - 12) / 3
    for i, s in enumerate(feats[:3]):
        x = 8 + i * (hw + 6)
        d.rectangle([x, hy, x + hw, hy + hh], fill=(255, 255, 255), outline=LINE, width=1)
        SCENES[s["scene"]](d, x + 1, hy + 1, hw - 2, 96)
        num_badge(d, x + 16, hy + 16, s["n"], r=11)
        ty = hy + 103
        d.text((x + 8, ty), s["kicker"], font=F["hero_kick"], fill=RED)
        ty += 14
        ty = para(d, x + 8, ty, wrap(d, s["headline"], F["hero_head"], hw - 16),
                  F["hero_head"], INK, leading=21, max_lines=3)
        ty += 2
        ty = para(d, x + 8, ty, wrap(d, s["body"], F["hero_body"], hw - 16),
                  F["hero_body"], INK, leading=13, max_lines=2)
        ty += 3
        why = "WHY IT MATTERS: " + s["why"]
        wl = wrap(d, why, F["hero_why"], hw - 16)
        d.rectangle([x + 8, ty, x + hw - 8, ty + len(wl) * 12 + 6], fill=(255, 246, 220))
        para(d, x + 12, ty + 3, wl, F["hero_why"], (120, 70, 0), leading=12)
        ty += len(wl) * 12 + 10
        d.text((x + 8, hy + hh - 18), "SOURCE: " + s["source"], font=F["hero_src"], fill=GREY)
        badge(d, x + hw - 8, hy + hh - 19, s["badge"])

    # --- small cards, 2 rows x 5
    sy, sh = 407, 146
    swd = (W - 16 - 24) / 5
    for row in range(2):
        for col in range(5):
            s = feats[3 + row * 5 + col]
            x = 8 + col * (swd + 6)
            y = sy + row * (sh + 6)
            d.rectangle([x, y, x + swd, y + sh], fill=(255, 255, 255), outline=LINE, width=1)
            SCENES[s["scene"]](d, x + 1, y + 1, swd - 2, 52)
            num_badge(d, x + 14, y + 14, s["n"], r=10)
            ty = y + 58
            d.text((x + 6, ty), s["kicker"], font=F["sm_kick"], fill=RED)
            ty += 11
            ty = para(d, x + 6, ty, wrap(d, s["headline"], F["sm_head"], swd - 12),
                      F["sm_head"], INK, leading=14, max_lines=2)
            ty += 1
            ty = para(d, x + 6, ty, wrap(d, s["body"], F["sm_body"], swd - 12),
                      F["sm_body"], INK, leading=11, max_lines=2)
            badge(d, x + swd - 6, y + sh - 19, s["badge"])
            src = "SOURCE: " + s["source"]
            sl = wrap(d, src, F["sm_src"], swd - 70)
            para(d, x + 6, y + sh - 18, sl, F["sm_src"], GREY, leading=9, max_lines=1)

    # --- map strip
    my, mh = 711, 86
    d.rectangle([8, my, W - 8, my + mh], fill=(255, 255, 255), outline=LINE, width=1)
    d.text((14, my + 4), "WHERE IT HAPPENED · PINS 1–13", font=F["map_head"], fill=NAVY)
    mx, mwy, mhh = 14, W - 28, 62
    myy = my + 20
    d.rectangle([mx, myy, mx + mwy, myy + mhh], fill=SKY)
    for poly in CONTINENTS:
        pts = [project(mx, myy, mwy, mhh, lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(170, 155, 110))
    # nudge duplicate pins apart so both stay readable
    nudges = {4: (-7, -5), 9: (8, 5), 7: (-8, -4), 10: (9, 5)}
    for p in DATA["pins"]:
        px, py = project(mx, myy, mwy, mhh, p["lon"], p["lat"])
        dx, dy = nudges.get(p["n"], (0, 0))
        num_badge(d, px + dx, py + dy, p["n"], r=9)

    # --- ALSO
    ay = 803
    d.text((10, ay), "ALSO ON FRIDAY 4 DECEMBER · 13 MORE", font=F["also_head"], fill=RED)
    d.line([(10, ay + 16), (W - 10, ay + 16)], fill=RED, width=2)
    colw = (W - 20 - 16) / 2
    for i, item in enumerate(DATA["also"]):
        col = i % 2
        row = i // 2
        x = 10 + col * (colw + 16)
        yy = ay + 22 + row * 13
        city = item["city"] + ": "
        d.text((x, yy), city, font=F["also_city"], fill=RED)
        cw = d.textlength(city, font=F["also_city"])
        d.text((x + cw, yy), item["text"] + " (" + item["source"] + ")",
               font=F["also"], fill=INK)

    # --- DATE CHECK footer
    fy = 912
    d.rectangle([0, fy, W, fy + 88], fill=NAVY)
    d.text((10, fy + 6), "DATE CHECK", font=F["foot"], fill=GOLD)
    ty = para(d, 10, fy + 22, wrap(d, DATA["date_check"], F["foot_small"], W - 20),
              F["foot_small"], (255, 255, 255), leading=12, max_lines=2)
    d.text((10, ty + 4), DATA["legend"], font=F["foot_small"], fill=(210, 215, 230))
    d.text((10, ty + 18), DATA["footer"], font=F["foot_small"], fill=(160, 170, 190))

    img.save(ROOT / "entry.png", format="PNG")
    print("wrote", ROOT / "entry.png", img.size)


if __name__ == "__main__":
    build()

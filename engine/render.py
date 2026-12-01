"""Render a story JSON into a vertical 1080x1920 Short.

usage: python3 engine/render.py stories/<slug>/story.json [--out output/<slug>.mp4] [--preview]

Art style: original blocky avatars and a blocky town, drawn in code. No Roblox assets,
logos or footage are used.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio  # noqa: E402

W, H = 720, 1280          # render size, upscaled to 1080x1920 by ffmpeg
WW, WH = 900, 1600        # world canvas (camera crops/zooms into this)
FPS = 30
GROUND = int(WH * 0.80)
CHAR_H = int(WH * 0.27)

FONT_PATHS = [
    "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def hexc(c, default=(200, 200, 200)):
    if not c:
        return default
    if isinstance(c, (list, tuple)):
        return tuple(c)
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    try:
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return default


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c)


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- backgrounds

SKY = {
    "day": ((120, 190, 255), (200, 235, 255)),
    "sunset": ((255, 140, 90), (255, 210, 150)),
    "night": ((15, 20, 55), (50, 60, 110)),
    "dawn": ((170, 160, 230), (255, 205, 190)),
}


def sky(d, time):
    top, bot = SKY.get(time, SKY["day"])
    for y in range(GROUND):
        t = y / GROUND
        d.line([(0, y), (WW, y)], fill=tuple(int(lerp(top[i], bot[i], t)) for i in range(3)))
    if time == "night":
        rng = np.random.default_rng(7)
        for _ in range(70):
            x, y = int(rng.integers(0, WW)), int(rng.integers(0, GROUND // 2))
            d.rectangle([x, y, x + 3, y + 3], fill=(255, 255, 230))
        d.rectangle([WW - 190, 110, WW - 110, 190], fill=(250, 245, 210))
    else:
        sun = (255, 230, 120) if time != "sunset" else (255, 190, 110)
        d.rectangle([WW - 200, 110, WW - 100, 210], fill=sun)
        for cx, cy in ((150, 200), (520, 140)):
            for dx, dy, s in ((0, 0, 70), (55, -20, 60), (100, 5, 55)):
                d.rectangle([cx + dx, cy + dy, cx + dx + s * 1.6, cy + dy + s * 0.7], fill=(255, 255, 255))


def block_house(d, x, y_base, w, h, wall, roof, night, label=None):
    d.rectangle([x, y_base - h, x + w, y_base], fill=wall, outline=shade(wall, 0.6), width=4)
    d.polygon([(x - 20, y_base - h), (x + w // 2, y_base - h - int(h * 0.45)), (x + w + 20, y_base - h)],
              fill=roof, outline=shade(roof, 0.6))
    win = (255, 225, 120) if night else (170, 220, 255)
    ww = w // 4
    for wx in (x + ww // 2, x + w - ww - ww // 2):
        d.rectangle([wx, y_base - h + h // 5, wx + ww, y_base - h + h // 5 + ww], fill=win,
                    outline=shade(wall, 0.5), width=4)
    dw = w // 4
    d.rectangle([x + w // 2 - dw // 2, y_base - h * 0.45, x + w // 2 + dw // 2, y_base],
                fill=shade(wall, 0.45))
    if label:
        f = font(30)
        tw = d.textlength(label, font=f)
        d.rectangle([x + w / 2 - tw / 2 - 12, y_base - h - 8, x + w / 2 + tw / 2 + 12, y_base - h + 36],
                    fill=(40, 40, 50))
        d.text((x + w / 2 - tw / 2, y_base - h - 4), label, font=f, fill=(255, 230, 120))


def tree(d, x, y_base, s=1.0, night=False):
    trunk = (110, 75, 45)
    leaf = (60, 160, 70) if not night else (30, 80, 45)
    d.rectangle([x - 14 * s, y_base - 120 * s, x + 14 * s, y_base], fill=trunk)
    d.rectangle([x - 70 * s, y_base - 230 * s, x + 70 * s, y_base - 110 * s], fill=leaf,
                outline=shade(leaf, 0.7), width=4)
    d.rectangle([x - 45 * s, y_base - 280 * s, x + 45 * s, y_base - 220 * s], fill=shade(leaf, 1.1),
                outline=shade(leaf, 0.7), width=4)


def background(setting, time, label=None, seed=0):
    img = Image.new("RGB", (WW, WH))
    d = ImageDraw.Draw(img)
    night = time == "night"
    dark = 0.55 if night else 1.0
    rng = np.random.default_rng(seed)
    palette = [(235, 120, 110), (250, 200, 110), (130, 190, 240), (160, 220, 140),
               (220, 160, 230), (245, 245, 235), (250, 170, 90)]

    if setting == "house":
        wall = shade((240, 215, 180), dark)
        d.rectangle([0, 0, WW, GROUND], fill=wall)
        for x in range(0, WW, 60):
            d.line([(x, 0), (x, GROUND)], fill=shade(wall, 0.95), width=2)
        d.rectangle([0, GROUND, WW, WH], fill=shade((170, 120, 80), dark))
        for y in range(GROUND, WH, 40):
            d.line([(0, y), (WW, y)], fill=shade((140, 95, 60), dark), width=3)
        win = (20, 25, 60) if night else (160, 215, 255)
        d.rectangle([100, 330, 360, 590], fill=win, outline=(120, 80, 50), width=12)
        d.line([(230, 330), (230, 590)], fill=(120, 80, 50), width=8)
        d.rectangle([560, 560, 860, GROUND], fill=shade((90, 110, 190), dark),
                    outline=shade((60, 75, 140), dark), width=5)  # couch
        d.rectangle([540, 520, 590, GROUND], fill=shade((70, 90, 160), dark))
        d.rectangle([830, 520, 880, GROUND], fill=shade((70, 90, 160), dark))
        d.rectangle([600, 250, 800, 400], fill=(250, 250, 250), outline=(90, 60, 40), width=8)  # picture
        d.rectangle([620, 270, 780, 380], fill=(140, 200, 120))
        return img

    if setting == "classroom":
        wall = shade((200, 225, 210), dark)
        d.rectangle([0, 0, WW, GROUND], fill=wall)
        d.rectangle([0, GROUND, WW, WH], fill=shade((200, 180, 140), dark))
        d.rectangle([120, 220, 780, 560], fill=(40, 85, 60), outline=(130, 90, 50), width=14)
        f = font(44)
        d.text((170, 260), label or "Today: Be Kind", font=f, fill=(240, 240, 240))
        for x in (160, 520):
            d.rectangle([x, GROUND - 170, x + 220, GROUND - 140], fill=(170, 120, 70))
            d.rectangle([x + 20, GROUND - 140, x + 40, GROUND], fill=(120, 80, 50))
            d.rectangle([x + 180, GROUND - 140, x + 200, GROUND], fill=(120, 80, 50))
        return img

    sky(d, time)
    grass = shade((95, 190, 85), dark)
    d.rectangle([0, GROUND - 40, WW, WH], fill=grass)

    if setting in ("street", "shop", "school", "town_square"):
        d.rectangle([0, GROUND - 10, WW, GROUND + 60], fill=shade((200, 200, 205), dark))  # sidewalk
        d.rectangle([0, GROUND + 60, WW, WH], fill=shade((70, 70, 80), dark))  # road
        for x in range(0, WW, 160):
            d.rectangle([x + 20, GROUND + 190, x + 110, GROUND + 205], fill=(240, 220, 90))

    if setting == "street":
        x = -40
        while x < WW:
            w = int(rng.integers(200, 260))
            h = int(rng.integers(260, 360))
            block_house(d, x, GROUND - 10, w, h, shade(palette[int(rng.integers(0, len(palette)))], dark),
                        shade((170, 70, 60), dark), night)
            x += w + 50
    elif setting == "shop":
        block_house(d, 60, GROUND - 10, 780, 420, shade((250, 240, 220), dark),
                    shade((60, 120, 200), dark), night, label=label or "SHOP")
        for i in range(8):
            c = (230, 80, 80) if i % 2 == 0 else (250, 250, 250)
            d.rectangle([60 + i * 97, GROUND - 330, 60 + (i + 1) * 97, GROUND - 290], fill=shade(c, dark))
    elif setting == "school":
        block_house(d, 40, GROUND - 10, 820, 520, shade((210, 100, 80), dark),
                    shade((90, 90, 100), dark), night, label=label or "MAPLEWICK SCHOOL")
        d.rectangle([410, GROUND - 640, 490, GROUND - 560], fill=(250, 250, 250), outline=(40, 40, 40), width=6)
        d.line([(450, GROUND - 600), (450, GROUND - 625)], fill=(0, 0, 0), width=5)
        d.line([(450, GROUND - 600), (470, GROUND - 600)], fill=(0, 0, 0), width=5)
    elif setting == "town_square":
        tw = shade((200, 190, 170), dark)
        d.rectangle([370, GROUND - 760, 530, GROUND - 10], fill=tw, outline=shade(tw, 0.6), width=5)
        d.polygon([(350, GROUND - 760), (450, GROUND - 880), (550, GROUND - 760)], fill=shade((120, 60, 60), dark))
        d.rectangle([395, GROUND - 720, 505, GROUND - 610], fill=(250, 250, 240), outline=(40, 40, 40), width=6)
        d.line([(450, GROUND - 665), (450, GROUND - 700)], fill=(0, 0, 0), width=5)
        d.line([(450, GROUND - 665), (478, GROUND - 665)], fill=(0, 0, 0), width=5)
        block_house(d, -30, GROUND - 10, 300, 300, shade(palette[0], dark), shade((150, 70, 60), dark), night, label)
        block_house(d, 630, GROUND - 10, 300, 330, shade(palette[2], dark), shade((150, 70, 60), dark), night)
    elif setting == "park":
        for x, s in ((90, 1.1), (330, 0.9), (640, 1.2), (850, 0.8)):
            tree(d, x, GROUND - 30, s, night)
        d.rectangle([380, GROUND - 90, 600, GROUND - 70], fill=(150, 100, 60))
        d.rectangle([390, GROUND - 70, 405, GROUND - 20], fill=(110, 70, 40))
        d.rectangle([575, GROUND - 70, 590, GROUND - 20], fill=(110, 70, 40))
    elif setting == "forest":
        for i in range(9):
            tree(d, int(rng.integers(0, WW)), GROUND - 30 + int(rng.integers(-20, 20)),
                 float(rng.uniform(0.8, 1.5)), night)
    return img


# ---------------------------------------------------------------- characters

def rot_rect(d, cx, cy, w, h, angle, fill, outline):
    """Rectangle hanging from (cx, cy) top-centre, rotated by angle (deg)."""
    a = math.radians(angle)
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]
    out = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    d.polygon(out, fill=fill, outline=outline)
    d.line(out + [out[0]], fill=outline, width=3)


def face(d, x0, y0, s, mood, blink):
    ink = (30, 30, 35)
    ex = s * 0.22
    ey = y0 + s * 0.38
    er = s * 0.07
    if blink:
        for sx in (-1, 1):
            d.line([(x0 + s / 2 + sx * ex - er, ey), (x0 + s / 2 + sx * ex + er, ey)], fill=ink, width=4)
    elif mood == "shocked":
        for sx in (-1, 1):
            d.ellipse([x0 + s / 2 + sx * ex - er * 1.4, ey - er * 1.4, x0 + s / 2 + sx * ex + er * 1.4,
                       ey + er * 1.4], fill=(255, 255, 255), outline=ink, width=3)
            d.ellipse([x0 + s / 2 + sx * ex - er * 0.6, ey - er * 0.6, x0 + s / 2 + sx * ex + er * 0.6,
                       ey + er * 0.6], fill=ink)
    else:
        for sx in (-1, 1):
            d.rectangle([x0 + s / 2 + sx * ex - er * 0.7, ey - er, x0 + s / 2 + sx * ex + er * 0.7, ey + er],
                        fill=ink)
    if mood == "angry":
        for sx in (-1, 1):
            d.line([(x0 + s / 2 + sx * ex - er * 1.5, ey - er * 2.3 + (0 if sx < 0 else 0)),
                    (x0 + s / 2 + sx * ex + er * 1.5 * (-sx), ey - er * 1.4)], fill=ink, width=5)
    my = y0 + s * 0.66
    mw = s * 0.22
    if mood in ("happy", "cheer", "neutral", None):
        if mood == "neutral":
            d.line([(x0 + s / 2 - mw * 0.6, my), (x0 + s / 2 + mw * 0.6, my)], fill=ink, width=5)
        else:
            d.arc([x0 + s / 2 - mw, my - mw * 0.8, x0 + s / 2 + mw, my + mw * 0.6], 20, 160, fill=ink, width=6)
    elif mood == "sad":
        d.arc([x0 + s / 2 - mw, my, x0 + s / 2 + mw, my + mw * 1.2], 200, 340, fill=ink, width=6)
        d.rectangle([x0 + s / 2 + ex - 4, ey + er + 4, x0 + s / 2 + ex + 4, ey + er + 22], fill=(90, 170, 255))
    elif mood == "shocked":
        d.ellipse([x0 + s / 2 - mw * 0.4, my - mw * 0.3, x0 + s / 2 + mw * 0.4, my + mw * 0.6], fill=ink)
    elif mood == "angry":
        d.arc([x0 + s / 2 - mw, my, x0 + s / 2 + mw, my + mw * 1.2], 200, 340, fill=ink, width=6)
    elif mood == "smirk":
        d.arc([x0 + s / 2 - mw * 0.2, my - mw * 0.8, x0 + s / 2 + mw * 1.1, my + mw * 0.4], 30, 150,
              fill=ink, width=6)


ICON_COLORS = {"coin": (255, 205, 50), "heart": (240, 70, 90), "star": (255, 225, 60),
               "brick": (190, 70, 50), "gem": (90, 220, 230), "skull": (235, 235, 235),
               "clock": (250, 250, 250), "crown": (255, 205, 50)}


def icon(d, kind, cx, cy, r):
    c = ICON_COLORS.get(kind, (255, 205, 50))
    o = shade(c, 0.55)
    if kind == "heart":
        d.ellipse([cx - r, cy - r * 0.8, cx, cy + r * 0.2], fill=c)
        d.ellipse([cx, cy - r * 0.8, cx + r, cy + r * 0.2], fill=c)
        d.polygon([(cx - r, cy - r * 0.2), (cx + r, cy - r * 0.2), (cx, cy + r)], fill=c)
    elif kind == "star":
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=c, outline=o)
    elif kind == "brick":
        d.rectangle([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=c, outline=o, width=3)
    elif kind == "gem":
        d.polygon([(cx, cy - r), (cx + r, cy - r * 0.2), (cx, cy + r), (cx - r, cy - r * 0.2)], fill=c, outline=o)
    elif kind == "crown":
        d.polygon([(cx - r, cy + r * 0.6), (cx - r, cy - r * 0.5), (cx - r * 0.5, cy), (cx, cy - r * 0.8),
                   (cx + r * 0.5, cy), (cx + r, cy - r * 0.5), (cx + r, cy + r * 0.6)], fill=c, outline=o)
    else:  # coin and default
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=o, width=4)
        d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], outline=o, width=3)


def character(d, look, x, t, action="idle", mood="happy", scale=1.0, flip=False, above=None, seed=0):
    skin = hexc(look.get("skin"), (245, 205, 120))
    shirt = hexc(look.get("shirt"), (70, 130, 230))
    pants = hexc(look.get("pants"), (50, 60, 90))
    hair = look.get("hair")
    hat = look.get("hat")
    ink = (30, 30, 40)
    s = CHAR_H * scale * float(look.get("size", 1.0))
    head = s * 0.30
    torso_h, torso_w = s * 0.34, s * 0.30
    leg_h, leg_w = s * 0.36, s * 0.145
    arm_h, arm_w = s * 0.32, s * 0.12
    phase = t * 2 * math.pi * 1.8 + seed
    bob = 0.0
    swing = 0.0
    arm_l = arm_r = 0.0
    lean = 0.0
    if action in ("walk", "run"):
        sp = 1.0 if action == "walk" else 1.8
        swing = 28 * math.sin(phase * sp)
        bob = abs(math.sin(phase * sp)) * s * 0.03
        arm_l, arm_r = -swing, swing
    elif action == "jump":
        bob = abs(math.sin(t * math.pi * 1.6)) * s * 0.35
        arm_l, arm_r = 150, -150
    elif action == "cheer":
        bob = abs(math.sin(t * math.pi * 2.4)) * s * 0.12
        arm_l, arm_r = 160 + 10 * math.sin(phase * 2), -160 - 10 * math.sin(phase * 2)
    elif action == "wave":
        arm_r = -140 + 25 * math.sin(phase * 2.2)
        arm_l = 8
    elif action == "point":
        arm_r = -90
        arm_l = 6
    elif action == "sad":
        lean = 0.06
        arm_l, arm_r = 4, -4
        bob = -s * 0.02
    elif action == "give":
        arm_r = -70
        arm_l = 5
    elif action == "shake":
        x += 6 * math.sin(t * 60)
    else:  # idle
        bob = math.sin(phase * 0.5) * s * 0.008
        arm_l, arm_r = 5 + 3 * math.sin(phase * 0.5), -5 - 3 * math.sin(phase * 0.5)
    if flip:
        arm_l, arm_r = -arm_r, -arm_l
        swing = -swing

    feet = GROUND - bob
    hip = feet - leg_h
    # shadow
    d.ellipse([x - s * 0.22, GROUND - 8, x + s * 0.22, GROUND + 10], fill=(0, 0, 0))
    # legs
    rot_rect(d, x - leg_w / 2, hip, leg_w, leg_h, swing, pants, ink)
    rot_rect(d, x + leg_w / 2, hip, leg_w, leg_h, -swing, shade(pants, 0.9), ink)
    # torso
    shoulder = hip - torso_h
    d.rectangle([x - torso_w / 2, shoulder, x + torso_w / 2, hip], fill=shirt, outline=ink, width=3)
    if look.get("logo"):
        icon(d, look["logo"], x, shoulder + torso_h * 0.45, torso_w * 0.18)
    # arms
    rot_rect(d, x - torso_w / 2 - arm_w / 2, shoulder + 4, arm_w, arm_h, arm_l, shade(shirt, 0.92), ink)
    rot_rect(d, x + torso_w / 2 + arm_w / 2, shoulder + 4, arm_w, arm_h, arm_r, shade(shirt, 0.92), ink)
    # head
    hx0 = x - head / 2 + lean * s
    hy0 = shoulder - head - 2 + lean * s * 0.6
    d.rounded_rectangle([hx0, hy0, hx0 + head, hy0 + head], radius=head * 0.14, fill=skin, outline=ink, width=3)
    if hair:
        hc = hexc(hair)
        d.rounded_rectangle([hx0 - 3, hy0 - 6, hx0 + head + 3, hy0 + head * 0.24], radius=6, fill=hc, outline=ink,
                            width=3)
    blink = (int(t * FPS) + seed * 7) % 110 < 4
    face(d, hx0, hy0, head, mood, blink)
    if hat:
        hc = hexc(look.get("hat_color"), (230, 60, 60))
        if hat == "cap":
            d.rectangle([hx0 - 2, hy0 - head * 0.22, hx0 + head + 2, hy0 + 4], fill=hc, outline=ink, width=3)
            d.rectangle([hx0 + head * 0.5, hy0 - 2, hx0 + head * 1.25, hy0 + 10], fill=hc, outline=ink, width=3)
        elif hat == "crown":
            icon(d, "crown", x + lean * s, hy0 - head * 0.2, head * 0.38)
        elif hat == "tophat":
            d.rectangle([hx0 - 12, hy0 - 6, hx0 + head + 12, hy0 + 8], fill=hc, outline=ink, width=3)
            d.rectangle([hx0 + head * 0.15, hy0 - head * 0.6, hx0 + head * 0.85, hy0 - 4], fill=hc, outline=ink,
                        width=3)
    # floating counter above head
    if above:
        f = font(int(head * 0.42))
        txt = str(above.get("text", ""))
        kind = above.get("icon", "coin")
        pop = 1.0 + 0.15 * max(0.0, 1 - t * 3)
        r = head * 0.2 * pop
        cy = hy0 - head * 0.55 - (head * 0.2 if hat else 0) + 4 * math.sin(t * 3)
        tw = d.textlength(txt, font=f) if txt else 0
        total = (r * 2 + (12 + tw if txt else 0))
        sx = x - total / 2
        if kind != "none":
            icon(d, kind, sx + r, cy, r)
        if txt:
            d.text((sx + 2 * r + 12, cy - f.size * 0.6), txt, font=f, fill=(255, 255, 255),
                   stroke_width=5, stroke_fill=ink)


# ---------------------------------------------------------------- props

def props(d, items, t):
    for p in items or []:
        kind = p.get("type", "coin")
        x = p.get("x", 0.5) * WW
        if kind == "rain":  # icons raining down (coins, hearts, bricks…)
            rng = np.random.default_rng(3)
            ic = p.get("icon", "coin")
            for k in range(int(p.get("count", 25))):
                px = rng.uniform(0, WW)
                speed = rng.uniform(300, 600)
                py = (rng.uniform(-WH, 0) + t * speed) % (WH + 100) - 100
                icon(d, ic, px, py, 18)
        elif kind == "sign":
            txt = p.get("text", "")
            f = font(40)
            tw = d.textlength(txt, font=f)
            y = GROUND - 330
            d.rectangle([x - 10, y + 70, x + 10, GROUND], fill=(120, 80, 50))
            d.rectangle([x - tw / 2 - 24, y - 10, x + tw / 2 + 24, y + 80], fill=(250, 245, 230),
                        outline=(120, 80, 50), width=8)
            d.text((x - tw / 2, y + 8), txt, font=f, fill=(40, 40, 40))
        elif kind == "pile":
            ic = p.get("icon", "coin")
            n = int(p.get("count", 10))
            for k in range(n):
                row = int((math.sqrt(8 * k + 1) - 1) / 2)
                col = k - row * (row + 1) // 2
                icon(d, ic, x + (col - row / 2) * 40, GROUND - 20 - (8 - row) * 0 - row * -0 - (n ** 0.5 - row) * 34,
                     22)
        else:  # single floating icon
            y = GROUND - p.get("y", 0.45) * CHAR_H * 2 + 10 * math.sin(t * 3)
            icon(d, kind, x, y, p.get("size", 40))


# ---------------------------------------------------------------- captions & banner

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=f) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def banner(img, text, t):
    d = ImageDraw.Draw(img)
    f = font(64)
    lines = wrap(d, text.upper(), f, W - 90)
    y = 110
    a = ease(t * 4)
    for line in lines:
        tw = d.textlength(line, font=f)
        d.text(((W - tw) / 2, y - (1 - a) * 40), line, font=f, fill=(255, 225, 60),
               stroke_width=7, stroke_fill=(20, 20, 30))
        y += 76


def caption(img, words, t_local, dur, has_banner=False):
    if not words:
        return
    d = ImageDraw.Draw(img)
    chunks = [words[i:i + 3] for i in range(0, len(words), 3)]
    weights = [sum(len(w) + 2 for w in c) for c in chunks]
    total = sum(weights)
    acc = 0.0
    idx = len(chunks) - 1
    for i, wgt in enumerate(weights):
        acc += wgt / total * dur
        if t_local < acc:
            idx = i
            break
    chunk = " ".join(chunks[idx]).upper()
    f = font(58)
    lines = wrap(d, chunk, f, W - 190)
    y = int(H * 0.785)
    for line in lines:
        tw = d.textlength(line, font=f)
        d.text(((W - tw) / 2, y), line, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(10, 10, 15))
        y += 68


# ---------------------------------------------------------------- scene timeline

def camera_box(cam, p):
    """Return crop box (x0,y0,x1,y1) in world coords for progress p in [0,1]."""
    p = ease(p)
    full = (0, 0, WW, WH)
    if cam == "zoom_in":
        z = lerp(1.0, 1.25, p)
    elif cam == "zoom_out":
        z = lerp(1.25, 1.0, p)
    elif cam == "close":
        z = 1.35
    else:
        z = 1.05
    cw, ch = WW / z, WH / z
    cx, cy = WW / 2, WH / 2 + (WH * 0.08 if z > 1.1 else 0)
    if cam == "pan_left":
        cx = lerp(WW / 2 + (WW - cw) / 2, WW / 2 - (WW - cw) / 2, p)
    elif cam == "pan_right":
        cx = lerp(WW / 2 - (WW - cw) / 2, WW / 2 + (WW - cw) / 2, p)
    x0 = max(0, min(WW - cw, cx - cw / 2))
    y0 = max(0, min(WH - ch, cy - ch / 2))
    return (x0, y0, x0 + cw, y0 + ch)


def draw_scene(scene, cast, bg, t, dur, scene_idx):
    world = bg.copy()
    d = ImageDraw.Draw(world)
    props(d, [p for p in scene.get("props", []) if p.get("type") != "rain"], t)
    actors = scene.get("actors", [])
    # draw back-to-front by scale
    for i, a in enumerate(sorted(actors, key=lambda a: a.get("scale", 1.0))):
        look = cast.get(a.get("who"), {})
        x0 = a.get("x", 0.5)
        x1 = a.get("to_x", x0)
        prog = ease(t / max(dur, 0.01)) if a.get("action") in ("walk", "run") else 1.0
        x = lerp(x0, x1, prog) * WW
        flip = x1 < x0 or a.get("flip", False)
        character(d, look, x, t, a.get("action", "idle"), a.get("mood", "happy"),
                  a.get("scale", 1.0), flip, a.get("above"), seed=i + scene_idx * 3)
    props(d, [p for p in scene.get("props", []) if p.get("type") == "rain"], t)
    box = camera_box(scene.get("camera", "static"), t / max(dur, 0.01))
    if scene.get("camera") == "shake":
        dx = 10 * math.sin(t * 50)
        box = (box[0] + dx, box[1], box[2] + dx, box[3])
    frame = world.resize((W, H), Image.BILINEAR, box=box)
    if scene.get("time") == "night":
        pass
    # fade in at scene start
    if t < 0.12 and scene_idx > 0:
        frame = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), frame, t / 0.12 * 0.6 + 0.4)
    return frame


def build(story_path, out_path, preview=False, voice=None):
    story = json.load(open(story_path))
    cast = story.get("cast", {})
    scenes = story["scenes"]
    voice = voice or story.get("voice", audio.DEFAULT_VOICE)
    work = tempfile.mkdtemp(prefix="mw_")

    # 1. narration per scene → durations
    narr, durs = [], []
    for i, sc in enumerate(scenes):
        wav = audio.tts(sc["text"], os.path.join(work, f"s{i}.wav"), voice=voice,
                        speed=story.get("speed", 1.05))
        pad = sc.get("pause", 0.25)
        narr.append(np.concatenate([wav, np.zeros(int(pad * audio.SR), dtype=np.float32)]))
        durs.append(len(narr[-1]) / audio.SR)
    total = sum(durs)
    if preview:
        print(f"scenes={len(scenes)} duration={total:.1f}s")

    # 2. audio mix
    voice_track = np.concatenate(narr)
    mus = audio.music(total + 0.5, story.get("mood", "upbeat"), seed=hash(story.get("slug", "")) % 1000)
    mix = np.zeros(len(mus), dtype=np.float32)
    mix[: len(voice_track)] += voice_track * 0.95
    mix += mus * story.get("music_volume", 1.0)
    t0 = 0.0
    for sc, du in zip(scenes, durs):
        fx = audio.sfx(sc.get("sfx"))
        s = int(t0 * audio.SR)
        mix[s:s + len(fx)] += fx[: len(mix) - s]
        t0 += du
    peak = np.max(np.abs(mix)) or 1.0
    mix = mix / peak * 0.92
    wav_path = os.path.join(work, "mix.wav")
    audio.write_wav(wav_path, mix)

    # 3. frames → ffmpeg
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav_path,
        "-vf", "scale=1080:1920:flags=lanczos",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_path,
    ], stdin=subprocess.PIPE)
    hook = story.get("hook_text")
    for i, (sc, du) in enumerate(zip(scenes, durs)):
        bg = background(sc.get("setting", "street"), sc.get("time", "day"), sc.get("label"), seed=i)
        words = sc.get("caption", sc["text"]).split()
        nf = int(round(du * FPS))
        for f_i in range(nf):
            t = f_i / FPS
            frame = draw_scene(sc, cast, bg, t, du, i)
            top = sc.get("on_screen") or (hook if i == 0 else None)
            if top:
                banner(frame, top, t)
            caption(frame, words, t, du - sc.get("pause", 0.25), has_banner=bool(top))
            ff.stdin.write(frame.tobytes())
        if preview:
            frame.save(os.path.join(os.path.dirname(os.path.abspath(out_path)), f"preview_{i}.png"))
    ff.stdin.close()
    ff.wait()
    if ff.returncode != 0:
        raise RuntimeError("ffmpeg failed")
    return total


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--out")
    ap.add_argument("--preview", action="store_true", help="also save one PNG per scene")
    a = ap.parse_args()
    story = json.load(open(a.story))
    out = a.out or os.path.join("output", story.get("slug", "video") + ".mp4")
    dur = build(a.story, out, a.preview)
    print(f"OK {out} {dur:.1f}s")

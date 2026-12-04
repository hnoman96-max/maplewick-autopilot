"""Animated 2D graphics for documentary shots: titles, cards, maps, timelines, charts, memorial, end card.

Every generator is `frames(shot, dur, ctx) -> iterator of PIL RGB images` at 1920x1080, 30 fps.
Nothing here is a still: lines draw on, maps zoom, numbers count, backgrounds drift.
Historical figures are only ever drawn from the claim ledger; estimates are labelled as estimates.
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from common import DOC_ROOT, FPS, H, W

FONTS = os.path.join(DOC_ROOT, "assets", "fonts")
GEO = os.path.join(DOC_ROOT, "assets", "geo")
INK = (242, 234, 216)
DIM = (170, 160, 142)
AMBER = (222, 146, 52)
MOLASSES = (122, 62, 20)
RED = (196, 52, 40)
BG = (14, 12, 10)

_F = {}


def F(name, size):
    k = (name, size)
    if k not in _F:
        p = {"title": "Caladea-Bold.ttf", "serif": "Caladea-Regular.ttf", "italic": "LiberationSerif-Italic.ttf",
             "sans": "Inter-Regular.otf", "semi": "Inter-SemiBold.otf", "bold": "Inter-Bold.otf"}[name]
        _F[k] = ImageFont.truetype(os.path.join(FONTS, p), size)
    return _F[k]


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


# ------------------------------------------------------------------ backgrounds

_BG = {}


def paper_bg(t, tint=(24, 20, 16), seed=0):
    """Dark textured backdrop with slow drift (never a frozen frame)."""
    key = (tint, seed)
    if key not in _BG:
        rng = np.random.default_rng(seed)
        n = rng.standard_normal((H // 4 + 40, W // 4 + 40)).astype(np.float32)
        img = Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(6)).resize((W + 160, H + 160), Image.BICUBIC)
        a = np.asarray(img, np.float32) / 255.0
        yy, xx = np.mgrid[0:H + 160, 0:W + 160]
        vig = 1 - 0.55 * (((xx - (W + 160) / 2) / (W * 0.62)) ** 2 + ((yy - (H + 160) / 2) / (H * 0.62)) ** 2)
        base = np.stack([tint[i] * (0.65 + 0.7 * a) * np.clip(vig, 0.35, 1) for i in range(3)], -1)
        _BG[key] = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    big = _BG[key]
    ox = int(80 + 60 * math.sin(t * 0.11 + seed))
    oy = int(80 + 50 * math.cos(t * 0.09 + seed))
    return big.crop((ox, oy, ox + W, oy + H)).copy()


def text_center(d, y, s, font, fill, alpha=1.0, spacing=0):
    if alpha <= 0:
        return
    w = d.textlength(s, font=font) + spacing * max(0, len(s) - 1)
    x = (W - w) / 2
    col = tuple(int(c * alpha) for c in fill)
    if spacing:
        for ch in s:
            d.text((x, y), ch, font=font, fill=col)
            x += d.textlength(ch, font=font) + spacing
    else:
        d.text((x, y), s, font=font, fill=col)


def fade(img, a):
    if a >= 1:
        return img
    return Image.blend(Image.new("RGB", img.size, (0, 0, 0)), img, max(0.0, a))


def envelope(t, dur, fin=0.6, fout=0.6):
    return min(1.0, t / fin if fin else 1, (dur - t) / fout if fout else 1)


# ------------------------------------------------------------------ title / cards / end / memorial

def title(shot, dur, ctx):
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (30, 18, 10), seed=3)
        d = ImageDraw.Draw(img)
        # a molasses "tide" rising behind the title
        k = ease_out(t / 2.4)
        y = int(H * (0.95 - 0.38 * k))
        wave = [(x, y + 14 * math.sin(x / 140 + t * 1.3)) for x in range(0, W + 40, 40)]
        d.polygon([(0, H)] + wave + [(W, H)], fill=(58, 28, 9))
        d.line(wave, fill=(120, 64, 22), width=4)
        a = ease((t - 0.4) / 1.0)
        sp = int(26 * (1 - ease(t / 3.0)) + 8)
        text_center(d, 380, shot.get("title", ""), F("title", 112), INK, a, spacing=sp)
        text_center(d, 540, shot.get("subtitle", ""), F("semi", 40), AMBER, ease((t - 1.2) / 0.8), spacing=6)
        yield fade(img, envelope(t, dur, 0.3, 0.5))


def card(shot, dur, ctx):
    n = int(round(dur * FPS))
    lines = shot.get("text", [])
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (20, 18, 16), seed=5)
        d = ImageDraw.Draw(img)
        y0 = H / 2 - len(lines) * 50
        for i, s in enumerate(lines):
            a = ease((t - 0.3 - i * 0.7) / 0.6)
            fnt = F("serif", 50) if i == 0 else F("sans", 40)
            text_center(d, y0 + i * 100 + 12 * (1 - a), s, fnt, INK if i == 0 else DIM, a)
        yield fade(img, envelope(t, dur, 0.4, 0.5))


def chapter(title_text, number, dur):
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        img = paper_bg(t * 2, (22, 17, 13), seed=7 + number)
        d = ImageDraw.Draw(img)
        a = ease((t - 0.2) / 0.6)
        text_center(d, 420, f"CHAPTER {number}", F("semi", 34), AMBER, a, spacing=10)
        w = 520 * ease_out((t - 0.3) / 0.9)
        d.line([(W / 2 - w / 2, 485), (W / 2 + w / 2, 485)], fill=AMBER, width=2)
        text_center(d, 515, title_text, F("title", 86), INK, ease((t - 0.5) / 0.7))
        yield fade(img, envelope(t, dur, 0.35, 0.45))


def memorial(shot, dur, ctx):
    n = int(round(dur * FPS))
    names = shot.get("names", [])
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (12, 11, 10), seed=9)
        d = ImageDraw.Draw(img)
        glow = Image.new("L", (W, H), 0)
        gd = ImageDraw.Draw(glow)
        r = 260 + 12 * math.sin(t * 1.7)
        gd.ellipse([W / 2 - r, 300 - r * 0.6, W / 2 + r, 300 + r * 0.6], fill=60)
        img = Image.composite(Image.new("RGB", (W, H), (60, 40, 22)), img, glow.filter(ImageFilter.GaussianBlur(90)))
        d = ImageDraw.Draw(img)
        text_center(d, 230, "21", F("title", 150), INK, ease(t / 1.0))
        text_center(d, 410, "LIVES LOST", F("semi", 38), AMBER, ease((t - 0.5) / 0.8), spacing=10)
        for i, s in enumerate(names):
            text_center(d, 540 + i * 80, s, F("serif", 54), INK, ease((t - 2.0 - i * 1.6) / 1.0))
        text_center(d, 560 + len(names) * 80, "and nineteen others", F("italic", 40), DIM,
                    ease((t - 2.0 - len(names) * 1.6) / 1.0))
        yield fade(img, envelope(t, dur, 0.6, 0.8))


def end(shot, dur, ctx):
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (26, 18, 12), seed=11)
        d = ImageDraw.Draw(img)
        text_center(d, 300, "THE GREAT MOLASSES FLOOD", F("title", 70), INK, ease(t / 1.0), spacing=6)
        text_center(d, 400, "Boston, 1919", F("semi", 34), AMBER, ease((t - 0.4) / 0.8), spacing=6)
        text_center(d, 560, "Which forgotten disaster should we cover next?", F("serif", 50), INK,
                    ease((t - 5.0) / 1.0))
        text_center(d, 640, "Tell us in the comments.", F("sans", 38), DIM, ease((t - 6.0) / 1.0))
        text_center(d, 820, "Sources and corrections policy in the description", F("sans", 28), DIM,
                    ease((t - 7.0) / 1.0))
        text_center(d, 900, "MAPLEWICK STORIES · HISTORY", F("semi", 26), AMBER, ease((t - 7.5) / 1.0), spacing=8)
        yield fade(img, envelope(t, dur, 0.4, 1.2))


# ------------------------------------------------------------------ timeline

def timeline(shot, dur, ctx):
    ev = shot["events"]
    n = int(round(dur * FPS))
    hi = shot.get("highlight")
    gap = 520
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (22, 19, 15), seed=13)
        d = ImageDraw.Draw(img)
        u = ease(t / max(1.0, dur - 1.5))
        cam = -gap * (len(ev) - 1) * u * 0.75 + 260
        y = 560
        d.line([(0, y), (W, y)], fill=(90, 80, 66), width=3)
        for i, (when, what) in enumerate(ev):
            x = 300 + i * gap + cam
            appear = ease((t - 0.3 - i * (dur - 2) / max(1, len(ev))) / 0.6)
            if appear <= 0:
                continue
            is_hi = i == hi
            col = AMBER if is_hi else INK
            r = 12 + (6 * math.sin(t * 4) if is_hi else 0)
            d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(c * appear) for c in col))
            d.line([(x, y - 30), (x, y - 120 * appear)], fill=tuple(int(c * appear) for c in DIM), width=2)
            fw = F("title", 64)
            d.text((x - d.textlength(when, font=fw) / 2, y - 220 + 20 * (1 - appear)), when, font=fw,
                   fill=tuple(int(c * appear) for c in col))
            fs = F("sans", 32)
            words, lines, cur = what.split(), [], ""
            for w_ in words:
                if d.textlength(cur + " " + w_, font=fs) > 420 and cur:
                    lines.append(cur)
                    cur = w_
                else:
                    cur = (cur + " " + w_).strip()
            lines.append(cur)
            for k, ln in enumerate(lines):
                d.text((x - d.textlength(ln, font=fs) / 2, y + 50 + k * 44), ln, font=fs,
                       fill=tuple(int(c * appear) for c in (INK if is_hi else DIM)))
        yield fade(img, envelope(t, dur, 0.4, 0.5))


# ------------------------------------------------------------------ charts / diagrams

def chart(shot, dur, ctx):
    kind = shot["chart"]
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (20, 18, 15), seed=17)
        d = ImageDraw.Draw(img)
        if kind == "temperature":
            # only the two reported values; the path between them is not data
            k = ease((t - 0.8) / 4.0)
            temp = 2 + (41 - 2) * k
            x0, y_top, y_bot = 760, 170, 860
            d.rounded_rectangle([x0 - 34, y_top, x0 + 34, y_bot], 34, outline=DIM, width=4)
            d.ellipse([x0 - 70, y_bot - 40, x0 + 70, y_bot + 100], outline=DIM, width=4)

            def ty(v):
                return y_bot - 40 - (v + 10) / 70 * (y_bot - 40 - y_top - 30)
            d.rectangle([x0 - 20, ty(temp), x0 + 20, y_bot + 10], fill=RED)
            d.ellipse([x0 - 56, y_bot - 26, x0 + 56, y_bot + 86], fill=RED)
            for v in (0, 20, 32, 40, 50):
                d.line([(x0 + 40, ty(v)), (x0 + 70, ty(v))], fill=DIM, width=2)
                d.text((x0 + 82, ty(v) - 18), f"{v}°F", font=F("sans", 30), fill=DIM)
            d.text((1000, 300), "Days earlier", font=F("sans", 36), fill=DIM)
            d.text((1000, 345), "about 2°F", font=F("title", 72), fill=INK)
            a2 = ease((t - 4.0) / 0.8)
            d.text((1000, 520), "January 15, 1919", font=F("sans", 36), fill=tuple(int(c * a2) for c in DIM))
            d.text((1000, 565), "above 40°F", font=F("title", 72), fill=tuple(int(c * a2) for c in AMBER))
            d.text((1000, 700), "Reported values. Exact daily readings vary by source.", font=F("italic", 30),
                   fill=tuple(int(c * a2) for c in DIM))
        elif kind == "viscosity":
            k = ease((t - 0.6) / 5.0)
            d.text((200, 150), "How thick the molasses became as it cooled", font=F("serif", 52), fill=INK)
            bx, by, bw = 300, 760, 260
            for i, (lab, val) in enumerate((("Warm afternoon", 1.0), ("After nightfall", 1.0 + 3.0 * k))):
                x = bx + i * 520
                hh = 110 * val
                d.rectangle([x, by - hh, x + bw, by], fill=MOLASSES if i else (150, 84, 30))
                d.text((x + bw / 2 - d.textlength(lab, font=F("sans", 34)) / 2, by + 20), lab, font=F("sans", 34),
                       fill=DIM)
                vs = "1x" if i == 0 else f"{val:.1f}x"
                d.text((x + bw / 2 - d.textlength(vs, font=F("title", 64)) / 2, by - hh - 90), vs,
                       font=F("title", 64), fill=INK if i == 0 else AMBER)
            d.text((1360, 420), "Roughly four times", font=F("serif", 44), fill=AMBER)
            d.text((1360, 475), "more viscous, or more", font=F("serif", 44), fill=AMBER)
            d.text((1360, 560), "Estimate: Sharp, Kennedy &", font=F("italic", 30), fill=DIM)
            d.text((1360, 600), "Rubinstein (Harvard), 2016", font=F("italic", 30), fill=DIM)
        elif kind == "gravity":
            # schematic: a tall column of heavy fluid slumps and spreads as a gravity current
            k = ease((t - 1.0) / max(2.0, dur - 3.0))
            gy = 820
            d.line([(120, gy), (W - 120, gy)], fill=DIM, width=3)
            cw0, ch0 = 300, 520
            area = cw0 * ch0
            hh = ch0 * (1 - 0.86 * k)
            ww = area / hh
            pts = []
            for i in range(0, 41):
                x = -ww / 2 + ww * i / 40
                e = abs(x) / (ww / 2)
                z = hh * (1 - e ** (2 + 6 * k)) if k > 0.05 else hh
                pts.append((W / 2 + x, gy - z))
            d.polygon([(W / 2 - ww / 2, gy)] + pts + [(W / 2 + ww / 2, gy)], fill=MOLASSES)
            if k < 0.05:
                d.rectangle([W / 2 - cw0 / 2 - 6, gy - ch0 - 6, W / 2 + cw0 / 2 + 6, gy], outline=DIM, width=6)
            for sgn in (-1, 1):
                ax = W / 2 + sgn * (ww / 2 + 30)
                d.line([(ax, gy - 40), (ax + sgn * 140 * k, gy - 40)], fill=AMBER, width=6)
                if k > 0.1:
                    tip = ax + sgn * 140 * k
                    d.polygon([(tip, gy - 58), (tip + sgn * 30, gy - 40), (tip, gy - 22)], fill=AMBER)
            d.line([(W / 2 + 420, 380), (W / 2 + 420, 480)], fill=AMBER, width=6)
            d.polygon([(W / 2 + 402, 480), (W / 2 + 438, 480), (W / 2 + 420, 514)], fill=AMBER)
            d.text((W / 2 + 450, 410), "gravity", font=F("sans", 34), fill=AMBER)
            d.text((160, 140), "A gravity current", font=F("title", 60), fill=INK)
            d.text((160, 215), "Heavy fluid, released all at once, slumps and races outward.", font=F("sans", 34),
                   fill=DIM)
        yield fade(img, envelope(t, dur, 0.4, 0.5))


# ------------------------------------------------------------------ maps

def _topo(path):
    tj = json.load(open(path))
    sx, sy = tj["transform"]["scale"]
    tx, ty = tj["transform"]["translate"]
    arcs = []
    for arc in tj["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(idx):
        out = []
        for i in idx:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out

    def geoms(obj):
        res = {}
        for g in tj["objects"][obj]["geometries"]:
            polys = []
            if g["type"] == "Polygon":
                polys = [[ring(r) for r in g["arcs"]]]
            elif g["type"] == "MultiPolygon":
                polys = [[ring(r) for r in p] for p in g["arcs"]]
            res[g.get("id", "")] = (g.get("properties", {}).get("name", ""), polys)
        return res
    return geoms


_GEO = {}


def geo():
    if not _GEO:
        _GEO["states"] = _topo(os.path.join(GEO, "states-10m.json"))("states")
        _GEO["counties"] = _topo(os.path.join(GEO, "counties-10m.json"))("counties")
    return _GEO


NE = {"09", "23", "25", "33", "44", "50", "36", "34", "42"}
BOSTON = (-71.0589, 42.3601)


def _proj(view):
    lon0, lat0, span = view  # center + horizontal span in degrees
    k = W / span
    c = math.cos(math.radians(lat0))

    def p(lon, lat):
        return (W / 2 + (lon - lon0) * c * k, H / 2 - (lat - lat0) * k)
    return p


def _lerp_view(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u))


def schematic(d, t, a):
    """Top-down North End waterfront drawn from the same layout as the 3D world (not to scale)."""
    def P(x, y):  # world meters -> screen
        return (W / 2 + x * 9.0, H / 2 + 170 - y * 9.0)
    col = lambda c: tuple(int(v * a) for v in c)
    d.rectangle([0, 0, W, P(0, 42)[1]], fill=col((28, 52, 62)))                       # harbor
    d.rectangle([0, P(0, 42)[1], W, P(0, 7)[1]], fill=col((58, 54, 48)))                # wharf & yard
    d.rectangle([0, P(0, 7)[1], W, P(0, -7)[1]], fill=col((40, 38, 35)))                # Commercial St
    d.rectangle([0, P(0, -9)[1], W, H], fill=col((88, 44, 32)))                         # tenements
    for yy in (-3.6, 1.6):
        d.line([P(-110, yy), P(110, yy)], fill=col((120, 140, 130)), width=4)          # the El
    cx, cy = P(0, 24)
    r = 13.5 * 9.0
    pulse = 1 + 0.04 * math.sin(t * 3)
    d.ellipse([cx - r * pulse, cy - r * pulse, cx + r * pulse, cy + r * pulse], fill=col((122, 62, 20)),
              outline=col(AMBER), width=5)
    fx, fy = P(-38, 18)
    d.rectangle([fx - 54, fy - 45, fx + 54, fy + 45], fill=col((140, 58, 44)))
    sx, sy = P(55, 57)
    d.rounded_rectangle([sx - 234, sy - 40, sx + 234, sy + 40], 40, fill=col((30, 33, 36)), outline=col(DIM), width=2)
    lab = [("Boston Harbor", P(-90, 52), DIM), ("Molasses tank", (cx - 120, cy - 22), INK),
           ("Firehouse", (fx - 70, fy + 52), DIM), ("USS Nantucket", (sx - 110, sy - 20), DIM),
           ("Commercial Street", P(-95, 4.5), DIM), ("Elevated railway", P(30, -0.4), (150, 170, 160)),
           ("North End homes", P(-95, -13), DIM)]
    for s, (x, y), c in lab:
        d.text((x, y), s, font=F("semi", 30), fill=col(c))
    d.text((60, H - 70), "Schematic based on historical accounts · not to scale", font=F("italic", 28), fill=col(DIM))


def map_zoom(shot, dur, ctx):
    g = geo()
    views = [(-73.5, 42.4, 16.0), (-71.6, 42.3, 3.2), (-71.06, 42.36, 0.45)]
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        u = t / dur
        img = paper_bg(t, (18, 22, 26), seed=19)
        d = ImageDraw.Draw(img)
        if u < 0.72:
            k = ease(u / 0.72)
            view = _lerp_view(views[0], views[1], ease(k / 0.55)) if k < 0.55 else \
                _lerp_view(views[1], views[2], ease((k - 0.55) / 0.45))
            p = _proj(view)
            for fid, (name, polys) in g["states"].items():
                if fid not in NE:
                    continue
                for poly in polys:
                    pts = [p(*q) for q in poly[0]]
                    d.polygon(pts, fill=(64, 58, 48) if fid != "25" else (96, 74, 46), outline=(130, 120, 100))
            if view[2] < 4:
                for fid, (name, polys) in g["counties"].items():
                    if not fid.startswith("25"):
                        continue
                    for poly in polys:
                        pts = [p(*q) for q in poly[0]]
                        d.polygon(pts, outline=(150, 132, 100), fill=(122, 82, 42) if fid == "25025" else None)
            bx, by = p(*BOSTON)
            rr = 10 + 6 * math.sin(t * 4)
            d.ellipse([bx - rr, by - rr, bx + rr, by + rr], fill=AMBER)
            d.text((bx + 22, by - 22), "BOSTON", font=F("bold", 40), fill=INK)
            if view[2] > 8:
                mx, my = p(-71.8, 42.25)
                d.text((mx - 60, my + 40), "MASSACHUSETTS", font=F("semi", 30), fill=DIM)
            d.text((60, H - 70), "Map data: U.S. Census Bureau via us-atlas (public domain)", font=F("italic", 26),
                   fill=DIM)
        a = ease((u - 0.68) / 0.12)
        if a > 0:
            if a < 1:
                ov = Image.new("RGB", (W, H), (0, 0, 0))
                schematic(ImageDraw.Draw(ov), t, 1.0)
                img = Image.blend(img, ov, a)
            else:
                img = Image.new("RGB", (W, H), (0, 0, 0))
                schematic(ImageDraw.Draw(img), t, 1.0)
        yield fade(img, envelope(t, dur, 0.4, 0.5))


def illustration(shot, dur, ctx):
    """Used when the archival image is unavailable: an honest, labelled illustration (never a fake document)."""
    n = int(round(dur * FPS))
    which = shot.get("image")
    for f in range(n):
        t = f / FPS
        img = paper_bg(t, (24, 20, 16), seed=23)
        d = ImageDraw.Draw(img)
        if which == "frontpage":
            papers = [("Boston Daily Globe", "January 16, 1919"), ("Boston Post", "January 16, 1919")]
            for i, (name, date) in enumerate(papers):
                k = ease_out((t - 0.2 - i * 0.5) / 0.8)
                x = 480 + i * 520 - 80 * (1 - k)
                y = 200 + i * 40 + 300 * (1 - k)
                rot = (-6 + i * 5)
                pg = Image.new("RGBA", (520, 680), (226, 216, 192, 255))
                pd = ImageDraw.Draw(pg)
                pd.text((26, 24), name, font=F("title", 44), fill=(40, 34, 28))
                pd.text((26, 84), date, font=F("sans", 24), fill=(90, 80, 66))
                pd.line([(20, 124), (500, 124)], fill=(60, 50, 40), width=3)
                for r_ in range(16):  # deliberately illegible column texture: no invented headlines
                    for c_ in range(3):
                        pd.rectangle([26 + c_ * 160, 150 + r_ * 30, 26 + c_ * 160 + 140 - (r_ * 13 % 40), 160 + r_ * 30],
                                     fill=(150, 140, 122))
                pg = pg.rotate(rot, expand=True, resample=Image.BICUBIC)
                img.paste(pg, (int(x), int(y)), pg)
            d = ImageDraw.Draw(img)
            d.text((60, H - 70), "Illustration. The original front pages are preserved in newspaper archives.",
                   font=F("italic", 28), fill=DIM)
        else:  # the site today
            a = 1.0
            d.rectangle([0, 0, W, 360], fill=(28, 52, 62))
            d.rectangle([0, 360, W, H], fill=(52, 70, 50))
            d.rectangle([0, 760, W, 860], fill=(44, 42, 40))
            k = ease((t - 0.3) / 1.2)
            d.ellipse([560, 420, 1360, 720], outline=(200, 200, 190), width=4)    # ball field
            px, py = 960, 600 - 40 * (1 - k)
            d.ellipse([px - 18, py - 18, px + 18, py + 18], fill=AMBER)
            d.polygon([(px - 14, py + 8), (px + 14, py + 8), (px, py + 46)], fill=AMBER)
            d.text((px + 34, py - 24), "Molasses Flood plaque", font=F("semi", 34), fill=INK)
            d.text((80, 300), "Boston Harbor", font=F("semi", 30), fill=DIM)
            d.text((80, 780), "Commercial Street", font=F("semi", 30), fill=DIM)
            d.text((80, 420), "Langone Park", font=F("title", 54), fill=INK)
            d.text((60, H - 70), "Schematic of the site today · not to scale", font=F("italic", 28), fill=DIM)
        yield fade(img, envelope(t, dur, 0.4, 0.5))


def archival(shot, dur, ctx):
    path = ctx.get("archival", {}).get(shot.get("image"))
    if not path or not os.path.exists(path):
        yield from illustration(shot, dur, ctx)
        return
    src = Image.open(path).convert("RGB")
    s = max(W / src.width, H / src.height) * 1.15
    src = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
    n = int(round(dur * FPS))
    for f in range(n):  # slow push-in plus drift (Ken Burns), with a period paper tone
        t = f / FPS
        u = t / dur
        z = 1.0 + 0.08 * ease(u)
        cw, ch = W * src.width / (W * 1.15 * z) / (src.width / (W * 1.15)), 0
        w_, h_ = int(src.width / z), int(src.height / z)
        x0 = int((src.width - w_) * (0.4 + 0.2 * u))
        y0 = int((src.height - h_) * 0.5)
        fr = src.crop((x0, y0, x0 + w_, y0 + h_)).resize((W, H), Image.BICUBIC)
        yield fade(fr, envelope(t, dur, 0.4, 0.5))


GEN = {"title": title, "card": card, "memorial": memorial, "end": end, "timeline": timeline, "chart": chart,
       "map": map_zoom, "archival": archival}

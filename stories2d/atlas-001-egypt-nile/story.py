"""WHY 95% OF EGYPT LIVES NEXT TO ONE RIVER. Atlas of Why, map series.

Facts (CIA World Factbook, factbook.json mirror, fetched 2026-12-18):
- population 112,870,457 (2025 est.)
- "approximately 95% of the population lives within 20 km (12 mi) of the Nile River and its delta"
- area 1,001,450 sq km; agricultural land 4.1%, other 95.9% (2023 est.)
Other: Texas 695,662 km2 + California 423,970 km2 = 1.12M km2 (US Census) -> Egypt is "almost as big as
Texas and California combined". Cairo averages roughly 25 mm (~1 inch) of rain a year.
Maps: Natural Earth (public domain). Cities: Natural Earth populated places.
"""
import math
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
import numpy as np  # noqa: E402
import skia  # noqa: E402

from maps import C, Cam, Geo, PAL, W, H, draw_cities, draw_globe, draw_space, font, label, lerp_cam, pill  # noqa: E402

SLUG = "atlas-001-egypt-nile"
TITLE = "Why 95% of Egypt Lives Next to One River"
SEED = 201
SPEED = 1.05
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}  # Eric: smooth, trustworthy American narrator

LINES = [
    {"voice": "nar", "tag": "[curious]", "text": "Over 112 million people live in Egypt. And about 95% of them live within 20 kilometers of one river.", "pause": 0.2},
    {"voice": "nar", "text": "Egypt is huge. Almost as big as Texas and California combined.", "pause": 0.15},
    {"voice": "nar", "text": "But only about 4% of it is farmland. The rest is mostly desert.", "pause": 0.15},
    {"voice": "nar", "text": "And it barely rains. Cairo gets about one inch of rain a year.", "pause": 0.15},
    {"voice": "nar", "tag": "[warmly]", "text": "So almost all the water comes from one place: the Nile.", "pause": 0.15},
    {"voice": "nar", "text": "It flows north out of the heart of Africa, and wherever it goes, cities follow.", "pause": 0.15},
    {"voice": "nar", "tag": "[amazed]", "text": "At night, from space, Egypt looks like a glowing flower on a thin stem.", "pause": 0.15},
    {"voice": "nar", "text": "The stem is the river. The flower is its delta, where the capital, Cairo, sits.", "pause": 0.2},
    {"voice": "nar", "tag": "[playful]", "text": "Which country should we explain next?", "pause": 0.1},
]
TAIL = 0.8
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"112", "million", "95%", "one", "river", "huge", "4%", "desert", "rains", "inch", "nile", "north", "cities", "flower", "delta", "cairo", "next"}

G = Geo.get()
NILE = None


def nile_pts():
    """the main Nile river line, ordered south -> north (radians)"""
    global NILE
    if NILE is None:
        segs = [ln for name, ln in G.rivers if name == "Nile"]
        pts = np.concatenate(segs)
        NILE = pts[np.argsort(pts[:, 1])]
    return NILE


EGY_CITIES = None


def egy_cities():
    global EGY_CITIES
    if EGY_CITIES is None:
        EGY_CITIES = [c for c in G.cities_of("EGY", 100000)]
    return EGY_CITIES


C_SPACE = Cam(10, 15, 0.95)
C_AFR = Cam(25, 12, 1.6)
C_EGY = Cam(30.5, 26.5, 4.3, cy=H * 0.42)
C_NILE = Cam(31.5, 26.5, 6.2, cy=H * 0.42)
C_DELTA = Cam(31.0, 30.4, 15.0, cy=H * 0.42)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def big_number(c, s, y, size=190, color=PAL["hl2"], alpha=1.0, sub=None):
    f = font(size)
    w = f.measureText(s)
    p = skia.Paint(AntiAlias=True, Color=C(PAL["ink"], int(230 * alpha)), Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.14,
                   StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s, (W - w) / 2, y, f, p)
    c.drawString(s, (W - w) / 2, y, f, skia.Paint(AntiAlias=True, Color=C(color, int(255 * alpha))))
    if sub:
        fs = font(64, "Black")
        label(c, sub, W / 2, y + 95, fs, center=True)


def nile_path(cam, frac=1.0):
    pts, vis = cam.project(nile_pts())
    n = max(2, int(len(pts) * frac))
    p = skia.Path()
    p.moveTo(*pts[0])
    for x, y in pts[1:n]:
        p.lineTo(x, y)
    return p, pts[n - 1]


def egypt_path(cam):
    from maps import ring_path
    path = None
    for ring in G.countries["EGY"]["rings"]:
        path = ring_path(cam, ring, path)
    return path


def green_valley(c, cam, alpha=1.0, color="#5fbf6a", blur=0):
    """the farmed strip: a soft green band along the river + the delta fan, clipped to Egypt"""
    c.save()
    ep = egypt_path(cam)
    if ep is not None:
        c.clipPath(ep, doAntiAlias=True)
    _green(c, cam, alpha, color, blur)
    c.restore()


def _green(c, cam, alpha, color, blur):
    p, _ = nile_path(cam)
    w = max(10, 0.9 * cam.r / 40)
    mf = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur) if blur else None
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(color, int(210 * alpha)), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                             StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, MaskFilter=mf))
    tri = skia.Path()
    for i, (lo, la) in enumerate(((31.24, 30.05), (29.9, 31.15), (30.5, 31.45), (31.6, 31.55), (32.3, 31.25))):
        (x, y), _v = cam.point(lo, la)
        (tri.moveTo if i == 0 else tri.lineTo)(x, y)
    tri.close()
    c.drawPath(tri, skia.Paint(AntiAlias=True, Color=C(color, int(210 * alpha)), StrokeJoin=skia.Paint.kRound_Join, MaskFilter=mf))


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    # frame 1: Egypt already lit, the Nile glowing, city lights along it, "95%" slamming in
    u = ease(t / 1.6)
    cam = lerp_cam(C_AFR, C_EGY, u)
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": (PAL["hl"], 200)}, rivers=["Nile"], river_glow=1.0)
    draw_cities(c, cam, egy_cities(), t, appear=min(1.0, 0.3 + t / 2.0), scale=0.7)
    n = int(112 * ease(t / 1.2))
    big_number(c, f"{n}M", 400, 170, PAL["text"], sub="people in Egypt")


def s_hook2(c, t, T, ctx):
    # tighter: the river valley glowing, cities lit, the 95% card
    cam = lerp_cam(C_EGY, C_NILE, ease(t / T))
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": (PAL["hl"], 200)}, rivers=["Nile"], river_glow=1.0)
    green_valley(c, cam, 0.8)
    draw_cities(c, cam, egy_cities(), t, appear=1.0, scale=0.7)
    pct = int(95 * ease(t / 0.5))
    big_number(c, f"{pct}%", 420, 230, PAL["hl2"], sub="live by ONE river")


def s_huge(c, t, T, ctx):
    cam = lerp_cam(C_EGY, Cam(30.5, 26.5, 3.6, cy=H * 0.42), ease(t / T))
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": PAL["hl"]}, hl_pulse=False)
    a = ease(t / 0.4)
    big_number(c, "1,001,450 km\u00b2", 400, 120, PAL["text"], alpha=a)
    if t > 1.3:
        pill(c, "\u2248 Texas + California", W / 2, 1300, font(64, "Bold"), bg="#2b6cb0", alpha=ease((t - 1.3) / 0.3))


def s_desert(c, t, T, ctx):
    cam = C_EGY
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": ("#e3b26a", 255)}, hl_pulse=False)
    green_valley(c, cam, alpha=ease((t - 0.3) / 0.6))
    # bar: 4% farmland vs 96% other
    x0, x1, y = 140, 940, 1260
    c.drawRoundRect(skia.Rect(x0, y, x1, y + 70), 35, 35, skia.Paint(AntiAlias=True, Color=C("#e3b26a")))
    fw = (x1 - x0) * 0.041 * ease((t - 0.5) / 0.6)
    c.drawRoundRect(skia.Rect(x0, y, x0 + max(70, fw), y + 70), 35, 35, skia.Paint(AntiAlias=True, Color=C("#5fbf6a")))
    label(c, "4% farmland", x0, y - 24, font(56, "Black"), color="#7bd88f")
    label(c, "96% desert & barren", x1 - font(44, "Bold").measureText("96% desert & barren"), y + 140, font(44, "Bold"), color="#ffd9a0")


def s_rain(c, t, T, ctx):
    draw_space(c, t)
    draw_globe(c, Cam(31.2, 30.0, 9.0, cy=H * 0.5), t, highlight={"EGY": ("#e3b26a", 255)}, hl_pulse=False, graticule=False)
    # sun + a cloud that only manages a few drops
    sx, sy = 760, 520
    for k in range(12):
        a = math.radians(k * 30 + t * 20)
        c.drawLine(sx + math.cos(a) * 120, sy + math.sin(a) * 120, sx + math.cos(a) * 170, sy + math.sin(a) * 170,
                   skia.Paint(AntiAlias=True, Color=C("#ffd166"), StrokeWidth=14, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(sx, sy, 100, skia.Paint(AntiAlias=True, Color=C("#ffd166")))
    cl = skia.Path()
    for cx_, cy_, r in ((330, 600, 90), (430, 560, 120), (540, 600, 90)):
        cl.addCircle(cx_, cy_, r)
    c.drawPath(cl, skia.Paint(AntiAlias=True, Color=C("#ffffff", 235)))
    for k in range(3):
        y = 700 + ((t * 300 + k * 120) % 360)
        c.drawOval(skia.Rect(370 + k * 70, y, 390 + k * 70, y + 34), skia.Paint(AntiAlias=True, Color=C(PAL["river"])))
    big_number(c, "~25 mm", 1200, 170, PAL["text"], sub="of rain a year in Cairo (~1 inch)")


def s_nile(c, t, T, ctx):
    cam = lerp_cam(C_EGY, C_NILE, ease(t / T))
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": ("#e3b26a", 255)}, hl_pulse=False)
    p, tip = nile_path(cam, frac=0.35 + 0.65 * ease(t / (T * 0.9)))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(PAL["river"], 170), Style=skia.Paint.kStroke_Style, StrokeWidth=26,
                             StrokeCap=skia.Paint.kRound_Cap, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(PAL["river"]), Style=skia.Paint.kStroke_Style, StrokeWidth=9,
                             StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    c.drawCircle(tip[0], tip[1], 16, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
    pill(c, "THE NILE", W / 2, 400, font(84, "Black"), bg="#1f6fb2")


def s_cities(c, t, T, ctx):
    cam = C_NILE
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": ("#e3b26a", 255)}, hl_pulse=False, rivers=["Nile"], river_glow=0.8)
    green_valley(c, cam, 0.7)
    draw_cities(c, cam, egy_cities(), t, appear=ease(t / (T * 0.8)), scale=0.75, labels=6, label_font=font(44, "Black"))
    # northward flow arrow
    ax, ay = 900, 1150 - 120 * ((t * 0.8) % 1)
    c.drawLine(ax, ay + 140, ax, ay, skia.Paint(AntiAlias=True, Color=C("#ffffff", 220), StrokeWidth=12, StrokeCap=skia.Paint.kRound_Cap))
    tri = skia.Path(); tri.moveTo(ax, ay - 40); tri.lineTo(ax - 34, ay + 10); tri.lineTo(ax + 34, ay + 10); tri.close()
    c.drawPath(tri, skia.Paint(AntiAlias=True, Color=C("#ffffff", 220)))
    label(c, "N", ax, ay - 60, font(48, "Black"), center=True)


def s_night(c, t, T, ctx):
    # night: the whole region goes dark; only the valley and the delta glow, a flower on a thin stem
    cam = lerp_cam(C_NILE, Cam(31.0, 27.5, 5.4, cy=H * 0.44), ease(t / T))
    draw_space(c, t)
    draw_globe(c, cam, t, graticule=False, hl_pulse=False)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#03040a", 215)))
    green_valley(c, cam, 1.0, color="#ffc861", blur=14)
    green_valley(c, cam, 0.9, color="#ffe9b0")
    draw_cities(c, cam, egy_cities(), t, appear=1.0, scale=0.5, color="#fff1c8")
    (fx, fy), _ = cam.point(30.9, 31.0)
    (sx, sy), _ = cam.point(32.6, 25.6)
    a = ease((t - 0.5) / 0.4)
    label(c, "flower", fx + 190, fy - 40, font(64, "Black"), color=C_HEX if False else "#ffe3a0", center=True) if a > 0 else None
    label(c, "stem", sx + 150, sy, font(64, "Black"), color="#ffe3a0", center=True) if a > 0 else None


def s_delta(c, t, T, ctx):
    cam = lerp_cam(Cam(31.0, 27.5, 5.4, cy=H * 0.44), C_DELTA, ease(t / (T * 0.8)))
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": ("#e3b26a", 255)}, hl_pulse=False, rivers=["Nile"], river_glow=0.6)
    green_valley(c, cam, 0.8)
    (x, y), _ = cam.point(31.24, 30.05)
    r = 22 + 6 * math.sin(t * 6)
    c.drawCircle(x, y, r * 2.5, skia.Paint(AntiAlias=True, Color=C(PAL["hl2"], 80), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(PAL["hl2"])))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    if t > 0.8:
        pill(c, "CAIRO", x, y - 60, font(72, "Black"), bg=PAL["hl"], alpha=ease((t - 0.8) / 0.3))
    if t > 1.6:
        label(c, "DELTA", W / 2, 480, font(96, "Black"), color="#7bd88f", center=True)


def s_end(c, t, T, ctx):
    # pull back to the opening frame so the Short loops
    cam = lerp_cam(C_DELTA, C_AFR, ease(t / T))
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"EGY": (PAL["hl"], 200)}, rivers=["Nile"], river_glow=1.0)
    big_number(c, "NEXT?", 420, 200, PAL["hl2"], sub="comment a country \U0001F447" if False else "comment a country")


SHOTS = [
    {"line": 0, "draw": s_hook, "grain": 4, "vignette": 0.25},
    {"line": 0, "at": 0.42, "draw": s_hook2, "grain": 4, "vignette": 0.25},
    {"line": 1, "draw": s_huge, "grain": 4, "vignette": 0.25},
    {"line": 2, "draw": s_desert, "grain": 4, "vignette": 0.25},
    {"line": 3, "draw": s_rain, "grain": 4, "vignette": 0.25},
    {"line": 4, "draw": s_nile, "grain": 4, "vignette": 0.25},
    {"line": 5, "draw": s_cities, "grain": 4, "vignette": 0.25},
    {"line": 6, "draw": s_night, "grain": 4, "vignette": 0.3},
    {"line": 7, "draw": s_delta, "grain": 4, "vignette": 0.25},
    {"line": 8, "draw": s_end, "grain": 4, "vignette": 0.25},
]

SFX = [
    (0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
    (0, 2.4, "el:bold impact hit with a bright synth sparkle|1", 0.6),
    (3, 0.1, "el:hot desert wind, light|3", 0.4),
    (4, 0.2, "el:flowing river water, gentle|3", 0.5),
    (5, 0.3, "el:soft pop sounds, like bubbles, in quick succession|2", 0.5),
    (6, 0.0, "el:soft magical shimmer swell|2", 0.5),
    (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6),
]
AMBIENCE = []
MUSIC = [(0, "mystery"), (4, "calm"), (6, "reveal")]
STINGERS = []

"""WHY MOST CANADIANS LIVE NEAR THE US BORDER. Atlas of Why, map series.

Facts (CIA World Factbook via factbook.json, fetched 2026-12-18):
- population 39,187,155 (2025 est.); area 9,984,670 sq km (2nd largest country after Russia)
- "vast majority of the population lives in a discontinuous band within approximately 300 km (186 mi)
  of the southern border with the United States"
- major urban areas: Toronto 6.372M, Montreal 4.308M, Vancouver 2.657M, Calgary, Edmonton, Ottawa 1.437M
Statistics Canada: the three territories (south boundary = 60th parallel) cover ~39% of Canada's area
with ~0.3% of its population.
"""
import math
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
import numpy as np  # noqa: E402
import skia  # noqa: E402

from kit import big_number, ease  # noqa: E402
from maps import C, Cam, Geo, PAL, W, H, draw_cities, draw_globe, draw_space, font, label, lerp_cam, pill, ring_path  # noqa: E402

SLUG = "atlas-003-canada-border"
TITLE = "Why Most Canadians Live Near the US Border"
SEED = 203
SPEED = 1.05
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}

LINES = [
    {"voice": "nar", "tag": "[intrigued]", "text": "Canada is the second biggest country on Earth. But most Canadians live in a thin strip along the US border.", "pause": 0.2},
    {"voice": "nar", "text": "About 39 million people, in a country of almost 10 million square kilometers.", "pause": 0.15},
    {"voice": "nar", "text": "Draw a line about 300 kilometers north of the border, and the vast majority of Canadians live below it.", "pause": 0.15},
    {"voice": "nar", "text": "Toronto, Montreal, Vancouver, Ottawa. They all hug the south.", "pause": 0.15},
    {"voice": "nar", "tag": "[serious]", "text": "Go north, and life gets hard. Long, freezing winters, rocky ground, and frozen soil called permafrost.", "pause": 0.15},
    {"voice": "nar", "text": "The three northern territories cover almost 40% of Canada. But less than 1% of Canadians live there.", "pause": 0.15},
    {"voice": "nar", "text": "The south has the farmland, the milder weather, and the US right next door.", "pause": 0.15},
    {"voice": "nar", "tag": "[playful]", "text": "Did you know Canada was this empty?", "pause": 0.1},
]
TAIL = 0.8
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"second", "thin", "border", "39", "million", "300", "below", "south", "permafrost", "40%", "1%", "us", "empty"}

G = Geo.get()
C_NA = Cam(-98, 45, 1.25)
C_CAN = Cam(-96, 58, 2.7, cy=H * 0.44)
C_SOUTH = Cam(-97, 50, 3.4, cy=H * 0.44)
C_NORTH = Cam(-105, 64, 3.2, cy=H * 0.44)


def can_path(cam):
    p = None
    for ring in G.countries["CAN"]["rings"]:
        p = ring_path(cam, ring, p)
    return p


def band_poly(cam, lat_top_fn, lat_bottom=30.0):
    """a polygon between lat_bottom and lat_top_fn(lon), across Canada's longitudes"""
    top = [(lo, lat_top_fn(lo)) for lo in np.linspace(-150, -40, 80)]
    right = [(-40, la) for la in np.linspace(lat_top_fn(-40), lat_bottom, 20)]
    bottom = [(lo, lat_bottom) for lo in np.linspace(-40, -150, 40)]
    left = [(-150, la) for la in np.linspace(lat_bottom, lat_top_fn(-150), 20)]
    pts = top + right + bottom + left
    p = skia.Path()
    for i, (lo, la) in enumerate(pts):
        (x, y), _ = cam.point(lo, la)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close()
    return p


def band_top(lo):
    # ~300 km (~2.7 deg) north of the border: 49N in the west, lower Great Lakes / St Lawrence border in the east
    border = 49.0 if lo < -95 else (49.0 - (lo + 95) * 0.13 if lo < -80 else 45.0 + (lo + 80) * 0.05)
    return border + 2.7


def fill_clipped(c, cam, poly, color, alpha):
    cp = can_path(cam)
    if cp is None:
        return
    c.save(); c.clipPath(cp, doAntiAlias=True)
    c.drawPath(poly, skia.Paint(AntiAlias=True, Color=C(color, alpha)))
    c.restore()


def base(c, cam, t, can="#e9dcc0"):
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"CAN": (can, 255)}, hl_pulse=False, colors={"USA": "#cfc2a6"})


def can_cities(minp=900000):
    return G.cities_of("CAN", minp)


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    cam = lerp_cam(C_NA, C_CAN, ease(t / 1.4))
    base(c, cam, t, can="#ff8a3d")
    fill_clipped(c, cam, band_poly(cam, band_top), PAL["hl2"], int(230 * ease((t - 1.2) / 0.6)))
    draw_cities(c, cam, can_cities(), t, appear=ease((t - 1.6) / 0.6), scale=0.8)
    big_number(c, "#2", 400, 230, PAL["hl2"], sub="biggest country on Earth")


def s_numbers(c, t, T, ctx):
    base(c, C_CAN, t, can="#ff8a3d")
    big_number(c, "39M people", 380, 130, PAL["text"], alpha=ease(t / 0.3))
    if t > 1.0:
        big_number(c, "~10M km\u00b2", 620, 130, PAL["hl2"], alpha=ease((t - 1.0) / 0.3))


def s_band(c, t, T, ctx):
    cam = C_CAN
    base(c, cam, t)
    u = ease(t / 1.2)
    fill_clipped(c, cam, band_poly(cam, lambda lo: band_top(lo) * u + 30 * (1 - u)), PAL["hl2"], 235)
    # the ~300 km line
    p = skia.Path()
    for i, lo in enumerate(np.linspace(-140, -53, 60)):
        (x, y), _ = cam.point(lo, band_top(lo) * u + 30 * (1 - u))
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=6,
                             PathEffect=skia.DashPathEffect.Make([24, 16], t * 40)))
    if t > 1.0:
        pill(c, "\u2248 300 km", W / 2, 420, font(80, "Black"), bg=PAL["hl"], alpha=ease((t - 1.0) / 0.3))


def s_cities(c, t, T, ctx):
    cam = lerp_cam(C_CAN, C_SOUTH, ease(t / T))
    base(c, cam, t)
    fill_clipped(c, cam, band_poly(cam, band_top), PAL["hl2"], 120)
    draw_cities(c, cam, can_cities(1000000), t, appear=ease(t / (T * 0.8)), scale=0.9, labels=6, label_font=font(52, "Black"))


def s_north(c, t, T, ctx):
    cam = lerp_cam(C_SOUTH, C_NORTH, ease(t / (T * 0.7)))
    base(c, cam, t, can="#e6eef8")
    import random
    rr = random.Random(5)
    for k in range(120):
        x = rr.uniform(0, W)
        y = (rr.uniform(0, H) + t * rr.uniform(80, 200)) % H
        c.drawCircle(x, y, rr.uniform(2, 5), skia.Paint(AntiAlias=True, Color=C("#ffffff", 200)))
    pill(c, "PERMAFROST", W / 2, 420, font(84, "Black"), bg="#4a78b8", alpha=ease((t - 0.8) / 0.3))


def s_territories(c, t, T, ctx):
    cam = C_CAN
    base(c, cam, t)
    u = ease(t / 0.8)
    fill_clipped(c, cam, band_poly(cam, lambda lo: 84.0, lat_bottom=60.0), "#7fb2e6", int(235 * u))
    (x, y), _ = cam.point(-120, 60)
    (x2, y2), _ = cam.point(-95, 60)
    label(c, "60\u00b0N", x - 60, y - 14, font(46, "Black"))
    if t > 1.0:
        big_number(c, "~40%", 380, 160, "#9fd0ff", sub="of the land", alpha=ease((t - 1.0) / 0.3))
    if t > T * 0.55:
        big_number(c, "<1%", 1350, 200, PAL["hl2"], sub="of the people", alpha=ease((t - T * 0.55) / 0.3))


def s_south(c, t, T, ctx):
    cam = C_SOUTH
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"CAN": ("#e9dcc0", 255), "USA": ("#4fb3ff", 110)}, hl_pulse=False)
    fill_clipped(c, cam, band_poly(cam, band_top), "#5fbf6a", 200)
    items = [("\U0001F33E farmland", 0.2), ("\u2600\ufe0f milder weather", 0.9), ("\U0001F1FA\U0001F1F8 next door", 1.6)]
    for i, (s_, at) in enumerate(items):
        if t > at:
            pill(c, s_.split(" ", 1)[1], W / 2, 380 + i * 120, font(64, "Black"), bg=["#3a8a46", "#d98a1a", "#2b6cb0"][i],
                 alpha=ease((t - at) / 0.3))


def s_end(c, t, T, ctx):
    cam = lerp_cam(C_SOUTH, C_NA, ease(t / T))
    base(c, cam, t, can="#ff8a3d")
    fill_clipped(c, cam, band_poly(cam, band_top), PAL["hl2"], 230)
    big_number(c, "THIS EMPTY?", 420, 150, PAL["hl2"], sub="did you know?")


SHOTS = [{"line": i, "draw": f, "grain": 4, "vignette": 0.25} for i, f in
         enumerate([s_hook, s_numbers, s_band, s_cities, s_north, s_territories, s_south, s_end])]
SHOTS.insert(1, {"line": 0, "at": 0.55, "draw": s_band, "grain": 4, "vignette": 0.25})

SFX = [
    (0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
    (2, 0.2, "el:marker pen drawing a line on paper, quick|1.5", 0.5),
    (3, 0.2, "el:soft pop sounds in quick succession|2", 0.5),
    (4, 0.0, "el:arctic wind howling over ice|3", 0.5),
    (7, 0.0, "el:whoosh pulling back into space|1.5", 0.6),
]
AMBIENCE = []
MUSIC = [(0, "mystery"), (4, "sad"), (6, "reveal")]
STINGERS = []

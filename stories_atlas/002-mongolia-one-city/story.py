"""HALF OF MONGOLIA LIVES IN ONE CITY. Atlas of Why, map series.

Facts (CIA World Factbook via factbook.json, fetched 2026-12-18):
- population 3,281,676 (2024 est.); Ulaanbaatar 1.673 million (2023) -> ~51%
- area 1,564,116 sq km (Texas 695,662 sq km -> ~2.25x)
- "population sparsely distributed throughout the country"
Widely documented: Mongolia is the most sparsely populated sovereign country (~2 people/km2);
Ulaanbaatar is often described as the coldest national capital; dzud winters have pushed many
herders to move to the city; many families live in gers (felt yurts).
"""
import math
import os
import random
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
import skia  # noqa: E402

from kit import big_number, ease, ger, pie, thermometer  # noqa: E402
from maps import C, Cam, Geo, PAL, W, H, draw_cities, draw_globe, draw_space, font, label, lerp_cam, pill  # noqa: E402

SLUG = "atlas-002-mongolia-one-city"
TITLE = "Half of Mongolia Lives in ONE City"
SEED = 202
SPEED = 1.04
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}

LINES = [
    {"voice": "nar", "tag": "[intrigued]", "text": "Half of everyone in Mongolia lives in just one city.", "pause": 0.2},
    {"voice": "nar", "text": "Mongolia is more than twice the size of Texas. But only about 3.3 million people live here.", "pause": 0.15},
    {"voice": "nar", "text": "That makes it the most sparsely populated country on Earth.", "pause": 0.15},
    {"voice": "nar", "text": "Out on the steppe, many families still live in gers: round felt tents they can pack up and move.", "pause": 0.15},
    {"voice": "nar", "tag": "[serious]", "text": "But brutal winters called dzud have killed millions of animals, and wiped out entire herds.", "pause": 0.15},
    {"voice": "nar", "text": "So families packed up their gers... and moved to the capital, Ulaanbaatar.", "pause": 0.15},
    {"voice": "nar", "text": "Today, around 1.7 million people live there. About half the country.", "pause": 0.15},
    {"voice": "nar", "tag": "[wry]", "text": "In what's often called the coldest capital city in the world.", "pause": 0.15},
    {"voice": "nar", "tag": "[playful]", "text": "Would you survive a winter there?", "pause": 0.1},
]
TAIL = 0.8
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"half", "one", "city", "twice", "3.3", "million", "sparsely", "gers", "dzud", "herds", "ulaanbaatar", "1.7", "coldest", "winter"}

G = Geo.get()
UB = (106.92, 47.92)
C_ASIA = Cam(100, 40, 1.4)
C_MNG = Cam(103.5, 46.5, 5.4, cy=H * 0.42)
C_UB = Cam(106.9, 47.9, 16.0, cy=H * 0.42)
rng = random.Random(7)
GERS = [(rng.uniform(90, 118), rng.uniform(42.5, 50.5)) for _ in range(40)]


def mng_cities():
    return G.cities_of("MNG", 0)


def mongolia(c, cam, t, hl=("#ff8a3d", 255), pulse=False):
    draw_space(c, t)
    draw_globe(c, cam, t, highlight={"MNG": hl}, hl_pulse=pulse)


def ub_marker(c, cam, t, big=1.0):
    (x, y), _ = cam.point(*UB)
    r = (18 + 6 * math.sin(t * 6)) * big
    c.drawCircle(x, y, r * 2.6, skia.Paint(AntiAlias=True, Color=C(PAL["hl2"], 90), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(PAL["hl2"])))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    return x, y


def people_split(c, t, frac_city, y0=1080):
    """two boxes of little people: the city vs the rest"""
    n = 40
    k = int(n * frac_city)
    for i in range(n):
        row, col = divmod(i, 10)
        x = 140 + col * 82
        y = y0 + row * 92
        appear = ease((t - i * 0.02) / 0.3)
        if appear <= 0:
            continue
        colr = PAL["hl2"] if i < k else "#9fb4d8"
        c.drawCircle(x, y - 34, 16 * appear, skia.Paint(AntiAlias=True, Color=C(colr)))
        c.drawRoundRect(skia.Rect(x - 18 * appear, y - 14, x + 18 * appear, y + 34), 14, 14, skia.Paint(AntiAlias=True, Color=C(colr)))


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    cam = lerp_cam(C_ASIA, C_MNG, ease(t / 1.3))
    mongolia(c, cam, t, pulse=True)
    ub_marker(c, cam, t, big=1.2)
    a = ease((t - 0.6) / 0.4)
    big_number(c, "50%", 420, 240, PAL["hl2"], alpha=a, sub="live in ONE city")


def s_size(c, t, T, ctx):
    mongolia(c, C_MNG, t)
    big_number(c, "3.3M people", 400, 120, PAL["text"], alpha=ease(t / 0.3))
    if t > 0.9:
        pill(c, "2\u00d7 Texas", W / 2, 1300, font(80, "Black"), bg="#2b6cb0", alpha=ease((t - 0.9) / 0.3))


def s_sparse(c, t, T, ctx):
    mongolia(c, C_MNG, t)
    # sparse dots: ~2 people per km2
    rr = random.Random(3)
    for i in range(int(60 * ease(t / 1.0))):
        lo, la = rr.uniform(88, 119), rr.uniform(42, 51.5)
        (x, y), _ = C_MNG.point(lo, la)
        c.drawCircle(x, y, 5, skia.Paint(AntiAlias=True, Color=C("#ffffff", 220)))
    big_number(c, "~2", 400, 230, PAL["hl2"], sub="people per km\u00b2")


def s_gers(c, t, T, ctx):
    cam = lerp_cam(C_MNG, Cam(103.5, 46.5, 7.0, cy=H * 0.42), ease(t / T))
    mongolia(c, cam, t, hl=("#c9b46a", 255))
    for i, (lo, la) in enumerate(GERS):
        (x, y), v = cam.point(lo, la)
        u = ease((t - i * 0.04) / 0.3)
        if v and u > 0:
            ger(c, x, y, 0.55 * u)
    pill(c, "GER", W / 2, 420, font(80, "Black"), bg=PAL["hl"])


def s_dzud(c, t, T, ctx):
    cam = Cam(103.5, 46.5, 7.0, cy=H * 0.42)
    mongolia(c, cam, t, hl=("#d8e6f4", 255))
    # snow falling, gers fading
    for i, (lo, la) in enumerate(GERS):
        (x, y), v = cam.point(lo, la)
        if v:
            ger(c, x, y, 0.55, alpha=int(255 * (1 - 0.7 * ease(t / T))))
    rr = random.Random(11)
    for k in range(140):
        x = rr.uniform(0, W)
        y = (rr.uniform(0, H) + t * rr.uniform(80, 220)) % H
        c.drawCircle(x, y, rr.uniform(2, 5), skia.Paint(AntiAlias=True, Color=C("#ffffff", 210)))
    pill(c, "DZUD", W / 2, 420, font(90, "Black"), bg="#4a78b8")
    thermometer(c, 880, 1350, 0.08, 0.8, "-40\u00b0")


def s_move(c, t, T, ctx):
    cam = C_MNG
    mongolia(c, cam, t)
    ux, uy = ub_marker(c, cam, t)
    for i, (lo, la) in enumerate(GERS[:24]):
        (x0, y0), v = cam.point(lo, la)
        u = ease((t - i * 0.05) / 1.2)
        x, y = x0 + (ux - x0) * u, y0 + (uy - y0) * u
        if v:
            ger(c, x, y, 0.5 * (1 - 0.5 * u))
    label(c, "Ulaanbaatar", ux + 40, uy - 40, font(56, "Black"))


def s_city(c, t, T, ctx):
    cam = lerp_cam(C_MNG, C_UB, ease(t / (T * 0.7)))
    mongolia(c, cam, t)
    ub_marker(c, cam, t, big=1.6)
    people_split(c, t, 0.51)
    big_number(c, "1.7M", 420, 220, PAL["hl2"], sub="of 3.3M people")


def s_cold(c, t, T, ctx):
    cam = C_UB
    mongolia(c, cam, t, hl=("#d8e6f4", 255))
    ub_marker(c, cam, t, big=1.4)
    thermometer(c, 540, 1350, 0.08 * ease(t / 0.8) + (1 - ease(t / 0.8)) * 0.6, 1.1, "")
    pill(c, "COLDEST CAPITAL", W / 2, 420, font(74, "Black"), bg="#2b6cb0", alpha=ease(t / 0.3))


def s_end(c, t, T, ctx):
    cam = lerp_cam(C_UB, C_ASIA, ease(t / T))
    mongolia(c, cam, t, pulse=True)
    ub_marker(c, cam, t, big=1.2)
    big_number(c, "WOULD YOU?", 420, 150, PAL["hl2"], sub="survive a winter there")


SHOTS = [{"line": i, "draw": f, "grain": 4, "vignette": 0.25} for i, f in
         enumerate([s_hook, s_size, s_sparse, s_gers, s_dzud, s_move, s_city, s_cold, s_end])]

SFX = [
    (0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
    (0, 0.6, "el:bold impact hit with a bright synth sparkle|1", 0.6),
    (3, 0.0, "el:wind over an open grassland steppe, horses far away|3", 0.4),
    (4, 0.0, "el:howling blizzard wind|3", 0.5),
    (6, 0.2, "el:soft pop sounds in quick succession|2", 0.5),
    (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6),
]
AMBIENCE = []
MUSIC = [(0, "mystery"), (4, "sad"), (6, "reveal")]
STINGERS = []

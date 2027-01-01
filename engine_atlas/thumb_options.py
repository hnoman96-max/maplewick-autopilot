"""Extra 1280x720 thumbnail options (B and C) for long videos, for YouTube Studio's "Dynamic thumbnails" (2 or 3 clearly different images).

usage: python3 engine_atlas/thumb_options.py [L005 ...]      -> thumbs/<slug>_B.jpg, _C.jpg  (A = the uploaded one, copied as _A.jpg)
The owner adds them by hand: Studio on a computer > Content > the video > Thumbnail > Experiments > Dynamic thumbnails (no API for it).
Canvas is 1920x1080 here; keep the bottom right corner free (YouTube puts the video length there).
"""
import glob
import math
import os
import sys

os.environ["ATLAS_LANDSCAPE"] = "1"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "engine2d"), os.path.join(ROOT, "engine_atlas")]
import skia  # noqa: E402
from PIL import Image  # noqa: E402

from chars import _bubble, _face, _flagimg, body, draw_chars  # noqa: E402
from flat import FlatCam, draw_flat  # noqa: E402
from maps import C, H, W, font  # noqa: E402

Y, WH, R, G = "#ffd166", "#ffffff", "#ff4d5e", "#7bd88f"
INK = "#05070d"
AFRICA = ("DZA AGO BEN BWA BFA BDI CPV CMR CAF TCD COM COG COD CIV DJI EGY GNQ ERI SWZ ETH GAB GMB GHA GIN GNB KEN LSO LBR LBY MDG MWI MLI "
          "MRT MUS MAR MOZ NAM NER NGA RWA STP SEN SYC SLE SOM SOL ZAF SDS SDN TZA TGO TUN UGA ZMB ZWE SAH").split()


def text(c, s, x, y, size, col=WH, center=False, maxw=None):
    f = font(size, "Black")
    if maxw and f.measureText(s) > maxw:
        f = font(size * maxw / f.measureText(s), "Black")
    if center:
        x -= f.measureText(s) / 2
    c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=C(INK), Style=skia.Paint.kStroke_Style, StrokeWidth=f.getSize() * 0.2, StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=C(col)))


def sat(c, lon, lat, k, dim=70, hl=None, **kw):
    cam = FlatCam(lon, lat, k)
    draw_flat(c, cam, 9.0, highlight=hl or {}, sat={"dim": dim, **kw})
    return cam


def chars(c, z, *qs, t=0.85):
    """characters in canvas pixels, drawn z times bigger so that bubbles and lines are thick enough for a small thumbnail"""
    c.save()
    c.scale(z, z)
    draw_chars(c, [{**q, "x": q["x"] / z, "y": q["y"] / z, "size": q["size"] / z, "say_at": -1.0 if q.get("shut") else 0.3, "at": -1,
                    **({"bub": (q["bub"][0] / z, q["bub"][1] / z)} if "bub" in q else {})} for q in qs], t)
    c.restore()


def stroke(col, w):
    return skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def fill(col, a=255):
    return skia.Paint(AntiAlias=True, Color=C(col, a))


def arrow(c, x0, y0, x1, y1, col=R, w=26):
    a = math.atan2(y1 - y0, x1 - x0)
    p = skia.Path()
    p.moveTo(x0, y0)
    p.lineTo(x1, y1)
    for d in (2.5, -2.5):
        p.moveTo(x1, y1)
        p.lineTo(x1 + 75 * math.cos(a + d), y1 + 75 * math.sin(a + d))
    c.drawPath(p, stroke(INK, w + 18))
    c.drawPath(p, stroke(col, w))


def l001b(c):
    sat(c, 95, 26, 1500, 95)
    chars(c, 1.7, dict(iso="IND", x=520, y=640, size=760, mood="happy", shut=1), dict(iso="CHN", x=1330, y=640, size=950, mood="smug", shut=1))
    text(c, "1 IN 3 PEOPLE", 960, 190, 190, Y, True)


def l001c(c):
    cam = sat(c, 88, 20, 900, 0, night=(-6, -6, 0, 1, 1.0))
    (x, y), _ = cam.point(100, 22)
    c.drawCircle(x, y, 470, fill(Y, 40))
    c.drawCircle(x, y, 470, stroke(INK, 34))
    c.drawCircle(x, y, 470, stroke(R, 20))
    text(c, "HALF OF", 60, 420, 190)
    text(c, "HUMANITY", 60, 610, 190, Y, maxw=900)


def l002b(c):
    sat(c, 32, 22, 2600, 80)
    chars(c, 1.75, dict(iso="EGY", x=470, y=660, size=640, mood="angry", say="NOT MINE!", bub=(0, -440)), dict(iso="SDN", x=1430, y=660, size=690, mood="smug", say="NOPE.", bub=(0, -450)))
    p = skia.Path()
    p.addPoly([skia.Point(830, 560), skia.Point(1090, 560), skia.Point(1040, 670), skia.Point(950, 700), skia.Point(880, 660)], True)
    c.drawPath(p, stroke(INK, 30))
    c.drawPath(p, fill(Y))
    _face(c, 958, 605, 27, "sad", 0.9, 1, False)
    text(c, "FREE LAND?", 960, 1000, 180, Y, True)


def l002c(c):
    for iso, x in (("BEL", 0), ("NLD", 960)):
        im = _flagimg(iso)
        c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(x, 0, x + 960, 1080), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
    c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", 90))
    roof = skia.Path()
    roof.addPoly([skia.Point(560, 560), skia.Point(960, 270), skia.Point(1360, 560)], True)
    wall = skia.Rect(640, 550, 1280, 1010)
    for pth in (roof,):
        c.drawPath(pth, stroke(INK, 40))
    c.drawRect(wall, stroke(INK, 40))
    c.drawRect(wall, fill("#fff3dc"))
    c.drawPath(roof, fill("#c8503c"))
    for x in (690, 1090):
        c.drawRect(skia.Rect(x, 640, x + 140, 780), fill("#8fd3ff"))
        c.drawRect(skia.Rect(x, 640, x + 140, 780), stroke(INK, 14))
    c.drawRect(skia.Rect(890, 740, 1030, 1010), fill("#7a4a2a"))
    c.drawRect(skia.Rect(890, 740, 1030, 1010), stroke(INK, 14))
    for k in range(9):
        c.drawLine(960, 250 + k * 92, 960, 300 + k * 92, stroke(WH, 20))
    text(c, "1 HOUSE", 480, 190, 185, WH, True)
    text(c, "2 COUNTRIES", 1420, 190, 185, Y, True, maxw=900)


def clock(c, x, y, r, h, m):
    c.drawCircle(x, y, r + 16, fill(INK))
    c.drawCircle(x, y, r, fill(WH))
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(x + r * 0.8 * math.sin(a), y - r * 0.8 * math.cos(a), x + r * 0.92 * math.sin(a), y - r * 0.92 * math.cos(a), stroke(INK, r * 0.05))
    for a, q, w in (((h + m / 60) * math.pi / 6, 0.5, 0.09), (m * math.pi / 30, 0.75, 0.06)):
        c.drawLine(x, y, x + r * q * math.sin(a), y - r * q * math.cos(a), stroke(R if q > 0.6 else INK, r * w))


def l003b(c):
    sat(c, 100, 35, 1300, 90)
    chars(c, 1.8, dict(iso="CHN", x=1290, y=640, size=980, mood="angry", say="ONE IS ENOUGH!", bub=(60, -460)))
    clock(c, 330, 640, 240, 10, 10)
    text(c, "5 ZONES", 60, 200, 175)
    text(c, "1 CLOCK?!", 60, 1020, 165, Y)


def l003c(c):
    sat(c, -172, -14, 2600, 40)
    c.save()
    c.translate(1290, 560)
    c.rotate(5)
    r = skia.RRect.MakeRectXY(skia.Rect(-360, -400, 360, 400), 40, 40)
    c.drawRRect(r, stroke(INK, 40))
    c.drawRRect(r, fill(WH))
    c.save()
    c.clipRRect(r, True)
    c.drawRect(skia.Rect(-360, -400, 360, -200), fill(R))
    c.restore()
    f = font(130, "Black")
    c.drawString("DEC", -f.measureText("DEC") / 2, -252, f, fill(WH))
    f = font(430, "Black")
    c.drawString("30", -f.measureText("30") / 2, 230, f, fill(INK))
    for a in (1, -1):
        c.drawLine(-290 * a, -130, 290 * a, 330, stroke(R, 46))
    c.restore()
    text(c, "THIS DAY", 60, 480, 180)
    text(c, "NEVER", 60, 670, 190, Y)
    text(c, "HAPPENED", 60, 860, 180, Y, maxw=790)


def l004b(c):
    sat(c, -40, 60, 700, 80)
    chars(c, 1.8, dict(iso="GRL", x=1370, y=560, size=930, mood="shock", say="WHO, ME?", bub=(-560, -330)))
    text(c, "NOT THIS", 60, 720, 200)
    text(c, "BIG!", 60, 940, 230, Y)


def l004c(c):
    k = 860
    sat(c, 5, 3, k, 40, hl={i: ("#7bd88f", 95) for i in AFRICA})
    size = body("USA")["span"] * k / math.cos(math.radians(20))   # true size at 20 N, where it is drawn
    chars(c, 1.3, dict(iso="USA", x=960, y=400, size=size, mood="shock", shut=1, limbs=False, hop=0))
    text(c, "AFRICA =", 50, 700, 160)
    text(c, "3x THE USA", 50, 890, 160, Y)


def l005b(c):
    cam = sat(c, -112, -40, 1000, 30)
    (x, y), _ = cam.point(-123.4, -48.9)
    c.save()
    c.translate(1300, 300)
    c.rotate(-14)
    for k in (-1, 1):
        for j in (0, 1):
            q = skia.Rect(k * (130 + j * 135) - 58, -150, k * (130 + j * 135) + 58, 150)
            c.drawRect(q, stroke(INK, 24))
            c.drawRect(q, fill("#e8a33d"))
            for m in range(1, 6):
                c.drawLine(q.left(), -150 + m * 50, q.right(), -150 + m * 50, stroke("#8a5a14", 5))
    c.drawLine(-330, 0, 330, 0, stroke(INK, 40))
    c.drawLine(-330, 0, 330, 0, stroke("#dfe6f2", 20))
    b = skia.RRect.MakeRectXY(skia.Rect(-62, -100, 62, 100), 40, 40)
    c.drawRRect(b, stroke(INK, 24))
    c.drawRRect(b, fill("#f4f7fc"))
    _face(c, 0, -25, 25, "happy", 0.85, 1, False)
    c.restore()
    arrow(c, 1240, 560, x + 40, y - 45, WH, 18)
    c.drawCircle(x, y, 34, fill(INK))
    c.drawCircle(x, y, 24, fill(R))
    text(c, "NEAREST", 60, 250, 170)
    text(c, "PEOPLE:", 60, 430, 170)
    text(c, "IN SPACE", 60, 1000, 230, Y)


def l005c(c):
    sat(c, -10, -45, 1500, 0)
    x, y = 1330, 660
    c.drawOval(skia.Rect(x - 400, y + 40, x + 400, y + 270), fill("#7fd6e8", 170))
    c.drawOval(skia.Rect(x - 330, y + 40, x + 330, y + 230), fill("#f0d9a0"))
    p = skia.Path()
    p.moveTo(x - 290, y + 130)
    p.cubicTo(x - 230, y - 260, x + 200, y - 300, x + 290, y + 130)
    p.close()
    c.drawPath(p, stroke(INK, 26))
    c.drawPath(p, fill("#4caf6a"))
    _face(c, x, y - 45, 66, "sad", 0.85, 1, False)
    c.save()
    c.scale(1.9, 1.9)
    _bubble(c, "ANYONE?", 1330 / 1.9, 210 / 1.9, (1330 / 1.9, 395 / 1.9), 1)
    c.restore()
    text(c, "LONELIEST", 60, 520, 175, WH, maxw=820)
    text(c, "ISLAND", 60, 720, 215, Y)


def l006b(c):
    sat(c, -66, -36, 1000, 90)
    chars(c, 1.8, dict(iso="CHL", x=1210, y=560, size=1010, mood="shock", say="RUDE!", bub=(370, -390), eye=1.7))
    text(c, "WHAT", 60, 330, 210)
    text(c, "HAPPENED", 60, 540, 190, maxw=900)
    text(c, "TO CHILE?", 60, 750, 190, Y, maxw=900)


def l006c(c):
    sat(c, 5, 10, 700, 120)
    chars(c, 1.7, dict(iso="GMB", x=480, y=520, size=760, mood="sad", shut=1, eye=1.1), dict(iso="NAM", x=1400, y=690, size=600, mood="shock", say="HEY!", bub=(200, -540)))
    text(c, "WHO DREW", 60, 200, 190)
    text(c, "THESE?!", 60, 960, 220, Y)


def l007b(c):
    sat(c, 60, 62, 560, 100)
    z = 1100 / body("RUS")["span"]   # both to the same scale
    chars(c, 1.8, dict(iso="RUS", x=1240, y=690, size=1100, mood="smug", shut=1), dict(iso="CAN", x=350, y=700, size=body("CAN")["span"] * z, mood="shock", say="HOW?!", bub=(40, -400)))
    text(c, "WHY SO BIG?", 1300, 230, 165, Y, True)


def l007c(c):
    cam = sat(c, 88, 60, 620, 60, hl={"RUS": ("#ff4d5e", 150)})
    (x, y), _ = cam.point(37.6, 55.8)
    c.drawCircle(x, y, 46, fill(INK))
    c.drawCircle(x, y, 34, fill(Y))
    arrow(c, x + 170, y + 270, x + 45, y + 75, WH, 26)
    text(c, "IT STARTED", 90, 1000, 180, WH)
    text(c, "HERE", 1200, 1000, 180, Y)


def l008b(c):
    k = dict(lon=12, lat=19, k=1750)
    sat(c, k["lon"], k["lat"], k["k"], 0)
    c.save()
    c.clipRect(skia.Rect(960, 0, W, H))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#5f8f3a"), BlendMode=skia.BlendMode.kColor))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#8fb06a"), BlendMode=skia.BlendMode.kMultiply))
    for n, (x, y, a) in enumerate(((1190, 760, 170), (1640, 420, 110), (1500, 900, 80), (1180, 420, 70))):   # lakes with uneven shores
        q = skia.Path()
        for m in range(73):
            th = m * math.pi / 36
            rr = a * (1 + 0.20 * math.sin(3 * th + n) + 0.11 * math.sin(5 * th + 2 * n) + 0.05 * math.sin(11 * th + n))
            (q.lineTo if m else q.moveTo)(x + rr * 1.25 * math.cos(th), y + rr * 0.8 * math.sin(th))
        q.close()
        c.drawPath(q, stroke("#d9e8b0", 8))
        c.drawPath(q, fill("#2b6fb5"))
    c.restore()
    c.drawLine(960, 0, 960, H, stroke(WH, 22))
    text(c, "NOW", 480, 620, 230, WH, True)
    text(c, "BEFORE", 1440, 200, 200, G, True)


def l008c(c):
    sat(c, 12, 22, 1500, 60)
    chars(c, 1.8, dict(iso="DZA", x=1330, y=610, size=800, mood="sad", say="I HAD HIPPOS!", bub=(-90, -480)))
    text(c, "THE SAHARA", 60, 480, 170, maxw=800)
    text(c, "HAD LAKES", 60, 680, 180, Y, maxw=800)


def l009b(c):
    """the ten smallest countries rule"""
    from rulekit import rulers
    sat(c, 30, 32, 560, **rulers("tiny10", -9, 1, dim=30, alpha=210)["sat"])
    chars(c, 1.8, dict(iso="LIE", x=1500, y=730, size=680, mood="smug", say="ALL MINE!", bub=(-20, -560), hat="crown"))
    text(c, "WHO RULES", 70, 300, 220, WH, maxw=1000)
    text(c, "THE WORLD?", 70, 530, 220, Y, maxw=1000)


def l009a(c):
    """money buys land: a giant Singapore (the uploaded one)"""
    import json
    from rulekit import GEO_DIR, rule, shares
    K = shares(json.load(open(os.path.join(GEO_DIR, "scores.json")))["gdp"])
    sat(c, 62, 30, 560, **rule(K, -9, 1)["sat"])
    chars(c, 1.8, dict(iso="SGP", x=1330, y=700, size=950, mood="smug", say="MINE NOW!", bub=(130, -440)))
    text(c, "MONEY", 70, 300, 240, WH, maxw=820)
    text(c, "= LAND", 70, 540, 240, Y, maxw=820)


def l009c(c):
    """the nearest king"""
    from rulekit import rulers
    sat(c, -98, 42, 900, **rulers("kings", -9, 1, dim=40)["sat"])
    chars(c, 1.8, dict(iso="NOR", x=1500, y=620, size=900, mood="smug", say="HELLO, L.A.!", bub=(-260, -330), hat="crown"))
    text(c, "NORWAY OWNS", 70, 620, 190, WH, maxw=1020)
    text(c, "HOLLYWOOD?!", 70, 830, 190, Y, maxw=1020)


def l010a(c):
    """America and its gold offer for Greenland (the uploaded one)"""
    from rulekit import paint
    sat(c, -30, 60, 620, **paint(("GRL", "#4da8e8", -9), dim=30)["sat"])
    chars(c, 1.8, dict(iso="USA", x=1450, y=740, size=780, mood="smug", say="I'LL TAKE IT!", bub=(0, -440)))
    text(c, "$100 MILLION", 60, 560, 200, Y, maxw=960)
    text(c, "IN GOLD?!", 60, 790, 230, WH, maxw=960)


def l010b(c):
    """France and Britain as one country"""
    from rulekit import paint
    sat(c, 0, 50, 1900, **paint(("GBR", "#ffd166", -9), ("FRA", "#ffd166", -9), dim=40)["sat"])
    chars(c, 1.8, dict(iso="GBR", x=420, y=560, size=640, mood="happy", say="MARRY ME?", bub=(60, -430)),
          dict(iso="FRA", x=1530, y=580, size=600, mood="shock", say="NON!", bub=(0, -430)))
    text(c, "ONE COUNTRY?", 360, 1000, 190, Y, maxw=1300)


def l010c(c):
    """the Mediterranean without water"""
    from rulekit import paint
    from importlib import import_module
    sys.path.insert(0, os.path.join(ROOT, "stories_atlas", "L010-map-almost-changed"))
    dry = import_module("story").dry
    sat(c, 14, 40, 2100, **paint(dim=20, **dry(-9, 1))["sat"])
    chars(c, 1.8, dict(iso="ITA", x=1540, y=690, size=700, mood="shock", say="MY BEACH!", bub=(-90, -480)))
    text(c, "NO MORE", 70, 760, 200, WH, maxw=1000)
    text(c, "MEDITERRANEAN", 70, 970, 200, Y, maxw=1100)


def main(ids):
    os.makedirs(os.path.join(ROOT, "thumbs"), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(ROOT, "stories_atlas", "L0*"))):
        slug = os.path.basename(f)
        k = slug.split("-")[0]
        if ids and k not in ids:
            continue
        a = os.path.join(ROOT, "output", f"atlas-{slug}_thumb.png")
        if os.path.exists(a):
            Image.open(a).convert("RGB").save(os.path.join(ROOT, "thumbs", f"{slug}_A.jpg"), quality=93)
        for o in "abc":   # an "a" function replaces the cover made by cover.py
            fn = globals().get(k.lower() + o)
            if not fn:
                continue
            s = skia.Surface(1280, 720)
            c = s.getCanvas()
            c.scale(1280 / W, 720 / H)
            fn(c)
            s.makeImageSnapshot().save(os.path.join(ROOT, "thumbs", f"{slug}_{o.upper()}.jpg"), skia.kJPEG, 93)
            if o == "a":
                s.makeImageSnapshot().save(a, skia.kPNG)
        print(slug)


if __name__ == "__main__":
    main(sys.argv[1:])

"""Countries as characters: the real outline of a country, filled with its flag, with eyes, mouth, arms, legs and a speech bubble.

In a flat spec:  "chars": [{
   "iso": "RUS", "x": px, "y": px (middle of the body), "size": px or (from, to, at, dur) (longest side),
   "at": s (pops in),  "say": "TEXT\\nTEXT", "say_at": s, "say_dur": s or None, "say2": (TEXT, at) replaces the bubble, "bub": (dx, dy) of the bubble's middle from the body's middle,
   "mood": "happy" | "sad" | "shock" | "smug" | "angry", "mood2": (mood, at), "hat": "crown" | "party", "hat_at": s,
   "limbs": True, "all": False (True = also far-away parts), "eye": 1.0 (eye size), "face": (fx, fy) 0..1 of the body box, "hop": 1.0, "slide": (dx, dy, at, dur)}]
Flags: flag-icons (MIT licence), rasterised to assets/flags/<iso2>.png by `python3 engine_atlas/chars.py <ISO3> ...`.
"""
import json
import math
import os
import sys

import numpy as np
import skia

from maps import C, GEO, Geo, H, W, font

FLAGS = os.path.join(os.path.dirname(GEO), "flags")
# Flags that carry scripture or God's name: a cartoon face must never sit on those words, so characters wear only the plain colours.
# iso3: (stripes side by side?, colours)
PLAIN = {"SAU": (False, ["#006c35"]), "IRN": (False, ["#239f40", "#ffffff", "#da0000"]), "IRQ": (False, ["#ce1126", "#ffffff", "#000000"]),
         "AFG": (True, ["#000000", "#d32011", "#007a36"]), "BRN": (False, ["#f7e017"])}


def _hex(col):
    return skia.Color(*bytes.fromhex(col[1:]))


def plain_flag(iso):
    """960x720 flag without its text or emblem"""
    sf = skia.Surface(960, 720)
    c = sf.getCanvas()
    side, cols = PLAIN[iso]
    w, h = (960 / len(cols), 720) if side else (960, 720 / len(cols))
    for k, col in enumerate(cols):
        c.drawRect(skia.Rect.MakeXYWH(k * w * side, k * h * (not side), w + 1, h + 1), skia.Paint(Color=_hex(col)))
    if iso == "BRN":   # white and black diagonals
        for dy, col in ((0, "#ffffff"), (165, "#000000")):
            p = skia.Path()
            p.addPoly([skia.Point(0, 30 + dy), skia.Point(960, 360 + dy), skia.Point(960, 525 + dy), skia.Point(0, 195 + dy)], True)
            c.drawPath(p, skia.Paint(Color=_hex(col), AntiAlias=True))
    sf.makeImageSnapshot().save(os.path.join(FLAGS, iso2(iso) + ".png"), skia.kPNG)


NEAR = {"USA": 0.45}   # leave out parts whose middle is farther from the main piece than this share of its size
SOLID = {"NPL": "#dc143c"}
_body, _a2, _only = {}, {}, {}


def iso2(iso):
    if not _a2:
        for f in json.load(open(os.path.join(GEO, "ne_50m_admin_0_countries.geojson")))["features"]:
            p = f["properties"]
            _a2[p["ADM0_A3"]] = (p.get("ISO_A2_EH") or p["ISO_A2"]).lower()
    return {"ENG": "gb-eng"}.get(iso) or _a2[iso]


def outline(iso):
    """detailed outline for England and tiny islands (build_char_only.py), otherwise the map's own"""
    if not _only:
        for k, rs in json.load(open(os.path.join(GEO, "char_only.json"))).items():
            _only[k] = [np.radians(np.array(r, dtype=np.float64)) for r in rs]
    return _only.get(iso) or Geo.get().countries[iso]["rings"]


def _out(u):   # overshoot, for things that pop in
    u = min(1.0, max(0.0, u))
    return 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def body(iso, everything=False):
    """outline in a unit box (longest side 1, middle at 0,0), true shape (equal-area), plus where the face and limbs go"""
    key = (iso, everything)
    if key in _body:
        return _body[key]
    rings = outline(iso)
    big = max(rings, key=lambda q: np.ptp(q[:, 0]) * np.ptp(q[:, 1]) * math.cos(float(q[:, 1].mean())))
    lon0, lat0 = (big[:, 0].min() + big[:, 0].max()) / 2, (big[:, 1].min() + big[:, 1].max()) / 2

    def flat(r):
        dl = (r[:, 0] - lon0 + math.pi) % (2 * math.pi) - math.pi
        k = np.sqrt(2 / np.maximum(1e-6, 1 + np.sin(lat0) * np.sin(r[:, 1]) + np.cos(lat0) * np.cos(r[:, 1]) * np.cos(dl)))
        return np.stack([k * np.cos(r[:, 1]) * np.sin(dl), -k * (np.cos(lat0) * np.sin(r[:, 1]) - np.sin(lat0) * np.cos(r[:, 1]) * np.cos(dl))], 1)

    P = [flat(r) for r in rings]
    m = flat(big)
    c0, span = (m.min(0) + m.max(0)) / 2, float(np.ptp(m, axis=0).max())
    P = [q for q in P if everything or float(np.abs((q.min(0) + q.max(0)) / 2 - c0).max()) < NEAR.get(iso, 0.60) * span]
    lo, hi = np.min([q.min(0) for q in P], 0), np.max([q.max(0) for q in P], 0)
    s, mid = float((hi - lo).max()), (lo + hi) / 2
    P = [(q - mid) / s for q in P]
    path = skia.Path()
    for q in P:
        path.addPoly([skia.Point(float(a), float(b)) for a, b in q], True)
    n = 160   # raster of the main piece: the roomiest place for the face, and edge points for the limbs
    sf = skia.Surface(n, n)
    cv = sf.getCanvas()
    cv.translate(n / 2, n / 2)
    cv.scale(n * 0.98, n * 0.98)
    mp = skia.Path()
    mp.addPoly([skia.Point(float(a), float(b)) for a, b in (m - mid) / s], True)
    cv.drawPath(mp, skia.Paint(Color=0xFFFFFFFF))
    A = sf.toarray()[..., 3] > 100
    d = np.zeros(A.shape, np.int32)
    e = A.copy()
    while e.any():   # distance to the edge by peeling
        d += e
        e = e & np.roll(e, 1, 0) & np.roll(e, -1, 0) & np.roll(e, 1, 1) & np.roll(e, -1, 1)
    score = d - 0.10 * np.abs(np.arange(n) - n / 2)[None, :] - 0.06 * np.abs(np.arange(n)[:, None] - n * 0.42)
    j, i = np.unravel_index(int(np.where(A, score, -99).argmax()), A.shape)
    u = lambda x, y: ((x - n / 2) / (n * 0.98), (y - n / 2) / (n * 0.98))  # noqa: E731
    row = np.nonzero(A[min(n - 1, j + int(d[j, i] * 0.5) + 1)])[0]
    row = row if len(row) else np.nonzero(A[j])[0]
    jr = min(n - 1, j + int(d[j, i] * 0.5) + 1) if A[min(n - 1, j + int(d[j, i] * 0.5) + 1)].any() else j
    # the run of pixels that holds the face column
    lft = i
    while lft > 0 and A[jr, lft - 1]:
        lft -= 1
    rgt = i
    while rgt < n - 1 and A[jr, rgt + 1]:
        rgt += 1
    cols = np.nonzero(A.any(0))[0]
    w = cols.max() - cols.min()
    legs = []
    for fx in (0.36, 0.64):
        q = int(cols.min() + w * fx)
        ys = np.nonzero(A[:, q])[0]
        legs.append(u(q, ys.max() if len(ys) else j))
    _body[key] = dict(span=s, path=path, box=path.getBounds(), face=u(i, j), room=float(d[j, i]) / n, arm=(u(lft, jr), u(rgt, jr)), legs=legs,
                      top=u(i, np.nonzero(A[:, i])[0].min()))
    return _body[key]


_flag = {}


def _flagimg(iso):
    if iso not in _flag:
        _flag[iso] = skia.Image.open(os.path.join(FLAGS, iso2(iso) + ".png"))
    return _flag[iso]


def _hat(c, kind, x, y, s):
    if kind == "crown":
        p = skia.Path()
        pts = [(-1, 0), (-1.12, -1.05), (-0.5, -0.5), (0, -1.3), (0.5, -0.5), (1.12, -1.05), (1, 0)]
        p.addPoly([skia.Point(x + a * s, y + b * s) for a, b in pts], True)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#0b1020"), Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.28, StrokeJoin=skia.Paint.kRound_Join))
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffd166")))
        for a, b in ((-1.12, -1.05), (0, -1.3), (1.12, -1.05)):
            c.drawCircle(x + a * s, y + b * s, s * 0.17, skia.Paint(AntiAlias=True, Color=C("#ff4d5e")))
    else:
        p = skia.Path()
        p.addPoly([skia.Point(x - 0.8 * s, y), skia.Point(x + 0.12 * s, y - 2.0 * s), skia.Point(x + 0.8 * s, y)], True)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#0b1020"), Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.26, StrokeJoin=skia.Paint.kRound_Join))
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ff4d8d")))
        c.save()
        c.clipPath(p, True)
        for k in range(4):
            c.drawLine(x - s, y - (0.1 + 0.55 * k) * s, x + s, y - (0.5 + 0.55 * k) * s, skia.Paint(AntiAlias=True, Color=C("#ffd166"), StrokeWidth=s * 0.16))
        c.restore()
        c.drawCircle(x + 0.12 * s, y - 2.0 * s, s * 0.28, skia.Paint(AntiAlias=True, Color=C("#ffffff")))


def _bubble(c, text, x, y, tail, u):
    lines = text.split("\n")
    f = font(62 if max(map(len, lines)) <= 13 else 54 if max(map(len, lines)) <= 17 else 46, "Black")
    w = max(f.measureText(s) for s in lines) + 84
    lh = f.getSize() * 1.12
    h = lh * len(lines) + 56
    x = min(W - w / 2 - 28, max(w / 2 + 28, x))
    k = _out(u)
    c.save()
    c.translate(*tail)
    c.scale(k, k)
    c.translate(-tail[0], -tail[1])
    r = skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path()
    p.addRoundRect(r, 40, 40)
    bx = min(r.right() - 70, max(r.left() + 70, tail[0]))
    by = r.bottom() - 4 if tail[1] > y else r.top() + 4
    t = skia.Path()
    t.addPoly([skia.Point(bx - 34, by), skia.Point(bx + 34, by), skia.Point(bx + (tail[0] - bx) * 0.75, by + (tail[1] - by) * 0.72)], True)
    ink = skia.Paint(AntiAlias=True, Color=C("#0b1020"), Style=skia.Paint.kStroke_Style, StrokeWidth=16, StrokeJoin=skia.Paint.kRound_Join)
    for q in (p, t):
        c.drawPath(q, ink)
    for q in (p, t):
        c.drawPath(q, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
    for n, s in enumerate(lines):
        c.drawString(s, x - f.measureText(s) / 2, r.top() + 28 + lh * (n + 0.80), f, skia.Paint(AntiAlias=True, Color=C("#0b1020")))
    c.restore()


def _face(c, x, y, r, mood, t, seed, talk):
    """two big eyes that blink and look around, brows, and a mouth"""
    ink = C("#0b1020")
    blink = 1.0
    ph = (t + seed * 1.37) % 2.7
    if ph < 0.14:
        blink = abs(ph - 0.07) / 0.07 * 0.9 + 0.1
    lx, ly = 0.28 * math.sin(t * 1.3 + seed), 0.14 * math.sin(t * 0.9 + seed * 2)
    if mood == "sad":
        ly = 0.3
    big = 1.18 if mood == "shock" else 1.0
    for k in (-1, 1):
        ex, ey, er = x + k * r * 1.06, y, r * big
        c.save()
        c.translate(ex, ey)
        c.scale(1, blink)
        c.drawCircle(0, 0, er, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
        c.drawCircle(0, 0, er, skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=max(3, r * 0.14)))
        pr = er * (0.36 if mood == "shock" else 0.52)
        c.drawCircle(lx * er, ly * er, pr, skia.Paint(AntiAlias=True, Color=ink))
        c.drawCircle(lx * er - pr * 0.3, ly * er - pr * 0.35, pr * 0.32, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
        c.restore()
        brow = {"angry": 0.42, "sad": -0.38, "smug": 0.22 if k > 0 else -0.05}.get(mood)
        if brow is not None:
            c.drawLine(ex - r * 0.85, ey - r * 1.28 + (-k) * brow * r * -1.0, ex + r * 0.85, ey - r * 1.28 + k * brow * r * -1.0,
                       skia.Paint(AntiAlias=True, Color=ink, StrokeWidth=r * 0.3, StrokeCap=skia.Paint.kRound_Cap))
    my = y + r * 1.72
    op = abs(math.sin(t * 13)) if talk else 0.0
    st = skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=max(4, r * 0.24), StrokeCap=skia.Paint.kRound_Cap)
    if mood == "shock" or op > 0.25:
        rr = skia.Rect.MakeXYWH(x - r * 0.55, my - r * (0.2 + 0.3 * op), r * 1.1, r * (0.55 + 0.75 * op) if mood != "shock" else r * (0.9 + 0.5 * op))
        c.drawOval(rr, skia.Paint(AntiAlias=True, Color=ink))
        c.save()
        c.clipRect(rr)
        c.drawCircle(x, rr.bottom() + r * 0.12, r * 0.42, skia.Paint(AntiAlias=True, Color=C("#ff6b81")))
        c.restore()
    else:
        p = skia.Path()
        dy = {"happy": 0.62, "smug": 0.3, "sad": -0.5, "angry": -0.38}.get(mood, 0.5)
        p.moveTo(x - r * 0.75, my + (0.25 * r if dy < 0 else 0))
        p.quadTo(x + (r * 0.35 if mood == "smug" else 0), my + dy * r + (0.25 * r if dy < 0 else 0), x + r * 0.75, my + (0.25 * r if dy < 0 else -0.18 * r if mood == "smug" else 0))
        c.drawPath(p, st)


def draw_flags(c, flags, t):
    """spec "flags": [(iso, x, y, height px, at), ...]: the real flag on a pole, waving a little"""
    for iso, x, y, h, at in flags:
        if t < at:
            continue
        k = max(0.02, _out((t - at) / 0.35))
        im = _flagimg(iso)
        c.save()
        c.translate(x, y + h)
        c.scale(k, k)
        c.rotate(2.5 * math.sin(t * 2.4))
        c.drawLine(0, h * 0.75, 0, -h - 26, skia.Paint(AntiAlias=True, Color=C("#e8edf7"), StrokeWidth=16, StrokeCap=skia.Paint.kRound_Cap))
        w = h * im.width() / im.height()
        c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(6, -h - 10, 6 + w, -10), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
        c.restore()


def draw_chars(c, chars, t):
    for n, q in enumerate(chars):
        at = q.get("at", 0.0)
        if t < at:
            continue
        B = body(q["iso"], q.get("all", False))
        sz = q["size"]
        grow = 0.0
        if isinstance(sz, tuple):
            u = _ease((t - sz[2]) / max(0.01, sz[3]))
            grow = u * (1 - u) * 4
            sz = sz[0] * (sz[1] / sz[0]) ** u
        k = sz * (1.0 if at <= 0 else max(0.02, _out((t - at) / 0.38)))
        x, y = q["x"], q["y"]
        if q.get("slide"):
            dx, dy, a, d = q["slide"]
            u = _ease((t - a) / d)
            x, y = x + dx * u, y + dy * u
        hop = q.get("hop", 1.0)
        b = abs(math.sin(t * 3.1 + n * 1.1))
        y -= b * 13 * hop
        sq = 1 + 0.022 * hop * math.cos(t * 6.2 + n * 2.2) + 0.03 * grow * math.sin(t * 22)
        if q.get("say2") and t >= q["say2"][1]:   # second bubble replaces the first
            q = {**q, "say": q["say2"][0], "say_at": q["say2"][1], "say_dur": None}
        say_at = q.get("say_at", at + 0.3)
        talk = bool(q.get("say")) and say_at <= t < say_at + min(1.6, 0.35 + 0.055 * len(q["say"]))
        mood = q.get("mood", "happy")
        if q.get("mood2") and t >= q["mood2"][1]:
            mood = q["mood2"][0]
        bx = B["box"]
        face = q.get("face")
        fx, fy = (bx.left() + bx.width() * face[0], bx.top() + bx.height() * face[1]) if face else B["face"]
        r = max(0.052, min(0.105, B["room"] * 0.42)) * q.get("eye", 1.0)
        c.save()
        c.translate(x, y)
        c.rotate(1.6 * hop * math.sin(t * 2.2 + n))
        c.scale(k * (2 - sq), k * sq)
        ink, wd = C("#0b1020"), 0.030
        limb = skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=wd, StrokeCap=skia.Paint.kRound_Cap)
        if q.get("limbs", True):
            for j, (lx, ly) in enumerate(B["legs"]):
                f = 0.03 * math.sin(t * 6.2 + j * math.pi)
                p = skia.Path()
                p.moveTo(lx, ly - 0.03)
                p.quadTo(lx + f, ly + 0.06, lx + f * 1.5, ly + 0.12 + f * 0.4)
                p.lineTo(lx + f * 1.5 + (0.05 if j else -0.05), ly + 0.12 + f * 0.4)
                c.drawPath(p, limb)
        path = B["path"]
        c.save()
        c.translate(0.012, 0.022)
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=C("#000000", 110), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.018)))
        c.restore()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=0.026, StrokeJoin=skia.Paint.kRound_Join))
        c.save()
        c.clipPath(path, True)
        c.drawPath(path, skia.Paint(Color=C(SOLID.get(q["iso"], "#ffffff"))))
        im = _flagimg(q["iso"])
        fw, fh = bx.width(), bx.height()
        if fw / fh < 0.75:   # tall country: keep the flag's middle instead of squeezing it flat
            fw = fh * 0.75
        elif fw / fh > 2.2:
            fh = fw / 2.2
        mx, my = (bx.left() + bx.right()) / 2, (bx.top() + bx.bottom()) / 2
        if q["iso"] in SOLID:   # flags that are not a rectangle: plain body with a rim in the second colour
            c.drawPath(path, skia.Paint(AntiAlias=True, Color=C("#003893"), Style=skia.Paint.kStroke_Style, StrokeWidth=0.05))
        else:
            c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(mx - fw / 2, my - fh / 2, mx + fw / 2, my + fh / 2),
                            skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
        c.restore()
        if q.get("limbs", True):
            for j, (ax, ay) in enumerate(B["arm"]):
                sd = 1 if j else -1
                up = 0.10 * math.sin(t * (9 if talk or grow > 0.1 else 3.2) + j * 2.0) - (0.10 if mood in ("shock", "happy") or talk else -0.06)
                p = skia.Path()
                p.moveTo(ax - sd * 0.015, ay)
                hx, hy = ax + sd * 0.135, ay + up
                p.quadTo(ax + sd * 0.09, ay + 0.05, hx, hy)
                c.drawPath(p, limb)
                c.drawCircle(hx, hy, 0.030, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
                c.drawCircle(hx, hy, 0.030, skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=0.013))
        c.restore()
        # the face is drawn in screen pixels so that its lines stay crisp
        th = math.radians(1.6 * hop * math.sin(t * 2.2 + n))
        px, py = fx * k * (2 - sq), fy * k * sq
        gx, gy = x + px * math.cos(th) - py * math.sin(th), y + px * math.sin(th) + py * math.cos(th)
        if q.get("hat") and t >= q.get("hat_at", at):
            v = 1.0 if q.get("hat_at", at) <= 0 else _out((t - q.get("hat_at", at)) / 0.35)
            tx, ty = (fx if face else B["top"][0]) * k, (bx.top() if face else B["top"][1]) * k
            hs = r * k * 1.25 * max(0.02, v)
            _hat(c, q["hat"], x + tx, max(y + ty + hs * 0.25, gy - r * k * 3.2) if q["hat"] == "crown" else y + ty + hs * 0.25, hs)
        _face(c, gx, gy, r * k, mood, t, n + len(q["iso"]) + ord(q["iso"][0]), talk)
        if q.get("say") and t >= say_at and (not q.get("say_dur") or t < say_at + q["say_dur"]):
            dx, dy = q.get("bub", (0, -k * bx.height() / 2 - 170))
            _bubble(c, q["say"], x + dx, q["y"] + dy, (gx, min(gy - r * k * 1.5, y + (B["top"][1] - 0.02) * k - (r * k * (2.6 if q["hat"] == "party" else 1.7) if q.get("hat") else 0)) if dy < 0 else gy + r * k * 2.6), (t - say_at) / 0.3)


if __name__ == "__main__":
    src = os.environ["FLAG_SVG"]   # folder flags/4x3 of the npm package flag-icons
    os.makedirs(FLAGS, exist_ok=True)
    for iso in sys.argv[1:]:
        if iso in PLAIN:
            plain_flag(iso)
            continue
        d = skia.SVGDOM.MakeFromStream(skia.FILEStream(os.path.join(src, iso2(iso) + ".svg")))
        d.setContainerSize(skia.Size(960, 720))
        s = skia.Surface(960, 720)
        d.render(s.getCanvas())
        s.makeImageSnapshot().save(os.path.join(FLAGS, iso2(iso) + ".png"), skia.kPNG)
        print(iso, iso2(iso))

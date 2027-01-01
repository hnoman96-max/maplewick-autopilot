"""Satellite base map (NASA Blue Marble) with data fields and moving countries, for "what if ... every country" Shorts.

In a flat spec: "sat": {
  "field": (name, from, to, at, dur, color, alpha)   name = "flood" (metres), "coast" (km) or "newyear" (quarter hours after 10:00 UTC on Dec 31, plus 4); area below the moving value is painted
        also "high" (sea level in metres, 0-8850) and "shelf" (sea floor shallower than the value, metres)
  "zones": {"at": s, "dur": s, "alpha": 0..255, "only": [iso, ...], "set": name}  land goes to the nearest capital; the colour spreads out from each capital
        set = another list of rulers from assets/geo/sat/points.json ("tiny10", "pop5")
  "sea": see _seazones(): the sea shared out to the nearest country
  "move": {"mode": "anti" | "scale", "iso": [..] or None for all, "at": s, "dur": s, "k": {iso: area share}, "color": hex or None}
     "show": s = not drawn before this moment
     anti  = every point goes to the exact opposite side of the Earth; scale = shrink or grow around the country's own middle
  "night": (h0, h1, at, dur[, darkness 0..1])  real day and night: the sun moves from h0 to h1 (UTC hours after 2027-01-01 00:00); night side shows city lights
  "fire": [(lon, lat, first burst at s, radius px, strength 0..1), ...]  fireworks over cities
     plane = one country drawn in true size over another place: {"mode": "plane", "iso": [one], "to": (lon, lat), "k": (from, to) times its area,
             "part": (lon0, lon1, lat0, lat1) draws only the pieces inside that box, for example Alaska}
  "dim": 0..255 darkens the photo   "borders": False hides them }
Build the images with build_sat.py.
"""
import json
import math
import os

import numpy as np
import skia

from flat import MAXLAT, _path, _period
from maps import C, GEO, Geo, H, W

YMAX = float(np.log(np.tan(np.pi / 4 + math.radians(82) / 2)))
TINT = ["#ff8a3d", "#ffd166", "#7bd88f", "#4fb3ff", "#ff6b81", "#c58bff", "#5fe0d0"]
SMOOTH = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_img = {}


def _load(name):
    if name not in _img:
        if name in ("earth", "lights"):
            im = skia.Image.open(os.path.join(GEO, "sat", name + ".jpg"))
            _img[name] = im.withDefaultMipmaps() if hasattr(im, "withDefaultMipmaps") else im
        else:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None
            im = Image.open(os.path.join(GEO, "sat", name + ".png"))
            _img[name] = [np.asarray(im)] + [np.asarray(im.reduce(k)) for k in (2, 4)]
    return _img[name]


def _field(c, cam, name, tab, colr):
    """paint the part of a data field that is on screen: cut it out, turn values into transparency, draw it scaled"""
    lev = _load(name)
    q = 0
    while q < 2 and lev[q].shape[1] / _period(cam) > 1.6:
        q += 1
    F = lev[q]
    k = F.shape[1] / _period(cam)   # field pixels per screen pixel
    x0 = cam.cx + (-math.pi - math.radians(cam.lon)) * cam.scale
    top = cam.cy - (YMAX - cam._y(np.array([math.radians(cam.lat)]))[0]) * cam.scale
    i0, i1 = math.floor(-x0 * k) - 2, math.ceil((W - x0) * k) + 2
    j0, j1 = max(0, math.floor(-top * k) - 2), min(F.shape[0], math.ceil((H - top) * k) + 2)
    A = np.asarray(tab, np.uint8)[F[j0:j1].take(range(i0, i1), axis=1, mode="wrap")]
    rgb = [int(colr.lstrip("#")[n:n + 2], 16) for n in (0, 2, 4)]
    px = np.empty(A.shape + (4,), np.uint8)
    px[..., :3] = rgb   # fromarray takes colour that is not multiplied by the transparency
    px[..., 3] = A
    im = skia.Image.fromarray(np.ascontiguousarray(px), colorType=skia.kRGBA_8888_ColorType, copy=True)
    c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(x0 + i0 / k, top + j0 / k, x0 + i1 / k, top + j1 / k),
                    skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())


def _blit(c, cam, im, paint, sampling):
    per = _period(cam)
    x0 = cam.cx + (-math.pi - math.radians(cam.lon)) * cam.scale
    top = cam.cy - (YMAX - cam._y(np.array([math.radians(cam.lat)]))[0]) * cam.scale
    x0 -= math.ceil(x0 / per) * per
    while x0 < W:
        c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(x0, top, x0 + per, top + 2 * YMAX * cam.scale), sampling, paint)
        x0 += per


def sun(h):
    """declination and longitude (radians) of the point under the sun, h hours after 2027-01-01 00:00 UTC (error about 0.01 deg)"""
    n = 9861.5 + h / 24 + 0.0008   # days since J2000 (2000-01-01 12:00)
    g = math.radians(357.529 + 0.98560028 * n)
    q = 280.459 + 0.98564736 * n
    lam = math.radians(q + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    e = math.radians(23.439 - 3.6e-7 * n)
    ra = math.atan2(math.cos(e) * math.sin(lam), math.cos(lam))
    gmst = math.radians((18.697374558 + 24.06570982441908 * n) % 24 * 15)
    return math.asin(math.sin(e) * math.sin(lam)), (ra - gmst + math.pi) % (2 * math.pi) - math.pi


def altitude(lon, lat, h):  # radians in, degrees out
    d, l0 = sun(h)
    return np.degrees(np.arcsin(np.sin(lat) * math.sin(d) + np.cos(lat) * math.cos(d) * np.cos(lon - l0)))


_zone_sets = {}


_sea = {}


def _seazones(c, cam, t, z):
    """"sea": {"at", "dur", "alpha", "only": [sovereign names], "rest"}: every piece of sea in the colour of the nearest country (build_sea.py); "col": {name: hex}"""
    import json
    if not _sea:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        for k in ("seaown", "seadist"):
            _sea[k] = np.asarray(Image.open(os.path.join(GEO, "sat", k + ".png")))
        _sea["names"] = json.load(open(os.path.join(GEO, "sat", "seaown.json")))
        N, nb = _sea["seaown"], {}
        for a, b in ((N[:, :-1], N[:, 1:]), (N[:-1], N[1:]), (N[:, -1], N[:, 0])):
            m = a != b
            for x, y in np.unique(np.stack([a[m], b[m]], 1), axis=0).tolist():
                nb.setdefault(x, set()).add(y)
                nb.setdefault(y, set()).add(x)
        fixed = {"France": 3, "United States of America": 0, "United Kingdom": 4, "Australia": 1, "Chile": 5, "New Zealand": 6, "Antarctica": 7}
        pal = TINT + ["#e8eef7"]
        col = {_sea["names"].index(k) + 1: v for k, v in fixed.items()}
        for i in sorted(nb, key=lambda q: -len(nb[q])):
            if i not in col:
                used = {col.get(q) for q in nb[i]}
                free = [q for q in range(len(TINT)) if q not in used] or [i % len(TINT)]
                col[i] = free[i % len(free)]
        _sea["rgb"] = np.array([[int(pal[col.get(i, 0)][q:q + 2], 16) for q in (1, 3, 5)] for i in range(len(_sea["names"]) + 1)], np.uint8)
    N, D = _sea["seaown"], _sea["seadist"]
    u = min(1.0, max(0.0, (t - z["at"]) / max(0.01, z["dur"])))
    v = 110 * u ** 1.5
    q = 3
    lon = math.radians(cam.lon) + ((np.arange(W // q) + .5) * q - cam.cx) / cam.scale
    my = cam._y(np.array([math.radians(cam.lat)]))[0] - ((np.arange(H // q) + .5) * q - cam.cy) / cam.scale
    i = (((lon + math.pi) / (2 * math.pi)) % 1 * N.shape[1]).astype(int)
    j = np.clip((YMAX - my) / (2 * YMAX) * N.shape[0], 0, N.shape[0] - 1).astype(int)
    n, d = N[j][:, i], D[j][:, i].astype(np.float32)
    alpha = np.full(len(_sea["names"]) + 1, z.get("alpha", 185), np.float32)
    if z.get("only"):
        alpha[:] = z.get("rest", 25)
        for k in z["only"]:
            alpha[_sea["names"].index(k) + 1] = z.get("alpha", 185)
    a = alpha[n] * np.clip((v + 2 - d) / 3, 0, 1)
    e = np.zeros(n.shape, bool)
    e[:, 1:] |= n[:, 1:] != n[:, :-1]
    e[1:] |= n[1:] != n[:-1]
    e &= a > 20
    px = np.zeros(n.shape + (4,), np.uint8)
    px[..., :3] = _sea["rgb"][n]
    px[e, :3] = 255
    px[..., 3] = a
    px[e, 3] = 220
    px[np.abs(my) > YMAX] = 0
    im = skia.Image.fromarray(np.ascontiguousarray(px), colorType=skia.kRGBA_8888_ColorType, copy=True)
    full = skia.Rect(0, 0, W, H)
    c.saveLayer(full)
    c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), full, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
    c.saveLayer(full, skia.Paint(BlendMode=skia.BlendMode.kDstOut))   # not on land
    for ctry in Geo.get().countries.values():
        for ring in ctry["rings"]:
            p = _path(cam, ring)
            bb = p.getBounds()
            if not (bb.right() < 0 or bb.left() > W or bb.bottom() < 0 or bb.top() > H):
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    c.restore()
    c.restore()


def _zones(c, cam, t, z):
    _zone = _zone_sets.setdefault(z.get("set", ""), {})
    if not _zone and z.get("set"):    # a custom list of rulers from points.json, with fixed colours
        import json
        q = json.load(open(os.path.join(GEO, "sat", "points.json")))[z["set"]]
        _zone["caps"] = q["pts"]
        _zone["rgb"] = np.array([[0, 0, 0]] + [[int(h[k:k + 2], 16) for k in (1, 3, 5)] for h in q["col"]], np.uint8)
    if not _zone:
        N = _load("near")[0]   # colours: neighbours never share one
        import json
        _zone["caps"] = json.load(open(os.path.join(GEO, "sat", "caps.json")))
        pairs = set()
        for a, b in ((N[:, :-1], N[:, 1:]), (N[:-1], N[1:]), (N[:, -1], N[:, 0])):
            m = (a != b) & (a > 0) & (b > 0)
            pairs |= set(map(tuple, np.unique(np.stack([a[m], b[m]], 1), axis=0).tolist()))
        nb = {}
        for a, b in pairs:
            nb.setdefault(a, set()).add(b)
            nb.setdefault(b, set()).add(a)
        col = {}
        for i in sorted(range(1, 256), key=lambda q: -len(nb.get(q, ()))):
            used = {col.get(q) for q in nb.get(i, ())}
            free = [q for q in range(len(TINT)) if q not in used] or [i % len(TINT)]
            col[i] = free[i % len(free)]
        _zone["rgb"] = np.array([[0, 0, 0]] + [[int(TINT[col[i]][q:q + 2], 16) for q in (1, 3, 5)] for i in range(1, 256)], np.uint8)
    u = min(1.0, max(0.0, (t - z["at"]) / max(0.01, z["dur"])))
    v = 254 * u ** 1.6
    if "xyz" not in _zone:
        ll = np.radians(np.array([q[2:] for q in _zone["caps"]]))
        _zone["xyz"] = np.stack([np.cos(ll[:, 1]) * np.cos(ll[:, 0]), np.cos(ll[:, 1]) * np.sin(ll[:, 0]), np.sin(ll[:, 1])], 0).astype(np.float32)
    q = 3   # one cell = 3 screen pixels, computed for this view, so borders are sharp at every zoom
    lon = math.radians(cam.lon) + ((np.arange(W // q) + .5) * q - cam.cx) / cam.scale
    lat = 2 * np.arctan(np.exp(cam._y(np.array([math.radians(cam.lat)]))[0] - ((np.arange(H // q) + .5) * q - cam.cy) / cam.scale)) - math.pi / 2
    X, V = _zone["xyz"], np.stack([np.cos(lon), np.sin(lon)], 1).astype(np.float32) @ _zone["xyz"][:2]
    n, d = np.empty((H // q, W // q), np.int32), np.empty((H // q, W // q), np.float32)
    for r, la in enumerate(lat):
        dot = V * math.cos(la) + X[2] * math.sin(la)
        n[r] = dot.argmax(1)
        d[r] = dot[np.arange(W // q), n[r]]
    n += 1
    d = 6371 * np.arccos(np.clip(d, -1, 1)) / (56 if z.get("set") else 20)   # few rulers: the colour must reach 14,000 km
    alpha = np.full(len(_zone["caps"]) + 1, z.get("alpha", 175), np.float32)
    if z.get("only"):
        alpha[:] = z.get("rest", 0)
        for q, (_, iso, _, _) in enumerate(_zone["caps"]):
            if iso in z["only"]:
                alpha[q + 1] = z.get("alpha", 175)
    px = np.zeros(n.shape + (4,), np.uint8)
    px[..., :3] = _zone["rgb"][n]
    a = alpha[n] * np.clip((v + 3 - d) / 6, 0, 1)
    e = np.zeros(n.shape, bool)
    e[:, 1:] |= n[:, 1:] != n[:, :-1]
    e[1:] |= n[1:] != n[:-1]
    e &= a > 20
    px[e, :3] = 255
    px[..., 3] = a
    px[e, 3] = 230
    im = skia.Image.fromarray(np.ascontiguousarray(px), colorType=skia.kRGBA_8888_ColorType, copy=True)
    full = skia.Rect(0, 0, W, H)
    c.saveLayer(full)
    c.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), full, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
    c.saveLayer(full, skia.Paint(BlendMode=skia.BlendMode.kDstIn))   # cut to the outlines of the countries
    for iso, ctry in Geo.get().countries.items():
        if iso != "ATA":
            for ring in ctry["rings"]:
                p = _path(cam, ring)
                bb = p.getBounds()
                if not (bb.right() < 0 or bb.left() > W or bb.bottom() < 0 or bb.top() > H):
                    c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    c.restore()
    c.restore()


def _plane(c, cam, m, u):
    """a country as a flat shape in true size (square root of k = how many times wider), centred on m["to"]"""
    iso = m["iso"][0]
    k = m["k"][0] * (m["k"][1] / m["k"][0]) ** u
    lon0, lat0 = _middle(iso)
    part = m.get("part")
    if part:
        lon0, lat0 = math.radians((part[0] + part[1]) / 2), math.radians((part[2] + part[3]) / 2)
    (x, y), _ = cam.point(*m["to"])
    f = math.sqrt(k) * cam.scale / math.cos(math.radians(m["to"][1]))
    p = skia.Path()
    for ring in Geo.get().countries[iso]["rings"]:
        if part:
            o, a = np.degrees(ring).mean(0)
            if not (part[0] < o < part[1] and part[2] < a < part[3]):
                continue
        dl = (ring[:, 0] - lon0 + math.pi) % (2 * math.pi) - math.pi
        kk = np.sin(lat0) * np.sin(ring[:, 1]) + np.cos(lat0) * np.cos(ring[:, 1]) * np.cos(dl)
        kk = np.sqrt(2 / np.maximum(1e-6, 1 + kk))   # Lambert azimuthal equal-area: true area
        X = kk * np.cos(ring[:, 1]) * np.sin(dl)
        Yy = kk * (np.cos(lat0) * np.sin(ring[:, 1]) - np.sin(lat0) * np.cos(ring[:, 1]) * np.cos(dl))
        p.addPoly([skia.Point(float(x + a * f), float(y - q * f)) for a, q in zip(X, Yy)], True)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(m.get("color", "#ffd166"), m.get("alpha", 215))))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=4))


def _night(c, cam, h, k=1.0):
    q = 6
    x, y = (np.arange(W // q) + .5) * q, (np.arange(H // q) + .5) * q
    lon = math.radians(cam.lon) + (x - cam.cx) / cam.scale
    m = cam._y(np.array([math.radians(cam.lat)]))[0] - (y - cam.cy) / cam.scale
    lat = 2 * np.arctan(np.exp(m)) - math.pi / 2
    a = np.clip((1.0 - altitude(lon[None, :], lat[:, None], h)) / 10.0, 0, 1)   # full night from 9 degrees below the horizon
    a = a * a * (3 - 2 * a)
    px = np.zeros(a.shape + (4,), np.uint8)
    px[..., 3] = (a * 248 * k).astype(np.uint8)
    mask = skia.Image.fromarray(px, colorType=skia.kRGBA_8888_ColorType, copy=True)
    full = skia.Rect(0, 0, W, H)
    c.saveLayer(full)
    _blit(c, cam, _load("lights"), skia.Paint(), SMOOTH)
    c.drawImageRect(mask, skia.Rect(0, 0, mask.width(), mask.height()), full, skia.SamplingOptions(skia.FilterMode.kLinear),
                    skia.Paint(BlendMode=skia.BlendMode.kDstIn))
    c.restore()


def _middle(iso):
    r = max(Geo.get().countries[iso]["rings"], key=lambda q: np.ptp(q[:, 0]) * np.ptp(q[:, 1]) * math.cos(float(q[:, 1].mean())))
    return (float((r[:, 0].min() + r[:, 0].max()) / 2), float((r[:, 1].min() + r[:, 1].max()) / 2))


def _moved(ring, mode, u, iso, k):
    if mode == "anti":
        return np.stack([ring[:, 0] + math.pi * u, np.clip(ring[:, 1] * (1 - 2 * u), -MAXLAT, MAXLAT)], 1)
    f = 1 + (math.sqrt(k.get(iso, 1.0)) - 1) * u
    m = _middle(iso)
    return np.stack([m[0] + (ring[:, 0] - m[0]) * f, m[1] + (ring[:, 1] - m[1]) * f], 1)


def _fire(c, cam, t, shows):
    """fireworks: repeated bursts of sparks with short trails, the same on every render"""
    cols = ["#ffd166", "#ff5c7a", "#7fd4ff", "#ffffff", "#b58bff", "#8dffb0"]
    for n, (lon, lat, at, r, k) in enumerate(shows):
        (x, y), _ = cam.point(lon, lat)
        if t < at or not (-r < x < W + r and -r < y < H + r):
            continue
        per = 1.15
        for b in range(int((t - at) / per) + 1):
            for lag, dx, dy, f in ((0, 0, 0, 1.0), (0.42, 0.45, -0.35, 0.7), (0.75, -0.5, -0.2, 0.8)):
                a = (t - at - b * per - lag) / 1.0
                if not 0 < a < 1:
                    continue
                rnd = np.random.RandomState(n * 97 + b * 13 + int(lag * 100))
                col, R = cols[rnd.randint(len(cols))], r * f
                ox, oy = x + dx * r, y + dy * r - r * 0.3
                fade = k * (1 - a) ** 1.2
                if a < 0.25:
                    c.drawCircle(ox, oy, R * 0.55 * (1 - a), skia.Paint(AntiAlias=True, Color=C(col, int(150 * k * (1 - a * 4))),
                                 MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1.0, R * 0.2))))
                e = lambda q: 1 - (1 - max(0.0, q)) ** 3  # noqa: E731
                for m in range(22):
                    th, v = m / 22 * 2 * math.pi + rnd.rand() * 0.2, 0.65 + 0.35 * rnd.rand()
                    p = [(ox + math.cos(th) * R * v * e(q), oy + math.sin(th) * R * v * e(q) + R * 0.28 * q * q) for q in (max(0.0, a - 0.16), a)]
                    c.drawLine(*p[0], *p[1], skia.Paint(AntiAlias=True, Color=C(col, int(235 * fade)), StrokeWidth=max(2.0, R * 0.045), StrokeCap=skia.Paint.kRound_Cap))
                    c.drawCircle(*p[1], max(1.6, R * 0.034), skia.Paint(AntiAlias=True, Color=C("#ffffff", int(255 * fade))))


AREAS = {}


def _areas(c, cam, t, items):
    """countries (ISO code) or regions (assets/geo/areas.json) painted in colour from a moment on: (key, colour, at)"""
    if not AREAS:
        AREAS.update({k: [np.radians(np.array(r)) for r in v] for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "geo", "areas.json"))).items()})
    for key, col, at in items:
        u = min(1.0, max(0.0, (t - at) / 0.5))
        if u <= 0:
            continue
        for ring in AREAS[key] if key in AREAS else Geo.get().countries[key]["rings"]:
            p = _path(cam, ring)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(col, int(205 * u))))
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff", int(255 * u)), Style=skia.Paint.kStroke_Style, StrokeWidth=3))


def draw_sat(c, cam, t, highlight, s):
    g = Geo.get()
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#0a1c38")))
    _blit(c, cam, _load("earth"), skia.Paint(), SMOOTH)
    if s.get("night"):
        h0, h1, at, dur = s["night"][:4]
        u = min(1.0, max(0.0, (t - at) / max(0.01, dur)))
        _night(c, cam, h0 + (h1 - h0) * u * u * (3 - 2 * u), *s["night"][4:])
    if s.get("dim"):
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#050b1c", s["dim"])))
    if s.get("field"):
        name, a, b, at, dur, colr, alpha = s["field"]
        u = min(1.0, max(0.0, (t - at) / max(0.01, dur)))
        v = (a + (b - a) * u * u * (3 - 2 * u)) / (0.8 if name == "coast" else 1.0)
        if name == "newyear":
            v = a + (b - a) * u   # the Earth turns at a steady speed
        if name == "high":
            v /= 36
        if v > 0.5:
            tab = [int(alpha * min(1.0, max(0.0, (v + 2 - x) / 4))) for x in range(256)]
            if name == "high":
                tab[0] = 0
            _field(c, cam, name, tab, colr)
    if s.get("sea"):
        _seazones(c, cam, t, s["sea"])
    if s.get("zones"):
        _zones(c, cam, t, s["zones"])
    vis = lambda b: not (b.right() < 0 or b.left() > W or b.bottom() < 0 or b.top() > H)  # noqa: E731
    edge = skia.Paint(AntiAlias=True, Color=C("#ffffff", 105), Style=skia.Paint.kStroke_Style, StrokeWidth=1.6)
    for iso, ctry in g.countries.items():
        col = highlight.get(iso)
        if not col and s.get("borders") is False:
            continue
        for ring in ctry["rings"]:
            p = _path(cam, ring)
            if not vis(p.getBounds()):
                continue
            if col:
                hx, a = (col if isinstance(col, tuple) else (col, 200))
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(hx, a)))
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
            else:
                c.drawPath(p, edge)
    for m in ([s["move"]] if isinstance(s.get("move"), dict) else s.get("move", [])):
        if t < m.get("show", -99):
            continue
        u = min(1.0, max(0.0, (t - m["at"]) / max(0.01, m["dur"])))
        u = u * u * (3 - 2 * u)
        if m["mode"] == "plane":
            _plane(c, cam, m, u)
            continue
        isos = m.get("iso") or list(g.countries)
        for n, iso in enumerate(isos):
            col = m.get("color") or TINT[(n * 5 + len(g.countries[iso]["rings"])) % len(TINT)]
            for ring in g.countries[iso]["rings"]:
                p = _path(cam, _moved(ring, m["mode"], u, iso, m.get("k", {})))
                b = p.getBounds()
                if not vis(b):
                    continue
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(col, m.get("alpha", 225))))
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=3 if m.get("iso") else 1.4))
    if s.get("areas"):
        _areas(c, cam, t, s["areas"])
    if s.get("fire"):
        _fire(c, cam, t, s["fire"])

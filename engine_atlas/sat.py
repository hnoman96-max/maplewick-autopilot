"""Satellite base map (NASA Blue Marble) with data fields and moving countries, for "what if ... every country" Shorts.

In a flat spec: "sat": {
  "field": (name, from, to, at, dur, color, alpha)   name = "flood" (metres) or "coast" (km); area below the moving value is painted
  "move": {"mode": "anti" | "scale", "iso": [..] or None for all, "at": s, "dur": s, "k": {iso: area share}, "color": hex or None}
     "show": s = not drawn before this moment
     anti  = every point goes to the exact opposite side of the Earth; scale = shrink or grow around the country's own middle
  "dim": 0..255 darkens the photo   "borders": False hides them }
Build the images with build_sat.py.
"""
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
        if name == "earth":
            im = skia.Image.open(os.path.join(GEO, "sat", "earth.jpg"))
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


def _middle(iso):
    r = max(Geo.get().countries[iso]["rings"], key=lambda q: np.ptp(q[:, 0]) * np.ptp(q[:, 1]) * math.cos(float(q[:, 1].mean())))
    return (float((r[:, 0].min() + r[:, 0].max()) / 2), float((r[:, 1].min() + r[:, 1].max()) / 2))


def _moved(ring, mode, u, iso, k):
    if mode == "anti":
        return np.stack([ring[:, 0] + math.pi * u, np.clip(ring[:, 1] * (1 - 2 * u), -MAXLAT, MAXLAT)], 1)
    f = 1 + (math.sqrt(k.get(iso, 1.0)) - 1) * u
    m = _middle(iso)
    return np.stack([m[0] + (ring[:, 0] - m[0]) * f, m[1] + (ring[:, 1] - m[1]) * f], 1)


def draw_sat(c, cam, t, highlight, s):
    g = Geo.get()
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#0a1c38")))
    _blit(c, cam, _load("earth"), skia.Paint(), SMOOTH)
    if s.get("dim"):
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#050b1c", s["dim"])))
    if s.get("field"):
        name, a, b, at, dur, colr, alpha = s["field"]
        u = min(1.0, max(0.0, (t - at) / max(0.01, dur)))
        v = (a + (b - a) * u * u * (3 - 2 * u)) / (0.8 if name == "coast" else 1.0)
        if v > 0.5:
            tab = [int(alpha * min(1.0, max(0.0, (v + 2 - x) / 4))) for x in range(256)]
            _field(c, cam, name, tab, colr)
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

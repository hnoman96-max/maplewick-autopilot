"""Shorts where ONE strange rule redraws the whole world map (the channel's best-performing kind), with country characters on top.

    from rulekit import *            # also gives everything of charkit
    K = shares({"BRA": 5, "DEU": 4})  # land handed out by any score: area multiplier for every country (0 = disappears)
    line("...", rule(K, at=0.0, dur=2.5), cam(...), one("BRA", ...))        countries grow and shrink
    line("...", rulers("pop5", at=0.0, dur=2.5), cam(...))                  land goes to the nearest of a few capitals (points.json)
"""
import json
import os

from charkit import *  # noqa: F401,F403
from charkit import GEO_DIR

AREA = json.load(open(os.path.join(GEO_DIR, "area_km2.json")))
LAND = sum(v for k, v in AREA.items() if k != "ATA")


def shares(score):
    """{iso: score} -> {iso: new area / old area} for every country on the map; no score = the country vanishes"""
    t = sum(score.values())
    return {k: max(1e-6, score.get(k, 0) / t * LAND / v) for k, v in AREA.items() if k != "ATA"}


def rule(K, at=-9, dur=1.0, iso=None, color=None, dim=95, show=-99):
    return {"sat": {"dim": dim, "borders": False, "move": {"mode": "scale", "at": at, "dur": dur, "iso": iso or list(K), "color": color, "k": K, "show": show}}}


def rulers(name, at=-9, dur=1.0, only=None, rest=40, alpha=190, dim=60):
    return {"sat": {"dim": dim, "zones": {"set": name, "at": at, "dur": dur, "alpha": alpha, **({"only": only, "rest": rest} if only else {})}}}


def sea(at=-9, dur=1.0, only=None, rest=25, alpha=185, dim=30):
    """every piece of sea goes to the nearest country; only = [names as in assets/geo/sat/seaown.json]"""
    return {"sat": {"dim": dim, "sea": {"at": at, "dur": dur, "alpha": alpha, **({"only": only, "rest": rest} if only else {})}}}


def paint(*areas, dim=95, **more):
    """countries or regions (assets/geo/areas.json) coloured on a word: paint(("GRL", B, "@greenland"), ("WA", R, 0.1)); more = other map parts (field=...)"""
    return {"sat": {"dim": dim, "areas": [(a, b, q) for a, b, q in areas], **more}}


def go_to(a, b, move=3.0):
    """camera from a=(lon, lat, scale) to b in `move` seconds"""
    return {"cam": [a, b], "move": move}


def tags(*p):
    """place names on the map: (lon, lat, text, at)"""
    return {"labels": list(p)}


def _unit_area(iso):
    """area of a character whose longest side is 1"""
    import numpy as np
    from chars import body
    b = body(iso)
    n = 300
    import skia
    sf = skia.Surface(n, n)
    c = sf.getCanvas()
    c.translate(n / 2, n / 2)
    c.scale(n, n)
    c.drawPath(b["path"], skia.Paint(Color=0xFFFFFFFF))
    a = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    return float((a[:, :, 3] > 127).mean())


def sized(spots, km2, px=60, grow=None, **k):
    """characters in true relative size. spots = {iso: (x, y)}, km2 = {iso: million km2}, px = pixels per 1,000 km.
    grow = (at, dur): they start at today's size. k = {iso: dict(say=..., mood=...)}"""
    import math
    out = []
    for iso, (x, y) in spots.items():
        u = _unit_area(iso)
        s = px * math.sqrt(km2[iso] / u)
        q = {"iso": iso, "x": x, "y": y, "size": s, "at": 0, "mood": "happy", **k.get(iso, {})}
        if grow:
            q["size"] = (px * math.sqrt(AREA.get(iso, 130000) / 1e6 / u), s, *grow)
        if q.get("say"):
            from chars import body
            q.setdefault("say_at", 0.4)
            q.setdefault("bub", (0, max(-body(iso)["box"].height() * s / 2 - 125 - 36 * q["say"].count("\n"), (110 if WIDE else 560) - y)))
        out.append(q)
    return {"chars": out}

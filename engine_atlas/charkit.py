"""Short way to write a character Short. A story.py is only:

    from charkit import *
    S = [line("Spoken text.", one("ITA", "OLD HABIT.", "smug", at=0, say_at="@kicking"), big("26%", "@quarter", "below sea level")), ...]
    HOOK = [...]; META = meta(title, desc, sources, tags, cover, (line, off)); I18N = names(es=(title, desc), ...)
    go(globals(), "135-hide-and-seek")

Times can be seconds or "@word": the moment that word is spoken (estimated from the text, about 17 characters a second).
one / duo / trio place and size the characters so that they stay under the headline and above the captions (y 1560).
"""
import math
import os

import numpy as np

from chars import body
from maps import GEO as GEO_DIR, Geo
from short_kit import WHOOSH_IN, WHOOSH_OUT, setup

Y, R, B, G, O, W = "#ffd166", "#ff4d5e", "#4fb3ff", "#7bd88f", "#ff8a3d", "#ffffff"
POP = "el:made in code: cartoon pop|0.3"


def _fit(iso, w, h):
    b = body(iso)["box"]
    return min(w / b.width(), h / b.height()), b


WIDE = bool(os.environ.get("ATLAS_LANDSCAPE"))   # 16:9 long videos: characters beside each other, bubbles may go higher
MID = (960, 590) if WIDE else (540, 1050)


def who(iso, say=None, mood="happy", x=MID[0], y=MID[1], w=900, h=620 if WIDE else 720, at=0, say_at=0.4, scale=1.0, **k):
    """one character fitted into a w x h box; to=(share, at, dur) shrinks or grows it to that share of its size"""
    s, b = _fit(iso, w, h)
    s *= scale
    grown = 1.0
    q = {"iso": iso, "x": x, "y": y, "size": s, "at": at, "mood": mood, **k}
    if "to" in q:
        f, a, d = q.pop("to")
        q["size"] = (s, s * f, a, d)
        grown = max(1.0, f)   # the bubble sits above the grown body
    if say:
        q.update(say=say, say_at=say_at)
        top = b.height() * s * grown / 2
        q.setdefault("bub", (0, max(-top - 125 - 36 * say.count("\n"), (110 if WIDE else 560) - y)))
    return {"chars": [q]}


def one(iso, say=None, mood="happy", **k):
    return who(iso, say, mood, **k)


def _place(items, spots):
    """spots: (x, y, w, h) for each character"""
    out = []
    for it, (x, y, w, h) in zip(items, spots):
        it = dict(it)
        out.append(who(it.pop("iso"), it.pop("say", None), it.pop("mood", "happy"), **{"x": x, "y": y, "w": w, "h": h, **it})["chars"][0])
    return {"chars": out}


def _best(items, layouts, row):
    """the layout that shows the smallest character biggest"""
    def least(sp):
        v = []
        for it, (_x, _y, w, h) in zip(items, sp):
            s, b = _fit(it["iso"], w, h)
            v.append(s * s * b.width() * b.height())
        return min(v)
    return _place(items, layouts[0] if row else max(layouts, key=least))


def duo(a, b, y=0, row=False):
    if WIDE:
        return _place((a, b), [(560, 620 + y, 700, 560), (1360, 620 + y, 700, 560)])
    return _best((a, b), [[(285, 1080 + y, 500, 640), (795, 1110 + y, 500, 640)], [(350, 870 + y, 660, 370), (730, 1310 + y, 660, 370)]], row)


def trio(a, b, c, y=0, row=False):
    if WIDE:
        return _place((a, b, c), [(360, 640 + y, 480, 500), (960, 640 + y, 480, 500), (1560, 640 + y, 480, 500)])
    return _best((a, b, c), [[(190, 1090 + y, 345, 560), (540, 1120 + y, 345, 560), (888, 1090 + y, 345, 560)],
                             [(275, 860 + y, 500, 340), (805, 880 + y, 500, 340), (540, 1310 + y, 620, 350)]], row)


def ch(iso, say=None, mood="happy", **k):
    return {"iso": iso, "say": say, "mood": mood, **k}


def big(s, at=0.5, sub=None, col=Y):
    return {"text": [("big", s, at, col)] + ([("sub", sub, at, W)] if sub else [])}


def pill(s, at=0.5, col=Y):
    return {"text": [("pill", s, at, col)]}


def title(s, at=0.1, col=Y):
    return {"text": [("title", s, at, col)]}


def cam(lon, lat, k, k2=None):
    return {"cam": [(lon, lat, k), (lon, lat, k2 or k * 1.12)]}


def _auto(iso):
    r = max(Geo.get().countries[iso]["rings"], key=len)
    lon, lat = math.degrees((r[:, 0].min() + r[:, 0].max()) / 2), math.degrees((r[:, 1].min() + r[:, 1].max()) / 2)
    k = min(4200, max(660, 420 / max(0.02, float(np.ptp(r, axis=0).max()))))
    top = 2.64 - 980 / k    # keep the edge of the map out of the picture
    my = max(-top, min(top, math.log(math.tan(math.pi / 4 + math.radians(max(-80, min(80, lat))) / 2))))
    return lon, math.degrees(2 * math.atan(math.exp(my)) - math.pi / 2), k


def line(text, *parts):
    low = text.lower()

    def tm(v):
        if isinstance(v, str) and v.startswith("@"):
            i = low.find(v[1:].lower())
            assert i >= 0, (v, text)
            return round(0.1 + i / 17.0, 2)
        return v

    sp = {"flat": {"sat": {"dim": 105}}, "chars": [], "text": []}
    for p in parts:
        for k, v in p.items():
            if k in ("chars", "text", "labels", "flags"):
                sp.setdefault(k, []).extend(v)
            elif k in ("cam", "move"):
                sp["flat"][k] = v
            elif k == "sat":
                sp["flat"]["sat"] = {**v, "areas": [(a, b, tm(q)) for a, b, q in v["areas"]]} if "areas" in v else v
                for m in ("move", "zones", "sea"):   # rule(K, "@word"): the map changes on a spoken word
                    if isinstance(v.get(m), dict) and isinstance(v[m].get("at"), str):
                        sp["flat"]["sat"] = {**sp["flat"]["sat"], m: {**v[m], "at": tm(v[m]["at"])}}
    for q in sp["chars"]:
        for k in ("at", "say_at", "hat_at", "say_dur"):
            if k in q:
                q[k] = tm(q[k])
        if "say2" in q:
            q["say2"] = (q["say2"][0], tm(q["say2"][1]))
        if "mood2" in q:
            q["mood2"] = (q["mood2"][0], tm(q["mood2"][1]))
        if isinstance(q["size"], tuple):
            q["size"] = (q["size"][0], q["size"][1], tm(q["size"][2]), q["size"][3])
        if "slide" in q:
            q["slide"] = (*q["slide"][:2], tm(q["slide"][2]), q["slide"][3])
    if any(x[0] in ("big", "title") for x in sp["text"]) and not WIDE:   # bubbles stay clear of the headline
        low_y = 575 if any(x[0] == "sub" for x in sp["text"]) else 530
        for q in sp["chars"]:
            if q.get("say") and q["bub"][1] < 0:
                q["bub"] = (q["bub"][0], max(q["bub"][1], low_y + 36 * q["say"].count("\n") - q["y"]))
    sp["text"] = [(a, b, tm(c), *d) for a, b, c, *d in sp["text"]]
    if "labels" in sp:
        sp["labels"] = [(a, b, c, tm(d), *e) for a, b, c, d, *e in sp["labels"]]
    if "cam" not in sp["flat"]:
        lo, la, k = _auto(sp["chars"][0]["iso"]) if sp["chars"] else (20, 20, 440)
        sp["flat"]["cam"] = [(lo, la, k), (lo, la, k * 1.12)]
    if not sp["chars"]:
        del sp["chars"]
    return text, sp


def meta(name, desc, sources, tags, cover, at):
    return {"title": name, "desc": desc, "sources": sources + " Flags: flag-icons (MIT). Satellite image: NASA Blue Marble.", "tags": tags,
            "cover": {"line": at[0], "off": at[1], "text": cover, "red": 1, "hl_color": Y, "clean": True}}


def names(**k):
    return {a: {"title": t, "desc": d} for a, (t, d) in k.items()}


def go(g, d, music=((0, "curious"), (4, "drive")), emphasis=()):
    S = g["S"]
    for q in S[0][1].get("chars", []):   # the two-line HOOK headline is added later: keep the first bubbles under it
        if q.get("say") and q["bub"][1] < 0:
            q["bub"] = (q["bub"][0], max(q["bub"][1], 565 + 55 * q["say"].count("\n") - q["y"]))
    fx = [(0, 0.0, WHOOSH_IN, 0.7), (len(S) - 1, 0.0, WHOOSH_OUT, 0.5)]
    for i, (_t, sp) in enumerate(S):
        T = sorted({round(max(0.05, q[k]), 2) for q in sp.get("chars", []) for k in ("at", "say_at", "hat_at") if q.get(k) and (k != "say_at" or q.get("say"))})
        last = -1
        for a in T:
            if a - last > 0.25:
                fx.append((i, a, POP, 0.8))
                last = a
    setup(g, slug="atlas-" + d, title=g["META"]["title"], seed=300 + int(d[:3]), music=list(music), sfx=fx, emphasis=set(emphasis))

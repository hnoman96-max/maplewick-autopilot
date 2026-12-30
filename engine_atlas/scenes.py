"""Declarative map scenes for long-form (16:9) and Shorts: a shot is a dict, rendered by `render_spec`.

spec keys (all optional except cam):
  cam: (lon, lat, zoom) or [(lon,lat,zoom), (lon,lat,zoom)] to move between two cameras over the shot
  cx: horizontal centre of the globe as a fraction of W (long-form puts the map right, text left)
  hl: {iso: color or (color, alpha)}     colors: {iso: color}   dim: 0..1
  rivers: [names]  river_glow: 0..1      cities: [(iso, min_pop, labels)]  cities_in: seconds to reveal
  circle: (lon, lat, radius_km, color)   band: (lat_bottom, lat_top, lon_from, lon_to, color, clip_iso)
  night: True                            snow: True
  text: [("big"|"pill"|"title"|"sub", string, at_seconds, color)]
  counter: (from, to, fmt, at, dur)      -> big animated number
"""
import math
import os
import random

import numpy as np
import skia

from maps import C, Cam, Geo, PAL, W, H, draw_cities, draw_globe, draw_space, font, label, lerp_cam, pill, ring_path

G = Geo.get()


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _cam(spec, t, T):
    cx = W * spec.get("cx", 0.62 if W > H else 0.5)
    cy = H * spec.get("cy", 0.52 if W > H else 0.44)
    R = spec.get("R", 420 if W > H else 440)
    cams = spec["cam"]
    if isinstance(cams, tuple):
        cams = [cams, cams]
    a = Cam(*cams[0], cx=cx, cy=cy, R=R)
    b = Cam(*cams[1], cx=cx, cy=cy, R=R)
    cam = lerp_cam(a, b, ease(t / max(0.01, spec.get("move", T))))
    # constant slow drift (push-in + pan) so no shot is ever a frozen still;
    # stronger on shots with no camera move of their own. spec "drift": 0 turns it off.
    still = cams[0] == cams[1] or t > spec.get("move", T)
    d = spec.get("drift", 1.0) * (1.0 if still else 0.7)
    td = min(t, 12.0)
    cam.zoom *= 1 + 0.02 * d * td
    cam.lon += 0.5 * d * td / cam.zoom
    return cam


def great_circle(lon, lat, radius_km, n=120):
    """points of a small circle of given radius around (lon, lat), in degrees"""
    R = 6371.0
    d = radius_km / R
    la1, lo1 = math.radians(lat), math.radians(lon)
    pts = []
    for k in range(n + 1):
        b = 2 * math.pi * k / n
        la2 = math.asin(math.sin(la1) * math.cos(d) + math.cos(la1) * math.sin(d) * math.cos(b))
        lo2 = lo1 + math.atan2(math.sin(b) * math.sin(d) * math.cos(la1), math.cos(d) - math.sin(la1) * math.sin(la2))
        pts.append((math.degrees(lo2), math.degrees(la2)))
    return pts


def country_path(cam, iso):
    p = None
    for ring in G.countries[iso]["rings"]:
        p = ring_path(cam, ring, p)
    return p


def poly(cam, pts):
    p = skia.Path()
    for i, (lo, la) in enumerate(pts):
        (x, y), _ = cam.point(lo, la)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close()
    return p


def text_block(c, items, t, landscape):
    """big numbers / titles / pills stacked top-down without overlap; long-form uses the left third"""
    x = W * 0.24 if landscape else W / 2
    y = H * 0.16 if landscape else 260  # running TOP edge of the next element
    for kind, s, at, colr in items:
        if t < at:
            continue
        a = ease((t - at) / 0.35)
        if kind == "big":
            size = 140 if landscape else 190
            f = font(size)
            w = f.measureText(s)
            maxw = W * (0.42 if landscape else 0.9)
            if w > maxw:  # shrink to fit
                size = int(size * maxw / w)
                f = font(size)
                w = f.measureText(s)
            base = y + size * 0.78 + (1 - a) * 30
            c.drawString(s, x - w / 2, base, f, skia.Paint(AntiAlias=True, Color=C(PAL["ink"], int(230 * a)), Style=skia.Paint.kStroke_Style,
                                                         StrokeWidth=size * 0.14, StrokeJoin=skia.Paint.kRound_Join))
            c.drawString(s, x - w / 2, base, f, skia.Paint(AntiAlias=True, Color=C(colr or PAL["hl2"], int(255 * a))))
            y += size * 0.95
        elif kind == "sub":
            size = 54 if landscape else 64
            while font(size, "Black").measureText(s) > W * (0.42 if landscape else 0.9) and size > 30:
                size -= 4
            label(c, s, x, y + size * 0.8, font(size, "Black"), color=colr or PAL["text"], center=True)
            y += size * 1.6
        elif kind == "title":
            size = 96 if landscape else 110
            while font(size, "Black").measureText(s) > W * (0.42 if landscape else 0.9) and size > 40:
                size -= 4
            label(c, s, x, y + size * 0.8, font(size, "Black"), color=colr or PAL["text"], center=True)
            y += size * 1.25
        elif kind == "pill":
            size = 62 if landscape else 76
            while font(size, "Black").measureText(s) + size * 1.215 > W * (0.44 if landscape else 0.92) and size > 34:
                size -= 2  # shrink to fit: long pills used to run off the screen
            bg = colr or PAL["hl"]
            r, g, bl = (int(bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
            fg = PAL["ink"] if 0.299 * r + 0.587 * g + 0.114 * bl > 165 else "#ffffff"  # dark text on light pills
            pill(c, s, x, y + size * 0.85, font(size, "Black"), bg=bg, fg=fg, alpha=a)
            y += size * 1.7


def arrow_head(c, a, b, col, size):
    """triangle at b pointing from a to b"""
    d = math.dist(a, b)
    if d < 1e-3:
        return
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    p = skia.Path()
    p.moveTo(b[0] + ux * size, b[1] + uy * size)
    p.lineTo(b[0] - uy * size * 0.7, b[1] + ux * size * 0.7)
    p.lineTo(b[0] + uy * size * 0.7, b[1] - ux * size * 0.7)
    p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(col)))


def render_flat(c, spec, t, T, landscape):
    from flat import FlatCam, draw_flat, lerp_flat
    f = spec["flat"]
    cams = f["cam"] if isinstance(f["cam"], list) else [f["cam"], f["cam"]]
    pr = f.get("proj", "merc")
    mx = f.get("mix", (0.0, 0.0))
    a = FlatCam(*cams[0], cx=W * f.get("cx", 0.5), cy=H * f.get("cy", 0.5), proj=pr, mix=mx[0])
    b = FlatCam(*cams[1], cx=W * f.get("cx", 0.5), cy=H * f.get("cy", 0.5), proj=pr, mix=mx[1])
    cam = lerp_flat(a, b, ease(min(1.0, t / max(0.01, f.get("move", T)))))
    cam.scale *= 1 + 0.015 * min(t, 12.0)  # slow push-in
    hl = {k: (v if isinstance(v, tuple) else (v, 255)) for k, v in spec.get("hl", {}).items()}
    draw_flat(c, cam, t, highlight=hl, ghosts=f.get("ghosts", ()), shallow=f.get("shallow"), sat=f.get("sat"))
    for pts, col, wd, at, dur in spec.get("lines", []):
        if t >= at:
            u = ease(min(1.0, (t - at) / max(0.01, dur)))
            xy = [cam.point(lo, la)[0] for lo, la in pts]
            n = max(2, int(round(1 + (len(xy) - 1) * u)))
            pth = skia.Path(); pth.moveTo(*xy[0])
            for q in xy[1:n]:
                pth.lineTo(*q)
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=wd,
                                       StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
            if spec.get("arrow") and (spec["arrow"] is True or col in spec["arrow"]):
                arrow_head(c, xy[max(0, n - 1 - max(2, len(xy) // 6))], xy[n - 1], col, 44)
    for (lo, la, col, at) in spec.get("dots", []):
        if t >= at:
            (x, y), _ = cam.point(lo, la)
            c.drawCircle(x, y, 17, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
            c.drawCircle(x, y, 13, skia.Paint(AntiAlias=True, Color=C(col)))
    for lab in spec.get("labels", []):
        lo, la, s, at = lab[:4]   # optional 5th value: when the label goes away
        if t >= at and (len(lab) < 5 or t < lab[4]):
            (x, y), _ = cam.point(lo, la)
            pill(c, s, x, y - 30, font(48 if landscape else 56, "Black"), bg="#1f2c4c", alpha=ease(min(1.0, (t - at) / 0.3)))
    if spec.get("chars"):
        from chars import draw_chars, draw_flags
        draw_flags(c, spec.get("flags", []), t)
        draw_chars(c, spec["chars"], t)
    if not os.environ.get("ATLAS_COVER_CLEAN"):
        text_block(c, spec.get("text", []), t, landscape)


def render_peaks(c, spec, t):
    """two mountains against sea level; at `drop` the second slides down to stand on the first one's base
    spec["peaks"] = {"items": [(name, km below sea, km above sea, color, "label")], "drop": s or None}"""
    pk = spec["peaks"]
    sea, km = H * 0.535, H * 0.039
    sky, deep = skia.Paint(Color=C("#0b1020")), skia.Paint(Color=C("#123a66"))
    c.drawRect(skia.Rect(0, 0, W, sea), sky)
    c.drawRect(skia.Rect(0, sea, W, H), deep)
    u = ease((t - pk["drop"]) / 1.4) if pk.get("drop") is not None and t > pk["drop"] else 0.0
    floor = pk["items"][0][1]
    c.drawRect(skia.Rect(0, sea + floor * km, W, H), skia.Paint(Color=C("#0a1d38")))
    for i, (name, below, above, col, lab) in enumerate(pk["items"]):
        x = W * (0.29 + 0.42 * i)
        g = ease(min(1.0, max(0.0, t - 0.15 * i) / 0.9))
        dy = floor * km * u if i else 0.0
        base, top = sea + below * km + dy, sea - above * km + dy
        top = base + (top - base) * g
        hw = W * (0.23 if i == 0 else 0.17)
        m = skia.Path()
        m.moveTo(x - hw, base)
        for dx, f in ((-0.62, 0.42), (-0.44, 0.52), (-0.2, 0.83), (0.0, 1.0), (0.17, 0.86), (0.38, 0.6), (0.6, 0.44), (1.0, 0.0)):
            m.lineTo(x + dx * hw, base + (top - base) * f)
        m.close()
        c.drawPath(m, skia.Paint(AntiAlias=True, Color=C(col)))
        a = ease((t - 0.8) / 0.4) if t > 0.8 else 0.0
        if a:
            pill(c, name, x, top - 118, font(46, "Black"), bg="#1f2c4c", alpha=a)
            pill(c, lab, x, top - 40, font(46, "Black"), bg=PAL["hl2"], fg="#0b1020", alpha=a)
    c.drawLine(0, sea, W, sea, skia.Paint(AntiAlias=True, Color=C("#4fb3ff"), StrokeWidth=5, PathEffect=skia.DashPathEffect.Make([22, 14], 0)))
    label(c, "SEA LEVEL", W * 0.53, sea + 46, font(32, "Black"), color="#4fb3ff", center=True)
    if not os.environ.get("ATLAS_COVER_CLEAN"):
        text_block(c, spec.get("text", []), t, W > H)


def render_spec(c, spec, t, T, frame=0):
    if "peaks" in spec:
        return render_peaks(c, spec, t)
    if "flat" in spec:
        draw_space(c, t)
        return render_flat(c, spec, t, T, W > H)
    landscape = W > H
    cam = _cam(spec, t, T)
    draw_space(c, t)
    hl = dict(spec.get("hl", {}))
    draw_globe(c, cam, t, highlight=hl, rivers=spec.get("rivers"), river_glow=spec.get("river_glow", 0.0),
               colors=spec.get("colors"), hl_pulse=spec.get("pulse", False), graticule=not spec.get("night"))
    if spec.get("night"):
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#03040a", 205)))
    if "band" in spec:
        lat0, lat1, lo0, lo1, colr, clip_iso = spec["band"]
        u = ease(t / 1.0)
        top = lat0 + (lat1 - lat0) * u
        pts = ([(lo, top) for lo in np.linspace(lo0, lo1, 60)] + [(lo1, la) for la in np.linspace(top, lat0, 12)] +
               [(lo, lat0) for lo in np.linspace(lo1, lo0, 40)] + [(lo0, la) for la in np.linspace(lat0, top, 12)])
        c.save()
        cp = country_path(cam, clip_iso) if clip_iso else None
        if cp is not None:
            c.clipPath(cp, doAntiAlias=True)
        c.drawPath(poly(cam, pts), skia.Paint(AntiAlias=True, Color=C(colr, 215)))
        c.restore()
    if "poly" in spec:  # free polygon in lon/lat, optionally clipped to a country, optionally with its first edge drawn as a line
        pts, colr, clip_iso, edge = spec["poly"]
        c.save()
        cp = country_path(cam, clip_iso) if clip_iso else None
        if cp is not None:
            c.clipPath(cp, doAntiAlias=True)
        c.drawPath(poly(cam, pts), skia.Paint(AntiAlias=True, Color=C(colr, int(215 * ease(t / 0.8)))))
        c.restore()
        if edge:
            u = ease(t / 1.0)
            (x0, y0), _ = cam.point(*pts[0])
            (x1, y1), _ = cam.point(*pts[1])
            c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, skia.Paint(AntiAlias=True, Color=C("#ff4d5e"), StrokeWidth=7,
                                                                             StrokeCap=skia.Paint.kRound_Cap))
    if "circle" in spec:
        lo, la, rkm, colr = spec["circle"]
        u = ease(t / 1.2)
        pts = great_circle(lo, la, rkm * u)
        pth = poly(cam, pts)
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=C(colr, 60)))
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=C(colr), Style=skia.Paint.kStroke_Style, StrokeWidth=6,
                                   PathEffect=skia.DashPathEffect.Make([22, 14], t * 30)))
    for ln in spec.get("lines", []):  # (pts[(lon,lat)...], color, width, at, dur): polyline drawn progressively
        pts, col, wd, at, dur = ln
        if t >= at:
            u = ease(min(1.0, (t - at) / max(0.01, dur)))
            xy = [cam.point(lo, la)[0] for lo, la in pts]
            seg = [((xy[i], xy[i + 1])) for i in range(len(xy) - 1)]
            L = [math.dist(a_, b_) for a_, b_ in seg]
            tot, acc = sum(L) * u, 0.0
            pth = skia.Path(); pth.moveTo(*xy[0])
            for (a_, b_), l_ in zip(seg, L):
                if acc + l_ <= tot:
                    pth.lineTo(*b_); acc += l_
                else:
                    f = (tot - acc) / max(1e-6, l_)
                    pth.lineTo(a_[0] + (b_[0] - a_[0]) * f, a_[1] + (b_[1] - a_[1]) * f); break
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=wd,
                                       StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    for (lo, la, col, at) in spec.get("dots", []):  # pulsing marker dots (screen-size), for places too small for the map data
        if t >= at:
            (x, y), vis = cam.point(lo, la)
            if vis:
                u = ease(min(1.0, (t - at) / 0.4))
                r = 14 * u + 3 * math.sin(t * 4.0) * u
                c.drawCircle(x, y, r + 9, skia.Paint(AntiAlias=True, Color=C(col, 70)))
                c.drawCircle(x, y, r + 3, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
                c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(col)))
    for iso, minp, nlab in spec.get("cities", []):
        appear = ease(t / spec.get("cities_in", 1.5))
        draw_cities(c, cam, G.cities_of(iso, minp), t, appear=appear, scale=spec.get("city_scale", 0.8),
                    color="#fff1c8" if spec.get("night") else None, labels=nlab, label_font=font(44 if landscape else 46, "Black"))
    if spec.get("snow"):
        rr = random.Random(5)
        for k in range(160):
            x = rr.uniform(0, W)
            y = (rr.uniform(0, H) + t * rr.uniform(80, 220)) % H
            c.drawCircle(x, y, rr.uniform(2, 5), skia.Paint(AntiAlias=True, Color=C("#ffffff", 200)))
    for lab in spec.get("labels", []):  # (lon, lat, text, at)
        lo, la, s, at = lab
        if t >= at:
            (x, y), v = cam.point(lo, la)
            if v:
                pill(c, s, x, y - 30, font(48 if landscape else 56, "Black"), bg="#1f2c4c", alpha=ease((t - at) / 0.3))
    if "counter" in spec:
        a, b, fmt, at, dur = spec["counter"]
        if t >= at:
            v = a + (b - a) * ease((t - at) / dur)
            text_block(c, [("big", fmt.format(v), at, PAL["hl2"])], t, landscape)
            return
    if not os.environ.get("ATLAS_COVER_CLEAN"):  # thumbnails can hide in-frame cards
        text_block(c, spec.get("text", []), t, landscape)

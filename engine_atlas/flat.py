"""Flat (Mercator) world map for map-projection explainers, plus 'true size' ghost overlays.

FlatCam(lon, lat, scale, cx, cy): centre of view and pixels per radian of longitude.
draw_flat(c, cam, t, highlight, ghosts): ocean, land, borders, highlighted countries, and ghosts:
  ghost = {"iso": "GRL", "dlon": deg, "dlat": deg, "color": hex, "at": s, "dur": s}
  The country's outline is shifted on the sphere by (dlon, dlat) over [at, at+dur] and re-projected, so its
  Mercator size shrinks or grows the way its true size would appear at the new latitude.
"""
import math

import numpy as np
import skia

from maps import C, PAL, Geo, H, W

MAXLAT = math.radians(82.0)


def merc_y(phi):
    phi = np.clip(phi, -MAXLAT, MAXLAT)
    return np.log(np.tan(np.pi / 4 + phi / 2))


def gall_y(phi):  # Gall-Peters (equal-area cylindrical, standard parallels 45 deg): x = lam cos45, y = sin(phi) / cos45
    return 1.41421356 * np.sin(phi)


class FlatCam:
    def __init__(self, lon=0.0, lat=20.0, scale=300.0, cx=W / 2, cy=H / 2, proj="merc", mix=0.0):
        self.lon, self.lat, self.scale, self.cx, self.cy, self.proj, self.mix = lon, lat, scale, cx, cy, proj, mix

    def _y(self, phi):
        if self.proj == "gall":
            return gall_y(phi)
        if self.mix:  # morph Mercator -> Gall-Peters
            return merc_y(phi) * (1 - self.mix) + gall_y(phi) * self.mix
        return merc_y(phi)

    def project(self, ll):  # ll: (N,2) radians
        lam = ll[:, 0] - math.radians(self.lon)
        lam = (lam + np.pi) % (2 * np.pi) - np.pi
        k = 0.7071 if self.proj == "gall" else (1 - 0.2929 * self.mix)
        x = self.cx + lam * self.scale * k
        y = self.cy - (self._y(ll[:, 1]) - self._y(np.array([math.radians(self.lat)]))[0]) * self.scale
        return np.stack([x, y], 1)

    def point(self, lon, lat):
        p = self.project(np.radians(np.array([[lon, lat]])))[0]
        return (p[0], p[1]), True


def lerp_flat(a, b, u):
    u = u * u * (3 - 2 * u)
    return FlatCam(a.lon + (b.lon - a.lon) * u, a.lat + (b.lat - a.lat) * u,
                   math.exp(math.log(a.scale) + (math.log(b.scale) - math.log(a.scale)) * u), a.cx, a.cy, a.proj,
                   a.mix + (b.mix - a.mix) * u)


def _period(cam):
    k = 0.7071 if cam.proj == "gall" else (1 - 0.2929 * cam.mix)
    return 2 * np.pi * cam.scale * k


def _path(cam, ring):
    """ring -> skia.Path; rings that cross the 180th meridian are unwrapped and drawn on both sides of the map edge"""
    pts = cam.project(ring)
    per = _period(cam)
    x = pts[:, 0].copy()
    dx = np.diff(x)
    jumps = np.where(np.abs(dx) > per / 2)[0]
    p = skia.Path()
    if len(jumps):
        corr = np.zeros_like(x)
        for j in jumps:
            corr[j + 1:] -= np.sign(dx[j]) * per
        x = x + corr
        shifts = [0.0, per] if x.mean() < cam.cx else [0.0, -per]
    else:
        shifts = [0.0]
    for sh in shifts:
        p.moveTo(x[0] + sh, pts[0, 1])
        for xx, yy in zip(x[1:] + sh, pts[1:, 1]):
            p.lineTo(xx, yy)
        p.close()
    return p


def shift_ring(ring, dlon, dlat):
    """rotate a ring on the sphere: move it dlat degrees in latitude (around the ring's own meridian) and dlon in longitude"""
    lon, lat = ring[:, 0], ring[:, 1]
    x, y, z = np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)
    lon0 = float(np.mean(lon))
    # rotate into frame where the ring's mean meridian is 0
    ca, sa = math.cos(-lon0), math.sin(-lon0)
    x, y = x * ca - y * sa, x * sa + y * ca
    # rotate about the y axis by -dlat (moves points along the meridian)
    a = math.radians(-dlat)
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    ca, sa = math.cos(lon0 + math.radians(dlon)), math.sin(lon0 + math.radians(dlon))
    x, y = x * ca - y * sa, x * sa + y * ca
    return np.stack([np.arctan2(y, x), np.arcsin(np.clip(z, -1, 1))], 1)


def draw_shallow(c, cam, metres, colr, alpha, box=None):
    """tint every sea area SHALLOWER than `metres`: fill the view (or a lon/lat outline), then paint the deeper sea back over it"""
    g = Geo.get()
    c.save()
    if box:  # limit the tint to an outline [(lon, lat), ...]
        p = skia.Path()
        q = [cam.point(lo, la)[0] for lo, la in box]
        p.moveTo(*q[0])
        for xy in q[1:]:
            p.lineTo(*xy)
        p.close()
        c.clipPath(p, doAntiAlias=True)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C(colr, alpha)))
    deep = skia.Paint(AntiAlias=True, Color=C(PAL["ocean"]))
    for poly in g.depth(metres):
        p = skia.Path()
        for ring in poly:
            p.addPath(_path(cam, ring))
        b = p.getBounds()
        if b.right() < 0 or b.left() > W or b.bottom() < 0 or b.top() > H:
            continue
        p.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(p, deep)
    c.restore()


def draw_flat(c, cam, t=0.0, highlight=None, ghosts=(), borders=True, shallow=None, sat=None):
    g = Geo.get()
    highlight = highlight or {}
    if sat is not None:
        from sat import draw_sat
        draw_sat(c, cam, t, highlight, sat)
        return draw_ghosts(c, cam, t, ghosts)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C(PAL["ocean"])))
    if shallow:  # (metres, color, at, dur, [(lon, lat), ...] or None)
        m, colr, at, dur, box = shallow[:5]
        u = min(1.0, max(0.0, (t - at) / max(0.01, dur)))
        if len(shallow) > 5:  # sixth value: when the sea comes back
            u *= 1 - min(1.0, max(0.0, (t - shallow[5]) / max(0.01, dur)))
        if u > 0:
            draw_shallow(c, cam, m, colr, int(235 * u * u * (3 - 2 * u)), box)
    # graticule
    gp = skia.Paint(AntiAlias=True, Color=C(PAL["grat"]), StrokeWidth=1.5, Style=skia.Paint.kStroke_Style)
    for la in range(-80, 81, 20):
        (_, y), _ = cam.point(cam.lon, la)
        c.drawLine(0, y, W, y, gp)
    for lo in range(-180, 181, 30):
        (x, y0), _ = cam.point(lo, -82)
        (_, y1), _ = cam.point(lo, 82)
        c.drawLine(x, y0, x, y1, gp)
    land = skia.Paint(AntiAlias=True, Color=C(PAL["land"]))
    edge = skia.Paint(AntiAlias=True, Color=C(PAL["border"], 160), Style=skia.Paint.kStroke_Style, StrokeWidth=1.2)
    for iso, ctry in g.countries.items():
        col = highlight.get(iso)
        paint = land
        if col:
            hx, a = (col if isinstance(col, tuple) else (col, 255))
            paint = skia.Paint(AntiAlias=True, Color=C(hx, a))
        for ring in ctry["rings"]:
            p = _path(cam, ring)
            c.drawPath(p, paint)
            if borders:
                c.drawPath(p, edge)
    # lakes after the countries, so the Great Lakes, Victoria etc. read as water
    lp = skia.Paint(AntiAlias=True, Color=C(PAL["ocean"]))
    le = skia.Paint(AntiAlias=True, Color=C(PAL["border"], 160), Style=skia.Paint.kStroke_Style, StrokeWidth=1.2)
    for ring in g.lakes:
        p = _path(cam, ring)
        b = p.getBounds()
        if b.right() < 0 or b.left() > W or b.bottom() < 0 or b.top() > H or max(b.width(), b.height()) < 4:
            continue
        c.drawPath(p, lp)
        if borders:
            c.drawPath(p, le)
    draw_ghosts(c, cam, t, ghosts)


def draw_ghosts(c, cam, t, ghosts):
    g = Geo.get()
    for gh in ghosts:
        if t < gh.get("show", -99):
            continue
        u = min(1.0, max(0.0, (t - gh.get("at", 0.0)) / gh.get("dur", 2.0)))
        u = u * u * (3 - 2 * u)
        col = gh.get("color", PAL["hl"])
        for ring in g.countries[gh["iso"]]["rings"]:
            r2 = shift_ring(ring, gh.get("dlon", 0.0) * u, gh.get("dlat", 0.0) * u)
            p = _path(cam, r2)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(col, 215)))
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=3))


def continent(name):
    return [iso for iso, v in Geo.get().countries.items() if v.get("continent") == name]

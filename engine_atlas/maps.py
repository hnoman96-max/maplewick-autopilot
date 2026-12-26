"""Atlas map engine: an orthographic globe drawn with skia from Natural Earth (public domain) data.

The camera is (lon, lat, zoom): the globe is centred on lon/lat; zoom 1 shows the whole globe at
GLOBE_R px radius, larger values dive into a region. Countries, rivers, lakes and real city points
(with populations) can be highlighted, labelled and animated.
"""
import json
import math
import os

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(os.path.dirname(HERE), "assets", "geo")
W, H = (1920, 1080) if os.environ.get("ATLAS_LANDSCAPE") else (1080, 1920)

PAL = {
    "space": "#070b1a", "space2": "#101a3a", "ocean": "#13325c", "ocean2": "#0d2648", "land": "#e9dcc0",
    "land2": "#d8c8a6", "border": "#8a7a62", "hl": "#ff8a3d", "hl2": "#ffd166", "river": "#4fb3ff",
    "text": "#ffffff", "ink": "#0b1020", "grat": "#1d4372", "red": "#ff4d5e", "green": "#7bd88f",
}


def C(h, a=255):
    h = h.lstrip("#")
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


# ------------------------------------------------------------------ data

class Geo:
    _inst = None

    @classmethod
    def get(cls):
        if cls._inst is None:
            cls._inst = Geo()
        return cls._inst

    def __init__(self):
        self.countries = {}  # ISO_A3 -> {name, rings:[np.array(lon,lat)], pop, continent}
        d = json.load(open(os.path.join(GEO, "ne_50m_admin_0_countries.geojson")))
        for f in d["features"]:
            p = f["properties"]
            iso = p.get("ADM0_A3") or p.get("ISO_A3")
            rings = []
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for poly in polys:
                for ring in poly[:1]:  # outer rings only
                    rings.append(np.radians(np.array(ring, dtype=np.float64)))
            self.countries[iso] = {"name": p.get("NAME"), "rings": rings, "pop": p.get("POP_EST"),
                                   "continent": p.get("CONTINENT"), "label": (p.get("LABEL_X"), p.get("LABEL_Y"))}
        # small places from Natural Earth 10m: Saint Martin, Ceuta, Melilla, Saibai, Boigu
        x = json.load(open(os.path.join(GEO, "extra_10m.json")))
        for iso, rs in x.get("new", {}).items():  # ESX = Ceuta and Melilla, drawn after Morocco
            self.countries[iso] = {"name": iso, "rings": [np.radians(np.array(r, dtype=np.float64)[:, :2]) for r in rs],
                                   "pop": 0, "continent": None, "label": (None, None)}
        for iso, rs in x["replace"].items():
            self.countries[iso]["rings"] = [np.radians(np.array(r, dtype=np.float64)[:, :2]) for r in rs]
        for iso, rs in x["add"].items():
            self.countries[iso]["rings"] += [np.radians(np.array(r, dtype=np.float64)[:, :2]) for r in rs]
        for iso, rs in x.get("swap", {}).items():  # swap one island of a country (Reunion) for its detailed outline
            for r in rs:
                r = np.radians(np.array(r, dtype=np.float64)[:, :2])
                m = r.mean(0)
                self.countries[iso]["rings"] = [q for q in self.countries[iso]["rings"] if np.abs(q.mean(0) - m).max() > 0.01] + [r]
        for iso in ("LSO", "SMR", "VAT"):  # countries inside a country: draw after the one around them
            self.countries[iso] = self.countries.pop(iso)
        self.rivers = []
        d = json.load(open(os.path.join(GEO, "ne_50m_rivers_lake_centerlines.geojson")))
        for f in d["features"]:
            g = f["geometry"]
            lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
            for ln in lines:
                self.rivers.append((f["properties"].get("name"), np.radians(np.array(ln, dtype=np.float64))))
        self.lakes = []
        d = json.load(open(os.path.join(GEO, "ne_50m_lakes.geojson")))
        for f in d["features"]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for poly in polys:
                self.lakes.append(np.radians(np.array(poly[0], dtype=np.float64)))
        self.cities = []
        d = json.load(open(os.path.join(GEO, "ne_10m_populated_places_simple.geojson")))
        for f in d["features"]:
            p = f["properties"]
            self.cities.append({"name": p.get("name"), "pop": p.get("pop_max") or 0, "iso": p.get("adm0_a3"),
                                "lon": math.radians(p["longitude"]), "lat": math.radians(p["latitude"]),
                                "capital": p.get("featurecla", "").startswith("Admin-0 capital")})

    def depth(self, metres):
        """Natural Earth 10m bathymetry: polygons (outer ring + holes) of sea DEEPER than 200 or 2000 m"""
        if not hasattr(self, "_depth"):
            d = json.load(open(os.path.join(GEO, "depth_10m.json")))
            self._depth = {int(k): [[np.radians(np.array(r, dtype=np.float64)) for r in poly] for poly in v]
                           for k, v in d.items()}
        return self._depth[metres]

    def cities_of(self, iso, min_pop=0):
        return [c for c in self.cities if c["iso"] == iso and c["pop"] >= min_pop]


# ------------------------------------------------------------------ projection

class Cam:
    def __init__(self, lon=0.0, lat=0.0, zoom=1.0, cx=W / 2, cy=H * 0.46, R=440):
        self.lon, self.lat, self.zoom, self.cx, self.cy, self.R = lon, lat, zoom, cx, cy, R

    @property
    def r(self):
        return self.R * self.zoom

    def project(self, lonlat):
        """lonlat: (N,2) radians -> (N,2) px, visible mask (orthographic)"""
        lam0, phi0 = math.radians(self.lon), math.radians(self.lat)
        lam, phi = lonlat[:, 0], lonlat[:, 1]
        cosc = math.sin(phi0) * np.sin(phi) + math.cos(phi0) * np.cos(phi) * np.cos(lam - lam0)
        x = np.cos(phi) * np.sin(lam - lam0)
        y = math.cos(phi0) * np.sin(phi) - math.sin(phi0) * np.cos(phi) * np.cos(lam - lam0)
        vis = cosc > 0
        # points behind the horizon are pushed onto the rim so partial shapes close cleanly
        n = np.sqrt(x * x + y * y) + 1e-12
        x = np.where(vis, x, x / n)
        y = np.where(vis, y, y / n)
        return np.stack([self.cx + x * self.r, self.cy - y * self.r], axis=1), vis

    def point(self, lon_deg, lat_deg):
        p, v = self.project(np.radians(np.array([[lon_deg, lat_deg]])))
        return (float(p[0, 0]), float(p[0, 1])), bool(v[0])


def lerp_cam(a, b, u):
    """great-circle-ish camera move: lerp lon/lat (shortest way), zoom in log space"""
    u = u * u * (3 - 2 * u)
    dl = ((b.lon - a.lon + 180) % 360) - 180
    z = math.exp(math.log(a.zoom) + (math.log(b.zoom) - math.log(a.zoom)) * u)
    return Cam(a.lon + dl * u, a.lat + (b.lat - a.lat) * u, z, a.cx + (b.cx - a.cx) * u, a.cy + (b.cy - a.cy) * u, a.R)


def ring_path(cam, ring, path=None, min_vis=1):
    pts, vis = cam.project(ring)
    if vis.sum() < min_vis:
        return path
    # skip shapes entirely off-screen
    if pts[:, 0].max() < -50 or pts[:, 0].min() > W + 50 or pts[:, 1].max() < -50 or pts[:, 1].min() > H + 50:
        return path
    path = path or skia.Path()
    path.moveTo(*pts[0])
    for x, y in pts[1:]:
        path.lineTo(x, y)
    path.close()
    return path


# ------------------------------------------------------------------ drawing

def draw_space(c, t=0.0, seed=3):
    sh = skia.GradientShader.MakeRadial((W / 2, H * 0.45), H * 0.8, [C(PAL["space2"]), C(PAL["space"])])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    rng = np.random.default_rng(seed)
    for _ in range(160):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.6, 2.2)
        tw = 0.6 + 0.4 * math.sin(t * rng.uniform(1, 3) + rng.uniform(0, 6))
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(150 * tw))))


def draw_globe(c, cam, t=0.0, highlight=None, dim_others=0.0, rivers=None, river_glow=0.0, lakes=True,
               graticule=True, hl_pulse=True, colors=None):
    """highlight: {iso: color_hex or (color_hex, alpha)}; rivers: list of river names to draw (or 'all')"""
    g = Geo.get()
    colors = colors or {}
    # atmosphere glow + ocean disc
    c.drawCircle(cam.cx, cam.cy, cam.r * 1.04, skia.Paint(AntiAlias=True, Color=C("#4fb3ff", 60),
                                                         MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, cam.r * 0.06)))
    oc = skia.GradientShader.MakeRadial((cam.cx - cam.r * 0.3, cam.cy - cam.r * 0.35), cam.r * 1.4,
                                        [C(PAL["ocean"]), C(PAL["ocean2"])])
    c.drawCircle(cam.cx, cam.cy, cam.r, skia.Paint(AntiAlias=True, Shader=oc))
    c.save()
    disc = skia.Path(); disc.addCircle(cam.cx, cam.cy, cam.r)
    c.clipPath(disc, doAntiAlias=True)
    if graticule:
        gp = skia.Paint(AntiAlias=True, Color=C(PAL["grat"], 110), Style=skia.Paint.kStroke_Style, StrokeWidth=1.2)
        for lon in range(-180, 180, 30):
            ln = np.radians(np.array([[lon, la] for la in range(-90, 91, 3)], dtype=float))
            pts, vis = cam.project(ln)
            p = skia.Path(); first = True
            for (x, y), v in zip(pts, vis):
                if v:
                    (p.moveTo if first else p.lineTo)(x, y); first = False
                else:
                    first = True
            c.drawPath(p, gp)
        for lat in range(-60, 90, 30):
            ln = np.radians(np.array([[lo, lat] for lo in range(-180, 181, 3)], dtype=float))
            pts, vis = cam.project(ln)
            p = skia.Path(); first = True
            for (x, y), v in zip(pts, vis):
                if v:
                    (p.moveTo if first else p.lineTo)(x, y); first = False
                else:
                    first = True
            c.drawPath(p, gp)
    land = skia.Paint(AntiAlias=True, Color=C(PAL["land"], int(255 * (1 - 0.45 * dim_others))))
    bord = skia.Paint(AntiAlias=True, Color=C(PAL["border"], 200), Style=skia.Paint.kStroke_Style,
                      StrokeWidth=max(0.8, min(2.4, 0.9 * cam.zoom)), StrokeJoin=skia.Paint.kRound_Join)
    hl_paths = []
    for iso, ct in g.countries.items():
        path = None
        for ring in ct["rings"]:
            path = ring_path(cam, ring, path)
        if path is None:
            continue
        if highlight and iso in highlight:
            hl_paths.append((iso, path, highlight[iso]))
            continue
        if iso in colors:
            c.drawPath(path, skia.Paint(AntiAlias=True, Color=C(colors[iso])))
        else:
            c.drawPath(path, land)
        c.drawPath(path, bord)
    for iso, path, spec in hl_paths:
        colr, a = (spec, 255) if isinstance(spec, str) else spec
        pulse = (0.85 + 0.15 * math.sin(t * 4)) if hl_pulse else 1.0
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=C(colr, int(a * pulse))))
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=C("#ffffff", 230), Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=max(1.5, min(4.5, 1.4 * cam.zoom)), StrokeJoin=skia.Paint.kRound_Join))
    if lakes:  # after highlights, so lakes inside highlighted countries stay visible
        lp = skia.Paint(AntiAlias=True, Color=C(PAL["ocean"]))
        le = skia.Paint(AntiAlias=True, Color=C("#ffffff", 120), Style=skia.Paint.kStroke_Style, StrokeWidth=1.5)
        for ring in g.lakes:
            p = ring_path(cam, ring)
            if p is not None:
                c.drawPath(p, lp)
                if cam.zoom > 3:
                    c.drawPath(p, le)
    if rivers:
        for name, ln in g.rivers:
            if rivers != "all" and name not in rivers:
                continue
            pts, vis = cam.project(ln)
            if vis.sum() < 2:
                continue
            p = skia.Path(); p.moveTo(*pts[0])
            for x, y in pts[1:]:
                p.lineTo(x, y)
            w = max(2.0, min(10.0, 1.6 * cam.zoom ** 0.8))
            if river_glow:
                c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(PAL["river"], int(160 * river_glow)), Style=skia.Paint.kStroke_Style,
                                         StrokeWidth=w * 5, StrokeCap=skia.Paint.kRound_Cap,
                                         MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 3)))
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=C(PAL["river"]), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                                     StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()
    # terminator-style shading for a 3D look
    sh = skia.GradientShader.MakeRadial((cam.cx - cam.r * 0.35, cam.cy - cam.r * 0.4), cam.r * 1.5,
                                        [C("#ffffff", 0), C("#000000", 0), C("#000000", 110)], [0, 0.55, 1])
    c.drawCircle(cam.cx, cam.cy, cam.r, skia.Paint(AntiAlias=True, Shader=sh))


def draw_cities(c, cam, cities, t=0.0, appear=1.0, scale=1.0, color=None, labels=0, label_font=None):
    """cities drawn as glowing dots sized by population (sqrt). appear 0..1 reveals biggest first."""
    if not cities:
        return
    cs = sorted(cities, key=lambda d: -d["pop"])
    n = int(len(cs) * appear + 0.999)
    maxp = max(1, cs[0]["pop"])
    font = label_font
    placed = []
    for i, ct in enumerate(cs[:n]):
        pts, vis = cam.project(np.array([[ct["lon"], ct["lat"]]]))
        if not vis[0]:
            continue
        x, y = pts[0]
        r = scale * (4 + 26 * math.sqrt(ct["pop"] / maxp)) * min(2.2, cam.zoom ** 0.4)
        colr = color or PAL["hl2"]
        c.drawCircle(x, y, r * 2.2, skia.Paint(AntiAlias=True, Color=C(colr, 70), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)))
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(colr, 235)))
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C("#ffffff", 200), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
        if i < labels and font:
            lw = font.measureText(ct["name"])
            box = (x + r + 10, y - font.getSize() * 0.8, x + r + 10 + lw, y + font.getSize() * 0.3)
            if not any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in placed):
                placed.append(box)
                label(c, ct["name"], x + r + 10, y + 12, font)


FONT = {}


def font(size, weight="Black"):
    key = (size, weight)
    if key not in FONT:
        tf = skia.Typeface.MakeFromFile(f"/usr/share/fonts/opentype/inter/Inter-{weight}.otf") or skia.Typeface("Inter")
        FONT[key] = skia.Font(tf, size)
    return FONT[key]


def label(c, s, x, y, f, color=PAL["text"], center=False, stroke=True):
    if center:
        x -= f.measureText(s) / 2
    if stroke:
        c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=C(PAL["ink"], 230), Style=skia.Paint.kStroke_Style,
                                            StrokeWidth=f.getSize() * 0.18, StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s, x, y, f, skia.Paint(AntiAlias=True, Color=C(color)))


def pill(c, s, x, y, f, bg=PAL["hl"], fg="#ffffff", center=True, alpha=1.0):
    w = f.measureText(s)
    h = f.getSize() * 1.35
    x0 = x - w / 2 - h * 0.45 if center else x
    r = skia.Rect(x0, y - h * 0.78, x0 + w + h * 0.9, y + h * 0.32)
    c.drawRoundRect(r, h / 2, h / 2, skia.Paint(AntiAlias=True, Color=C(bg, int(255 * alpha))))
    c.drawString(s, x0 + h * 0.45, y, f, skia.Paint(AntiAlias=True, Color=C(fg, int(255 * alpha))))

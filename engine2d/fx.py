"""Lighting, camera and film post for the 2D engine."""
import math
import os
import random

import numpy as np
import skia

W, H = (1920, 1080) if os.environ.get("ATLAS_LANDSCAPE") else (1080, 1920)


class Cam:
    """camera over a 1080x1920 world: centre (x, y), zoom, roll, handheld shake"""
    def __init__(self, x=540, y=960, zoom=1.0, roll=0.0, shake=0.0, seed=0):
        self.x, self.y, self.zoom, self.roll, self.shake, self.seed = x, y, zoom, roll, shake, seed

    def apply(self, c, t):
        sx = sy = 0.0
        if self.shake:
            sx = self.shake * (math.sin(t * 1.7 + self.seed) * 0.6 + math.sin(t * 4.3 + 1.3 * self.seed) * 0.4)
            sy = self.shake * (math.sin(t * 1.3 + 2 * self.seed) * 0.6 + math.sin(t * 3.7 + self.seed) * 0.4)
        # never show past the edge of the 1080x1920 set (keep a small margin for shake)
        z = max(self.zoom, 1.0)
        hw, hh = W / (2 * z) + abs(self.shake), H / (2 * z) + abs(self.shake)
        x = min(max(self.x, hw), W - hw) if hw < W / 2 else W / 2
        y = min(max(self.y, hh), H - hh) if hh < H / 2 else H / 2
        c.translate(W / 2, H / 2)
        c.rotate(self.roll + (self.shake * 0.02 * math.sin(t * 1.1 + self.seed)))
        c.scale(self.zoom, self.zoom)
        c.translate(-x - sx, -y - sy)


def cam_move(a, b, u, ease=True):
    """interpolate two (x, y, zoom) tuples"""
    if ease:
        u = u * u * (3 - 2 * u)
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


class Lighting:
    """multiply light map: ambient + additive light pools, then screen-blended glow"""
    def __init__(self, ambient):
        self.ambient = ambient
        self.lights = []

    def point(self, x, y, r, color, k=1.0):
        self.lights.append(("pt", x, y, r, color, k))
        return self

    def cone(self, x, y, ang, spread, length, color, k=1.0):
        self.lights.append(("cone", x, y, ang, spread, length, color, k))
        return self

    def rect(self, rect, color, k=1.0, blur=40):
        self.lights.append(("rect", rect, color, k, blur))
        return self

    def apply(self, surf_canvas, cam=None, t=0.0, glow=True):
        lm = skia.Surface(W, H)
        lc = lm.getCanvas()
        lc.clear(self.ambient)
        lc.save()
        if cam:
            cam.apply(lc, t)
        for L in self.lights:
            if L[0] == "pt":
                _, x, y, r, color, k = L
                cc = _scale(color, k)
                sh = skia.GradientShader.MakeRadial((x, y), r, [cc, _scale(cc, 0.35), 0xFF000000], [0, 0.45, 1])
                lc.drawCircle(x, y, r, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))
            elif L[0] == "cone":
                _, x, y, ang, spread, length, color, k = L
                p = skia.Path()
                p.moveTo(x, y)
                for a in np.linspace(ang - spread, ang + spread, 12):
                    p.lineTo(x + math.cos(math.radians(a)) * length, y + math.sin(math.radians(a)) * length)
                p.close()
                cc = _scale(color, k)
                sh = skia.GradientShader.MakeRadial((x, y), length, [cc, _scale(cc, 0.3), 0xFF000000], [0, 0.6, 1])
                lc.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus,
                                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)))
            else:
                _, rect, color, k, blur = L
                lc.drawRect(rect, skia.Paint(Color=_scale(color, k), BlendMode=skia.BlendMode.kPlus,
                                             MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)))
        lc.restore()
        img = lm.makeImageSnapshot()
        surf_canvas.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
        if glow:
            g = skia.Paint(BlendMode=skia.BlendMode.kScreen, Alpha=70,
                           ImageFilter=skia.ImageFilters.Blur(60, 60))
            surf_canvas.drawImage(img, 0, 0, skia.SamplingOptions(), g)


def _scale(color, k):
    r, g, b = skia.ColorGetR(color), skia.ColorGetG(color), skia.ColorGetB(color)
    return skia.Color(min(255, int(r * k)), min(255, int(g * k)), min(255, int(b * k)), 255)


# ---------------------------------------------------------------- film post

_GRAIN = None


def _grain_imgs():
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(7)
        _GRAIN = []
        for _ in range(6):
            n = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
            a = np.full_like(n, 255)
            arr = np.dstack([n, n, n, a])
            _GRAIN.append(skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType))
    return _GRAIN


def film(c, frame, grain=18, vignette=0.55, flicker=0.0, seed=0):
    g = _grain_imgs()[frame % 6]
    c.drawImageRect(g, skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear),
                    skia.Paint(Alpha=grain, BlendMode=skia.BlendMode.kOverlay))
    if vignette:
        sh = skia.GradientShader.MakeRadial((W / 2, H * 0.48), H * 0.68,
                                            [0x00000000, 0x00000000, skia.Color(0, 0, 0, int(255 * vignette))],
                                            [0, 0.55, 1])
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    if flicker:
        rng = random.Random(seed * 1000 + frame)
        if rng.random() < flicker:
            c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(0, 0, 0, rng.randint(40, 110))))


def fog(c, t, color=(150, 170, 200), alpha=40, y0=1100, y1=1900, seed=1):
    rng = random.Random(seed)
    for i in range(7):
        bx = rng.uniform(-200, W + 200) + math.sin(t * 0.15 + i) * 120 + t * 14 * (1 if i % 2 else -1)
        by = rng.uniform(y0, y1)
        r = rng.uniform(260, 520)
        c.drawOval(skia.Rect(bx - r * 1.6, by - r * 0.5, bx + r * 1.6, by + r * 0.5),
                   skia.Paint(AntiAlias=True, Color=skia.Color(*color, alpha),
                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 90)))


def rain(c, t, n=160, alpha=70, seed=3, rect=(0, 0, W, H), slant=0.18, speed=1900):
    rng = random.Random(seed)
    x0, y0, x1, y1 = rect
    p = skia.Paint(AntiAlias=True, Color=skia.Color(190, 205, 230, alpha), StrokeWidth=2.0,
                   StrokeCap=skia.Paint.kRound_Cap)
    hgt = y1 - y0
    for i in range(n):
        x = rng.uniform(x0, x1)
        off = rng.uniform(0, hgt)
        L = rng.uniform(30, 70)
        y = y0 + (off + t * speed * rng.uniform(0.85, 1.15)) % hgt
        c.drawLine(x, y, x + slant * L, y + L, p)


def dust(c, t, n=40, seed=5, rect=(0, 0, W, H), alpha=60):
    rng = random.Random(seed)
    x0, y0, x1, y1 = rect
    for i in range(n):
        x = x0 + (rng.uniform(0, x1 - x0) + math.sin(t * 0.3 + i) * 30) % (x1 - x0)
        y = y0 + (rng.uniform(0, y1 - y0) - t * 8 * rng.uniform(0.5, 1.5)) % (y1 - y0)
        c.drawCircle(x, y, rng.uniform(1.2, 2.8), skia.Paint(AntiAlias=True, Color=skia.Color(230, 220, 200, alpha)))


def footage(src_img, c, t, label="CAM 04", stamp="", mode="cctv", rect=None, frame=0):
    """draw a rendered scene image as security/phone footage into rect (default: full frame)"""
    rect = rect or skia.Rect(0, 0, W, H)
    if mode == "cctv":
        m = [0.25, 0.55, 0.12, 0, 0.02,
             0.28, 0.6, 0.14, 0, 0.05,
             0.22, 0.5, 0.1, 0, 0.02,
             0, 0, 0, 1, 0]
    else:  # phone night mode: grey-green with lifted blacks
        m = [0.3, 0.5, 0.1, 0, 0.06,
             0.32, 0.58, 0.12, 0, 0.1,
             0.26, 0.46, 0.1, 0, 0.06,
             0, 0, 0, 1, 0]
    p = skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))
    c.drawImageRect(src_img, rect, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.save()
    c.clipRect(rect)
    # scanlines + noise + roll bar
    sl = skia.Paint(Color=skia.Color(0, 0, 0, 38))
    y = rect.top()
    while y < rect.bottom():
        c.drawRect(skia.Rect(rect.left(), y, rect.right(), y + 2), sl)
        y += 5
    g = _grain_imgs()[frame % 6]
    c.drawImageRect(g, rect, skia.SamplingOptions(), skia.Paint(Alpha=40, BlendMode=skia.BlendMode.kOverlay))
    bar = rect.top() + ((t * 220) % (rect.height() + 200)) - 100
    c.drawRect(skia.Rect(rect.left(), bar, rect.right(), bar + 60), skia.Paint(Color=skia.Color(255, 255, 255, 10)))
    sc = rect.width() / W
    font = skia.Font(skia.Typeface("DejaVu Sans Mono"), 34 * sc)
    tp = skia.Paint(AntiAlias=True, Color=skia.Color(235, 235, 225, 230))
    if label:
        c.drawString(label, rect.left() + 34 * sc, rect.top() + 70 * sc, font, tp)
    if stamp:
        c.drawString(stamp, rect.left() + 34 * sc, rect.bottom() - 40 * sc, font, tp)
    if mode == "phone" and int(t * 2) % 2 == 0:
        c.drawCircle(rect.right() - 150 * sc, rect.top() + 58 * sc, 13 * sc, skia.Paint(AntiAlias=True, Color=0xFFE03030))
        c.drawString("REC", rect.right() - 128 * sc, rect.top() + 70 * sc, font, tp)
    c.restore()

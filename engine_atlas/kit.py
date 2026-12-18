"""Shared motion-graphics helpers for Atlas of Why videos."""
import math

import skia

from maps import C, PAL, W, H, font, label


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def pop(u):
    """overshoot pop-in 0..1 -> scale"""
    u = max(0.0, min(1.0, u))
    return 1 + 0.18 * math.sin(u * math.pi) * (1 - u) * 2 if u < 1 else 1.0


def big_number(c, s, y, size=190, color=PAL["hl2"], alpha=1.0, sub=None, sub_color=PAL["text"]):
    f = font(size)
    w = f.measureText(s)
    p = skia.Paint(AntiAlias=True, Color=C(PAL["ink"], int(230 * alpha)), Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.14,
                   StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s, (W - w) / 2, y, f, p)
    c.drawString(s, (W - w) / 2, y, f, skia.Paint(AntiAlias=True, Color=C(color, int(255 * alpha))))
    if sub:
        label(c, sub, W / 2, y + 95, font(64, "Black"), color=sub_color, center=True)


def ger(c, x, y, s=1.0, alpha=255):
    """a Mongolian ger (round felt tent): white drum + domed roof + door"""
    body = skia.Rect(x - 36 * s, y - 34 * s, x + 36 * s, y)
    c.drawRect(body, skia.Paint(AntiAlias=True, Color=C("#f4efe4", alpha)))
    roof = skia.Path(); roof.moveTo(x - 42 * s, y - 32 * s); roof.quadTo(x, y - 78 * s, x + 42 * s, y - 32 * s); roof.close()
    c.drawPath(roof, skia.Paint(AntiAlias=True, Color=C("#ffffff", alpha)))
    c.drawPath(roof, skia.Paint(AntiAlias=True, Color=C(PAL["ink"], alpha), Style=skia.Paint.kStroke_Style, StrokeWidth=3 * s))
    c.drawRect(body, skia.Paint(AntiAlias=True, Color=C(PAL["ink"], alpha), Style=skia.Paint.kStroke_Style, StrokeWidth=3 * s))
    c.drawRect(skia.Rect(x - 10 * s, y - 22 * s, x + 10 * s, y), skia.Paint(AntiAlias=True, Color=C("#e0503a", alpha)))
    for k in (-1, 1):
        c.drawLine(x + k * 24 * s, y - 30 * s, x + k * 24 * s, y, skia.Paint(AntiAlias=True, Color=C("#c8502e", alpha), StrokeWidth=4 * s))


def thermometer(c, x, y, level, s=1.0, label_text=None):
    """level 0..1 (low = cold), blue mercury"""
    tube = skia.RRect.MakeRectXY(skia.Rect(x - 28 * s, y - 360 * s, x + 28 * s, y), 28 * s, 28 * s)
    c.drawRRect(tube, skia.Paint(AntiAlias=True, Color=C("#ffffff", 230)))
    c.drawCircle(x, y + 30 * s, 58 * s, skia.Paint(AntiAlias=True, Color=C("#ffffff", 230)))
    merc = PAL["river"]
    c.drawCircle(x, y + 30 * s, 44 * s, skia.Paint(AntiAlias=True, Color=C(merc)))
    top = y - 30 * s - 300 * s * level
    c.drawRoundRect(skia.Rect(x - 16 * s, top, x + 16 * s, y + 10 * s), 16 * s, 16 * s, skia.Paint(AntiAlias=True, Color=C(merc)))
    for k in range(6):
        yy = y - 60 * s - k * 50 * s
        c.drawLine(x + 30 * s, yy, x + 52 * s, yy, skia.Paint(AntiAlias=True, Color=C("#ffffff", 200), StrokeWidth=4 * s))
    if label_text:
        label(c, label_text, x + 80 * s, y - 120 * s, font(int(64 * s), "Black"))


def pie(c, cx, cy, r, frac, color, back="#2b3a5c", label_text=None):
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=C(back)))
    c.drawArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, 360 * frac, True, skia.Paint(AntiAlias=True, Color=C(color)))
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=C("#ffffff", 220), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
    if label_text:
        label(c, label_text, cx, cy + 30, font(int(r * 0.45), "Black"), center=True)

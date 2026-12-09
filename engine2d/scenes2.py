"""Second set pack: doorbell camera, phone UI, bedroom (bed facing camera), car interior cutaway,
rear-view mirror, party street, police station. All drawn in code, 1080x1920 world."""
import math
import random

import skia

from rig import INK, col, mix, shade, smooth_poly, fill_part, Light
from sets import P, ink, rect, door

W, H = 1080, 1920
MONO = lambda size, bold=False: skia.Font(skia.Typeface("DejaVu Sans Mono", skia.FontStyle.Bold() if bold else skia.FontStyle.Normal()), size)
UI = lambda size, bold=False: skia.Font(skia.Typeface.MakeFromFile(
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf" if bold else "/usr/share/fonts/opentype/inter/Inter-Regular.otf"), size)


def text(c, s, x, y, font, color=0xFFFFFFFF, center=False):
    if center:
        x -= font.measureText(s) / 2
    c.drawString(s, x, y, font, skia.Paint(AntiAlias=True, Color=color))


# ================================================================ house exterior from the doorbell

def porch(c, t, state):
    """night front yard seen from a doorbell at door height, looking down the path (one-point)."""
    vp = (540, 700)
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#0b1020")))
    # sky + street + houses across
    c.drawRect(skia.Rect(0, 0, W, vp[1]), P(col("#10172a")))
    for hx, hw, hh in ((-40, 360, 260), (380, 330, 300), (760, 380, 240)):
        rect(c, hx, vp[1] - hh, hx + hw, vp[1], col("#1a2133"), 3)
        roof = skia.Path(); roof.moveTo(hx - 20, vp[1] - hh); roof.lineTo(hx + hw / 2, vp[1] - hh - 110)
        roof.lineTo(hx + hw + 20, vp[1] - hh); roof.close()
        c.drawPath(roof, P(col("#151a28"))); c.drawPath(roof, ink(3))
        rect(c, hx + hw * 0.6, vp[1] - hh * 0.6, hx + hw * 0.78, vp[1] - hh * 0.3, col("#3a3420"), 2)
    # streetlamp
    c.drawLine(900, 260, 900, vp[1], ink(10, col("#2a2e38")))
    c.drawCircle(900, 260, 22, P(col("#ffd48a")))
    # lawn both sides, path converging
    c.drawRect(skia.Rect(0, vp[1], W, H), P(col("#1a2a1e")))
    path = skia.Path(); path.moveTo(330, H); path.lineTo(750, H); path.lineTo(580, vp[1]); path.lineTo(500, vp[1]); path.close()
    c.drawPath(path, P(col("#4a4a50"))); c.drawPath(path, ink(3))
    for k in range(1, 9):  # paving joints
        u = (k / 9) ** 1.8
        y = vp[1] + (H - vp[1]) * u
        half = 40 + 170 * u
        c.drawLine(540 - half, y, 540 + half, y, ink(2, col("#2c2c30")))
    # porch floor + steps (bottom)
    rect(c, -10, 1560, W + 10, H + 10, col("#5a4a3c"), 4)
    for y in (1560, 1640):
        c.drawLine(0, y, W, y, ink(3, col("#3a2e24")))
    # hedge + mailbox
    rng = random.Random(3)
    for k in range(18):
        x = rng.uniform(0, 300) if k % 2 else rng.uniform(780, W)
        y = rng.uniform(vp[1] + 40, 1300)
        r = rng.uniform(40, 80)
        c.drawCircle(x, y, r, P(col("#14231a")))
    rect(c, 820, 900, 880, 960, col("#2a3040"), 3)
    c.drawLine(850, 960, 850, 1120, ink(8, col("#3a3a3a")))


def fisheye_ui(c, t, label="Front Door", live=True, stamp="3:02 AM"):
    """doorbell app chrome over a rendered porch image"""
    # lens vignette
    sh = skia.GradientShader.MakeRadial((W / 2, H / 2), H * 0.62, [0x00000000, 0x00000000, 0xF0000000], [0, 0.62, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    c.drawRect(skia.Rect(0, 0, W, 150), P(skia.Color(0, 0, 0, 150)))
    text(c, label, 60, 100, UI(46, True))
    if live:
        c.drawRoundRect(skia.Rect(W - 230, 52, W - 60, 112), 30, 30, P(0xFFE53935))
        text(c, "LIVE", W - 190, 98, UI(40, True))
    text(c, stamp, 60, H - 70, MONO(40, True), 0xFFE8E8E8)


# ================================================================ phone UI

def phone_frame(c, cx, cy, s, content, t, glow=True):
    """a phone held up to camera; content(c, rect, t) draws the screen"""
    w, h = 620 * s, 1260 * s
    r = skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    if glow:
        c.drawRoundRect(r.makeOutset(60, 60), 120 * s, 120 * s, skia.Paint(AntiAlias=True, Color=skia.Color(140, 170, 255, 60),
                                                                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
    c.drawRoundRect(r, 90 * s, 90 * s, P(0xFF0E0E12))
    scr = r.makeInset(22 * s, 22 * s)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(scr, 70 * s, 70 * s), doAntiAlias=True)
    content(c, scr, t)
    c.restore()
    c.drawRoundRect(r, 90 * s, 90 * s, ink(6))
    c.drawRoundRect(skia.Rect(cx - 90 * s, scr.top() + 18 * s, cx + 90 * s, scr.top() + 62 * s), 22 * s, 22 * s, P(0xFF000000))


def lockscreen(c, r, t, time_s="3:02", note=None, note_t=0.0):
    sh = skia.GradientShader.MakeLinear([(r.left(), r.top()), (r.right(), r.bottom())], [0xFF1B2540, 0xFF07080E])
    c.drawRect(r, skia.Paint(Shader=sh))
    sc = r.width() / 576
    text(c, time_s, r.centerX(), r.top() + 300 * sc, UI(150 * sc, True), 0xF0FFFFFF, center=True)
    text(c, "Wednesday, December 10", r.centerX(), r.top() + 150 * sc, UI(30 * sc), 0xC0FFFFFF, center=True)
    if note:
        u = min(1.0, max(0.0, (t - note_t) / 0.35))
        u = 1 - (1 - u) ** 3
        y = r.top() + 380 * sc + (1 - u) * -200 * sc
        card = skia.Rect(r.left() + 24 * sc, y, r.right() - 24 * sc, y + 150 * sc)
        c.drawRoundRect(card, 36 * sc, 36 * sc, P(skia.Color(235, 235, 240, int(235 * u))))
        c.drawRoundRect(skia.Rect(card.left() + 22 * sc, card.top() + 28 * sc, card.left() + 92 * sc, card.top() + 98 * sc),
                        18 * sc, 18 * sc, P(skia.Color(30, 120, 230, int(255 * u))))
        text(c, note[0], card.left() + 112 * sc, card.top() + 58 * sc, UI(30 * sc, True), skia.Color(20, 20, 20, int(255 * u)))
        text(c, note[1], card.left() + 112 * sc, card.top() + 102 * sc, UI(28 * sc), skia.Color(40, 40, 40, int(255 * u)))
        text(c, "now", card.right() - 80 * sc, card.top() + 58 * sc, UI(24 * sc), skia.Color(90, 90, 90, int(255 * u)))


def clip_list(c, r, t, rows, highlight=None, reveal=1.0):
    """doorbell app event history: rows = [(day, time, label)]"""
    c.drawRect(r, P(0xFF101218))
    sc = r.width() / 576
    text(c, "Front Door  ·  History", r.left() + 30 * sc, r.top() + 130 * sc, UI(34 * sc, True))
    y = r.top() + 180 * sc
    n = int(len(rows) * reveal + 0.999)
    for i, (day, tm, label) in enumerate(rows[:n]):
        row = skia.Rect(r.left() + 20 * sc, y, r.right() - 20 * sc, y + 118 * sc)
        hl = highlight is not None and i in highlight
        c.drawRoundRect(row, 20 * sc, 20 * sc, P(0xFF3A1418 if hl else 0xFF1C1F28))
        c.drawRoundRect(skia.Rect(row.left() + 14 * sc, row.top() + 14 * sc, row.left() + 164 * sc, row.bottom() - 14 * sc),
                        12 * sc, 12 * sc, P(0xFF2A3A2E))
        c.drawCircle(row.left() + 89 * sc, row.centerY(), 16 * sc, P(0xFF9AB0A0))
        text(c, f"{day}  {tm}", row.left() + 185 * sc, row.top() + 52 * sc, UI(28 * sc, True))
        text(c, label, row.left() + 185 * sc, row.top() + 92 * sc, UI(26 * sc), 0xFFFF6B6B if hl else 0xFFA8B0C0)
        y += 132 * sc


def messages(c, r, t, msgs, typing=False, title="Sis"):
    """iMessage-style thread. msgs = [(from_me, text, appear_t)]"""
    c.drawRect(r, P(0xFF000000))
    sc = r.width() / 576
    text(c, title, r.centerX(), r.top() + 120 * sc, UI(32 * sc, True), center=True)
    y = r.top() + 190 * sc
    f = UI(28 * sc)
    for me, msg, at in msgs:
        if t < at:
            continue
        u = min(1.0, (t - at) / 0.2)
        w = min(r.width() * 0.75, f.measureText(msg) + 50 * sc)
        x0 = r.right() - 24 * sc - w if me else r.left() + 24 * sc
        bub = skia.Rect(x0, y, x0 + w, y + 66 * sc)
        c.drawRoundRect(bub, 30 * sc, 30 * sc, P(skia.Color(10, 132, 255, int(255 * u)) if me else skia.Color(60, 60, 66, int(255 * u))))
        text(c, msg, x0 + 25 * sc, y + 44 * sc, f, skia.Color(255, 255, 255, int(255 * u)))
        y += 86 * sc


# ================================================================ bedroom with bed facing camera

def bedroom2(c, t, state):
    wall = col("#2f3a52")
    c.drawRect(skia.Rect(0, 0, W, 1380), P(wall))
    c.drawRect(skia.Rect(0, 1380, W, H), P(col("#3a2e28")))
    rect(c, -10, 1350, W + 10, 1390, shade(wall, 1.3), 3)
    # window with curtains (moonlight)
    rect(c, 640, 300, 980, 820, col("#0c1426"), 5)
    c.drawCircle(880, 400, 36, P(col("#dfe6f2")))
    c.drawLine(810, 300, 810, 820, ink(6, col("#3a4560")))
    c.drawLine(640, 560, 980, 560, ink(6, col("#3a4560")))
    for x0, x1 in ((590, 680), (940, 1030)):
        cur = smooth_poly([(x0, 280), (x1, 280), (x1 + 10, 860), (x0 - 10, 860)])
        fill_part(c, cur, col("#4a3550"), Light(-0.5, -0.5), 60)
    # frame on wall + nightstand + phone glow
    rect(c, 120, 420, 330, 640, col("#20283a"), 4)
    rect(c, 60, 1180, 240, 1400, col("#4a3628"), 3)
    rect(c, 60, 1180, 240, 1210, col("#5a4232"), 3)


def bed2(c, x, y, lump=0.0, sheet="#55607e", lump_rise=0.0):
    """bed seen side-on, headboard left. lump: someone under the covers behind the sitter.
    Drawn in two parts so a character can sit on the edge: call with part='back' then 'front'."""
    rect(c, x - 30, y - 420, x + 10, y + 60, col("#3a2a20"), 3)
    # pillow
    pil = smooth_poly([(x + 20, y - 210), (x + 220, y - 225), (x + 240, y - 150), (x + 30, y - 140)])
    fill_part(c, pil, col("#c8ccd8"), Light(-0.6, -0.4), 60)
    # mattress / blanket with lump
    lh = 70 * lump + 160 * lump_rise
    bl = smooth_poly([(x + 10, y - 140), (x + 150, y - 150 - lh * 0.6), (x + 330, y - 160 - lh), (x + 520, y - 150 - lh * 0.5),
                      (x + 760, y - 140), (x + 780, y + 20), (x + 10, y + 20)])
    fill_part(c, bl, col(sheet), Light(-0.6, -0.5), 80)
    for k in range(3):
        q = skia.Path(); q.moveTo(x + 200 + k * 170, y - 120 - lh * 0.4); q.quadTo(x + 240 + k * 170, y - 50, x + 220 + k * 170, y + 10)
        c.drawPath(q, ink(2.5, shade(col(sheet), 0.6)))
    rect(c, x, y + 20, x + 790, y + 80, col("#2c2018"), 3)


# ================================================================ car interior cutaway (side view, facing right)

def car_interior(c, t, state):
    """sedan cut open along its length; driver front-right, passenger rear-left. Street lights sweep
    through the windows. state: speed (lights per second), lock (0 up .. 1 down), police (0..1)"""
    speed = state.get("speed", 1.0)
    # outside world through windows: night street, passing lamps
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#06080f")))
    win = skia.Path()
    win.moveTo(90, 760); win.lineTo(240, 560); win.lineTo(880, 560); win.lineTo(1000, 760); win.close()
    c.save(); c.clipPath(win, doAntiAlias=True)
    c.drawRect(skia.Rect(0, 500, W, 800), P(col("#0d1322")))
    off = (t * 900 * speed) % 700
    for k in range(-1, 4):
        lx = W - (k * 700 - off) - 100
        c.drawRect(skia.Rect(lx, 560, lx + 18, 760), P(col("#2a2e3a")))
        c.drawCircle(lx + 9, 600, 26, P(col("#ffcf80")))
    bld = (t * 380 * speed) % 400
    for k in range(-1, 5):
        bx = W - (k * 400 - bld)
        rect(c, bx - 300, 650, bx - 20, 800, col("#151a26"), 0)
    pol = state.get("police", 0.0)
    if pol:
        ph = int(t * 6) % 2
        c.drawRect(skia.Rect(0, 500, W, 800), P(skia.Color(255, 40, 40, int(90 * pol)) if ph else skia.Color(40, 80, 255, int(90 * pol))))
    c.restore()
    # body shell
    roof = skia.Path()
    roof.moveTo(40, 800); roof.lineTo(200, 520); roof.lineTo(920, 520); roof.lineTo(1060, 800)
    c.drawPath(roof, ink(16, col("#1a1d24")))
    for px in (560,):  # B-pillar
        c.drawLine(px, 540, px - 20, 800, ink(26, col("#1a1d24")))
    c.drawPath(win, ink(5))
    # door panels / interior below window line
    c.drawRect(skia.Rect(0, 800, W, 1500), P(col("#23262e")))
    c.drawLine(0, 800, W, 800, ink(5))
    # lock pins on the sills (they drop when locked)
    lk = state.get("lock", 0.0)
    for px in (300, 760):
        c.drawRect(skia.Rect(px, 780 - 40 * (1 - lk), px + 16, 800), P(col("#9aa0a8")))
    # floor
    c.drawRect(skia.Rect(0, 1500, W, H), P(col("#111318")))
    # front dash + wheel (right)
    dash = smooth_poly([(860, 820), (1080, 780), (1080, 1000), (900, 1010)])
    fill_part(c, dash, col("#16181e"), Light(-0.5, -0.5), 80)
    c.drawCircle(1000, 900, 18, P(col("#3a7bd5")))  # nav screen glow
    # seats: rear bench (left) and driver seat (right), hidden man between floor and driver seat back
    return {"rear_seat": (330, 1300), "driver_seat": (760, 1300)}


def rear_seat(c):
    back = smooth_poly([(150, 860), (270, 840), (300, 1300), (170, 1310)])
    fill_part(c, back, col("#3a3530"), Light(-0.5, -0.5), 80)
    cush = smooth_poly([(170, 1240), (520, 1230), (540, 1330), (180, 1340)])
    fill_part(c, cush, col("#433c36"), Light(-0.5, -0.5), 80)


def driver_seat(c):
    back = smooth_poly([(600, 860), (700, 840), (730, 1300), (620, 1320)])
    fill_part(c, back, col("#3a3530"), Light(-0.5, -0.5), 80)
    head = smooth_poly([(615, 770), (690, 760), (695, 850), (620, 860)])
    fill_part(c, head, col("#3a3530"), Light(-0.5, -0.5), 80)
    cush = smooth_poly([(640, 1240), (940, 1230), (950, 1330), (650, 1340)])
    fill_part(c, cush, col("#433c36"), Light(-0.5, -0.5), 80)
    c.drawCircle(980, 1000, 110, ink(18, col("#0d0e12")))  # steering wheel


def mirror(c, t, eyes_fn):
    """rear-view mirror close-up; eyes_fn(c, rect, t) draws the driver's eyes in the glass"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#05060a")))
    c.drawRect(skia.Rect(0, 0, W, 520), P(col("#0b0e16")))  # windshield
    off = (t * 600) % 900
    for k in range(3):
        x = (k * 900 + off) % 1800 - 300
        c.drawCircle(x, 300, 60, skia.Paint(AntiAlias=True, Color=0x55FFCF80, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
    c.drawLine(540, 0, 540, 640, ink(26, col("#15161a")))
    m = skia.Rect(90, 640, 990, 1060)
    c.drawRoundRect(m.makeOutset(30, 30), 110, 110, P(col("#15161a")))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(m, 90, 90), doAntiAlias=True)
    c.drawRect(m, P(col("#141a26")))
    eyes_fn(c, m, t)
    streak = skia.Path(); streak.moveTo(300, 640); streak.lineTo(420, 640); streak.lineTo(240, 1060); streak.lineTo(120, 1060); streak.close()
    c.drawPath(streak, P(skia.Color(200, 220, 255, 22)))
    c.restore()
    c.drawRoundRect(m, 90, 90, ink(8))


# ================================================================ party street + police station (exterior, car side view)

def street(c, t, state):
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#0c1120")))
    # house with party lights
    rect(c, 60, 520, 760, 1300, col("#232a3c"), 4)
    roof = skia.Path(); roof.moveTo(20, 520); roof.lineTo(410, 280); roof.lineTo(800, 520); roof.close()
    c.drawPath(roof, P(col("#1a1f2c"))); c.drawPath(roof, ink(4))
    hue = int(t * 3) % 3
    party = [col("#ff4fa0"), col("#4fd2ff"), col("#ffd84f")][hue]
    for wx in (130, 470):
        rect(c, wx, 660, wx + 200, 900, party, 4)
    door(c, 340, 1000, 450, 1300, 0.6, col("#232a3c"))
    # sidewalk + road
    c.drawRect(skia.Rect(0, 1300, W, 1420), P(col("#3a3c42")))
    c.drawRect(skia.Rect(0, 1420, W, H), P(col("#202228")))
    for x in range(0, W, 220):
        c.drawRect(skia.Rect(x, 1700, x + 120, 1716), P(col("#c9b36a")))
    c.drawLine(980, 400, 980, 1310, ink(10, col("#2a2e38")))
    c.drawCircle(980, 400, 24, P(col("#ffd48a")))


def car_side(c, x, y, s=1.0, rear_door=0.0, far_door=0.0, lights=True, color="#2b2f3a"):
    """sedan exterior side view facing left. rear_door opens toward camera."""
    body = smooth_poly([(x - 420 * s, y - 40 * s), (x - 400 * s, y - 170 * s), (x - 230 * s, y - 190 * s),
                        (x - 150 * s, y - 320 * s), (x + 200 * s, y - 320 * s), (x + 300 * s, y - 190 * s),
                        (x + 420 * s, y - 170 * s), (x + 430 * s, y - 40 * s)])
    fill_part(c, body, col(color), Light(-0.6, -0.6), 100)
    win = smooth_poly([(x - 130 * s, y - 200 * s), (x - 100 * s, y - 300 * s), (x + 180 * s, y - 300 * s), (x + 270 * s, y - 200 * s)])
    c.drawPath(win, P(col("#0e1219"))); c.drawPath(win, ink(3))
    c.drawLine(x + 40 * s, y - 300 * s, x + 40 * s, y - 40 * s, ink(4))
    for wx in (x - 270 * s, x + 280 * s):
        c.drawCircle(wx, y - 30 * s, 75 * s, P(col("#111111")))
        c.drawCircle(wx, y - 30 * s, 36 * s, P(col("#5a5a5a")))
    if lights:
        c.drawOval(skia.Rect(x - 430 * s, y - 150 * s, x - 390 * s, y - 110 * s), P(col("#fff2c0")))
        c.drawOval(skia.Rect(x + 405 * s, y - 150 * s, x + 435 * s, y - 110 * s), P(col("#ff3030")))
    if rear_door > 0:
        d = skia.Path()
        x0 = x + 40 * s
        x1 = x0 + 230 * s * (1 - 0.55 * rear_door)
        d.moveTo(x0 + 230 * s, y - 300 * s); d.lineTo(x1 + 230 * s * 0.55 * rear_door + 60 * s * rear_door, y - 330 * s)
        d.lineTo(x1 + 230 * s * 0.55 * rear_door + 60 * s * rear_door, y - 20 * s); d.lineTo(x0 + 230 * s, y - 40 * s); d.close()
        c.drawRect(skia.Rect(x0, y - 300 * s, x0 + 230 * s, y - 40 * s), P(col("#08090c")))
        c.drawPath(d, P(shade(col(color), 1.15))); c.drawPath(d, ink(4))


def police_station(c, t, state):
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#0b0f1c")))
    rect(c, 40, 360, 1040, 1300, col("#2c3242"), 5)
    rect(c, 360, 860, 720, 1300, col("#3c4458"), 4)
    for gx in (380, 545):
        rect(c, gx, 880, gx + 155, 1290, col("#8fb0d8"), 3)
    c.drawRect(skia.Rect(240, 560, 840, 680), P(col("#1a2030")))
    text(c, "POLICE", 540, 650, UI(96, True), 0xFFE8EEF8, center=True)
    for lx in (160, 920):
        c.drawCircle(lx, 760, 30, P(col("#e8f0ff")))
    c.drawRect(skia.Rect(0, 1300, W, H), P(col("#2a2c32")))
    for x in range(40, W, 260):
        c.drawLine(x, 1320, x - 60, H, ink(5, col("#d8d0a0")))
    pol = state.get("police", 1.0)
    ph = int(t * 6) % 2
    c.drawRect(skia.Rect(0, 0, W, H), P(skia.Color(255, 40, 40, int(55 * pol)) if ph else skia.Color(40, 80, 255, int(55 * pol))))

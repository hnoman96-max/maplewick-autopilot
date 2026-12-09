"""Third set pack: house front at night (missing poster, porch light, basement window), delivery-app
order card, window-across-the-street, peephole view, streamer desk + chat, attic hatch ceiling,
smart speaker. 1080x1920 world, all drawn in code."""
import math
import random

import skia

from rig import INK, col, mix, shade, smooth_poly, fill_part, Light
from sets import P, ink, rect, door
from scenes2 import UI, MONO, text

W, H = 1080, 1920


# ================================================================ house front (seen from the street)

def house_front(c, t, state):
    """old two-storey house; door centre; poster on the door; basement window low-left.
    state: door (0..1), porch_light (0..1), hand (0..1 hand on basement glass), poster (bool)"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#0b1020")))
    # siding
    rect(c, 60, 360, 1020, 1520, col("#3b3a44"), 5)
    for y in range(390, 1520, 46):
        c.drawLine(62, y, 1018, y, ink(2, col("#2c2b33")))
    roof = skia.Path(); roof.moveTo(20, 380); roof.lineTo(540, 120); roof.lineTo(1060, 380); roof.close()
    c.drawPath(roof, P(col("#22212a"))); c.drawPath(roof, ink(5))
    # upstairs windows (dark, one with a curtain)
    for wx in (180, 720):
        rect(c, wx, 480, wx + 180, 720, col("#0d1018"), 5)
        c.drawLine(wx + 90, 480, wx + 90, 720, ink(4, col("#3b3a44")))
    cur = smooth_poly([(735, 490), (800, 490), (790, 712), (740, 712)])
    c.drawPath(cur, P(col("#5a4a4a")))
    # porch roof + posts + steps
    rect(c, 240, 860, 840, 900, col("#2a2930"), 4)
    for px in (270, 790):
        rect(c, px, 900, px + 26, 1400, col("#4a4850"), 3)
    for k, y in enumerate((1400, 1450, 1500)):
        rect(c, 300 - k * 30, y, 780 + k * 30, y + 50, col("#4a4038"), 3)
    # front door
    door(c, 440, 980, 640, 1400, state.get("door", 0.0), col("#3b3a44"), dark_inside="dark", color="#5a2a2a")
    if state.get("poster", True) and state.get("door", 0.0) < 0.3:
        rect(c, 475, 1040, 605, 1210, col("#e8e2d0"), 3)
        text(c, "MISSING", 540, 1076, UI(30, True), 0xFFB01818, center=True)
        c.drawCircle(540, 1130, 34, P(col("#8a8478")))
        c.drawOval(skia.Rect(500, 1150, 580, 1200), P(col("#8a8478")))
        for y in (1196,):
            c.drawLine(490, y, 590, y, ink(2, col("#555")))
    # porch light
    pl = state.get("porch_light", 1.0)
    c.drawCircle(690, 1010, 16, P(mix(col("#3a3530"), col("#ffd890"), pl)))
    # basement window (low, left), with a hand pressed on the glass
    bw = skia.Rect(150, 1530, 330, 1620)
    c.drawRect(skia.Rect(60, 1520, 1020, 1640), P(col("#2a2830")))
    c.drawRect(bw, P(col("#07080c"))); c.drawRect(bw, ink(4))
    c.drawLine(240, 1530, 240, 1620, ink(3, col("#2a2830")))
    hand = state.get("hand", 0.0)
    if hand:
        a = int(255 * hand)
        palm = skia.Path(); palm.addOval(skia.Rect(178, 1566, 214, 1606))
        c.drawPath(palm, P(skia.Color(200, 180, 168, a)))
        for k in range(4):
            c.drawRoundRect(skia.Rect(176 + k * 10, 1540 - (k % 2) * 4, 184 + k * 10, 1572), 4, 4, P(skia.Color(200, 180, 168, a)))
        c.drawRoundRect(skia.Rect(212, 1570, 228, 1580), 4, 4, P(skia.Color(200, 180, 168, a)))
    # lawn + sidewalk + streetlamp
    c.drawRect(skia.Rect(0, 1640, W, 1800), P(col("#18241a")))
    c.drawRect(skia.Rect(0, 1800, W, H), P(col("#3a3c42")))
    c.drawLine(960, 300, 960, 1800, ink(10, col("#2a2e38")))
    c.drawCircle(960, 300, 24, P(col("#ffd48a")))


def order_card(c, r, t, notes_reveal=1.0, phone_match=False):
    """delivery driver app: completed order with customer notes"""
    c.drawRect(r, P(0xFF0F1115))
    sc = r.width() / 576
    text(c, "Order #4417  ·  Delivered", r.left() + 30 * sc, r.top() + 130 * sc, UI(30 * sc, True), 0xFF7CD38A)
    text(c, "1 Large Pepperoni", r.left() + 30 * sc, r.top() + 200 * sc, UI(34 * sc, True))
    text(c, "Paid: cash", r.left() + 30 * sc, r.top() + 245 * sc, UI(26 * sc), 0xFFA8B0C0)
    box = skia.Rect(r.left() + 24 * sc, r.top() + 290 * sc, r.right() - 24 * sc, r.top() + 640 * sc)
    c.drawRoundRect(box, 24 * sc, 24 * sc, P(0xFF1C1F28))
    text(c, "Customer notes", box.left() + 24 * sc, box.top() + 50 * sc, UI(26 * sc, True), 0xFFA8B0C0)
    lines = ["Extra pepperoni.", "Please call 911.", "I'm in her basement."]
    shown = int(len(lines) * notes_reveal + 0.999)
    for i, ln in enumerate(lines[:shown]):
        text(c, ln, box.left() + 24 * sc, box.top() + (110 + 56 * i) * sc, UI(34 * sc, True),
             0xFFFF5A5A if i else 0xFFFFFFFF)
    text(c, "Customer phone", r.left() + 30 * sc, r.top() + 720 * sc, UI(26 * sc), 0xFFA8B0C0)
    text(c, "(555) 019-2246", r.left() + 30 * sc, r.top() + 770 * sc, UI(38 * sc, True),
         0xFFFF5A5A if phone_match else 0xFFFFFFFF)


def poster_close(c, t, number_hl=0.0):
    """the missing poster, close: photo, name, number"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#5a2a2a")))
    c.save(); c.rotate(-2)
    rect(c, 160, 380, 920, 1500, col("#ece6d4"), 5)
    text(c, "MISSING", 540, 560, UI(130, True), 0xFFB01818, center=True)
    rect(c, 330, 620, 750, 1080, col("#9a948a"), 4)
    c.drawCircle(540, 800, 110, P(col("#6a6458")))
    c.drawOval(skia.Rect(400, 880, 680, 1080), P(col("#6a6458")))
    text(c, "DANIEL REYES, 34", 540, 1170, UI(56, True), 0xFF222222, center=True)
    text(c, "Last seen Nov 18", 540, 1240, UI(42), 0xFF333333, center=True)
    hl = int(255 * number_hl)
    if hl:
        c.drawRoundRect(skia.Rect(240, 1300, 840, 1400), 20, 20, P(skia.Color(255, 60, 60, hl // 2)))
    text(c, "(555) 019-2246", 540, 1375, UI(70, True), 0xFF111111, center=True)
    c.restore()


# ================================================================ window across the street (neighbour)

def window_across(c, t, state):
    """the house across the street seen through the narrator's own window frame.
    state: zoom_photo (bool), wave (0..1 arm up), eyes_closed, crouched (0..1 visible), empty"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#c9d4dc") if state.get("day", True) else col("#0b1020")))
    day = state.get("day", True)
    # street + neighbour house
    c.drawRect(skia.Rect(0, 1150, W, H), P(col("#5a6a52") if day else col("#141c18")))
    c.drawRect(skia.Rect(0, 1240, W, 1340), P(col("#7a7a7e") if day else col("#2a2a30")))
    rect(c, 150, 420, 930, 1160, col("#b8a890") if day else col("#2a2a32"), 5)
    roof = skia.Path(); roof.moveTo(110, 430); roof.lineTo(540, 220); roof.lineTo(970, 430); roof.close()
    c.drawPath(roof, P(col("#6a4a3a") if day else col("#1a1a22"))); c.drawPath(roof, ink(5))
    door(c, 680, 820, 830, 1160, 0.0, col("#b8a890"), color="#4a5a6a")


def neighbor_window(c, t, man, state, x0=260, y0=640, w=340, h=380):
    """front window of the house across with the old man in his chair. Called by window_across users."""
    win = skia.Rect(x0, y0, x0 + w, y0 + h)
    c.drawRect(win, P(col("#2a2420")))
    c.save(); c.clipRect(win)
    if not state.get("empty"):
        # armchair + old man seated, facing out
        rect(c, x0 + 60, y0 + 120, x0 + 280, y0 + h, col("#6a3a2a"), 3)
        wave = state.get("wave", 0.0)
        pose = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76,
                "near_shoulder": -150 * wave - 10 * (1 - wave) + 8 * math.sin(t * 6) * wave, "near_elbow": -20 * wave,
                "near_grip": 0.1, "near_spread": 0.6 * wave, "head": 14 if state.get("eyes_closed") else 0}
        face = {"blink": 1.0 if state.get("eyes_closed") else 0.0, "brow": "neutral", "smile": 0.0 if state.get("eyes_closed") else 0.3}
        mx, my = x0 + 150, y0 + h + 140
        if state.get("crouched"):
            a = int(255 * state["crouched"])
            # a face peeking around the right edge of the chair back, one eye showing
            fx_, fy_ = x0 + 285, y0 + 205
            c.drawOval(skia.Rect(fx_, fy_, fx_ + 62, fy_ + 80), P(skia.Color(196, 178, 166, a)))
            c.drawOval(skia.Rect(fx_ - 2, fy_ - 12, fx_ + 64, fy_ + 30), P(skia.Color(30, 26, 24, a)))
            c.drawOval(skia.Rect(fx_ + 8, fy_ + 38, fx_ + 30, fy_ + 50), P(skia.Color(240, 236, 228, a)))
            c.drawCircle(fx_ + 19, fy_ + 44, 5, P(skia.Color(10, 10, 10, a)))
            c.drawOval(skia.Rect(fx_ + 8, fy_ + 38, fx_ + 30, fy_ + 50), skia.Paint(AntiAlias=True, Color=skia.Color(14, 11, 16, a), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
        j = man.draw(c, mx, my, 64, pose=pose, face=face, light=Light(-0.5, -0.5))
        if state.get("crouched"):
            a = int(255 * state["crouched"])
            wx, wy = mx + j["near_wrist"][0], my + j["near_wrist"][1]
            # dark sleeve from behind the chair up to his wrist, and a pale hand gripping it
            sl = skia.Paint(AntiAlias=True, Color=skia.Color(24, 24, 30, a), StrokeWidth=15, StrokeCap=skia.Paint.kRound_Cap)
            c.drawLine(x0 + 285, y0 + 250, wx + 12, wy + 10, sl)
            c.drawOval(skia.Rect(wx - 14, wy - 8, wx + 16, wy + 16), P(skia.Color(196, 178, 166, a)))
            for k in range(3):
                c.drawRoundRect(skia.Rect(wx - 16 + k * 9, wy - 14, wx - 9 + k * 9, wy + 4), 3, 3, P(skia.Color(196, 178, 166, a)))
    c.restore()
    c.drawRect(win, ink(6))
    c.drawLine(x0 + w / 2, y0, x0 + w / 2, y0 + h, ink(5, col("#d8d0c0")))
    c.drawLine(x0, y0 + h / 2, x0 + w, y0 + h / 2, ink(5, col("#d8d0c0")))


def my_window_frame(c, curtain=0.0):
    """the narrator's own window frame + curtains, foreground"""
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    p.addRect(skia.Rect(0, 0, W, H)); p.addRect(skia.Rect(90, 200, 990, 1500))
    c.drawPath(p, P(col("#d8d2c4")))
    c.drawRect(skia.Rect(90, 200, 990, 1500), ink(8))
    c.drawLine(540, 200, 540, 1500, ink(14, col("#d8d2c4")))
    for x0, x1 in ((0, 150 + 200 * curtain), (930 - 200 * curtain, W)):
        cur = smooth_poly([(x0, 150), (x1, 150), (x1 + 20, 1600), (x0 - 20, 1600)])
        fill_part(c, cur, col("#7a5a6a"), Light(-0.5, -0.5), 80)
    c.drawRect(skia.Rect(0, 1500, W, H), P(col("#4a3a30")))


def peephole(c, t, figure_fn):
    """fisheye view through a door peephole; figure_fn(c, t) draws who's outside"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#020204")))
    c.save()
    circ = skia.Path(); circ.addCircle(540, 900, 470)
    c.clipPath(circ, doAntiAlias=True)
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#1c2230")))
    c.drawRect(skia.Rect(0, 1150, W, H), P(col("#2a2420")))
    figure_fn(c, t)
    sh = skia.GradientShader.MakeRadial((540, 900), 470, [0x00000000, 0x00000000, 0xFF000000], [0, 0.7, 1])
    c.drawCircle(540, 900, 470, skia.Paint(Shader=sh))
    c.restore()
    c.drawCircle(540, 900, 470, ink(10, col("#0a0a0a")))


# ================================================================ streamer desk + chat

def streamer_room(c, t, state):
    """bedroom-office: desk, monitor glow, ring light, closet (slatted doors) behind."""
    wall = col("#2a2440")
    c.drawRect(skia.Rect(0, 0, W, 1420), P(wall))
    c.drawRect(skia.Rect(0, 1420, W, H), P(col("#26202a")))
    # LED strip
    hue = (t * 0.1) % 1
    c.drawRect(skia.Rect(0, 300, W, 312), P(col("#b04aff")))
    # closet with slatted doors (left), one door ajar by state['closet']
    op = state.get("closet", 0.0)
    rect(c, 90, 520, 520, 1420, col("#0a0a0e"), 5)
    for k, (x0, x1) in enumerate(((90, 305), (305, 520))):
        ox = -150 * op if k == 0 else 0
        rect(c, x0 + ox, 520, x1 + ox * 0.6, 1420, col("#3a3448"), 4)
        for y in range(560, 1400, 34):
            c.drawLine(x0 + ox + 20, y, x1 + ox * 0.6 - 20, y + 10, ink(3, col("#1a1622")))
    # poster, shelf
    rect(c, 640, 460, 900, 760, col("#3a2c5a"), 4)


def desk(c, t):
    rect(c, 480, 1260, W + 20, 1300, col("#1a1820"), 4)
    rect(c, 1000, 1300, 1030, 1600, col("#1a1820"), 3)
    rect(c, 700, 960, 1060, 1200, col("#0c0c12"), 5)  # monitor (back, facing her)
    c.drawLine(880, 1200, 880, 1260, ink(14, col("#222")))
    c.drawCircle(980, 830, 70, ink(10, col("#f0f0ff")))  # ring light


def chat_overlay(c, r, t, msgs, title="LIVE  ·  1,204 watching", live=True):
    """stream chat panel. msgs = [(user, text, appear_t, color)]"""
    c.drawRoundRect(r, 24, 24, P(skia.Color(10, 8, 16, 225)))
    fs = max(30, min(54, r.width() / 16))
    text(c, title, r.left() + 24, r.top() + fs * 1.5, UI(fs * 0.9, True), 0xFFFF4A6A if live else 0xFF888888)
    y = r.top() + fs * 3.1
    for u, m, at, colr in msgs:
        if t < at:
            continue
        text(c, u + ":", r.left() + 24, y, UI(fs, True), colr)
        text(c, m, r.left() + 24 + fs * 0.4 + UI(fs, True).measureText(u + ":"), y, UI(fs, True), 0xFFFFFFFF)
        y += fs * 1.55
        if y > r.bottom() - 20:
            break


# ================================================================ ceiling + attic hatch, smart speaker

def ceiling(c, t, hatch=0.0, eyes=0.0):
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#2a3048")))
    for x in range(0, W, 120):
        c.drawLine(x, 0, x + 300, H, ink(2, col("#262b42")))
    hx = skia.Rect(290, 640, 790, 1140)
    c.drawRect(hx.makeOutset(26, 26), P(col("#d8d2c4")))
    c.drawRect(hx.makeOutset(26, 26), ink(5))
    c.drawRect(hx, P(col("#05050a")))
    # the hatch panel slides away
    panel = skia.Rect(hx.left() + 500 * hatch, hx.top(), hx.right() + 500 * hatch, hx.bottom())
    c.save(); c.clipRect(hx)
    c.drawRect(panel, P(col("#cfc8ba"))); c.drawRect(panel, ink(4))
    if eyes:
        a = int(255 * eyes)
        for ex in (480, 600):
            c.drawOval(skia.Rect(ex - 30, 860, ex + 30, 890), P(skia.Color(235, 230, 220, a)))
            c.drawCircle(ex, 875, 10, P(skia.Color(10, 10, 10, a)))
        # fingers curled over the edge
        for k in range(4):
            c.drawRoundRect(skia.Rect(400 + k * 34, 1100, 424 + k * 34, 1160), 10, 10, P(skia.Color(200, 182, 170, a)))
    c.restore()


def speaker(c, x, y, s=1.0, ring=0.0, t=0.0):
    """cylindrical smart speaker; ring 0..1 lights the blue ring (it's listening/talking)"""
    rect(c, x - 70 * s, y - 150 * s, x + 70 * s, y, col("#2a2c34"), 4)
    for k in range(5):
        c.drawLine(x - 60 * s, y - 120 * s + k * 22 * s, x + 60 * s, y - 120 * s + k * 22 * s, ink(2, col("#1a1c22")))
    c.drawOval(skia.Rect(x - 70 * s, y - 168 * s, x + 70 * s, y - 132 * s), P(col("#3a3c44")))
    if ring:
        pulse = 0.6 + 0.4 * math.sin(t * 8)
        c.drawOval(skia.Rect(x - 70 * s, y - 168 * s, x + 70 * s, y - 132 * s),
                   skia.Paint(AntiAlias=True, Color=skia.Color(60, 160, 255, int(255 * ring * pulse)), Style=skia.Paint.kStroke_Style, StrokeWidth=10 * s))
        c.drawCircle(x, y - 150 * s, 120 * s, skia.Paint(AntiAlias=True, Color=skia.Color(60, 160, 255, int(70 * ring)),
                                                     MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40 * s)))


def voice_log(c, r, t, rows, highlight=None, reveal=1.0):
    """smart-speaker app voice history; rows = [(time, quote)]"""
    c.drawRect(r, P(0xFF0E1018))
    sc = r.width() / 576
    text(c, "Voice History", r.left() + 30 * sc, r.top() + 130 * sc, UI(36 * sc, True))
    text(c, "Bedroom Speaker", r.left() + 30 * sc, r.top() + 172 * sc, UI(24 * sc), 0xFF7A8AA8)
    y = r.top() + 220 * sc
    n = int(len(rows) * reveal + 0.999)
    for i, (tm, q) in enumerate(rows[:n]):
        hl = highlight is not None and i in highlight
        row = skia.Rect(r.left() + 20 * sc, y, r.right() - 20 * sc, y + 112 * sc)
        c.drawRoundRect(row, 18 * sc, 18 * sc, P(0xFF3A1418 if hl else 0xFF1A1E2A))
        text(c, tm, row.left() + 24 * sc, row.top() + 44 * sc, UI(24 * sc), 0xFF8A9AB8)
        text(c, q, row.left() + 24 * sc, row.top() + 88 * sc, UI(30 * sc, True), 0xFFFF6B6B if hl else 0xFFFFFFFF)
        y += 126 * sc

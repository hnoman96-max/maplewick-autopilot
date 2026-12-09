"""Reusable environments and non-human rigs for the Maplewick horror studio.

Sets are staged side-on (theatre style) in a 1080x1920 world with foreground/background layers, so
characters can walk across them and the camera can push, pan and parallax. Every set takes a
`state` dict for things that animate (door angle, lamp on/off, monitor content, time of night).
"""
import math
import random

import skia

from rig import INK, capsule, col, fill_part, mix, shade, smooth_poly, union, Light

W, H = 1080, 1920


def P(color, **kw):
    return skia.Paint(AntiAlias=True, Color=color, **kw)


def ink(w=4.0, color=INK):
    return skia.Paint(AntiAlias=True, Color=color, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)


def rect(c, x0, y0, x1, y1, color, line=3.0):
    r = skia.Rect(x0, y0, x1, y1)
    c.drawRect(r, P(color))
    if line:
        c.drawRect(r, ink(line))


def wobble_line(c, x0, y0, x1, y1, paint, seed=0, amp=1.5):
    """slightly irregular line: hand-drawn feel for long straight edges"""
    rng = random.Random(seed)
    p = skia.Path()
    p.moveTo(x0, y0)
    n = 4
    for i in range(1, n + 1):
        u = i / n
        p.lineTo(x0 + (x1 - x0) * u + rng.uniform(-amp, amp), y0 + (y1 - y0) * u + rng.uniform(-amp, amp))
    c.drawPath(p, paint)


# ================================================================ apartment hallway

def hallway(c, state):
    """apartment hall at night. state: door (0 closed .. 1 open), dawn (0..1)"""
    dawn = state.get("dawn", 0.0)
    wall = mix(col("#4a5568"), col("#8a8f96"), dawn)
    # ceiling + crown
    c.drawRect(skia.Rect(0, 0, W, 300), P(shade(wall, 0.7)))
    rect(c, -10, 280, W + 10, 312, shade(wall, 1.15), 3)
    # wallpaper with faint stripes
    c.drawRect(skia.Rect(0, 312, W, 1460), P(wall))
    for x in range(20, W, 54):
        c.drawRect(skia.Rect(x, 312, x + 16, 1460), P(shade(wall, 0.94)))
    # floor: planks converging slightly
    c.drawRect(skia.Rect(0, 1460, W, H), P(col("#5b4636")))
    for i, y in enumerate([1500, 1560, 1640, 1740, 1860]):
        c.drawLine(0, y, W, y, ink(2.5, shade(col("#5b4636"), 0.7)))
    rng = random.Random(4)
    for y0, y1 in ((1460, 1500), (1500, 1560), (1560, 1640), (1640, 1740), (1740, 1860), (1860, 1920)):
        x = rng.uniform(0, 200)
        while x < W:
            c.drawLine(x, y0, x, y1, ink(2, shade(col("#5b4636"), 0.72)))
            x += rng.uniform(220, 380)
    # baseboard
    rect(c, -10, 1420, W + 10, 1466, shade(wall, 1.3), 3)
    # runner rug
    rug = skia.Path()
    rug.moveTo(80, 1600); rug.lineTo(1000, 1600); rug.lineTo(1040, 1780); rug.lineTo(40, 1780); rug.close()
    c.drawPath(rug, P(col("#6b2f2f")))
    c.drawPath(rug, ink(3))
    rug2 = skia.Path()
    rug2.moveTo(110, 1620); rug2.lineTo(970, 1620); rug2.lineTo(1005, 1760); rug2.lineTo(75, 1760); rug2.close()
    c.drawPath(rug2, ink(2.5, col("#c9a46a")))
    # bedroom doorway (left), warm spill when lamp on
    rect(c, 20, 420, 300, 1440, col("#2b2420"), 0)
    lamp = state.get("bedroom_lamp", 0.0)
    if lamp:
        c.drawRect(skia.Rect(40, 440, 280, 1440), P(skia.Color(255, 190, 120, int(60 * lamp))))
    for x0, y0, x1, y1 in ((0, 400, 40, 1450), (280, 400, 320, 1450), (0, 390, 320, 430)):
        rect(c, x0, y0, x1, y1, shade(wall, 1.3), 3)
    # framed photo
    rect(c, 400, 640, 560, 840, col("#2a2018"), 4)
    rect(c, 418, 658, 542, 822, mix(col("#7b8a8a"), col("#b9b0a0"), 0.3), 2)
    c.drawCircle(480, 720, 28, P(col("#3a3028")))
    c.drawOval(skia.Rect(440, 750, 520, 822), P(col("#3a3028")))
    # light switch
    rect(c, 360, 1000, 396, 1060, col("#d8d2c4"), 2.5)
    # closet door (right). Frame first.
    door(c, 640, 440, 1000, 1440, state.get("door", 0.0), wall, dark_inside=state.get("inside", "dark"))


def door(c, x0, y0, x1, y1, open_, wall, dark_inside="dark", color="#d6cfc2"):
    """paneled door that swings in (away from camera); open_ 0..1. Hinge on the left edge."""
    fw = 26
    # opening / interior
    inside = col("#07070a") if dark_inside == "dark" else col("#3a3530")
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(inside))
    if dark_inside == "coats":
        # coats on a rod, boxes below
        c.drawRect(skia.Rect(x0, y0, x1, y1), P(col("#2e2a27")))
        c.drawLine(x0, y0 + 160, x1, y0 + 160, ink(8, col("#8a8a8a")))
        rng = random.Random(9)
        x = x0 + 20
        for k in range(6):
            w = rng.uniform(60, 90)
            cc = [col("#3d4f5e"), col("#6b4b3a"), col("#2f3a2f"), col("#5a3a4a"), col("#4a4a52"), col("#7a6a50")][k]
            coat = smooth_poly([(x + w * 0.5, y0 + 160), (x + w, y0 + 220), (x + w * 1.05, y0 + 620),
                                (x - w * 0.05, y0 + 640), (x, y0 + 220)])
            fill_part(c, coat, cc, Light(-0.6, -0.4), 60)
            x += w * 0.85
        for bx, bw_, bh in ((x0 + 30, 150, 120), (x0 + 190, 130, 170), (x0 + 120, 120, 90)):
            rect(c, bx, y1 - bh, bx + bw_, y1, col("#8a6a48"), 3)
    gap_w = (x1 - x0) * min(1.0, open_ * 0.95)
    if open_ > 0:
        # visible door slab foreshortened toward the hinge as it swings inward
        sw = (x1 - x0) - gap_w
        slab = skia.Path()
        slab.moveTo(x0, y0); slab.lineTo(x0 + sw, y0 + 14 * open_); slab.lineTo(x0 + sw, y1 - 10 * open_)
        slab.lineTo(x0, y1); slab.close()
        c.drawPath(slab, P(shade(col(color), 1 - 0.25 * open_)))
        c.drawPath(slab, ink(3))
        _panels(c, x0, y0, x0 + sw, y1, col(color), squash=1 - open_ * 0.3)
        # dark edge where the opening is
        c.drawLine(x0 + sw, y0 + 14 * open_, x0 + sw, y1 - 10 * open_, ink(6))
    else:
        rect(c, x0, y0, x1, y1, col(color), 3)
        _panels(c, x0, y0, x1, y1, col(color))
        c.drawCircle(x1 - 50, (y0 + y1) / 2 + 40, 15, P(col("#b8a070")))
        c.drawCircle(x1 - 50, (y0 + y1) / 2 + 40, 15, ink(2.5))
    # frame
    for a in ((x0 - fw, y0 - fw, x0, y1 + 6), (x1, y0 - fw, x1 + fw, y1 + 6), (x0 - fw, y0 - fw, x1 + fw, y0)):
        rect(c, *a, shade(wall, 1.3), 3)


def _panels(c, x0, y0, x1, y1, color, squash=1.0):
    w = x1 - x0
    for py0, py1 in ((0.07, 0.44), (0.52, 0.93)):
        r = skia.Rect(x0 + w * 0.14, y0 + (y1 - y0) * py0, x1 - w * 0.14, y0 + (y1 - y0) * py1)
        c.drawRect(r, P(shade(color, 0.92)))
        c.drawRect(r, ink(2.5, shade(color, 0.6)))


# ================================================================ bedroom

def bedroom(c, state):
    wall = col("#3e4a5c")
    c.drawRect(skia.Rect(0, 0, W, 1480), P(wall))
    c.drawRect(skia.Rect(0, 1480, W, H), P(col("#4a3a30")))
    for y in (1540, 1640, 1780):
        c.drawLine(0, y, W, y, ink(2, col("#382b23")))
    rect(c, -10, 1440, W + 10, 1486, shade(wall, 1.3), 3)
    # window with blinds (left)
    rect(c, 70, 380, 470, 900, col("#0d1424"), 5)
    c.drawCircle(380, 470, 40, P(col("#d9e2f0")))
    for y in range(392, 890, 26):
        c.drawRect(skia.Rect(80, y, 460, y + 12), P(col("#9aa4b4")))
    rect(c, 50, 900, 490, 930, shade(wall, 1.3), 3)
    # bedroom door (right), closed
    door(c, 760, 420, 1050, 1450, state.get("door", 0.0), wall, color="#cfc8ba")
    # gap under the door: light / shadow of feet
    feet = state.get("feet_under_door", 0.0)
    c.drawRect(skia.Rect(760, 1440, 1050, 1452), P(skia.Color(200, 210, 230, int(80 * state.get("hall_light", 0.4)))))
    if feet:
        for fx in (850, 950):
            c.drawRect(skia.Rect(fx, 1440, fx + 60, 1452), P(skia.Color(0, 0, 0, int(230 * feet))))
    # nightstand + lamp
    rect(c, 470, 1180, 640, 1480, col("#5a4030"), 3)
    rect(c, 470, 1180, 640, 1210, col("#6a4a38"), 3)
    lamp_on = state.get("lamp", 0.0)
    c.drawRect(skia.Rect(548, 1080, 562, 1180), P(col("#2a2a2a")))
    shade_p = skia.Path()
    shade_p.moveTo(505, 1090); shade_p.lineTo(605, 1090); shade_p.lineTo(585, 1000); shade_p.lineTo(525, 1000); shade_p.close()
    c.drawPath(shade_p, P(mix(col("#8a7a60"), col("#ffe2b0"), lamp_on)))
    c.drawPath(shade_p, ink(3))


def bed(c, x, y, blanket="#5d6b8a"):
    """bed in front of the character (drawn after the character: covers the legs)"""
    rect(c, x - 40, y - 330, x, y + 20, col("#4a3426"), 3)  # headboard
    m = skia.Path()
    m.moveTo(x, y - 150); m.lineTo(x + 520, y - 150); m.lineTo(x + 540, y + 10); m.lineTo(x, y + 10); m.close()
    c.drawPath(m, P(col(blanket)))
    c.drawPath(m, ink(4))
    for k in range(3):
        q = skia.Path(); q.moveTo(x + 80 + k * 150, y - 140); q.quadTo(x + 120 + k * 150, y - 60, x + 100 + k * 150, y)
        c.drawPath(q, ink(2.5, shade(col(blanket), 0.65)))
    rect(c, x - 10, y + 10, x + 560, y + 70, col("#3a2a20"), 3)


# ================================================================ parking booth + garage

def booth(c, state, t=0.0):
    """attendant booth interior. state: feeds (list of callables(c, rect, t)), rain"""
    wall = col("#3b4148")
    c.drawRect(skia.Rect(0, 0, W, H), P(wall))
    # big window onto the ramp (top)
    win = skia.Rect(60, 260, 1020, 860)
    c.drawRect(win, P(col("#14181f")))
    # outside: ramp + sodium lamps
    c.save(); c.clipRect(win)
    c.drawRect(skia.Rect(60, 640, 1020, 860), P(col("#2a2c30")))
    ramp = skia.Path(); ramp.moveTo(60, 860); ramp.lineTo(600, 600); ramp.lineTo(1020, 600); ramp.lineTo(1020, 860); ramp.close()
    c.drawPath(ramp, P(col("#33353a")))
    for px in (180, 520, 880):
        rect(c, px, 300, px + 60, 860, col("#4a4c50"), 3)
    for lx in (320, 720):
        c.drawRect(skia.Rect(lx - 50, 300, lx + 50, 312), P(col("#ffcf8a")))
    c.drawString("P4", 690, 560, skia.Font(skia.Typeface("DejaVu Sans", skia.FontStyle.Bold()), 90), P(col("#c9b36a")))
    c.restore()
    c.drawRect(win, ink(6))
    rect(c, 40, 860, 1040, 900, shade(wall, 1.25), 3)
    # desk
    rect(c, -10, 1380, W + 10, 1440, col("#5a4a3c"), 4)
    c.drawRect(skia.Rect(0, 1440, W, H), P(shade(wall, 0.7)))
    # monitor bank (right half), 2 x 2 screens + radio + coffee
    feeds = state.get("feeds", [])
    k = 0
    for r_ in range(2):
        for q in range(2):
            x0, y0 = 540 + q * 250, 960 + r_ * 210
            rect(c, x0, y0, x0 + 236, y0 + 196, col("#1a1a1c"), 4)
            scr = skia.Rect(x0 + 12, y0 + 12, x0 + 224, y0 + 168)
            if k < len(feeds) and feeds[k]:
                c.save(); c.clipRect(scr); feeds[k](c, scr, t); c.restore()
            else:
                c.drawRect(scr, P(col("#0c120f")))
            k += 1
    rect(c, 640, 1380 - 20, 940, 1380, col("#2a2a2a"), 3)
    # coffee cup
    rect(c, 360, 1290, 430, 1382, col("#e8e0d0"), 3)
    c.drawArc(skia.Rect(420, 1305, 465, 1350), -90, 180, False, ink(6, col("#e8e0d0")))
    # radio
    rect(c, 230, 1320, 320, 1382, col("#202224"), 3)
    c.drawLine(300, 1320, 312, 1240, ink(4))


def garage(c, state, t=0.0):
    """parking level seen from a high CCTV corner. state: level, car_door (0..1)"""
    c.drawRect(skia.Rect(0, 0, W, H), P(col("#55585c")))
    # ceiling with fluorescent tubes (one-point perspective, VP at 540,820)
    vp = (540, 820)
    ceil = skia.Path(); ceil.moveTo(0, 0); ceil.lineTo(W, 0); ceil.lineTo(vp[0] + 300, vp[1] - 120); ceil.lineTo(vp[0] - 300, vp[1] - 120); ceil.close()
    c.drawPath(ceil, P(col("#3e4144")))
    floor = skia.Path(); floor.moveTo(0, H); floor.lineTo(W, H); floor.lineTo(vp[0] + 300, vp[1] + 60); floor.lineTo(vp[0] - 300, vp[1] + 60); floor.close()
    c.drawPath(floor, P(col("#6a6c6e")))
    c.drawRect(skia.Rect(vp[0] - 300, vp[1] - 120, vp[0] + 300, vp[1] + 60), P(col("#2c2e30")))
    for k in range(5):
        u = k / 5
        y = 0 + (vp[1] - 120) * (1 - (1 - u) ** 2)
        w_ = 380 * (1 - u) + 120
        flick = 1.0 if not (k == 2 and int(t * 7) % 5 == 0) else 0.3
        c.drawRect(skia.Rect(vp[0] - w_ / 2, y, vp[0] + w_ / 2, y + 18 * (1 - u) + 5),
                   P(skia.Color(int(240 * flick), int(245 * flick), int(225 * flick), 255)))
    # parking lines
    for k in range(-4, 5):
        x_far = vp[0] + k * 70
        x_near = vp[0] + k * 520
        c.drawLine(x_far, vp[1] + 60, x_near, H, ink(5, col("#d8d0a0")))
    # pillars
    for side in (-1, 1):
        for d in (0.25, 0.6):
            x = vp[0] + side * (700 * (1 - d) + 300 * d)
            w_ = 150 * (1 - d) + 50 * d
            rect(c, x - w_ / 2, 0, x + w_ / 2, vp[1] + 60 + (H - vp[1] - 60) * (1 - d) * 0.6, col("#7a7c7e"), 3)
            c.drawString(state.get("level", "P4"), x - w_ * 0.32, 500 + 200 * (1 - d),
                         skia.Font(skia.Typeface("DejaVu Sans", skia.FontStyle.Bold()), 60 * (1 - d) + 24),
                         P(col("#c9b36a")))
    if state.get("car", True):
        sedan(c, 540, 1330, 1.0, state.get("car_door", 0.0), state.get("driver", True))


def sedan(c, x, y, s, door_open=0.0, driver=True):
    body = smooth_poly([(x - 330 * s, y), (x - 320 * s, y - 130 * s), (x - 170 * s, y - 150 * s),
                        (x - 110 * s, y - 250 * s), (x + 140 * s, y - 250 * s), (x + 220 * s, y - 150 * s),
                        (x + 340 * s, y - 130 * s), (x + 345 * s, y)])
    c.drawPath(body, P(col("#2d3a4a")))
    c.drawPath(body, ink(4))
    win = smooth_poly([(x - 95 * s, y - 160 * s), (x - 70 * s, y - 235 * s), (x + 125 * s, y - 235 * s), (x + 185 * s, y - 160 * s)])
    c.drawPath(win, P(col("#151b22")))
    c.drawPath(win, ink(3))
    if driver:
        c.drawCircle(x - 10 * s, y - 195 * s, 26 * s, P(col("#0a0a0c")))
        c.drawRect(skia.Rect(x - 40 * s, y - 175 * s, x + 20 * s, y - 160 * s), P(col("#0a0a0c")))
    for wx in (x - 210 * s, x + 220 * s):
        c.drawCircle(wx, y, 62 * s, P(col("#141414")))
        c.drawCircle(wx, y, 30 * s, P(col("#6a6a6a")))
    if door_open > 0:
        d = skia.Path()
        d.moveTo(x - 90 * s, y - 150 * s); d.lineTo(x - 90 * s - 150 * s * door_open, y - 170 * s)
        d.lineTo(x - 90 * s - 150 * s * door_open, y - 10 * s); d.lineTo(x - 90 * s, y - 20 * s); d.close()
        c.drawPath(d, P(col("#3a4a5c")))
        c.drawPath(d, ink(3))


# ================================================================ dog rig (side view, facing right)

class Dog:
    def __init__(self, coat="#8a5a32", belly="#d8b890", ear="#5a3a20"):
        self.coat, self.belly, self.ear = col(coat), col(belly), col(ear)

    def draw(self, c, x, y, S, pose=None, light=None, facing=1, t=0.0):
        """x,y = ground under chest; S = scale (head length px). pose: sit, lean, head_ang,
        ear (0 up..1 flat), tail (wag speed), mouth (0..1), walk (phase or None), whine (0..1)"""
        pose = pose or {}
        light = light or Light()
        sit = pose.get("sit", 0.0)
        lean = pose.get("lean", 0.0)
        rear = pose.get("rear", 0.0)  # 0..1: stands on hind legs, front paws up (pushing a door)
        breath = 1.0 + 0.025 * math.sin(t * 2 * math.pi * pose.get("breath_rate", 0.6))
        c.save()
        c.translate(x, y)
        if facing < 0:
            c.scale(-1, 1)
        c.rotate(-lean * 8 - sit * 14 - rear * 48)
        c.scale(1.0, breath)
        L = S
        chest = (0.55 * L, -1.62 * L)
        hips = (-1.35 * L, -1.55 * L + 0.75 * L * sit)
        # shadow
        c.drawOval(skia.Rect(-2.4 * L, -0.12 * L, 1.4 * L, 0.12 * L),
                   skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 90),
                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, L * 0.15)))
        ph = pose.get("walk")
        def leg(base, ang, knee, w, far):
            k = (base[0] + math.sin(math.radians(ang)) * 0.62 * L, base[1] + math.cos(math.radians(ang)) * 0.62 * L)
            f = (k[0] + math.sin(math.radians(ang - knee)) * 0.66 * L, min(0, k[1] + math.cos(math.radians(ang - knee)) * 0.66 * L))
            path = union(capsule(base, k, w, w * 0.78), capsule(k, f, w * 0.72, w * 0.6))
            paw = skia.Path(); paw.addOval(skia.Rect(f[0] - 0.12 * L, f[1] - 0.14 * L, f[0] + 0.28 * L, f[1] + 0.02 * L))
            fill_part(c, union(path, paw), shade(self.coat, 0.8 if far else 1.0), light, L * 2, facing=facing)
        sw = (lambda o: 28 * math.sin(ph * 2 * math.pi + o)) if ph is not None else (lambda o: 0)
        # far legs
        leg((chest[0] - 0.1 * L, chest[1] + 0.3 * L), 5 + sw(math.pi), 0, 0.24 * L, True)
        if sit < 0.5:
            leg((hips[0] + 0.1 * L, hips[1] + 0.2 * L), -8 + sw(0), -25, 0.3 * L, True)
        # tail
        wag = math.sin(t * 2 * math.pi * pose.get("tail", 0.0) * 2) * 18 if pose.get("tail") else 0
        tail_ang = pose.get("tail_ang", -35) + wag
        tb = (hips[0] - 0.4 * L, hips[1] - 0.2 * L)
        tm = (tb[0] - math.cos(math.radians(tail_ang)) * 0.7 * L, tb[1] + math.sin(math.radians(tail_ang)) * 0.7 * L)
        te = (tm[0] - math.cos(math.radians(tail_ang + 25)) * 0.6 * L, tm[1] + math.sin(math.radians(tail_ang + 25)) * 0.6 * L)
        fill_part(c, union(capsule(tb, tm, 0.13 * L, 0.1 * L), capsule(tm, te, 0.1 * L, 0.05 * L)), self.coat, light, L * 2, facing=facing)
        # body
        body = smooth_poly([(chest[0] + 0.5 * L, chest[1] - 0.75 * L), (chest[0] + 0.78 * L, chest[1] + 0.1 * L),
                            (chest[0] + 0.25 * L, chest[1] + 0.72 * L), ((chest[0] + hips[0]) / 2, chest[1] + 0.5 * L),
                            (hips[0] - 0.1 * L, hips[1] + 0.5 * L), (hips[0] - 0.6 * L, hips[1] - 0.1 * L),
                            (hips[0] - 0.3 * L, hips[1] - 0.7 * L), ((chest[0] + hips[0]) / 2, chest[1] - 0.68 * L)])
        fill_part(c, body, self.coat, light, L * 2, facing=facing)
        bel = smooth_poly([(chest[0] + 0.55 * L, chest[1] - 0.1 * L), (chest[0] + 0.4 * L, chest[1] + 0.45 * L),
                           (chest[0] - 0.2 * L, chest[1] + 0.45 * L), (chest[0] + 0.1 * L, chest[1] - 0.05 * L)])
        c.drawPath(bel, skia.Paint(AntiAlias=True, Color=self.belly))
        # near legs
        if sit >= 0.5:
            haunch = smooth_poly([(hips[0] - 0.5 * L, hips[1] - 0.3 * L), (hips[0] + 0.5 * L, hips[1] - 0.2 * L),
                                  (hips[0] + 0.7 * L, -0.15 * L), (hips[0] - 0.4 * L, -0.05 * L)])
            fill_part(c, haunch, self.coat, light, L * 2, facing=facing)
            paw = skia.Path(); paw.addOval(skia.Rect(hips[0] + 0.3 * L, -0.2 * L, hips[0] + 0.95 * L, 0.02 * L))
            fill_part(c, paw, self.coat, light, L * 2, facing=facing)
        else:
            leg((hips[0] + 0.25 * L, hips[1] + 0.15 * L), 8 + sw(math.pi), -25, 0.32 * L, False)
        leg((chest[0] + 0.15 * L, chest[1] + 0.35 * L), -5 + sw(0), 0, 0.25 * L, False)
        # head
        ha = pose.get("head_ang", 0.0)
        hc = (chest[0] + 0.7 * L, chest[1] - 1.0 * L)
        c.save()
        c.translate(*hc)
        c.rotate(ha)
        neck = capsule((-0.45 * L, 0.55 * L), (0.0, 0.1 * L), 0.42 * L, 0.36 * L)
        fill_part(c, neck, self.coat, light, L * 2, facing=facing)
        ear_flat = pose.get("ear", 0.0)
        far_ear = smooth_poly([(-0.1 * L, -0.35 * L), (-0.05 * L, -0.9 * L + 0.5 * L * ear_flat), (0.25 * L, -0.35 * L)])
        fill_part(c, far_ear, shade(self.ear, 0.8), light, L * 2, facing=facing)
        mo = pose.get("mouth", 0.0)
        skull = smooth_poly([(-0.42 * L, -0.1 * L), (-0.25 * L, -0.42 * L), (0.2 * L, -0.45 * L), (0.5 * L, -0.25 * L),
                             (0.95 * L, -0.12 * L), (1.05 * L, 0.05 * L), (0.95 * L, 0.18 * L + 0.1 * L * mo),
                             (0.4 * L, 0.25 * L), (-0.2 * L, 0.3 * L)])
        fill_part(c, skull, self.coat, light, L * 2, facing=facing)
        muz = smooth_poly([(0.45 * L, 0.0), (1.0 * L, 0.02 * L), (0.95 * L, 0.2 * L + 0.1 * L * mo), (0.5 * L, 0.24 * L)])
        c.drawPath(muz, skia.Paint(AntiAlias=True, Color=self.belly))
        c.drawCircle(1.0 * L, -0.02 * L, 0.09 * L, skia.Paint(AntiAlias=True, Color=0xFF111111))
        if mo > 0.05:
            c.drawLine(0.55 * L, 0.18 * L, 0.98 * L, 0.16 * L + 0.08 * L * mo, ink(max(2, L * 0.04)))
        # eye: glint; whites show when scared
        c.drawOval(skia.Rect(0.22 * L, -0.24 * L, 0.38 * L, -0.08 * L), skia.Paint(AntiAlias=True, Color=0xFF0B0908))
        if pose.get("blink", 0) > 0.5:
            c.drawOval(skia.Rect(0.2 * L, -0.26 * L, 0.4 * L, -0.06 * L), skia.Paint(AntiAlias=True, Color=shade(self.coat, 0.85)))
            c.drawLine(0.2 * L, -0.15 * L, 0.4 * L, -0.14 * L, ink(max(1.5, L * 0.03)))
        if pose.get("whale_eye"):
            c.drawOval(skia.Rect(0.18 * L, -0.24 * L, 0.26 * L, -0.1 * L), skia.Paint(AntiAlias=True, Color=0xFFE8E0D0))
        c.drawCircle(0.33 * L, -0.2 * L, 0.03 * L, skia.Paint(AntiAlias=True, Color=0xDDFFFFFF))
        near_ear = smooth_poly([(-0.25 * L, -0.3 * L), (-0.55 * L + 0.2 * L * ear_flat, -0.95 * L + 0.75 * L * ear_flat),
                                (-0.05 * L, -0.42 * L)])
        fill_part(c, near_ear, self.ear, light, L * 2, facing=facing)
        c.restore()
        c.restore()


def chair(c, x, y, s=1.0, color="#2a2d33"):
    """office chair in side view, seat top at (x, y)"""
    rect(c, x - 95 * s, y - 10 * s, x + 95 * s, y + 28 * s, col(color), 3)
    rect(c, x - 110 * s, y - 330 * s, x - 80 * s, y, col(color), 3)
    c.drawLine(x, y + 28 * s, x, y + 160 * s, ink(10 * s, col("#55585e")))
    c.drawLine(x - 90 * s, y + 175 * s, x + 90 * s, y + 175 * s, ink(9 * s, col("#55585e")))

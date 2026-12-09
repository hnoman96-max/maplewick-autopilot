"""UBER. Original Maplewick horror short (fiction, realistic).

Hook: the driver locks the doors and tells her not to look down.
Misdirection: he misses her street, speeds up, won't answer. We think HE is the danger.
Twist (shown): he drives into a police station; officers open her door and pull a man off the
floor behind the driver's seat. He had been there the whole ride.
Ending: the man is holding her house keys (he was going to her home).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H  # noqa: E402
from rig import Light, col, INK  # noqa: E402
from sets import rect  # noqa: E402
from scenes2 import car_interior, car_side, driver_seat, messages, mirror, phone_frame, police_station, rear_seat, street  # noqa: E402

SLUG = "004-uber"
TITLE = "My Uber Driver Locked the Doors"
SEED = 44
SPEED = 1.04
VOICES = {"jess": cast.VOICES["jess"], "marcus": cast.VOICES["marcus"]}

LINES = [
    {"voice": "jess", "tag": "[tense]", "text": "My Uber driver locked the doors and said, \"Whatever you do... don't look down.\"", "pause": 0.3},
    {"voice": "jess", "text": "Ten minutes earlier, I'd left a party and got in the back.", "pause": 0.2},
    {"voice": "jess", "tag": "[uneasy]", "text": "He kept checking his mirror. Not at me. At the floor by my feet.", "pause": 0.25},
    {"voice": "jess", "tag": "[scared]", "text": "He drove right past my street. I said, \"That was my turn.\" He just drove faster.", "pause": 0.2},
    {"voice": "jess", "tag": "[panicked whisper]", "text": "I texted my sister my location.", "pause": 0.2},
    {"voice": "marcus", "tag": "[calm but urgent, quiet]", "text": "Keep talking to me. Don't look down.", "pause": 0.25, "onscreen": "marcus"},
    {"voice": "jess", "tag": "[breathless]", "text": "He swerved into a police station.", "pause": 0.15},
    {"voice": "jess", "text": "Two officers yanked open the door beside me.", "pause": 0.3},
    {"voice": "jess", "tag": "[shaken]", "text": "A man was curled on the floor behind his seat. The whole ride.", "pause": 0.45},
    {"voice": "jess", "tag": "[whispers]", "text": "And in his hand... were my house keys.", "pause": 0.2},
]
TAIL = 1.4
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"locked", "down", "mirror", "floor", "street", "faster", "shaking", "police", "man", "whole", "keys"}

jess, marcus, hider = cast.get("jess"), cast.get("marcus"), cast.get("hider")
cop, cop2 = cast.get("cop"), cast.get("cop2")
blink = Blinker(41)
blink_scared = Blinker(43, scared=True)
DASH = Light(0.8, -0.3, rim=col("#ffcf80"), rim_k=0.55, shadow=0.55)
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 2,
       "near_shoulder": -22, "near_elbow": -60, "far_shoulder": -18, "far_elbow": -50}
CURL = {"near_hip": -125, "far_hip": -120, "near_knee": -150, "far_knee": -145, "bob": 2.55, "lean": 38,
        "near_shoulder": -70, "near_elbow": -60, "near_grip": 0.9, "neck": 10}


def cabin(c, t, cam, speed=1.0, lock=1.0, jess_face=None, jess_pose=None, marcus_face=None, marcus_pose=None,
          police=0.0, hider_vis=0.0, flash=0.0):
    c.save()
    cam.apply(c, t)
    car_interior(c, t, {"speed": speed, "lock": lock, "police": police})
    rear_seat(c)
    jess.draw(c, 330, 1540, 104, pose=jess_pose or merge(SIT, breathe(t)), face=jess_face or {}, light=DASH)
    # the gap behind the driver's seat: dark, with a man curled in it (only seen when lit)
    if hider_vis:
        c.save()
        c.translate(560, 1530)
        hider.draw(c, 0, 0, 82, pose=CURL, face={"brow": "angry", "gaze": (-0.6, -0.6), "blink": 0.0},
                   light=Light(-0.9, -0.3, rim=col("#e8f0ff"), rim_k=0.6), facing=-1,)
        c.restore()
    driver_seat(c)
    marcus.draw(c, 800, 1540, 108, pose=marcus_pose or merge(SIT, breathe(t), {"near_shoulder": -78, "near_elbow": -18,
                                                                              "near_grip": 0.9, "lean": 6}),
                face=marcus_face or {"brow": "worry", "gaze": (1.0, -0.1), "blink": blink(t)}, light=DASH)
    lit = Lighting(col("#4c5672"))
    lit.point(1000, 900, 520, col("#6aa0ff"), 0.6)
    sweep = (t * 900 * speed) % 700
    lit.point(W - sweep + 100, 640, 600, col("#ffcf80"), 0.8)
    if police:
        ph = int(t * 6) % 2
        lit.point(540, 700, 900, col("#ff3030") if ph else col("#3060ff"), 0.8 * police)
    if flash:
        lit.cone(420, 760, 100, 30, 900, col("#f0f4ff"), 1.6 * flash)
    lit.apply(c, cam, t)
    c.restore()


def eyes_in_mirror(down, t):
    def f(c, r, tt):
        Hc = 520
        j = marcus.skeleton({}, Hc)
        g = {"brow": "worry", "gaze": (-0.6, 0.9 * down - 0.2 * (1 - down)), "blink": blink(t + 1), "tired": 1}
        marcus.draw(c, r.centerX() - j["head"][0] + 60, r.centerY() - j["head"][1] + 30, Hc, face=g, facing=-1,
                    light=Light(0.6, 0.6, rim=col("#ffcf80"), rim_k=0.4, shadow=0.5))
        c.drawRect(r, skia.Paint(Color=skia.Color(10, 20, 40, 70), BlendMode=skia.BlendMode.kMultiply))
    return f


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    # mirror: his eyes flick down to the floor behind her, then back to her; at "locked" the pins drop
    if t < T * 0.42:
        down = 1.0 if (t % 1.2) < 0.6 else 0.0
        mirror(c, t, eyes_in_mirror(down, t))
    else:
        tt = t - T * 0.42
        lock = ease(tt / 0.25)
        sh = 10 * max(0.0, 1 - tt * 3) * math.sin(tt * 60)
        c.drawPaint(skia.Paint(Color=col("#0a0c12")))
        # window above the sill, streetlight sweeping across it
        c.drawRect(skia.Rect(0, 0, W, 900), skia.Paint(Color=col("#0f1524")))
        sweep = (t * 900) % 1600
        c.drawCircle(W - sweep + 300, 420, 220, skia.Paint(AntiAlias=True, Color=0x55FFCF80, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 80)))
        rect(c, -20, 900 + sh, W + 20, 1060 + sh, col("#2a2d36"), 6)
        rect(c, -20, 1060 + sh, W + 20, H, col("#23262e"), 0)
        pin_top = 640 + 300 * lock
        c.drawRoundRect(skia.Rect(480, pin_top + sh, 600, 960 + sh), 30, 30, skia.Paint(AntiAlias=True, Color=col("#a8aeb8")))
        c.drawRoundRect(skia.Rect(480, pin_top + sh, 600, 960 + sh), 30, 30, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        Lighting(col("#3a4256")).point(540, 800, 600, col("#ffcf80"), 0.7).apply(c)
        f = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf"), 120)
        if lock > 0.9:
            c.drawString("CLICK", 330, 1300, f, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(200 * max(0, 1 - (tt - 0.25) * 2)))))


def s_party(c, t, T, ctx):
    # 10 min earlier: she leaves the party and gets in; a hooded man slips in the far side behind the car (planted)
    cam = Cam(600, 1260, 1.25, seed=2)
    c.save(); cam.apply(c, t)
    street(c, t, {})
    u = ease(t / (T * 0.8))
    # the hider crouches behind the car (only his hood shows over the roof line, then ducks)
    duck = ease((t - 1.0) / 0.6)
    car_side(c, 640, 1620, 1.0, rear_door=0.6 * (1 - ease((t - T + 0.6) / 0.4)))
    hider.draw(c, 760, 1430 + 120 * duck, 74, pose=breathe(t), face={"brow": "angry", "gaze": (-1, 0.3)}, light=Light(-0.3, -0.9),
               facing=-1) if duck < 0.95 else None
    car_side(c, 640, 1620, 1.0, rear_door=0.0, lights=False) if False else None
    jess.draw(c, 260 + 420 * u, 1760, 104, pose=walk(t, 0.9) if u < 0.98 else breathe(t), face={"brow": "neutral", "gaze": (1, 0),
                                                                                                  "blink": blink(t), "smile": 0.3},
              light=Light(-0.6, -0.5, rim=col("#ff9ad0"), rim_k=0.4))
    Lighting(col("#3a4258")).point(300, 800, 700, col("#ff80c0"), 0.7).point(980, 400, 700, col("#ffd48a"), 0.8).apply(c, cam, t)
    c.restore()


def s_mirror(c, t, T, ctx):
    down = 1.0 if (t % 1.0) < 0.55 else 0.0
    mirror(c, t, eyes_in_mirror(down, t))


def s_street(c, t, T, ctx):
    turn = ease((t - 0.6) / 0.5)
    cam = Cam(400, 1000, 1.7, shake=2, seed=4)
    cabin(c, t, cam, speed=1.2, jess_face={"brow": "worry", "gaze": (-1.0 * turn + 0.2, -0.2), "blink": blink(t), "turn": -0.4 * turn})
    # green street sign flying past the window
    x = W - ((t * 1400) % 2600)
    c.save(); cam.apply(c, t)
    rect(c, x, 600, x + 260, 680, col("#1f6a3a"), 4)
    c.drawString("MAPLE ST", x + 26, 660, skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Bold.otf"), 48),
                 skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    c.restore()


def s_faster(c, t, T, ctx):
    lean = ease(t / 0.6)
    cam = Cam(560, 1000, 1.45, shake=4 + 3 * ease(t / T), seed=5)
    cabin(c, t, cam, speed=1.2 + 1.6 * ease(t / T),
          jess_pose=merge(SIT, breathe(t, scared=1), {"lean": 12 * lean, "near_shoulder": -70 * lean, "near_elbow": -30, "near_spread": lean}),
          jess_face={"brow": "fear", "gaze": (1.0, -0.3), "blink": blink_scared(t), "mouth": "C" if 0.2 < t < 1.2 else "X"},
          marcus_face={"brow": "worry", "gaze": (-0.4, 0.8), "blink": 0.0})


def s_text(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    msgs = [(True, "📍 Sharing live location", 0.2), (True, "driver wont stop", 1.0), (True, "something is wrong", 1.8)]
    shake = 6 * math.sin(t * 31)
    phone_frame(c, 540 + shake, 960, 1.25, lambda cc, r, tt: messages(cc, r, tt, msgs), t)


def s_marcus(c, t, T, ctx):
    Hc = 420
    j = marcus.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0c0f16")))
    c.save()
    sweep = (t * 700) % 1400
    c.drawCircle(W - sweep + 200, 600, 260, skia.Paint(AntiAlias=True, Color=0x44FFCF80,
                                                     MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 90)))
    face = {"brow": "worry", "gaze": (0.9, -0.6 + 0.3 * math.sin(t * 2)), "blink": blink(t + 2), "mouth": ctx.mouth("marcus"), "tired": 1}
    marcus.draw(c, 520 - j["head"][0], 1050 - j["head"][1], Hc, pose=merge(breathe(t), {"near_shoulder": -60, "near_elbow": -40, "near_grip": 0.9}),
                face=face, light=Light(0.8, -0.2, rim=col("#ffcf80"), rim_k=0.6, shadow=0.5))
    Lighting(col("#2a3040")).point(900, 900, 800, col("#ffcf80"), 0.8).point(300, 1300, 500, col("#5a8aff"), 0.4).apply(c)
    c.restore()


def s_station(c, t, T, ctx):
    # car swings in and stops hard, lights flashing
    cam = Cam(540, 1250, 1.2, shake=8 * max(0.0, 1 - abs(t - 1.2) * 3), seed=7)
    c.save(); cam.apply(c, t)
    police_station(c, t, {"police": 1.0})
    u = ease(t / 1.2)
    car_side(c, 1500 - 900 * u, 1700 + 10 * math.sin(min(t, 1.2) * 20) * (t > 1.1), 1.0)
    c.restore()


def s_officers(c, t, T, ctx):
    cam = Cam(560, 1250, 1.2, shake=2, seed=8)
    c.save(); cam.apply(c, t)
    police_station(c, t, {"police": 1.0})
    car_side(c, 600, 1700, 1.0, rear_door=ease((t - 1.6) / 0.4))
    run = ease(t / 1.6)
    cop.draw(c, 380 + 360 * run, 1790, 98, pose=walk(t, 1.6, run=True) if run < 0.98 else breathe(t), face={"brow": "angry", "gaze": (1, 0.2)},
             light=Light(0.0, -1.0, rim=col("#ff4040"), rim_k=0.5))
    cop2.draw(c, 200 + 420 * run, 1830, 94, pose=walk(t + 0.3, 1.6, run=True) if run < 0.98 else breathe(t), face={"brow": "angry", "gaze": (1, 0.2)},
              light=Light(0.0, -1.0, rim=col("#4060ff"), rim_k=0.5))
    c.restore()


def s_reveal(c, t, T, ctx):
    # inside, flashlight beam hits the floor behind the driver's seat: a man, curled, staring up at her
    flash = ease(t / 0.4)
    z = 1.7 + 0.6 * ease((t - 1.6) / 1.2)
    cam = Cam(520, 1350, z, shake=3, seed=9)
    cabin(c, t, cam, speed=0.0, police=1.0, hider_vis=1.0, flash=flash,
          jess_pose=merge(SIT, breathe(t, scared=1), {"lean": -10, "near_shoulder": -100, "near_elbow": -100, "near_spread": 1}),
          jess_face={"brow": "fear", "wide": 1, "gaze": (0.6, 0.9), "blink": 0.0, "gasp": 0.8})


def s_keys(c, t, T, ctx):
    # insert: his hand opens. Her keys, with her initial on the keyring
    c.drawPaint(skia.Paint(Color=col("#0a0c12")))
    c.save()
    z = 1.0 + 0.15 * ease(t / T)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    open_ = ease((t - 0.5) / 0.6)
    pose = {"near_shoulder": -95, "near_elbow": -10, "near_grip": 0.9 - 0.8 * open_, "near_spread": 0.3 * open_}
    j = hider.skeleton(pose, 420)
    hx, hy = j["near_hand"]
    if open_ > 0.3:
        a = int(255 * min(1, (open_ - 0.3) * 3))
        for k, (dx, dy) in enumerate(((-30, 0), (10, 20), (40, -10))):
            p = skia.Path(); p.moveTo(540 + dx, 1000 + dy); p.lineTo(540 + dx + 40, 1000 + dy - 160); p.lineTo(540 + dx + 70, 1000 + dy - 150)
            p.lineTo(540 + dx + 36, 1000 + dy + 10); p.close()
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(200, 200, 205, a)))
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(14, 11, 16, a), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
        c.drawCircle(540, 1020, 60, skia.Paint(AntiAlias=True, Color=skia.Color(180, 180, 190, a), Style=skia.Paint.kStroke_Style, StrokeWidth=10))
        c.drawCircle(560, 1120, 46, skia.Paint(AntiAlias=True, Color=skia.Color(230, 70, 110, a)))
        c.drawString("J", 544, 1140, skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf"), 56),
                     skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, a)))
    hider.draw(c, 540 - hx, 1260 - hy, 420, pose=pose, face={"brow": "angry"}, light=Light(0.0, -1.0, rim=col("#e8f0ff"), rim_k=0.5))
    ph = int(t * 6) % 2
    Lighting(col("#2a3040")).point(540, 1050, 700, col("#ff4040") if ph else col("#4060ff"), 0.7).point(540, 900, 500, col("#f0f4ff"), 0.9).apply(c)
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_hook},
    {"line": 1, "draw": s_party, "fade_in": 0.2},
    {"line": 2, "draw": s_mirror},
    {"line": 3, "draw": s_street},
    {"line": 3, "at": 0.45, "draw": s_faster},
    {"line": 4, "draw": s_text},
    {"line": 5, "draw": s_marcus},
    {"line": 6, "draw": s_station},
    {"line": 7, "draw": s_officers},
    {"line": 8, "draw": s_reveal},
    {"line": 9, "draw": s_keys, "fade_out": 0.4},
]

SFX = [
    (0, 1.5, "el:car door locks clicking shut, heavy thunk inside a car|1", 1.0),
    (1, 0.0, "el:muffled house party music through walls, outdoor night|4", 0.5),
    (1, 2.4, "el:car door closing|1", 0.8),
    (3, 2.0, "el:car engine revving and accelerating, interior perspective|4", 0.8),
    (4, 0.1, "el:phone keyboard typing quickly|2.5", 0.6),
    (6, 0.0, "el:car tires screeching to a hard stop|2", 1.0),
    (6, 0.5, "el:police siren short burst|2", 0.6),
    (7, 0.9, "el:car door yanked open forcefully|1", 1.0),
    (9, 0.6, "el:keys jingling in a hand|1.5", 1.0),
]
AMBIENCE = [("el:inside a moving car at night, road noise, loopable|8", 0.45)]
MUSIC = [(0, "creep"), (3, "dread"), (8, "dread")]
STINGERS = [(0, 1.5, "sting"), (8, 0.0, "sting"), (9, 1.4, "heartbeat")]

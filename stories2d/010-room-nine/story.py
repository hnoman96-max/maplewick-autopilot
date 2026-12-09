"""ROOM 9. Original Maplewick horror short (fiction, night shift / mimic).

Hook: 3 a.m., room 9 calls the motel desk: "Someone's standing over my bed."
Escalation: the walkway camera shows no one went in. There is no security. She calls back, relieved:
"Oh, never mind... it's just you."
Ending (shown): he is alone at the desk. On camera, room 9's door opens and HE walks out, looks up
at the camera, and heads for the front desk.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H, footage  # noqa: E402
from rig import Light, col  # noqa: E402
from scenes3 import motel_desk, motel_walkway  # noqa: E402

SLUG = "010-room-nine"
TITLE = "Room 9 Called the Front Desk at 3 AM"
SEED = 110
VOICES = {"dan": cast.VOICES["dan"], "guest": "pFZP5JQG7iQjIQuC4Bku"}

LINES = [
    {"voice": "guest", "tag": "[terrified whisper, on the phone]", "text": "Someone's standing over my bed.", "pause": 0.3, "fx": "muffled"},
    {"voice": "dan", "tag": "[tense]", "text": "That was room nine, at 3 a.m. I work nights at a roadside motel.", "pause": 0.25},
    {"voice": "dan", "text": "I checked the walkway camera. Nobody had gone in. Nobody had come out.", "pause": 0.25},
    {"voice": "dan", "tag": "[uneasy]", "text": "I told her I'd send security. We don't have security.", "pause": 0.3},
    {"voice": "dan", "text": "A minute later, room nine called again.", "pause": 0.3},
    {"voice": "guest", "tag": "[relieved, soft laugh, on the phone]", "text": "Oh, never mind... it's just you.", "pause": 0.45, "fx": "muffled"},
    {"voice": "dan", "tag": "[whispers]", "text": "I was at the front desk. Alone.", "pause": 0.4},
    {"voice": "dan", "tag": "[scared whisper]", "text": "On the camera, the door to room nine opened.", "pause": 0.3},
    {"voice": "dan", "tag": "[terrified whisper]", "text": "And I walked out... looked up at the camera... and started toward the front desk.", "pause": 0.2},
]
TAIL = 1.6
CAPTION_STYLE = {"y": 1500}
EMPHASIS = {"bed", "nine", "nobody", "security", "again", "you", "alone", "opened", "walked", "desk"}

dan = cast.get("dan")
blink = Blinker(101)
blink_scared = Blinker(103, scared=True)
DESK = Light(0.8, -0.2, rim=col("#a8e0c8"), rim_k=0.55, shadow=0.55)
STAMP = lambda t, base=0: f"03:{(4 + (base + int(t)) // 60) % 60:02d}:{(base + int(t)) % 60:02d}"


def walkway_img(t, open9=0.0, double=None):
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    motel_walkway(g, t, {"open9": open9})
    if double:
        x, y, hh, pose, face = double
        dan.draw(g, x, y, hh, pose=pose, face=face, light=Light(0.0, -1.0, rim=col("#ffd890"), rim_k=0.5), facing=-1)
    Lighting(col("#6a7070")).point(640, 300, 700, col("#ffd890"), 0.8).point(300, 700, 700, col("#ffd890"), 0.6).apply(g, None, t, glow=False)
    return sub.makeImageSnapshot()


def feed(open9=0.0, double_fn=None, base=0):
    def f(c, r, t):
        footage(walkway_img(t, open9(t) if callable(open9) else open9, double_fn(t) if double_fn else None), c, t,
                label="CAM 2  WALKWAY", stamp=STAMP(t, base), rect=r)
    return f


def desk_scene(c, t, cam, face, pose=None, ringing=False, fd=None, phone_up=0.0):
    c.save(); cam.apply(c, t)
    motel_desk(c, t, {"feed": fd or feed(), "ringing": ringing})
    p = pose or breathe(t)
    if phone_up:
        p = merge(p, {"near_shoulder": -30 - 45 * phone_up, "near_elbow": -150 * phone_up, "near_grip": 0.9})
    j = dan.draw(c, 420, 1960, 120, pose=p, face=face, light=DESK)
    if phone_up > 0.3:  # beige desk-phone handset held to his ear
        hx, hy = 420 + j["near_hand"][0], 1960 + j["near_hand"][1]
        c.save(); c.translate(hx, hy); c.rotate(-60)
        c.drawRoundRect(skia.Rect(-26, -110, 26, 40), 22, 22, skia.Paint(AntiAlias=True, Color=col("#d8cfb8")))
        c.drawRoundRect(skia.Rect(-26, -110, 26, 40), 22, 22, skia.Paint(AntiAlias=True, Color=0xFF0E0B10, Style=skia.Paint.kStroke_Style, StrokeWidth=4))
        c.restore()
    Lighting(col("#3a4844")).point(830, 1100, 600, col("#a8e0c8"), 1.0).point(540, 200, 900, col("#e8f0d8"), 0.45).apply(c, cam, t)
    c.restore()


# ---------------------------------------------------------------- shots

def s_call(c, t, T, ctx):
    # first frame: the desk phone blinking, he has it at his ear, eyes widening
    desk_scene(c, t, Cam(430, 1080, 1.9 + 0.2 * ease(t / T), shake=1.5, seed=1), phone_up=1.0, ringing=True,
               face={"brow": "fear", "wide": 0.5 + 0.5 * ease(t / 1.0), "gaze": (0.9, 0.1), "blink": blink_scared(t), "tired": 1})


def s_motel(c, t, T, ctx):
    desk_scene(c, t, Cam(540, 1000, 1.05, seed=2), phone_up=1.0 - ease((t - 1.5) / 0.6),
               face={"brow": "worry", "gaze": (0.9, 0.3), "blink": blink(t), "tired": 1})


def s_cam(c, t, T, ctx):
    footage(walkway_img(t), c, t, label="CAM 2  WALKWAY", stamp=STAMP(t, 8), frame=ctx.frame)


def s_security(c, t, T, ctx):
    desk_scene(c, t, Cam(430, 1080, 1.9, seed=4), phone_up=1.0,
               face={"brow": "worry", "gaze": (0.6, 0.0), "blink": blink(t), "mouth": "C" if (t * 5) % 2 < 1 and t < 1.6 else "X", "tired": 1})


def s_again(c, t, T, ctx):
    ring = t < 1.4
    desk_scene(c, t, Cam(300, 1250, 2.6, shake=2 * ring, seed=5), ringing=ring, phone_up=ease((t - 1.2) / 0.5),
               face={"brow": "fear", "gaze": (0.2, 0.9), "blink": blink_scared(t), "tired": 1})


def s_just_you(c, t, T, ctx):
    Hc = 480
    j = dan.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0e1412")))
    z = 1.0 + 0.12 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    dan.draw(c, 560 - j["head"][0], 1080 - j["head"][1], Hc, pose={"near_shoulder": -75, "near_elbow": -150, "near_grip": 0.9},
             face={"brow": "fear", "wide": 0.6 + 0.4 * ease((t - 1.0) / 0.4), "gaze": (0.9, 0.1), "blink": 0.0 if t > 1.0 else blink(t), "tired": 1},
             light=Light(0.8, -0.2, rim=col("#a8e0c8"), rim_k=0.6, shadow=0.5))
    Lighting(col("#243028")).point(960, 1000, 800, col("#a8e0c8"), 1.0).apply(c)
    c.restore()


def s_alone(c, t, T, ctx):
    # wide: the empty office around him. He slowly turns to the monitor.
    turn = ease((t - 0.8) / 0.6)
    desk_scene(c, t, Cam(540, 960, 1.0 + 0.05 * ease(t / T), seed=7),
               face={"brow": "fear", "wide": 0.8, "gaze": (1.0 * turn - 0.3 * (1 - turn), 0.2), "blink": 0.0, "tired": 1},
               pose=merge(breathe(t, scared=1), {"lean": 4 * turn}))


def s_open(c, t, T, ctx):
    footage(walkway_img(t, open9=ease((t - 0.4) / 1.0)), c, t, label="CAM 2  WALKWAY", stamp=STAMP(t, 120), frame=ctx.frame)


def s_double(c, t, T, ctx):
    # he (the double) steps out of 9, stops, looks up into the lens, then walks toward the camera / office
    step = ease(t / 0.8)
    look = ease((t - 1.0) / 0.4) * (1 - ease((t - 2.4) / 0.3))
    go = ease((t - 2.4) / (T - 2.4))
    x = 640 - 40 * step - 500 * go
    y = 1000 + 30 * step + 700 * go
    hh = 52 + 6 * step + 110 * go
    pose = merge(walk(t, 0.8) if (step < 1 or go > 0) else breathe(t), {"head": -20 * look, "neck": -8 * look})
    face = {"brow": "blank", "gaze": (0.0, -1.0 * look), "grin": 0.5 * look, "blink": 0.0}
    z = 1.0 + 1.0 * look
    c.save()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2 - (x - 540) * (z - 1) / max(z, 1), -H / 2 - (y - 700 - 960) * (z - 1) / max(z, 1) * 0.6)
    footage(walkway_img(t, open9=1.0, double=(x, y, hh, pose, face)), c, t, label="CAM 2  WALKWAY", stamp=STAMP(t, 124), frame=ctx.frame)
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_call},
    {"line": 1, "draw": s_motel},
    {"line": 2, "draw": s_cam, "grain": 26},
    {"line": 3, "draw": s_security},
    {"line": 4, "draw": s_again},
    {"line": 5, "draw": s_just_you},
    {"line": 6, "draw": s_alone},
    {"line": 7, "draw": s_open, "grain": 26},
    {"line": 8, "draw": s_double, "grain": 28, "fade_out": 0.4},
]

SFX = [
    (0, -0.2, "el:old desk phone ringing once then picked up|1.5", 0.7),
    (4, 0.0, "el:old desk phone ringing in a quiet motel office|2", 0.9),
    (6, 0.0, "el:buzzing vending machine and fluorescent hum in a silent room|3", 0.6),
    (7, 0.4, "el:motel room door opening slowly, outdoors at night|2", 0.8),
    (8, 2.6, "el:footsteps on concrete getting closer|3", 0.8),
]
AMBIENCE = [("night", 0.6)]
MUSIC = [(0, "dread"), (2, "creep"), (5, "dread")]
STINGERS = [(5, 0.8, "sting"), (7, 0.4, "heartbeat"), (8, 1.1, "sting")]

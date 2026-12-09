"""HOME EARLY. Original Maplewick horror short (fiction, mimic).

Hook: the parents' one rule for the babysitter: if we come home before midnight, hide.
Escalation: 11:40, the front door opens, "We're home!" Then a text from Mom: stuck in traffic, home at one.
Climax (shown): under the bed with the boy; two pairs of feet come in; Mom's voice asks for the babysitter.
Ending: "They always come early. Last time, the babysitter answered."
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
from sets import rect, door, hallway  # noqa: E402
from scenes2 import bedroom2, bed2, messages, phone_frame, text, UI  # noqa: E402

SLUG = "009-home-early"
TITLE = "The Parents' One Rule: If We Come Home Early, Hide"
SEED = 99
VOICES = {"ava": cast.VOICES["ava"], "mom": cast.VOICES["mom"]}

LINES = [
    {"voice": "ava", "tag": "[uneasy]", "text": "The parents left me one rule: \"If we come home before midnight... hide.\"", "pause": 0.3},
    {"voice": "ava", "text": "I thought it was a joke. Their son, Leo, didn't laugh.", "pause": 0.3},
    {"voice": "ava", "text": "At 11:40, the front door opened. \"We're home!\" Mom called.", "pause": 0.2},
    {"voice": "ava", "tag": "[scared]", "text": "Then my phone buzzed. A text from Mom: \"Stuck in traffic. Home around one.\"", "pause": 0.35},
    {"voice": "ava", "tag": "[panicked whisper]", "text": "Leo grabbed my hand and pulled me under his bed.", "pause": 0.3},
    {"voice": "ava", "tag": "[whispers]", "text": "Footsteps came up the stairs. Slow. Two people.", "pause": 0.3},
    {"voice": "mom", "tag": "[sweet, sing-song, slightly wrong]", "text": "Leo, sweetie? Is the babysitter with you?", "pause": 0.4, "fx": "muffled", "gain": 0.9},
    {"voice": "ava", "tag": "[terrified whisper]", "text": "Leo put a finger to his lips. \"They always come early,\" he whispered.", "pause": 0.35},
    {"voice": "ava", "tag": "[barely a whisper]", "text": "\"Last time... the babysitter answered.\"", "pause": 0.2},
]
TAIL = 1.6
CAPTION_STYLE = {"y": 1500}
EMPHASIS = {"rule", "hide", "laugh", "home", "traffic", "one", "bed", "two", "babysitter", "early", "answered"}

ava, leo, mom, dad = cast.get("ava"), cast.get("leo"), cast.get("mom"), cast.get("dad")
blink = Blinker(91)
blink_scared = Blinker(93, scared=True)
LAMP = Light(-0.6, -0.5, rim=col("#ffd0a0"), rim_k=0.4, shadow=0.6)
NIGHT = Light(0.6, -0.5, rim=col("#9db8ff"), rim_k=0.55, shadow=0.55)
MIMIC = {"grin": 0.0, "brow": "blank", "blink": 0.0, "gaze": (0.0, 0.0)}


def living(c, t, cam, ava_face=None, leo_face=None, door_open=0.0, figures=0.0, note=False, ava_pose=None):
    """living room by the front door, warm lamp; the parents' note on the fridge-style corkboard"""
    c.save(); cam.apply(c, t)
    wall = col("#4a3e3a")
    c.drawRect(skia.Rect(0, 0, W, 1460), skia.Paint(Color=wall))
    c.drawRect(skia.Rect(0, 1460, W, H), skia.Paint(Color=col("#3a2c24")))
    rect(c, -10, 1430, W + 10, 1466, col("#5a4a44"), 3)
    door(c, 700, 440, 1000, 1440, door_open, wall, dark_inside="dark", color="#7a5a40")
    if door_open > 0.05 and figures:
        a = int(255 * figures)
        for k, fx in enumerate((790, 900)):
            c.drawRect(skia.Rect(fx - 40, 620 - k * 30, fx + 40, 1440), skia.Paint(Color=skia.Color(8, 8, 10, a)))
            c.drawCircle(fx, 590 - k * 30, 46, skia.Paint(AntiAlias=True, Color=skia.Color(8, 8, 10, a)))
    # sofa + lamp + note
    rect(c, 60, 1180, 560, 1460, col("#5a3a3a"), 4)
    rect(c, 60, 1100, 560, 1200, col("#6a4646"), 4)
    c.drawLine(610, 1460, 610, 980, skia.Paint(AntiAlias=True, Color=col("#2a2a2a"), StrokeWidth=8))
    sh = skia.Path(); sh.moveTo(560, 990); sh.lineTo(660, 990); sh.lineTo(640, 900); sh.lineTo(580, 900); sh.close()
    c.drawPath(sh, skia.Paint(AntiAlias=True, Color=col("#ffe2b0")))
    if note:
        rect(c, 220, 560, 520, 860, col("#f4ecd0"), 4)
        text(c, "RULES", 370, 620, UI(44, True), 0xFF222222, center=True)
        text(c, "Bed by 9", 250, 690, UI(32), 0xFF333333)
        text(c, "No sugar", 250, 740, UI(32), 0xFF333333)
        text(c, "If we come home", 250, 800, UI(30, True), 0xFFB01818)
        text(c, "before 12, HIDE.", 250, 840, UI(30, True), 0xFFB01818)
    ava.draw(c, 330, 1700, 112, pose=ava_pose or breathe(t), face=ava_face or {"blink": blink(t)}, light=LAMP)
    leo.draw(c, 560, 1700, 112, pose=breathe(t + 1), face=leo_face or {"blink": blink(t + 2), "brow": "worry"}, light=LAMP, facing=-1)
    Lighting(col("#4a4250")).point(610, 940, 800, col("#ffd8a0"), 1.0).apply(c, cam, t)
    c.restore()


def under_bed(c, t, feet=0.0, stop=False, leo_face=None, ava_face=None, leo_finger=0.0, crouch=0.0, hand=0.0):
    """floor-level view from under the bed: slats overhead, Leo and her lying on the carpet in the
    foreground, the bedroom door at the back; legs walk in and stop by the bed."""
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=col("#2a2a3a")))
    # far wall + door with hallway light
    c.drawRect(skia.Rect(0, 560, W, 1080), skia.Paint(Color=col("#323a52")))
    c.drawRect(skia.Rect(0, 1080, W, H), skia.Paint(Color=col("#2a2430")))
    rect(c, 560, 600, 820, 1090, col("#e8d8b0"), 4)
    # legs entering (cropped by the bed edge above): two people walking in step, then stopping
    for k, (who, x0) in enumerate(((mom, 640), (dad, 760))):
        u = feet
        x = x0 + 150 * u + 70 * k
        pose = walk(t * 0.6 + k * 0.5, 0.6) if (not stop and 0 < u < 1) else {}
        if k == 0 and crouch:  # her knees slowly bend: she is getting down to look
            pose = {"near_hip": -60 * crouch, "far_hip": -55 * crouch, "near_knee": -110 * crouch, "far_knee": -105 * crouch,
                    "bob": 0.9 * crouch, "lean": 25 * crouch}
        who.draw(c, x, 1150 + 110 * u, 150 + 70 * u, pose=pose, face={}, light=Light(0.6, -0.4, rim=col("#ffe8b8"), rim_k=0.9, shadow=0.6), facing=-1)
    # bed underside (top of frame) occludes everything above the shins
    c.drawRect(skia.Rect(0, 0, W, 900), skia.Paint(Color=col("#0c0b10")))
    for x in range(-40, W, 150):
        c.drawRect(skia.Rect(x, 860, x + 110, 900), skia.Paint(Color=col("#2a1e18")))
    c.drawRect(skia.Rect(0, 880, W, 912), skia.Paint(Color=col("#3a2a20")))
    if hand:  # a pale hand comes down and spreads its fingers on the carpet at the bed's edge
        a = int(255 * min(1.0, hand * 1.5))
        hy = 760 + 330 * hand
        hx = 560
        c.drawRoundRect(skia.Rect(hx - 30, 880, hx + 30, hy), 28, 28, skia.Paint(AntiAlias=True, Color=skia.Color(60, 44, 70, a)))
        c.drawOval(skia.Rect(hx - 62, hy - 38, hx + 62, hy + 38), skia.Paint(AntiAlias=True, Color=skia.Color(216, 204, 196, a)))
        for k_ in range(4):
            fx = hx - 64 + k_ * 36
            c.drawRoundRect(skia.Rect(fx, hy, fx + 22, hy + 90 + 14 * (k_ % 2)), 11, 11, skia.Paint(AntiAlias=True, Color=skia.Color(216, 204, 196, a)))
            c.drawRoundRect(skia.Rect(fx, hy, fx + 22, hy + 90 + 14 * (k_ % 2)), 11, 11, skia.Paint(AntiAlias=True, Color=skia.Color(14, 11, 16, a), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    # the two of them, lying on their fronts, faces toward camera, in the dark foreground
    for who, x, face in ((ava, 330, ava_face or {"brow": "fear", "wide": 1, "gaze": (0.3, -0.5), "blink": blink_scared(t)}),
                         (leo, 620, leo_face or {"brow": "worry", "gaze": (-0.6, -0.2), "blink": blink(t)})):
        Hc = 210 if who is ava else 185
        j = who.skeleton({}, Hc)
        c.save()
        c.clipRect(skia.Rect(0, 1240, W, H))
        pose = {"near_shoulder": -88 * leo_finger, "near_elbow": -150 * leo_finger, "near_grip": 0.7} if who is leo else {}
        who.draw(c, x - j["head"][0], 1420 - j["head"][1], Hc, pose=pose, face=face, light=Light(0.0, -1.0, rim=col("#e8d8b0"), rim_k=0.5),
                 facing=1 if who is ava else -1)
        c.restore()
    Lighting(col("#3a3c4c")).point(690, 900, 900, col("#ffe8b8"), 1.3).point(560, 1250, 600, col("#c8c0b0"), 0.7).apply(c, None, t, glow=True)


# ---------------------------------------------------------------- shots

def s_rule(c, t, T, ctx):
    # first frame: the handwritten rules, the last one in red, push in
    z = 1.9 + 0.6 * ease(t / T)
    living(c, t, Cam(370, 760, z, seed=1), note=True)


def s_read(c, t, T, ctx):
    # she reads the note, half smiling; Leo watches her, not smiling
    living(c, t, Cam(430, 1150, 2.0, seed=11), note=True,
           ava_face={"smile": 0.35, "gaze": (-0.2, -0.9), "blink": blink(t), "brow": "neutral"},
           leo_face={"brow": "worry", "gaze": (-1, -0.2), "blink": blink(t + 2)})


def s_leo(c, t, T, ctx):
    laugh = 0.5 * ease(t / 0.4) * (1 - ease((t - 1.6) / 0.4))
    living(c, t, Cam(450, 1180, 1.6, seed=2), note=True,
           ava_face={"smile": laugh, "mouth": "C" if 0.2 < t < 1.3 else "X", "blink": blink(t), "gaze": (1, 0)},
           leo_face={"brow": "worry", "gaze": (-1, -0.1), "blink": blink(t + 2), "smile": -0.4})


def s_door(c, t, T, ctx):
    op = ease((t - 0.3) / 0.6)
    turn = ease((t - 0.5) / 0.4)
    living(c, t, Cam(660, 1050, 1.15, seed=3), door_open=0.45 * op, figures=op,
           ava_face={"smile": 0.4 * turn, "gaze": (1, -0.2), "blink": blink(t)}, leo_face={"brow": "fear", "wide": 1, "gaze": (-1, 0), "blink": 0.0})


def s_text(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    msgs = [(False, "Have fun! Back by 1 ❤️", -1.0), (False, "Stuck in traffic. Home around one.", 0.6)]

    def scr(cc, r, tt):
        messages(cc, r, tt, msgs, title="Mom")
    phone_frame(c, 540, 960 + 6 * math.sin(t * 25) * (t > 0.6), 1.3, scr, t)


def s_grab(c, t, T, ctx):
    # Leo grabs her wrist and they run out of frame left, toward the stairs
    pull = ease((t - 0.3) / (T - 0.3))
    cam = Cam(450, 1150, 1.5, shake=3, seed=5)
    c.save(); cam.apply(c, t)
    living(c, t, Cam(540, 960, 1.0), ava_face={"blink": 0.0}) if False else None
    c.restore()
    c.save(); cam.apply(c, t)
    wall = col("#4a3e3a")
    c.drawRect(skia.Rect(0, 0, W, 1460), skia.Paint(Color=wall))
    c.drawRect(skia.Rect(0, 1460, W, H), skia.Paint(Color=col("#3a2c24")))
    rect(c, 60, 1180, 560, 1460, col("#5a3a3a"), 4)
    rect(c, 60, 1100, 560, 1200, col("#6a4646"), 4)
    door(c, 700, 440, 1000, 1440, 0.45, wall, dark_inside="dark", color="#7a5a40")
    run = walk(t, 1.5, run=True) if pull > 0.05 else breathe(t)
    leo.draw(c, 560 - 700 * pull, 1700, 112, pose=merge(run, {"far_shoulder": 70}), face={"brow": "fear", "wide": 0.8, "gaze": (1, 0), "blink": 0.0},
             light=LAMP, facing=-1)
    ava.draw(c, 360 - 640 * pull + 120 * (1 - pull) * 0, 1700, 112, pose=merge(walk(t + 0.2, 1.5, run=True) if pull > 0.05 else breathe(t), {"near_shoulder": -60, "near_elbow": -10}),
             face={"brow": "fear", "wide": 1, "gaze": (1, 0), "blink": 0.0}, light=LAMP, facing=-1)
    Lighting(col("#4a4250")).point(610, 940, 800, col("#ffd8a0"), 1.0).apply(c, cam, t)
    c.restore()


def s_steps(c, t, T, ctx):
    under_bed(c, t, feet=min(1.0, t / (T * 0.9)))


def s_voice(c, t, T, ctx):
    under_bed(c, t, feet=1.0, stop=True, crouch=ease((t - 0.6) / (T - 0.6)) * 0.6)


def s_finger(c, t, T, ctx):
    under_bed(c, t, feet=1.0, stop=True, leo_finger=ease(t / 0.5), crouch=0.6 + 0.4 * ease(t / T),
              leo_face={"brow": "worry", "gaze": (-1, -0.1), "blink": blink(t), "mouth": "F" if 1.2 < t < T - 0.3 else "X"})


def s_end(c, t, T, ctx):
    if t < T * 0.55:  # the hand comes down onto the carpet
        under_bed(c, t, feet=1.0, stop=True, crouch=1.0, hand=ease(t / (T * 0.45)),
                  ava_face={"brow": "fear", "wide": 1, "gaze": (-0.8, -0.3), "blink": 0.0, "gasp": 0.3})
        return
    t = t - T * 0.55
    # close on her face under the bed
    Hc = 520
    j = ava.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#08080c")))
    z = 1.0 + 0.15 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    c.drawRect(skia.Rect(0, 0, W, 760), skia.Paint(Color=col("#0c0b10")))
    for x in range(-40, W, 150):
        c.drawRect(skia.Rect(x, 720, x + 110, 760), skia.Paint(Color=col("#2a1e18")))
    ava.draw(c, 540 - j["head"][0], 1150 - j["head"][1], Hc, pose=breathe(t, scared=1),
             face={"brow": "fear", "wide": 1, "gaze": (0.1, -0.6), "blink": 0.0, "gasp": 0.2}, light=Light(0.0, -1.0, rim=col("#e8d8b0"), rim_k=0.5))
    Lighting(col("#1a1c26")).point(540, 700, 800, col("#e8d8b0"), 0.9).apply(c)
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_rule},
    {"line": 0, "at": 0.5, "draw": s_read},
    {"line": 1, "draw": s_leo},
    {"line": 2, "draw": s_door},
    {"line": 3, "draw": s_text},
    {"line": 4, "draw": s_grab},
    {"line": 5, "draw": s_steps, "fade_in": 0.2},
    {"line": 6, "draw": s_voice},
    {"line": 7, "draw": s_finger},
    {"line": 8, "draw": s_end, "fade_out": 0.4},
]

SFX = [
    (2, 0.2, "el:front door unlocking and opening, keys|1.5", 0.9),
    (3, 0.1, "el:phone vibrating on a wooden table|1", 0.8),
    (4, 0.3, "el:two people scrambling, sliding under a bed on carpet|1.5", 0.8),
    (5, 0.0, "el:slow heavy footsteps climbing wooden stairs, two people in step|4", 0.9),
    (7, 0.0, "el:child whispering shh very quietly|1", 0.5),
]
AMBIENCE = [("interior", 0.7)]
MUSIC = [(0, "creep"), (3, "dread")]
STINGERS = [(3, 0.6, "sting"), (6, 0.0, "heartbeat"), (8, 2.0, "sting")]

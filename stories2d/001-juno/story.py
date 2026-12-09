"""JUNO. Original Maplewick horror short (fiction).

Logline: a dog stares at the hall closet for nine nights. A night-vision recording shows he was
never watching it. He was holding it shut. The ending turns the mimic idea inward: the thing in
the closet has learned the owner's voice.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H, dust, fog, footage  # noqa: E402
from rig import Light, col  # noqa: E402
from sets import bed, bedroom, hallway, rect  # noqa: E402

SLUG = "001-juno"
TITLE = "My Dog Wasn't Watching the Closet"
SEED = 7
SPEED = 1.03
VOICES = {"maya": cast.VOICES["maya"]}
NS = {"stability": 0.5}

LINES = [
    {"voice": "maya", "tag": "[quietly]", "text": "For nine nights, my dog stared at the hallway closet.", "pause": 0.19},
    {"voice": "maya", "tag": "[uneasy]", "text": "He wouldn't eat. He wouldn't sleep. He just... watched it.", "pause": 0.28},
    {"voice": "maya", "text": "Every morning, I checked inside. Coats. Boxes. Nothing.", "pause": 0.22},
    {"voice": "maya", "tag": "[quietly]", "text": "So on night ten, I left my phone recording.", "pause": 0.31},
    {"voice": "maya", "tag": "[whispers]", "text": "At 3:40 a.m., the closet door opened. Just an inch.", "pause": 0.25},
    {"voice": "maya", "tag": "[nervously]", "text": "Juno got up... and leaned his whole body against it. Until it clicked shut.", "pause": 0.34},
    {"voice": "maya", "tag": "[shaken]", "text": "He was never watching it. He was holding it shut.", "pause": 0.43},
    {"voice": "maya", "text": "So tonight, I locked us both in my bedroom.", "pause": 0.22},
    {"voice": "maya", "tag": "[whispers]", "text": "At 3:40, Juno started whining at the door.", "pause": 0.31},
    {"voice": "maya", "tag": "[whispers]", "text": "Juno... come here, boy.", "pause": 0.37, "fx": "muffled", "caption": False,
     "gain": 0.8},
    {"voice": "maya", "tag": "[terrified, whispering]", "text": "Someone in the hallway was calling him. In my voice.", "pause": 0.12},
]
TAIL = 1.3
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"nine", "closet", "nothing", "3:40", "opened", "shut", "holding", "whining", "voice", "calling"}

maya = cast.get("maya")
juno = cast.juno()
blink = Blinker(3)
blink_scared = Blinker(5, scared=True)
_jb = Blinker(17)


def jblink(t):
    return _jb(t)
MOON = Light(0.75, -0.45, rim=col("#9db8ff"), rim_k=0.55, shadow=0.55)
WARM = Light(-0.7, -0.4, rim=col("#ffc890"), rim_k=0.35, shadow=0.6)


def night_hall(c, t, cam, door=0.04, ir=False, juno_pose=None, juno_x=520, maya_at=None, maya_pose=None, maya_face=None,
               table_phone=False, dawn=0.0, juno_facing=1):
    c.save()
    cam.apply(c, t)
    hallway(c, {"door": door, "dawn": dawn, "inside": "coats" if dawn > 0.5 else "dark"})
    # side table with key bowl (left of the closet)
    rect(c, 440, 1230, 600, 1250, col("#5a4030"), 3)
    rect(c, 455, 1250, 470, 1440, col("#4a3426"), 2)
    rect(c, 570, 1250, 585, 1440, col("#4a3426"), 2)
    if table_phone:
        rect(c, 485, 1200, 565, 1232, col("#111114"), 2)
        c.drawCircle(498, 1216, 5, skia.Paint(AntiAlias=True, Color=0xFFE03030 if int(t * 2) % 2 == 0 else 0xFF501010))
    if juno_pose is not None:
        juno.draw(c, juno_x, 1700, 66, juno_pose, light=MOON if dawn < 0.5 else WARM, facing=juno_facing, t=t)
    if maya_at is not None:
        maya.draw(c, maya_at[0], maya_at[1], 112, pose=maya_pose or breathe(t), face=maya_face or {},
                  light=MOON if dawn < 0.5 else WARM)
    lit = Lighting(col("#7a8496") if ir else (col("#34405c") if dawn < 0.5 else col("#8a8070")))
    if dawn < 0.5:
        lit.point(880, 760, 950, col("#7890cc"), 1.0).point(560, 1550, 600, col("#4a5a84"), 0.8)
    else:
        lit.point(700, 700, 1200, col("#ffd8a8"), 0.7)
    lit.apply(c, cam, t)
    c.restore()
    fog(c, t, alpha=14 if dawn < 0.5 else 6, seed=2)


# ---------------------------------------------------------------- shots

def s_open(c, t, T, ctx):
    # first frame: dog rigid, staring at a door left open a sliver of black
    z = 1.5 + 0.2 * ease(t / T)
    cam = Cam(790, 1430, z, shake=2, seed=1)
    drift = 0.1 + 0.07 * ease(t / 2.2) - 0.03 * ease((t - 2.6) / 1.0)
    flick = ease((t - 1.6) / 0.25) - ease((t - 2.2) / 0.3)
    pose = {"sit": 1, "head_ang": -6 + 1.5 * math.sin(t * 0.8) - 6 * flick, "ear": 0.15 + 0.5 * flick,
            "tail_ang": -20 - 25 * flick, "blink": jblink(t), "breath_rate": 0.9}
    night_hall(c, t, cam, door=drift, juno_pose=pose, juno_x=640)


def s_dog_close(c, t, T, ctx):
    # tight on Juno's head; full food bowl untouched behind him
    cam = Cam(600, 1530, 2.7 + 0.25 * ease(t / T), shake=1.5, seed=2)
    c.save()
    cam.apply(c, t)
    hallway(c, {"door": 0.12})
    c.drawOval(skia.Rect(330, 1660, 440, 1700), skia.Paint(AntiAlias=True, Color=0xFF8A2E2E))
    c.drawOval(skia.Rect(340, 1655, 430, 1675), skia.Paint(AntiAlias=True, Color=0xFF6A4A2A))
    look = ease((t - (T - 1.0)) / 0.25)
    juno.draw(c, 470, 1700, 66, {"sit": 1, "head_ang": -6 + 8 * math.sin(t * 1.3) * (1 - look) + 10 * look,
                                 "ear": 0.1 + 0.25 * abs(math.sin(t * 2.2)), "tail_ang": -20 + 6 * math.sin(t * 0.7),
                                 "mouth": 0.25 * max(0.0, math.sin(t * 4.0)) * (t < 1.5), "blink": jblink(t + 1),
                                 "breath_rate": 1.1, "whale_eye": look > 0.5}, light=MOON, t=t)
    Lighting(col("#25304a")).point(880, 760, 900, col("#6f86c0"), 0.9).point(600, 1500, 400, col("#4a5a80"), 0.7).apply(c, cam, t)
    c.restore()


def s_door_slit(c, t, T, ctx):
    cam = Cam(900, 1050, 2.0 + 0.45 * ease(t / T), seed=3)
    night_hall(c, t, cam, door=0.12 + 0.05 * ease(t / T))
    shift = ease((t - 0.5) / (T - 0.5))
    c.save(); cam.apply(c, t)
    c.drawOval(skia.Rect(950, 820 - 40 * shift, 990, 900 - 40 * shift),
               skia.Paint(AntiAlias=True, Color=skia.Color(170, 170, 180, int(55 * shift)),
                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    c.restore()
    # breath of cold air: dust drifting out of the gap
    dust(c, t, n=30, rect=(560, 300, 1080, 1700), alpha=45)


def s_morning(c, t, T, ctx):
    # dawn: Maya opens the closet, looks in, glances back at Juno
    u = ease(min(1, t / 1.0))
    door = 0.9 * u
    gl = ease((t - (T - 1.4)) / 0.4)
    face = {"brow": "worry", "gaze": (0.9 - 1.6 * gl, 0.1), "blink": blink(t), "tired": 1, "turn": -0.6 * gl}
    pose = merge(breathe(t), {"near_shoulder": -70 * (1 - u * 0.6), "near_elbow": -20})
    cam = Cam(640, 1080, 1.25, seed=4)
    night_hall(c, t, cam, door=door, dawn=1.0, maya_at=(560, 1700), maya_pose=pose, maya_face=face,
               juno_pose={"sit": 1, "head_ang": -4, "ear": 0.2, "tail_ang": -20}, juno_x=250)


def s_phone(c, t, T, ctx):
    # night ten: Maya sets the phone on the table and backs away
    u = ease(t / 1.4)
    back = ease((t - 1.6) / 1.2)
    pose = merge(breathe(t), {"near_shoulder": -75 * (u - back) - 5, "near_elbow": -25 * (u - back), "lean": 6 * (u - back)})
    face = {"brow": "worry", "gaze": (0.8, 0.5 - 0.6 * back), "blink": blink(t + 3), "tired": 1}
    cam = Cam(520, 1250, 1.5 - 0.1 * ease(t / T), seed=5)
    night_hall(c, t, cam, maya_at=(330 - 60 * back, 1700), maya_pose=pose, maya_face=face, table_phone=t > 1.2,
               juno_pose={"sit": 1, "head_ang": -6, "ear": 0.15}, juno_x=560)


def _footage_scene(t, door, jpose, jx):
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    night_hall(g, t, Cam(720, 1420, 1.2), door=door, juno_pose=jpose, juno_x=jx, ir=True)
    return sub.makeImageSnapshot()


def s_rec_open(c, t, T, ctx):
    door = 0.04 + 0.16 * ease((t - 0.5) / (T - 1.0))
    jp = {"sit": 1, "head_ang": -6, "ear": 0.1}
    sec = 12 + int(t)
    footage(_footage_scene(t, door, jp, 470), c, t, label="NIGHT MODE", stamp=f"03:40:{sec:02d}", mode="phone",
            frame=ctx.frame)


def s_rec_lean(c, t, T, ctx):
    # Juno stands, walks to the door, leans into it until it closes
    stand = ease(t / 0.6)
    walk_u = ease((t - 0.6) / 1.4)
    rear = ease((t - 2.0) / 0.7)
    door = 0.2 * (1 - ease((t - 2.6) / max(0.5, T - 3.2)))
    jx = 470 + 360 * walk_u
    push = 0.06 * math.sin(t * 9) * rear * (door > 0.02)
    jp = {"sit": 1 - stand, "head_ang": -10 * rear, "ear": 0.7 * rear, "rear": rear + push,
          "walk": (t * 1.4) % 1 if 0.6 < t < 2.0 else None, "tail_ang": -20 - 40 * rear}
    sec = 12 + int(t + 4)
    footage(_footage_scene(t, door, jp, jx), c, t, label="NIGHT MODE", stamp=f"03:40:{sec:02d}", mode="phone",
            frame=ctx.frame)


def s_realise(c, t, T, ctx):
    # close-up of Maya lit from below by the phone, the realisation lands
    Hc = 470
    j = maya.skeleton({}, Hc)
    cam_y = 0.0
    z = 1.0 + 0.08 * ease(t / T)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.drawPaint(skia.Paint(Color=col("#10141f")))
    turn = ease((t - 1.6) / 0.8)
    face = {"brow": "fear", "wide": 0.6 + 0.4 * ease(t / 1.5), "gaze": (0.5 - 1.4 * turn, 0.7 - 0.7 * turn),
            "blink": blink_scared(t), "gasp": 0.5 * ease((t - 1.0) / 0.5), "tired": 1, "turn": -0.5 * turn}
    c.translate(3 * math.sin(t * 23), 2 * math.sin(t * 19))
    maya.draw(c, 520 - j["head"][0], 1150 - j["head"][1] + cam_y, Hc, pose=breathe(t, scared=1), face=face,
              light=Light(0.2, 0.9, rim=col("#bcd6ff"), rim_k=0.6, shadow=0.45), props={"phone": "lit"})
    Lighting(col("#1c2236")).point(560, 1500, 800, col("#a8c4ff"), 1.0).apply(c)
    c.restore()


def s_bedroom(c, t, T, ctx):
    cam = Cam(560, 1180, 1.15, seed=6)
    c.save()
    cam.apply(c, t)
    bedroom(c, {"lamp": 0.0, "hall_light": 0.3})
    maya.draw(c, 300, 1560, 110, pose=merge(breathe(t), {"near_hip": -85, "far_hip": -85, "near_knee": -85,
                                                          "far_knee": -85, "bob": 1.75, "lean": -4}),
              face={"brow": "worry", "gaze": (0.9 + 0.1 * math.sin(t), 0.2 - 0.3 * ease((t - 1.2) / 0.5)),
                    "blink": blink(t + 7), "tired": 1, "turn": 0.3 * ease((t - 1.2) / 0.6)}, light=MOON)
    bed(c, 180, 1560)
    up = ease((t - 1.6) / 0.4)
    juno.draw(c, 720, 1760, 60, {"sit": 1, "head_ang": -8 - 10 * up, "ear": 0.2 - 0.2 * up + 0.8 * up * (t > T - 0.6),
                                 "blink": jblink(t + 2), "breath_rate": 0.8}, light=MOON, t=t)
    Lighting(col("#2c3652")).point(270, 640, 650, col("#8fa8e0"), 0.85).rect(skia.Rect(760, 1430, 1050, 1460),
                                                                               col("#b0c0e0"), 0.8, 30).apply(c, cam, t)
    c.restore()


def s_whine(c, t, T, ctx):
    cam = Cam(820, 1520, 2.0 + 0.2 * ease(t / T), shake=2, seed=7)
    c.save()
    cam.apply(c, t)
    bedroom(c, {"lamp": 0.0, "hall_light": 0.4})
    mo = 0.3 + 0.3 * abs(math.sin(t * 5))
    juno.draw(c, 720, 1760, 60, {"sit": 0, "head_ang": -14, "ear": 1, "tail_ang": -80, "mouth": mo,
                                 "whale_eye": 1, "lean": 0.1 * math.sin(t * 3)}, light=MOON, t=t)
    Lighting(col("#2c3652")).point(900, 1450, 520, col("#b8c8e8"), 1.1).apply(c, cam, t)
    c.restore()


def s_gap(c, t, T, ctx):
    # the light under the door: two shadows step into it
    cam = Cam(905, 1440, 3.6 + 0.3 * ease(t / T), seed=8)
    feet = ease((t - 0.6) / 0.5) * (0.85 + 0.15 * math.sin(t * 2.3))
    c.save()
    cam.apply(c, t)
    bedroom(c, {"lamp": 0.0, "hall_light": 0.7, "feet_under_door": feet})
    Lighting(col("#2a3248")).rect(skia.Rect(740, 1420, 1070, 1470), col("#d0dcf8"), 2.2, 26).apply(c, cam, t)
    c.restore()


def s_end(c, t, T, ctx):
    Hc = 560
    j = maya.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0c0f18")))
    turn = ease((t - 0.9) / 1.4)
    face = {"brow": "fear", "wide": 1, "gaze": (1.0 - 0.2 * turn, 0.0), "blink": blink_scared(t) if t < 1.2 else 0.0,
            "gasp": 0.3 + 0.4 * ease((t - 2.4) / 0.3), "tired": 1, "turn": 0.25 * turn}
    z = 1.0 + 0.12 * ease(t / T)
    c.save()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    maya.draw(c, 470 - j["head"][0], 1000 - j["head"][1], Hc, pose=breathe(t, scared=1), face=face,
              light=Light(0.9, -0.2, rim=col("#9db8ff"), rim_k=0.7, shadow=0.4))
    Lighting(col("#141a2a")).point(980, 900, 700, col("#8fa8e0"), 0.9).apply(c)
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_open},
    {"line": 1, "draw": s_dog_close},
    {"line": 1, "at": 0.62, "draw": s_door_slit},
    {"line": 2, "draw": s_morning, "fade_in": 0.25},
    {"line": 3, "draw": s_phone},
    {"line": 4, "draw": s_rec_open, "grain": 30, "fade_in": 0.2},
    {"line": 5, "draw": s_rec_lean, "grain": 30},
    {"line": 6, "draw": s_realise},
    {"line": 7, "draw": s_bedroom, "fade_in": 0.3},
    {"line": 8, "draw": s_whine},
    {"line": 9, "draw": s_gap},
    {"line": 10, "draw": s_end, "fade_out": 0.5},
]

# (line, seconds after line start, kind, gain)
SFX = [
    (0, -0.2, "el:low wooden floor creak in a quiet house at night|1.5", 0.5),
    (2, 0.15, "creak", 0.6),
    (3, 1.2, "el:smartphone placed on a wooden table, soft tap|1", 0.7),
    (4, 0.8, "el:slow creaking closet door opening an inch, quiet house|2.5", 0.9),
    (5, 0.4, "el:dog paws on hardwood floor, a few steps|1.5", 0.7),
    (5, 2.8, "el:door latch clicking shut softly|0.8", 1.0),
    (8, 0.2, "el:dog whining softly and anxiously at a closed door|3", 0.9),
    (9, -0.3, "el:slow footsteps stopping outside a bedroom door|1.5", 0.6),
]
AMBIENCE = [("interior", 0.8)]
MUSIC = [(0, "creep"), (6, "dread"), (9, "dread")]
STINGERS = [(4, 0.9, "heartbeat"), (6, 0.0, "sting"), (10, 2.0, "sting")]

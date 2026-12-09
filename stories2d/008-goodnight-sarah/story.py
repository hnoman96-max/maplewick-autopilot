"""GOODNIGHT, SARAH. Original Maplewick horror short (fiction, home intruder).

Hook: her smart speaker says "Goodnight, Sarah" at 2 a.m. She lives alone; she isn't Sarah.
Evidence: voice history shows a woman whispering to it every night at 2 a.m. for six months,
since the week she moved in. The newest entry, thirty seconds ago: "She's awake."
Ending (shown): the attic hatch above her bed slides open. The speaker was saying goodnight to
the woman who lives in her ceiling.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H  # noqa: E402
from rig import Light, col  # noqa: E402
from scenes2 import bed2, bedroom2, phone_frame  # noqa: E402
from scenes3 import ceiling, speaker, voice_log  # noqa: E402

SLUG = "008-goodnight-sarah"
TITLE = "My Smart Speaker Said Goodnight to Someone Else"
SEED = 88
VOICES = {"maya": "hpp4J3VqNfWAUOO0d1Us"}  # Bella: warm American female

LINES = [
    {"voice": "maya", "tag": "[unsettled]", "text": "At 2 a.m., my smart speaker whispered, \"Goodnight, Sarah.\" I live alone. My name isn't Sarah.", "pause": 0.3},
    {"voice": "maya", "text": "So I opened the app and checked the voice history.", "pause": 0.2},
    {"voice": "maya", "tag": "[uneasy]", "text": "Every night at 2 a.m., a woman had been talking to it. Whispering.", "pause": 0.3},
    {"voice": "maya", "tag": "[reading, quietly]", "text": "\"Turn off the hallway camera.\" \"Is she asleep?\" \"Goodnight.\"", "pause": 0.3},
    {"voice": "maya", "text": "The first recording was from six months ago. The week I moved in.", "pause": 0.3},
    {"voice": "maya", "tag": "[scared]", "text": "The newest one was from thirty seconds ago. It said, \"She's awake.\"", "pause": 0.45},
    {"voice": "maya", "tag": "[whispers]", "text": "Right above my bed, the attic hatch... slid open.", "pause": 0.45},
    {"voice": "maya", "tag": "[terrified whisper]", "text": "It was never saying goodnight to me. It was saying goodnight to the woman who lives in my ceiling.", "pause": 0.2},
]
TAIL = 1.5
CAPTION_STYLE = {"y": 1500}
EMPHASIS = {"sarah", "alone", "history", "whispering", "asleep", "moved", "awake", "hatch", "ceiling"}

maya = cast.get("maya")
blink = Blinker(81)
blink_scared = Blinker(83, scared=True)
MOON = Light(0.6, -0.5, rim=col("#9db8ff"), rim_k=0.55, shadow=0.55)
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 4,
       "near_shoulder": -70, "near_elbow": -70, "near_grip": 0.85, "far_shoulder": -40, "far_elbow": -60}
ROWS = [("Tonight  2:14 AM", "She's awake."), ("Tonight  2:00 AM", "Goodnight."), ("Tonight  1:59 AM", "Is she asleep?"),
        ("Tonight  1:58 AM", "Turn off the hallway camera."), ("Dec 8  2:00 AM", "Goodnight."), ("Dec 8  1:59 AM", "Is she asleep?")]
FIRST = [("Jun 3  2:00 AM", "Is anyone living here yet?"), ("Jun 3  2:01 AM", "Goodnight."), ("Jun 4  2:00 AM", "She's pretty."),
         ("Jun 5  2:00 AM", "Turn off the hallway camera.")]


def room(c, t, cam, lying=True, face=None, ring=0.0, pose=None, phone=False):
    c.save(); cam.apply(c, t)
    bedroom2(c, t, {})
    speaker(c, 150, 1180, 0.8, ring=ring, t=t)
    bed2(c, 260, 1500)
    if lying:
        c.save(); c.translate(1120, 1318); c.rotate(-90)
        maya.draw(c, 0, 0, 105, pose=breathe(t, rate=0.25), face=face or {"blink": 1.0}, light=MOON)
        c.restore()
        bl = skia.Path()
        bl.moveTo(440, 1290); bl.cubicTo(560, 1215, 840, 1250, 1045, 1360); bl.lineTo(1045, 1520); bl.lineTo(440, 1520); bl.close()
        c.drawPath(bl, skia.Paint(AntiAlias=True, Color=col("#55607e")))
        c.drawPath(bl, skia.Paint(AntiAlias=True, Color=0xFF0E0B10, Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    else:
        maya.draw(c, 720, 1800, 112, pose=pose or merge(SIT, breathe(t)), face=face or {}, light=MOON, props={"phone": "lit"} if phone else None)
    lit = Lighting(col("#3a4668")).point(880, 420, 850, col("#8fa8e0"), 0.85)
    if ring:
        lit.point(150, 1060, 420, col("#3aa0ff"), 1.2 * ring)
    lit.apply(c, cam, t)
    c.restore()


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    ring = 1.0 if 0.3 < t < 2.6 else 0.0
    wake = ease((t - 0.8) / 0.2)
    room(c, t, Cam(420, 1250, 1.55 + 0.15 * ease(t / T), seed=1), ring=ring,
         face={"blink": 1.0 - wake, "brow": "worry" if wake else "neutral", "gaze": (0.2, -1.0), "wide": 0.5 * wake})


def s_wake(c, t, T, ctx):
    # tight on her face on the pillow, eyes open in the dark, the speaker's blue glow on her cheek
    Hc = 460
    j = maya.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0c101a")))
    c.save()
    c.translate(W / 2, H / 2); z = 1.0 + 0.1 * ease(t / T); c.scale(z, z); c.translate(-W / 2, -H / 2)
    c.drawOval(skia.Rect(-200, 900, 900, 1250), skia.Paint(AntiAlias=True, Color=col("#c8ccd8")))  # pillow
    c.save(); c.translate(560, 930); c.rotate(-80)
    maya.draw(c, -j["head"][0], -j["head"][1], Hc, pose=breathe(t, scared=0.8),
              face={"brow": "fear", "wide": 0.6, "gaze": (0.6 - 1.4 * ease((t - 1.2) / 0.5), -0.4), "blink": blink_scared(t), "tired": 1},
              light=Light(-0.9, 0.0, rim=col("#3aa0ff"), rim_k=0.7, shadow=0.45))
    c.restore()
    Lighting(col("#2c3450")).point(-50, 850, 1000, col("#3aa0ff"), 1.2).apply(c)
    c.restore()


def s_app(c, t, T, ctx):
    room(c, t, Cam(620, 1300, 1.45, seed=2), lying=False, phone=True,
         face={"brow": "worry", "gaze": (0.6, 0.8), "blink": blink(t), "tired": 1})


def log_shot(c, t, rows, hl=None, reveal=1.0, z=1.25):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    phone_frame(c, 540, 960, z, lambda cc, r, tt: voice_log(cc, r, tt, rows, highlight=hl, reveal=reveal), t)


def s_history(c, t, T, ctx):
    log_shot(c, t, ROWS[1:], reveal=min(1.0, t / 1.5))


def s_quotes(c, t, T, ctx):
    # the hallway camera at 2 a.m.: a pale woman walks slowly toward the bedroom door, then the feed dies
    from sets import hallway
    from fx import footage
    off = t > T * 0.72
    if off:
        c.drawPaint(skia.Paint(Color=col("#000000")))
        f = skia.Font(skia.Typeface("DejaVu Sans Mono", skia.FontStyle.Bold()), 64)
        c.drawString("CAMERA OFF", 540 - f.measureText("CAMERA OFF") / 2, 960, f, skia.Paint(AntiAlias=True, Color=0xFFE8E8E8))
        return
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    hallway(g, {"door": 0.0})
    u = t / (T * 0.72)
    woman = cast.get("mom")
    woman.draw(g, 980 - 620 * u, 1720, 112, pose=walk(t, 0.5), face={"brow": "blank", "blink": 0.0, "gaze": (-1, 0)},
               light=Light(0.0, -1.0, rim=col("#e8f0ff"), rim_k=0.5), facing=-1)
    Lighting(col("#6a7080")).point(540, 800, 900, col("#e8eef8"), 0.9).apply(g, None, t, glow=False)
    footage(sub.makeImageSnapshot(), c, t, label="HALLWAY CAM", stamp=f"12/09  01:58:{10 + int(t):02d}", frame=ctx.frame)
    if T * 0.62 < t < T * 0.72:  # glitch before it cuts out
        c.drawRect(skia.Rect(0, H * ((t * 37) % 1), W, H * ((t * 37) % 1) + 120), skia.Paint(Color=0x66FFFFFF))


def s_first(c, t, T, ctx):
    # her face lit by the phone as she scrolls to the first entry; a slow realisation, eyes drift up to the ceiling
    Hc = 470
    j = maya.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0c101a")))
    up = ease((t - (T - 1.4)) / 0.8)
    c.save(); z = 1.0 + 0.1 * ease(t / T); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    maya.draw(c, 560 - j["head"][0], 1080 - j["head"][1], Hc, pose=merge(breathe(t, scared=0.6), {"head": -6 * up}),
              face={"brow": "fear" if t > 1.0 else "worry", "wide": 0.3 + 0.5 * ease((t - 0.8) / 0.6),
                    "gaze": (0.5, 0.8 - 1.8 * up), "blink": blink_scared(t), "tired": 1},
              light=Light(0.2, 0.9, rim=col("#bcd6ff"), rim_k=0.6, shadow=0.45), props={"phone": "lit"})
    Lighting(col("#1e2438")).point(620, 1500, 900, col("#a8c4ff"), 1.0).apply(c)
    c.restore()


def s_newest(c, t, T, ctx):
    hl = [0] if t > 0.4 else None
    log_shot(c, t, ROWS, hl=hl, z=1.25 + 0.35 * ease((t - 1.6) / 1.0))


def s_hatch(c, t, T, ctx):
    z = 1.0 + 0.2 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    ceiling(c, t, hatch=ease((t - 0.5) / 1.6), eyes=0.0)
    Lighting(col("#3a4668")).point(540, 1600, 1100, col("#8fa8e0"), 0.8).apply(c, None, t)
    c.restore()


def s_end(c, t, T, ctx):
    if t < T * 0.45:
        Hc = 470
        j = maya.skeleton({}, Hc)
        c.drawPaint(skia.Paint(Color=col("#0c101a")))
        c.save(); z = 1.0 + 0.1 * ease(t / 2); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        maya.draw(c, 560 - j["head"][0], 1100 - j["head"][1], Hc, pose={"head": -10, "neck": -6},
                  face={"brow": "fear", "wide": 1.0, "gaze": (0.2, -1.0), "blink": 0.0, "gasp": 0.4},
                  light=Light(0.0, -1.0, rim=col("#9db8ff"), rim_k=0.6, shadow=0.45))
        Lighting(col("#1e2438")).point(540, 400, 900, col("#a8c4ff"), 1.0).apply(c)
        c.restore()
    else:
        tt = t - T * 0.45
        z = 1.25 + 0.35 * ease(tt / 2.5)
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2 - 20)
        ceiling(c, t, hatch=1.0, eyes=ease(tt / 0.8))
        Lighting(col("#3a4668")).point(540, 1600, 1100, col("#8fa8e0"), 0.8).apply(c, None, t)
        c.restore()


SHOTS = [
    {"line": 0, "draw": s_hook},
    {"line": 0, "at": 0.5, "draw": s_wake},
    {"line": 1, "draw": s_app},
    {"line": 2, "draw": s_history},
    {"line": 3, "draw": s_quotes},
    {"line": 4, "draw": s_first},
    {"line": 5, "draw": s_newest},
    {"line": 6, "draw": s_hatch},
    {"line": 7, "draw": s_end, "fade_out": 0.4},
]

SFX = [
    (0, 0.2, "el:smart speaker soft activation chime in a dark bedroom|1", 0.7),
    (1, 0.2, "el:phone unlock click, bed sheets rustle|1.5", 0.5),
    (5, 1.9, "el:smart speaker soft activation chime|1", 0.8),
    (6, 0.5, "el:wooden attic hatch sliding slowly open, dust falling|2.5", 1.0),
    (7, 1.5, "el:slow breathing from above in a quiet room|3", 0.6),
]
AMBIENCE = [("interior", 0.7)]
MUSIC = [(0, "creep"), (5, "dread")]
STINGERS = [(4, 1.6, "heartbeat"), (6, 0.5, "sting"), (7, 3.0, "sting")]

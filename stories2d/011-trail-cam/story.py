"""TRAIL CAM. Original Maplewick horror short (fiction, camping).

Hook: every night at 3:12 the trail camera photographs their tent.
Escalation (shown): night 1 tent only; night 2 someone at the tree line; night 3 right beside the tent.
They pack up in the dark, hike five miles, leave the camera behind.
Ending (shown): at 3:12 a new photo uploads, their new tent. Then she sees the red light: the trail
camera is strapped to their tent pole, right above their heads.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H, fog  # noqa: E402
from rig import Light, col  # noqa: E402
from scenes2 import phone_frame, text, UI  # noqa: E402
from scenes3 import forest, tent_inside, trailcam_frame  # noqa: E402

SLUG = "011-trail-cam"
TITLE = "Our Trail Camera Took a Photo Every Night at 3:12"
SEED = 121
VOICES = {"jess": cast.VOICES["jess"]}

LINES = [
    {"voice": "jess", "tag": "[uneasy]", "text": "Every night at 3:12, our trail camera took a photo of our tent.", "pause": 0.3},
    {"voice": "jess", "text": "Night one: just the tent.", "pause": 0.25},
    {"voice": "jess", "tag": "[nervous]", "text": "Night two: someone standing by the trees.", "pause": 0.3},
    {"voice": "jess", "tag": "[scared]", "text": "Night three: right beside the tent.", "pause": 0.35},
    {"voice": "jess", "text": "So we packed up in the dark, hiked five miles, and left the camera behind.", "pause": 0.3},
    {"voice": "jess", "tag": "[whispers]", "text": "At 3:12, my phone buzzed. A new photo had uploaded.", "pause": 0.3},
    {"voice": "jess", "tag": "[terrified whisper]", "text": "It was a photo of us. Inside our new tent.", "pause": 0.5},
    {"voice": "jess", "tag": "[barely a whisper]", "text": "Then I saw the red light blinking... strapped to our tent pole, right above our heads.", "pause": 0.2},
]
TAIL = 1.6
CAPTION_STYLE = {"y": 1500}
EMPHASIS = {"3:12", "tent", "trees", "beside", "behind", "new", "red", "pole", "heads"}

jess, friend, watcher = cast.get("jess"), cast.get("marcus"), cast.get("pale")
blink = Blinker(111)
blink_scared = Blinker(113, scared=True)


def camp(t, figure=None, tent_x=540, glow=0.0, seed=5):
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    forest(g, t, {"tent_x": tent_x, "glow": glow, "seed": seed})
    if figure:
        x, y, hh = figure
        watcher.draw(g, x, y, hh, pose={"near_shoulder": 2, "far_shoulder": -2}, face={"brow": "blank", "blink": 0.0, "gaze": (0, 0)},
                     light=Light(0.0, -1.0, rim=col("#e8f0ff"), rim_k=0.6, shadow=0.4), facing=-1)
    Lighting(col("#5a6470")).point(540, 1250, 900, col("#e8eef8"), 1.1).apply(g, None, t, glow=False)
    return sub.makeImageSnapshot()


def photo_shot(c, t, T, ctx, figure, night, z0=1.0, z1=1.12, seed=5):
    z = z0 + (z1 - z0) * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    trailcam_frame(c, t, camp(0.0, figure, seed=seed), f"NIGHT {night}   03:12:07")
    c.restore()
    # flash pop at the start of each photo
    if t < 0.12:
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(255, 255, 255, int(200 * (1 - t / 0.12)))))


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    # the camera strapped to a tree, red light; then the flash
    cam = Cam(540, 1100, 1.2 + 0.25 * ease(t / T), seed=1)
    c.save(); cam.apply(c, t)
    forest(c, t, {"tent_x": 640, "glow": 0.5})
    # trail camera on the near trunk (left foreground)
    c.drawRect(skia.Rect(0, 0, 220, H), skia.Paint(Color=col("#1c1410")))
    c.drawRect(skia.Rect(150, 900, 300, 1100), skia.Paint(AntiAlias=True, Color=col("#4a4a32")))
    c.drawCircle(225, 990, 34, skia.Paint(AntiAlias=True, Color=col("#111")))
    if int(t * 2.5) % 2 == 0:
        c.drawCircle(275, 925, 10, skia.Paint(AntiAlias=True, Color=0xFFFF3030))
    Lighting(col("#2a3440")).point(640, 1300, 600, col("#e8b060"), 0.9).point(900, 300, 900, col("#8fa8e0"), 0.5).apply(c, cam, t)
    c.restore()
    fog(c, t, alpha=18, y0=1000, y1=1700)
    if T - 0.5 < t < T - 0.35:
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=0xDDFFFFFF))


def s_n1(c, t, T, ctx):
    photo_shot(c, t, T, ctx, None, 1)


def s_n2(c, t, T, ctx):
    photo_shot(c, t, T, ctx, (130, 1130, 58), 2, z1=1.25)


def s_n3(c, t, T, ctx):
    photo_shot(c, t, T, ctx, (300, 1480, 92), 3, z0=1.15, z1=1.45)


def s_hike(c, t, T, ctx):
    # dark trail, headlamps, two of them hurrying away, packs on
    c.drawPaint(skia.Paint(Color=col("#05080c")))
    cam = Cam(540, 1250, 1.35, shake=3, seed=4)
    c.save(); cam.apply(c, t)
    forest(c, t * 0.2, {"tent_x": -900, "seed": 9})
    u = t / T
    for who, x0, off in ((jess, 900, 0.0), (friend, 700, 0.3)):
        x = x0 - 760 * u
        j = who.draw(c, x, 1720, 112, pose=walk(t + off, 1.2), face={"brow": "fear", "gaze": (1, 0), "blink": blink(t + off)},
                     light=Light(0.6, -0.6, rim=col("#e8eef8"), rim_k=0.5), facing=-1)
    lit = Lighting(col("#3c4858"))
    for x0, off in ((900, 0.0), (700, 0.3)):
        lit.cone(x0 - 760 * u - 30, 840, 175, 18, 900, col("#f8fbff"), 2.0)
    lit.apply(c, cam, t)
    c.restore()


def tent_scene(c, t, cam):
    c.save()
    cam.apply(c, t)
    tent_inside(c, t, {"cam": 0.0})
    for who, x, fac in ((jess, 360, 1), (friend, 760, -1)):
        Hc = 230
        j = who.skeleton({}, Hc)
        who.draw(c, x - j["head"][0] * fac, 1460 - j["head"][1], Hc, pose=breathe(t),
                 face={"brow": "fear" if who is jess else "neutral", "blink": 1.0 if who is friend else blink_scared(t), "gaze": (0.4, 0.8)},
                 light=Light(0.0, 1.0, rim=col("#bcd6ff"), rim_k=0.6), facing=fac, props={"phone": "lit"} if who is jess else None)
    c.drawRect(skia.Rect(0, 1560, W, H), skia.Paint(Color=col("#3a5070")))  # sleeping bags
    Lighting(col("#1a2434")).point(470, 1450, 700, col("#bcd6ff"), 1.1).apply(c, cam, t)
    c.restore()


def s_buzz(c, t, T, ctx):
    # inside the new tent: the phone buzzes, she lifts her head and looks around; he sleeps on, breathing
    c.save()
    cam = Cam(540, 1250, 1.25 + 0.1 * ease(t / T), seed=5)
    cam.apply(c, t)
    tent_inside(c, t, {"cam": 0.0})
    lift = ease((t - 0.3) / 0.5)
    look = math.sin(max(0.0, t - 1.0) * 2.2) * ease((t - 1.0) / 0.4)
    Hc = 230
    j = jess.skeleton({}, Hc)
    jess.draw(c, 360 - j["head"][0], 1460 - 60 * lift - j["head"][1], Hc, pose=merge(breathe(t, scared=1), {"head": -8 * lift}),
              face={"brow": "fear", "wide": 0.6, "gaze": (look, 0.6 - 0.8 * lift), "blink": blink_scared(t), "turn": -0.3 * look},
              light=Light(0.0, 1.0, rim=col("#bcd6ff"), rim_k=0.6), props={"phone": "lit"})
    j2 = friend.skeleton({}, Hc)
    friend.draw(c, 760 + j2["head"][0], 1460 - j2["head"][1] + 4 * math.sin(t * 1.6), Hc, pose=breathe(t, rate=0.2),
                face={"blink": 1.0, "mouth": "B" if math.sin(t * 1.6) > 0.6 else "X"}, light=Light(0.0, 1.0, rim=col("#bcd6ff"), rim_k=0.6), facing=-1)
    c.drawRect(skia.Rect(0, 1560, W, H), skia.Paint(Color=col("#3a5070")))
    Lighting(col("#22304a")).point(470, 1400, 700, col("#bcd6ff"), 1.2).apply(c, cam, t)
    c.restore()


def s_new_tent(c, t, T, ctx):
    # the uploaded photo: the two of them inside this tent, seen from above, her face lit by the phone. Taken just now.
    c.drawPaint(skia.Paint(Color=col("#05060a")))

    def scr(cc, r, tt):
        sub = skia.Surface(W, H)
        g = sub.getCanvas()
        inner = skia.Surface(W, H)
        tent_scene(inner.getCanvas(), 0.0, Cam(540, 1350, 1.45))
        trailcam_frame(g, t, inner.makeImageSnapshot(), "NEW PHOTO   03:12:04")
        cc.drawImageRect(sub.makeImageSnapshot(), r, skia.SamplingOptions(skia.FilterMode.kLinear))
    phone_frame(c, 540, 960, 1.3 + 0.12 * ease(t / T), scr, t)


def s_pole(c, t, T, ctx):
    # her face: eyes drifting up toward the pole; then the strapped camera, red light blinking
    if t < T * 0.38:
        Hc = 470
        j = jess.skeleton({}, Hc)
        c.drawPaint(skia.Paint(Color=col("#0e1420")))
        up = ease(t / (T * 0.3))
        c.save(); c.translate(W / 2, H / 2); z = 1.0 + 0.08 * ease(t / (T * 0.38)); c.scale(z, z); c.translate(-W / 2, -H / 2)
        jess.draw(c, 560 - j["head"][0], 1150 - j["head"][1], Hc, pose={"head": -10 * up, "neck": -6 * up},
                  face={"brow": "fear", "wide": 0.5 + 0.5 * up, "gaze": (0.1, 0.5 - 1.5 * up), "blink": 0.0},
                  light=Light(0.0, 1.0, rim=col("#ff4040"), rim_k=0.5 * up, shadow=0.45))
        Lighting(col("#1e2a3c")).point(560, 1500, 900, col("#bcd6ff"), 1.0).point(560, 400, 500, col("#ff3030"), 0.6 * up).apply(c)
        c.restore()
        return
    t = t - T * 0.38
    T = T * 0.62
    up = ease(t / (T * 0.5))
    z = 1.0 + 1.3 * ease((t - T * 0.45) / (T * 0.5))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2 - (380 * ease((t - T * 0.45) / (T * 0.5))))
    tent_inside(c, t, {"cam": 1.0})
    Lighting(col("#1e2a3c")).point(540, 1200, 900, col("#bcd6ff"), 0.9).point(570, 540, 160, col("#ff3030"), 0.8).apply(c)
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_hook},
    {"line": 1, "draw": s_n1, "grain": 28},
    {"line": 2, "draw": s_n2, "grain": 28},
    {"line": 3, "draw": s_n3, "grain": 28},
    {"line": 4, "draw": s_hike},
    {"line": 5, "draw": s_buzz, "fade_in": 0.2},
    {"line": 6, "draw": s_new_tent},
    {"line": 7, "draw": s_pole, "fade_out": 0.4},
]

SFX = [
    (0, 0.0, "el:night forest ambience with crickets and an owl|4", 0.5),
    (1, 0.0, "el:camera shutter click with a flash recharge whine|1", 0.6),
    (2, 0.0, "el:camera shutter click with a flash recharge whine|1", 0.6),
    (3, 0.0, "el:camera shutter click with a flash recharge whine|1", 0.6),
    (4, 0.0, "el:two people hiking fast on a forest trail at night, heavy breathing|4", 0.6),
    (5, 0.2, "el:phone vibrating on a sleeping bag|1", 0.8),
    (7, 1.2, "el:tiny electronic beep|0.5", 0.7),
]
AMBIENCE = [("night", 0.8)]
MUSIC = [(0, "creep"), (3, "dread")]
STINGERS = [(3, 0.0, "sting"), (6, 0.0, "heartbeat"), (7, 2.6, "sting")]

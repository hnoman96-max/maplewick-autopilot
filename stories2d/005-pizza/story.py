"""PIZZA. Original Maplewick horror short (fiction, realistic).

Hook: a pizza delivery to a house with a missing-person poster on its own front door.
Escalation: the old woman pays in coins and says "He loves pepperoni."
Twist (shown): the order note reads "Please call 911. I'm in her basement." The order's phone
number matches the poster. A hand is pressed to the basement window.
Ending: the old woman is in the doorway, watching him dial.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H, rain  # noqa: E402
from rig import Light, col  # noqa: E402
from sets import rect  # noqa: E402
from scenes2 import car_interior, driver_seat, phone_frame  # noqa: E402
from scenes3 import house_front, order_card, poster_close  # noqa: E402

SLUG = "005-pizza"
TITLE = "The Pizza Order Said 'I'm in Her Basement'"
SEED = 55
SPEED = 1.0
VOICES = {"kai": cast.VOICES["kai"], "vale": cast.VOICES["vale"]}

LINES = [
    {"voice": "kai", "tag": "[uneasy]", "text": "I delivered a pizza to a house with a missing poster taped to the front door.", "pause": 0.25},
    {"voice": "kai", "text": "The man on the poster had been gone for three weeks.", "pause": 0.25},
    {"voice": "kai", "text": "An old woman answered. She paid in coins and smiled.", "pause": 0.15},
    {"voice": "vale", "tag": "[sweetly, softly]", "text": "He loves pepperoni.", "pause": 0.25, "onscreen": "vale"},
    {"voice": "kai", "tag": "[confused]", "text": "I asked who. She just shut the door.", "pause": 0.3},
    {"voice": "kai", "text": "Back in my car, I finally read the order notes.", "pause": 0.2},
    {"voice": "kai", "tag": "[reading slowly, alarmed]", "text": "\"Extra pepperoni. Please call 911. I'm in her basement.\"", "pause": 0.35},
    {"voice": "kai", "tag": "[scared]", "text": "The phone number on the order... was the same one on the poster.", "pause": 0.3},
    {"voice": "kai", "tag": "[whispers]", "text": "In the basement window, a hand was pressed against the glass.", "pause": 0.4},
    {"voice": "kai", "tag": "[terrified whisper]", "text": "And the old woman was standing in the doorway... watching me dial.", "pause": 0.2},
]
TAIL = 1.4
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"missing", "three", "coins", "pepperoni", "shut", "911", "basement", "same", "hand", "watching", "dial"}

kai, vale = cast.get("kai"), cast.get("vale")
blink = Blinker(51)
blink_scared = Blinker(53, scared=True)
PORCH = Light(0.6, -0.6, rim=col("#ffd890"), rim_k=0.5, shadow=0.55)
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 4,
       "near_shoulder": -70, "near_elbow": -60, "near_grip": 0.9, "far_shoulder": -40, "far_elbow": -50}
BOX = lambda c, x, y, s=1.0: (rect(c, x - 70 * s, y - 14 * s, x + 70 * s, y + 14 * s, col("#e8dcc0"), 3),
                              c.drawString("PIZZA", x - 40 * s, y + 8 * s, skia.Font(skia.Typeface.MakeFromFile(
                                  "/usr/share/fonts/opentype/inter/Inter-Black.otf"), 22 * s), skia.Paint(AntiAlias=True, Color=0xFFB02A2A)))


def night(c, cam, t, extra=None):
    lit = Lighting(col("#3e4660")).point(690, 1010, 700, col("#ffd890"), 1.0).point(960, 300, 700, col("#ffd48a"), 0.6)
    if extra:
        extra(lit)
    lit.apply(c, cam, t)


# ---------------------------------------------------------------- shots

def s_house(c, t, T, ctx):
    # first frame: a lit porch, a red front door, a MISSING poster on it. He walks up with the box.
    cam = Cam(540, 1150 - 80 * ease(t / T), 1.05 + 0.35 * ease(t / T), seed=1)
    c.save(); cam.apply(c, t)
    house_front(c, t, {"door": 0.0})
    u = min(1.0, t / (T * 0.9))
    x = 120 + 200 * u
    hs = 120 - 30 * u
    j = kai.draw(c, x, 1860 - 340 * u, hs, pose=merge(walk(t, 0.9), {"near_shoulder": -70, "near_elbow": -40, "near_grip": 0.8}),
                 face={"brow": "neutral", "gaze": (1, -0.2), "blink": blink(t)}, light=PORCH)
    BOX(c, x + j["near_hand"][0], 1860 - 340 * u + j["near_hand"][1] - hs * 0.1, hs / 60)
    night(c, cam, t)
    c.restore()


def s_poster(c, t, T, ctx):
    z = 1.0 + 0.18 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    poster_close(c, t)
    Lighting(col("#6a6070")).point(700, 600, 1100, col("#ffd890"), 1.0).apply(c, None, t, glow=False)
    c.restore()


def doorway(c, t, cam, door=0.9, vale_face=None, vale_pose=None, kai_pose=None, kai_face=None, coins=False, box=False):
    c.save(); cam.apply(c, t)
    house_front(c, t, {"door": door, "poster": door < 0.3})
    # warm hallway light spilling from the open door
    if door > 0.3:
        c.drawRect(skia.Rect(444, 984, 636, 1396), skia.Paint(Color=skia.Color(255, 200, 140, int(150 * door))))
        vale.draw(c, 560, 1400, 50, pose=vale_pose or breathe(t), face=vale_face or {"smile": 0.5, "blink": blink(t + 2)},
                  light=Light(-0.2, -0.6, rim=col("#ffc890"), rim_k=0.6), facing=-1)
    j = kai.draw(c, 380, 1520, 58, pose=kai_pose or merge(breathe(t), {"near_shoulder": -60, "near_elbow": -40, "near_grip": 0.8}),
                 face=kai_face or {"brow": "neutral", "gaze": (1, -0.3), "blink": blink(t)}, light=PORCH)
    if box:
        BOX(c, 380 + j["near_hand"][0], 1520 + j["near_hand"][1] - 6, 0.95)
    if coins:
        for k in range(4):
            c.drawCircle(470 + k * 7, 1220 - (t * 120 + k * 30) % 60, 5, skia.Paint(AntiAlias=True, Color=0xFFE0C060))
    night(c, cam, t, lambda lit: lit.point(540, 1150, 400, col("#ffc890"), 1.0 * door))
    c.restore()


def s_answer(c, t, T, ctx):
    op = ease(t / 0.7)
    doorway(c, t, Cam(500, 1250, 3.0, seed=2), door=0.9 * op, coins=t > 1.4, box=t < 1.2,
            vale_pose=merge(breathe(t), {"near_shoulder": -60 * ease((t - 1.0) / 0.4), "near_elbow": -30, "near_grip": 0.6}))


def s_pepperoni(c, t, T, ctx):
    # close on her face as she says it
    Hc = 470
    j = vale.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#2a1e18")))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(255, 190, 130, 60)))
    z = 1.0 + 0.1 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    vale.draw(c, 540 - j["head"][0], 1040 - j["head"][1], Hc, pose=breathe(t), facing=-1,
              face={"smile": 0.6, "mouth": ctx.mouth("vale"), "blink": blink(t + 5), "gaze": (-0.8, 0.1), "brow": "neutral"},
              light=Light(-0.2, -0.8, rim=col("#ffc890"), rim_k=0.6, shadow=0.55))
    Lighting(col("#5a4a48")).point(540, 700, 900, col("#ffc890"), 1.0).apply(c, None, t)
    c.restore()


def s_shut(c, t, T, ctx):
    shut = ease((t - 1.0) / 0.25)
    doorway(c, t, Cam(500, 1250, 3.0, shake=10 * max(0, 1 - abs(t - 1.25) * 4), seed=3), door=0.9 * (1 - shut),
            kai_face={"brow": "worry", "gaze": (1, -0.3), "blink": blink(t), "mouth": "C" if t < 0.9 else "X"})


def car_scene(c, t, cam, face, phone=True):
    c.save(); cam.apply(c, t)
    car_interior(c, t, {"speed": 0.0, "lock": 0.0})
    driver_seat(c)
    kai.draw(c, 800, 1540, 108, pose=merge(SIT, breathe(t)), face=face, light=Light(0.3, 0.8, rim=col("#bcd6ff"), rim_k=0.6),
             props={"phone": "lit"} if phone else None)
    Lighting(col("#3a4258")).point(900, 1050, 500, col("#bcd6ff"), 1.1).apply(c, cam, t)
    c.restore()


def s_car(c, t, T, ctx):
    car_scene(c, t, Cam(820, 1080, 2.0 + 0.1 * ease(t / T), seed=4),
              {"brow": "neutral", "gaze": (0.5, 0.9), "blink": blink(t + 1), "tired": 1})


def s_notes(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    z = 1.2 + 0.25 * ease(t / T)
    phone_frame(c, 540, 1000, z, lambda cc, r, tt: order_card(cc, r, tt, notes_reveal=min(1.0, 0.34 + t / (T * 0.8))), t)


def s_match(c, t, T, ctx):
    if t < T * 0.5:
        c.drawPaint(skia.Paint(Color=col("#05060a")))
        phone_frame(c, 540, 820, 1.4, lambda cc, r, tt: order_card(cc, r, tt, phone_match=True), t)
    else:
        tt = t - T * 0.5
        c.save(); c.translate(W / 2, H / 2); z = 1.1 + 0.25 * ease(tt / 1.2); c.scale(z, z); c.translate(-W / 2, -H / 2 - 120 * ease(tt / 1.2))
        poster_close(c, t, number_hl=ease(tt / 0.4))
        c.restore()


def s_window(c, t, T, ctx):
    # from the car: push in on the basement window; a hand fades onto the glass
    hand = ease((t - 0.6) / 0.6)
    cam = Cam(240, 1575, 1.2 + 4.4 * ease(t / (T * 0.8)), shake=1.5, seed=6)
    c.save(); cam.apply(c, t)
    house_front(c, t, {"door": 0.0, "hand": hand})
    night(c, cam, t, lambda lit: lit.point(240, 1575, 200, col("#c8d0e0"), 0.6))
    c.restore()


def s_watching(c, t, T, ctx):
    # pull back: the door is open again. She is standing in it, backlit, perfectly still, looking at the car.
    cam = Cam(540, 1200, 2.4 - 0.5 * ease(t / T), seed=7)
    c.save(); cam.apply(c, t)
    house_front(c, t, {"door": 0.9, "poster": False, "hand": 1.0})
    c.drawRect(skia.Rect(444, 984, 636, 1396), skia.Paint(Color=skia.Color(255, 200, 140, 170)))
    vale.draw(c, 545, 1400, 52, pose={"near_shoulder": 2, "far_shoulder": -2}, facing=-1,
              face={"smile": 0.15 + 0.35 * ease((t - 1.2) / 0.8), "blink": 0.0, "gaze": (-0.3, 0.2), "brow": "blank"},
              light=Light(0.0, -1.0, rim=col("#ffc890"), rim_k=0.9, shadow=0.3))
    night(c, cam, t, lambda lit: lit.point(540, 1150, 420, col("#ffc890"), 1.1))
    c.restore()


SHOTS = [
    {"line": 0, "draw": s_house},
    {"line": 1, "draw": s_poster},
    {"line": 2, "draw": s_answer},
    {"line": 3, "draw": s_pepperoni},
    {"line": 4, "draw": s_shut},
    {"line": 5, "draw": s_car},
    {"line": 6, "draw": s_notes},
    {"line": 7, "draw": s_match},
    {"line": 8, "draw": s_window},
    {"line": 9, "draw": s_watching, "fade_out": 0.4},
]

SFX = [
    (0, 0.0, "el:footsteps on a wooden porch at night, crickets|3", 0.6),
    (2, 0.0, "el:old front door creaking open|1.5", 0.8),
    (2, 1.4, "el:handful of coins dropped into a palm|1.2", 0.8),
    (4, 1.0, "el:front door slammed shut, then a deadbolt|1.2", 1.0),
    (5, 0.0, "el:car door closing, quiet car interior at night|1.5", 0.6),
    (6, 0.2, "el:low tense synth swell|3", 0.5),
    (8, 0.7, "el:palm pressing against a window glass, soft squeak|1", 0.9),
    (9, 1.0, "el:phone dial tones, three beeps|1.2", 0.8),
]
AMBIENCE = [("night", 0.7)]
MUSIC = [(0, "creep"), (6, "dread")]
STINGERS = [(6, 0.0, "sting"), (8, 0.7, "heartbeat"), (9, 2.0, "sting")]

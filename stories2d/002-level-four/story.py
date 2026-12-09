"""LEVEL FOUR. Original Maplewick horror short (fiction).

Logline: a parking-garage night attendant watches a motionless driver on CCTV get out and walk
level by level toward his booth. He never arrives, until the attendant reads the timestamp: the
feed is four hours old. The twist is planted from frame one (every feed reads 21:14 while the booth
clock reads 1:06 AM) so a second viewing pays off.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, lerp_pose, merge, walk  # noqa: E402
from fx import Cam, Lighting, W, H, footage, rain  # noqa: E402
from rig import Light, col  # noqa: E402
from sets import booth, chair, garage, rect  # noqa: E402

SLUG = "002-level-four"
TITLE = "The Driver on Level Four Never Moved"
SEED = 21
SPEED = 1.06
VOICES = {"dan": cast.VOICES["dan"]}

LINES = [
    {"voice": "dan", "tag": "[tired]", "text": "There was one car left on level four. The driver hadn't moved in three hours.", "pause": 0.17},
    {"voice": "dan", "text": "I'm the night attendant. Nothing ever happens here.", "pause": 0.17},
    {"voice": "dan", "tag": "[quietly]", "text": "At one a.m., the driver's door opened.", "pause": 0.21},
    {"voice": "dan", "tag": "[uneasy]", "text": "He stepped out... and looked straight up. Into the camera.", "pause": 0.24},
    {"voice": "dan", "text": "Then he started walking. Level three. Level two.", "pause": 0.17},
    {"voice": "dan", "tag": "[nervous, into an intercom]", "text": "Sir? The garage is closed.", "pause": 0.21,
     "onscreen": "dan", "caption": True},
    {"voice": "dan", "tag": "[tense]", "text": "He didn't answer. He just kept coming. Toward my booth.", "pause": 0.21},
    {"voice": "dan", "text": "I locked the door. Nobody came.", "pause": 0.32},
    {"voice": "dan", "tag": "[slowly]", "text": "Then I saw the timestamp on the footage.", "pause": 0.21},
    {"voice": "dan", "tag": "[realizing, scared]", "text": "Nine fourteen p.m. Four hours ago. Right when I clocked in.", "pause": 0.28},
    {"voice": "dan", "tag": "[whispers]", "text": "He didn't stop walking. He reached my booth hours ago.", "pause": 0.24},
    {"voice": "dan", "tag": "[whispers, terrified]", "text": "He's been standing behind me all night.", "pause": 0.14},
]
TAIL = 0.9
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"four", "moved", "opened", "camera", "walking", "closed", "booth", "timestamp", "nine", "fourteen",
            "hours", "behind", "night"}

dan = cast.get("dan")
pale = cast.get("pale")
blink = Blinker(11)
blink_scared = Blinker(13, scared=True)
MON = Light(0.85, -0.15, rim=col("#a8d4ff"), rim_k=0.6, shadow=0.5)
STAMP0 = 21 * 3600 + 14 * 60 + 7  # every feed is four hours behind
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 4}


def stamp(t, base=0):
    s = STAMP0 + base + int(t)
    return f"12/09  {s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}"


def feed_scene(t, level="P4", car_door=0.0, driver=True, fig=None):
    """garage render (full frame) -> image. fig = (x, y, H, pose, face)"""
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    garage(g, {"level": level, "car_door": car_door, "driver": driver, "car": level == "P4"}, t)
    if fig:
        x, y, hh, pose, face = fig[:5]
        pale.draw(g, x, y, hh, pose=pose, face=face, light=Light(0.0, -1.0, rim=col("#e8f0ff"), rim_k=0.3, shadow=0.55),
                  facing=fig[5] if len(fig) > 5 else 1)
    Lighting(col("#7a7e84")).point(540, 300, 900, col("#c8d0d8"), 0.9).apply(g, None, t, glow=False)
    return sub.makeImageSnapshot()


def monitor_feed(level, fig_fn=None, base=0):
    def f(c, r, t):
        fig = fig_fn(t) if fig_fn else None
        img = feed_scene(t, level=level, driver=(level == "P4" and fig is None), fig=fig)
        footage(img, c, t, label=f"CAM {level[1]}", stamp=stamp(t, base), rect=r)
    return f


def booth_scene(c, t, cam, dan_pose, dan_face, feeds=None, clock="1:06", dan_x=330, standing=False, facing=1,
                props=None):
    c.save()
    cam.apply(c, t)
    booth(c, {"feeds": feeds or [monitor_feed("P4"), monitor_feed("P3"), monitor_feed("P2"), monitor_feed("P1")]}, t)
    rain(c, t, n=90, alpha=60, rect=(60, 260, 1020, 860))
    # desk clock: the true time
    rect(c, 120, 1312, 225, 1382, col("#141416"), 3)
    c.drawString(clock, 132, 1362, skia.Font(skia.Typeface("DejaVu Sans Mono", skia.FontStyle.Bold()), 34),
                 skia.Paint(AntiAlias=True, Color=0xFFFF5A3A))
    c.drawString("AM", 186, 1378, skia.Font(skia.Typeface("DejaVu Sans Mono"), 14), skia.Paint(AntiAlias=True, Color=0xFFFF5A3A))
    if not standing:
        chair(c, dan_x - 30, 1492)
    dan.draw(c, dan_x, 1700, 118, pose=dan_pose, face=dan_face, light=MON, facing=facing, props=props)
    Lighting(col("#2c3442")).point(820, 1100, 700, col("#a8d0e8"), 1.05).point(540, 330, 760, col("#ffb868"), 0.45) \
        .point(170, 1340, 140, col("#ff6040"), 0.5).apply(c, cam, t)
    c.restore()


# ---------------------------------------------------------------- shots

def s_open(c, t, T, ctx):
    img = feed_scene(t)
    z = 1.0 + 0.25 * ease(t / T)
    c.save()
    c.translate(W / 2, H * 0.62); c.scale(z, z); c.translate(-W / 2, -H * 0.62)
    footage(img, c, t, label="CAM 4   LEVEL 4", stamp=stamp(t), frame=ctx.frame)
    c.restore()


def s_booth(c, t, T, ctx):
    sip = ease((t - 0.6) / 0.6) - ease((t - 2.4) / 0.6)
    pose = merge(SIT, breathe(t), {"near_shoulder": -55 * sip, "near_elbow": -125 * sip, "head": -8 * sip})
    face = {"brow": "neutral", "tired": 1, "blink": blink(t), "gaze": (0.9, 0.3)}
    booth_scene(c, t, Cam(560, 1080, 1.12 + 0.05 * ease(t / T), seed=1), pose, face,
                props={"cup": sip})


def s_door(c, t, T, ctx):
    img = feed_scene(t, car_door=ease((t - 0.6) / 1.2), driver=t < 1.2)
    c.save(); c.translate(W / 2, H * 0.7); c.scale(1.55, 1.55); c.translate(-W / 2 + 120, -H * 0.7)
    footage(img, c, t, label="CAM 4   LEVEL 4", stamp=stamp(t, 20), frame=ctx.frame)
    c.restore()


def s_lookup(c, t, T, ctx):
    look = ease((t - 1.3) / 0.7)
    fig = (330, 1460, 74, {"lean": 0, "head": -28 * look, "neck": -10 * look},
           {"brow": "blank", "gaze": (0.1, -1.0 * look), "smile": 0.25 * look, "mouth": "X"})
    img = feed_scene(t, car_door=1.0, driver=False, fig=fig)
    z = 1.5 + 1.6 * ease((t - 1.6) / (T - 1.6))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-330 * 1.0 + 0, -1100)
    c.translate(-W / 2 + 540 + 0, 0)
    footage(img, c, t, label="CAM 4   LEVEL 4", stamp=stamp(t, 26), frame=ctx.frame)
    c.restore()


def walker(x0, x1, y0, y1, h0, h1, T):
    def fig(t):
        u = min(1.0, t / T)
        return (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, h0 + (h1 - h0) * u, walk(t, 0.8),
                {"brow": "blank", "gaze": (0.0, 0.0), "smile": 0.2})
    return fig


def s_levels(c, t, T, ctx):
    feeds = [monitor_feed("P4", base=31), monitor_feed("P3", walker(200, 760, 1500, 1500, 70, 70, 2.2), 33),
             monitor_feed("P2", (lambda tt: walker(150, 700, 1520, 1520, 74, 74, 2.0)(max(0, tt - 1.6))), 35),
             monitor_feed("P1", base=37)]
    pose = merge(SIT, breathe(t, scared=0.4), {"lean": 12, "near_shoulder": -40, "near_elbow": -50})
    face = {"brow": "worry", "gaze": (1.0, 0.2), "blink": blink(t + 2), "tired": 1}
    booth_scene(c, t, Cam(790, 1180, 2.05 + 0.1 * ease(t / T), seed=2), pose, face, feeds=feeds)


def s_intercom(c, t, T, ctx):
    pose = merge(SIT, breathe(t, scared=0.6), {"lean": 16, "near_shoulder": -62, "near_elbow": -48, "head": 4})
    face = {"brow": "worry", "gaze": (1.0, 0.1), "blink": blink_scared(t), "mouth": ctx.mouth("dan"), "tired": 1}
    c.save()
    booth_scene(c, t, Cam(560, 1000, 2.1, shake=1.5, seed=3), pose, face)
    c.restore()
    # intercom box on the desk edge
    c.save(); Cam(560, 1000, 2.1, shake=1.5, seed=3).apply(c, t)
    rect(c, 520, 1330, 600, 1380, col("#2a2c30"), 3)
    c.drawCircle(560, 1352, 10, skia.Paint(AntiAlias=True, Color=0xFF60FF80 if ctx.mouth("dan") != "X" else 0xFF205030))
    c.restore()


def s_approach(c, t, T, ctx):
    u = ease(t / T)
    fig = (540 - 30 * u, 1300 + 520 * u, 70 + 210 * u, walk(t, 0.7),
           {"brow": "blank", "gaze": (-0.2, -0.3), "smile": 0.3, "blink": 0.0}, 1)
    img = feed_scene(t, level="P1", fig=fig)
    footage(img, c, t, label="CAM 1   BOOTH", stamp=stamp(t, 40), frame=ctx.frame)


def s_locked(c, t, T, ctx):
    stand = ease(t / 0.9)
    pose = lerp_pose(SIT, merge(breathe(t, scared=1), {"near_shoulder": -20, "near_elbow": -30}), stand)
    face = {"brow": "fear", "gaze": (0.9, -0.6), "blink": blink_scared(t), "wide": 0.4, "tired": 1}
    booth_scene(c, t, Cam(540, 980, 1.08, seed=4), pose, face, standing=stand > 0.5, dan_x=430,
                feeds=[monitor_feed("P4", base=44), monitor_feed("P3", base=44), monitor_feed("P2", base=44),
                       monitor_feed("P1", base=44)])


def s_stamp(c, t, T, ctx):
    img = feed_scene(t)
    z = 2.0 + 0.4 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / (2 * z) - 0, -(H - H / (2 * z)))
    footage(img, c, t, label="CAM 4   LEVEL 4", stamp=stamp(t, 45), frame=ctx.frame)
    c.restore()
    # the stamp bleeds red once he reads it
    a = int(140 * ease((t - 0.8) / 0.6))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(120, 0, 0, a // 3), BlendMode=skia.BlendMode.kMultiply))


def face_close(c, t, T, ctx, face, z0=1.0, z1=1.12, figure=0.0):
    Hc = 500
    j = dan.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0d1118")))
    z = z0 + (z1 - z0) * ease(t / T)
    c.save()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    if figure:
        # out of focus behind his shoulder: a pale face where the dark corner should be
        f = skia.Paint(AntiAlias=True, Color=skia.Color(200, 196, 188, int(255 * figure)),
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
        c.drawOval(skia.Rect(140, 330, 330, 590), f)
        for ex in (190, 270):
            c.drawOval(skia.Rect(ex - 14, 440, ex + 14, 458), skia.Paint(AntiAlias=True, Color=skia.Color(10, 10, 10, int(230 * figure)),
                                                                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    dan.draw(c, 560 - j["head"][0], 1060 - j["head"][1], Hc, pose=breathe(t, scared=1), face=face, light=MON)
    Lighting(col("#1a2030")).point(1000, 1000, 900, col("#a8d0e8"), 1.1).apply(c)
    c.restore()


def s_realise(c, t, T, ctx):
    face_close(c, t, T, ctx, {"brow": "fear", "wide": 0.3 + 0.7 * ease(t / 1.6), "gaze": (0.9, 0.4), "blink": blink_scared(t),
                              "gasp": 0.4 * ease((t - 1.8) / 0.5), "tired": 1})


def s_reflection(c, t, T, ctx):
    # a dead monitor's black glass: his reflection, and the tall shape standing behind it
    c.drawPaint(skia.Paint(Color=col("#05070a")))
    c.save()
    z = 1.0 + 0.1 * ease(t / T)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    lit = Light(0.6, -0.4, rim=col("#5a7aa0"), rim_k=0.5, shadow=0.4)
    tilt = 6 * ease((t - 1.2) / 1.0)
    pale.draw(c, 760, 2050, 175, pose={"head": tilt, "near_shoulder": 2, "far_shoulder": -2},
              face={"brow": "blank", "gaze": (-0.3, 0.1), "smile": 0.35, "blink": 0.0}, light=lit, facing=-1)
    dan.draw(c, 360, 2300, 190, pose=SIT if False else {}, face={"brow": "worry", "gaze": (0.8, 0.3), "blink": blink(t)},
             light=lit)
    c.restore()
    # glass: tint + reflection streak + bezel
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(20, 40, 70, 120), BlendMode=skia.BlendMode.kMultiply))
    streak = skia.Path(); streak.moveTo(620, 0); streak.lineTo(780, 0); streak.lineTo(260, H); streak.lineTo(100, H); streak.close()
    c.drawPath(streak, skia.Paint(AntiAlias=True, Color=skia.Color(160, 190, 230, 18)))
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(AntiAlias=True, Color=0xFF141416, Style=skia.Paint.kStroke_Style, StrokeWidth=60))


def s_end(c, t, T, ctx):
    face_close(c, t, T, ctx, {"brow": "fear", "wide": 1.0, "gaze": (-1.0, 0.2), "blink": 0.0, "tired": 1},
               z0=1.12, z1=1.3, figure=ease((t - 0.8) / 1.2) * 0.85)


SHOTS = [
    {"line": 0, "draw": s_open, "grain": 26},
    {"line": 1, "draw": s_booth},
    {"line": 2, "draw": s_door, "grain": 26},
    {"line": 3, "draw": s_lookup, "grain": 30},
    {"line": 4, "draw": s_levels},
    {"line": 5, "draw": s_intercom},
    {"line": 6, "draw": s_approach, "grain": 28},
    {"line": 7, "draw": s_locked},
    {"line": 8, "draw": s_stamp, "grain": 30},
    {"line": 9, "draw": s_realise},
    {"line": 10, "draw": s_reflection, "fade_in": 0.2},
    {"line": 11, "draw": s_end, "fade_out": 0.5},
]

SFX = [
    (2, 0.7, "el:car door opening slowly in an empty concrete parking garage, echo|2", 0.9),
    (4, 0.0, "el:slow footsteps echoing in a concrete parking garage|4", 0.7),
    (5, -0.3, "el:intercom button click and short static burst|1", 0.8),
    (6, 0.5, "el:footsteps getting closer on wet concrete|3", 0.7),
    (7, 0.1, "el:metal door deadbolt locking, sharp click|1", 1.0),
    (10, 0.0, "el:fluorescent light buzzing then flickering off|2.5", 0.6),
]
AMBIENCE = [("el:rain on a small booth window with distant city hum, loopable|10", 0.35)]
MUSIC = [(0, "creep"), (6, "dread"), (9, "dread")]
STINGERS = [(3, 1.9, "sting"), (9, 0.0, "heartbeat"), (11, 1.6, "sting")]

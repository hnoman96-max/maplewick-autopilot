"""DOORBELL. Original Maplewick horror short (fiction).

Hook: the doorbell camera records the narrator coming home at 3 a.m. while she is in bed.
Escalation: it has her keys and habits; the second night it looks into the lens and smiles.
Twist (shown, not implied): a week of clips, it came in every night and never walked out.
Ending: the lump in the bed behind her (visible since the second night) sits up. It's her.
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
from sets import hallway, rect  # noqa: E402
from scenes2 import bed2, bedroom2, clip_list, fisheye_ui, lockscreen, phone_frame, porch  # noqa: E402

SLUG = "003-doorbell"
TITLE = "My Doorbell Camera Recorded Me Coming Home"
SEED = 33
SPEED = 1.0
VOICES = {"nora": cast.VOICES["nora"]}

LINES = [
    {"voice": "nora", "tag": "[unsettled]", "text": "At 3 a.m., my doorbell camera recorded me coming home. I never left my bed.", "pause": 0.3},
    {"voice": "nora", "text": "Same hoodie. My keys. It even wiped its feet the way I do.", "pause": 0.25},
    {"voice": "nora", "tag": "[nervous]", "text": "I checked every room. Nobody. The door was still locked.", "pause": 0.3},
    {"voice": "nora", "text": "The next night, it came back. Same time. Same walk.", "pause": 0.25},
    {"voice": "nora", "tag": "[scared]", "text": "But this time, it stopped... looked right into the camera... and smiled.", "pause": 0.35},
    {"voice": "nora", "text": "I went back through a week of recordings.", "pause": 0.2},
    {"voice": "nora", "tag": "[shaken]", "text": "Every night at 3 a.m., it walked in.", "pause": 0.25},
    {"voice": "nora", "tag": "[whispers]", "text": "It never once walked out.", "pause": 0.55},
    {"voice": "nora", "tag": "[whispering, terrified]", "text": "Then, right behind me... my bed creaked.", "pause": 0.5},
    {"voice": "nora", "tag": "[barely a whisper]", "text": "It never left. It had been sleeping next to me all week.", "pause": 0.2},
]
TAIL = 1.4
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"3", "a.m.", "bed", "keys", "locked", "smiled", "never", "out", "creaked", "sleeping", "week"}

nora = cast.get("nora")
blink = Blinker(31)
blink_scared = Blinker(37, scared=True)
MOON = Light(0.7, -0.5, rim=col("#9db8ff"), rim_k=0.55, shadow=0.55)
DOUBLE_FACE = {"brow": "blank", "gaze": (0.0, -0.1), "blink": 0.0}
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 3,
       "near_shoulder": -28, "near_elbow": -62, "far_shoulder": -20, "far_elbow": -55}


def doorbell_feed(c, t, approach, stamp, label="Front Door", walking=True, look=0.0, wipe=0.0, keys=False, cam=None):
    """the double walks up the path toward the doorbell. approach 0 (street) .. 1 (porch). cam zooms the scene, not the app UI"""
    c.save()
    if cam:
        cam.apply(c, t)
    porch(c, t, {})
    u = approach
    y = 760 + 760 * u ** 1.3
    hh = 22 + 150 * u ** 1.6
    pose = walk(t, 0.85) if walking else breathe(t)
    if wipe:
        pose = merge(breathe(t), {"near_hip": 14 * math.sin(t * 9), "near_knee": 18 * max(0, math.sin(t * 9))})
    if keys:
        pose = merge(pose, {"near_shoulder": -45, "near_elbow": -60, "near_grip": 0.85})
    face = dict(DOUBLE_FACE)
    if look:
        pose = merge(pose, {"head": -18 * look, "neck": -8 * look})
        face.update({"gaze": (0.0, -1.0 * look), "grin": look, "pinprick": look > 0.5, "wide": look})
    nora.draw(c, 540 + 20 * math.sin(t * 0.3), y, hh, pose=pose, face=face, light=Light(0.0, -1.0, rim=col("#ffe0a8"), rim_k=0.4))
    Lighting(col("#3a4458")).point(540, 1650, 900, col("#ffcf8a"), 0.9).point(900, 260, 500, col("#ffd48a"), 0.6).apply(c, cam, t, glow=False)
    c.restore()
    # night-vision tint + fisheye chrome
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(40, 60, 40, 60), BlendMode=skia.BlendMode.kOverlay))
    fisheye_ui(c, t, label=label, stamp=stamp)


def in_bed(c, t, eyes_closed=True, lump=0.0):
    bedroom2(c, t, {})
    bed2(c, 120, 1500, lump=lump)
    # Nora asleep: lying on her back, head on the pillow (drawn rotated), blanket pulled up to the chin
    c.save()
    c.translate(980, 1318)
    c.rotate(-90)
    nora.draw(c, 0, 0, 105, pose=breathe(t, rate=0.2), face={"blink": 1.0 if eyes_closed else blink(t), "brow": "neutral",
                                                               "mouth": "X"}, light=MOON)
    c.restore()
    bl = skia.Path()
    bl.moveTo(300, 1290); bl.cubicTo(420, 1215 - 6 * math.sin(t * 1.2), 700, 1250, 905, 1360); bl.lineTo(905, 1520); bl.lineTo(300, 1520); bl.close()
    c.drawPath(bl, skia.Paint(AntiAlias=True, Color=col("#55607e")))
    c.drawPath(bl, skia.Paint(AntiAlias=True, Color=0xFF0E0B10, Style=skia.Paint.kStroke_Style, StrokeWidth=4))


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    # first frame: the doorbell feed, someone with her face walking up her path at 3:02
    cam = Cam(540, 1000, 1.1 + 0.3 * ease(t / T), shake=1.5, seed=1)
    doorbell_feed(c, t, min(1.0, 0.35 + t / 7.0), "3:02 AM", cam=cam)


def s_asleep(c, t, T, ctx):
    cam = Cam(380, 1300, 1.7 + 0.1 * ease(t / T), seed=2)
    c.save(); cam.apply(c, t)
    in_bed(c, t)
    Lighting(col("#3c4870")).point(880, 420, 900, col("#8fa8e0"), 0.9).apply(c, cam, t)
    c.restore()


def s_keys(c, t, T, ctx):
    cam = Cam(560, 760 + 500 * ease((t - T * 0.5) / 0.6), 1.5, shake=1, seed=3)
    wipe = t > T * 0.55
    doorbell_feed(c, t, 1.0, "3:03 AM", walking=False, wipe=wipe, keys=not wipe, cam=cam)
    # keys glint
    if not wipe:
        c.drawCircle(700, 1080, 10 + 6 * math.sin(t * 10), skia.Paint(AntiAlias=True, Color=0x99FFF4C0,
                                                                   MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))


def s_search(c, t, T, ctx):
    # she walks the hall with her phone light up; last beat: the deadbolt, still locked
    if t < T * 0.62:
        u = t / (T * 0.62)
        cam = Cam(300 + 420 * u, 1250, 1.45, shake=2, seed=4)
        c.save(); cam.apply(c, t)
        hallway(c, {"door": 0.0})
        x = 140 + 560 * u
        pose = merge(walk(t, 0.75), {"near_shoulder": -80, "near_elbow": -30, "near_grip": 0.9})
        nora.draw(c, x, 1720, 110, pose=pose, face={"brow": "worry", "gaze": (1.0, 0.1), "blink": blink(t)}, light=MOON,
                  props={"phone": "lit"})
        Lighting(col("#1c2236")).cone(x + 150, 1000, 0, 28, 900, col("#e8f0ff"), 1.2).point(x + 120, 1000, 300, col("#a8c0ff"), 0.6) \
            .apply(c, cam, t)
        c.restore()
    else:
        # insert: deadbolt + chain, locked
        c.drawPaint(skia.Paint(Color=col("#2a2420")))
        rect(c, 300, 0, 780, H, col("#5a4636"), 4)
        rect(c, 470, 820, 610, 960, col("#b89a60"), 4)
        c.drawCircle(540, 890, 34, skia.Paint(AntiAlias=True, Color=col("#8a7040")))
        c.drawRect(skia.Rect(530, 860, 550, 920), skia.Paint(Color=col("#3a2a18")))
        for k in range(6):
            c.drawOval(skia.Rect(600 + k * 34, 1000 + k * 8, 640 + k * 34, 1024 + k * 8),
                       skia.Paint(AntiAlias=True, Color=col("#b0b0b0"), Style=skia.Paint.kStroke_Style, StrokeWidth=7))
        Lighting(col("#141a2a")).point(540, 900, 520, col("#e0ecff"), 1.1).apply(c)


def s_watch(c, t, T, ctx):
    # night two: she sits on the edge of the bed watching the live feed. The blanket behind her has a lump.
    cam = Cam(520, 1250, 1.3 + 0.08 * ease(t / T), seed=5)
    c.save(); cam.apply(c, t)
    bedroom2(c, t, {})
    bed2(c, 120, 1500, lump=1.0)
    nora.draw(c, 720, 1800, 112, pose=merge(SIT, breathe(t)), face={"brow": "worry", "gaze": (0.6, 0.7), "blink": blink(t + 4),
                                                                    "tired": 1}, light=MOON, props={"phone": "lit"})
    Lighting(col("#3a4668")).point(880, 420, 850, col("#8fa8e0"), 0.85).point(700, 1250, 300, col("#b8ccff"), 0.9).apply(c, cam, t)
    c.restore()


def s_smile(c, t, T, ctx):
    stop = ease((t - 0.8) / 0.4)
    look = ease((t - 1.6) / 0.6)
    snap = ease((t - 2.3) / 0.3)  # snap zoom to the face on "smiled"
    cam = Cam(545, 1000 - 610 * snap, 1.1 + 2.3 * snap, shake=2 + 3 * look, seed=6)
    doorbell_feed(c, t, 0.9, "3:02 AM", walking=stop < 0.5, look=look, cam=cam)


def s_history(c, t, T, ctx):
    rows = [("MON", "3:02 AM", "Person arrived"), ("TUE", "3:02 AM", "Person arrived"), ("WED", "3:02 AM", "Person arrived"),
            ("THU", "3:02 AM", "Person arrived"), ("FRI", "3:02 AM", "Person arrived"), ("SAT", "3:02 AM", "Person arrived"),
            ("SUN", "3:02 AM", "Person arrived")]
    c.drawPaint(skia.Paint(Color=col("#07080d")))
    phone_frame(c, 540, 960 + 10 * math.sin(t * 2), 1.25, lambda cc, r, tt: clip_list(cc, r, tt, rows, reveal=min(1.0, t / 1.6)), t)


def s_montage(c, t, T, ctx):
    days = ["MON", "TUE", "WED", "THU"]
    k = min(len(days) - 1, int(t / (T / len(days))))
    lt = t - k * T / len(days)
    c.save()
    doorbell_feed(c, lt + k * 3, 0.45 + 0.5 * min(1.0, lt / (T / len(days))), f"{days[k]}  3:02 AM")
    c.restore()


def s_never_out(c, t, T, ctx):
    rows = [(d, "3:02 AM", "Person arrived") for d in ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")]
    hl = list(range(7)) if t > 0.4 else None
    c.drawPaint(skia.Paint(Color=col("#07080d")))
    z = 1.25 + 0.12 * ease(t / T)
    phone_frame(c, 540, 960, z, lambda cc, r, tt: clip_list(cc, r, tt, rows, highlight=hl), t)
    # the red "0 departures" stamp
    if t > 0.9:
        a = int(255 * ease((t - 0.9) / 0.3))
        f = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf"), 86)
        s_ = "0 DEPARTURES"
        w = f.measureText(s_)
        c.save(); c.translate(540, 1580); c.rotate(-6)
        c.drawRoundRect(skia.Rect(-w / 2 - 30, -90, w / 2 + 30, 30), 16, 16, skia.Paint(AntiAlias=True, Color=skia.Color(200, 20, 30, a)))
        c.drawString(s_, -w / 2, 0, f, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, a)))
        c.restore()


def face_close(c, t, nface, behind=0.0, z0=1.0, z1=1.12, rise=0.0):
    Hc = 470
    j = nora.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#0c101a")))
    z = z0 + (z1 - z0) * ease(t / 3)
    c.save()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    if behind:
        # blanket over her shoulder, shifting
        sh = skia.Path()
        sh.moveTo(0, 1500 - 80 * behind); sh.quadTo(300, 1280 - 140 * behind - 200 * rise, 620, 1460); sh.lineTo(0, 1920); sh.close()
        c.drawPath(sh, skia.Paint(AntiAlias=True, Color=col("#3e4866"), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    nora.draw(c, 600 - j["head"][0], 1050 - j["head"][1], Hc, pose=breathe(t, scared=1), face=nface,
              light=Light(0.3, 0.9, rim=col("#bcd6ff"), rim_k=0.6, shadow=0.45))
    Lighting(col("#1e2438")).point(640, 1500, 900, col("#a8c4ff"), 1.0).apply(c)
    c.restore()


def s_creak(c, t, T, ctx):
    slide = ease((t - 0.8) / 0.6)
    face_close(c, t, {"brow": "fear", "wide": 0.5 + 0.5 * slide, "gaze": (0.6 - 1.6 * slide, 0.1), "blink": 0.0 if t > 0.6 else blink_scared(t),
                      "gasp": 0.25 * slide, "tired": 1}, behind=ease((t - 1.0) / 0.8))


def s_reveal(c, t, T, ctx):
    rise = ease((t - 0.3) / 1.1)
    if t < T - 1.6:
        cam = Cam(520, 1250, 1.3 + 0.1 * rise, shake=1 + 2 * rise, seed=9)
        c.save(); cam.apply(c, t)
        bedroom2(c, t, {})
        bed2(c, 120, 1500, lump=1.0 - rise, lump_rise=0.0)
        # the double sits up out of the covers behind her
        c.save()
        c.translate(330, 1460)
        c.rotate(-90 + 90 * rise)
        nora.draw(c, 0, 0, 108, pose={"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76},
                  face={"grin": rise, "pinprick": True, "wide": 1, "gaze": (1.0, 0.2), "blink": 0.0}, light=MOON)
        c.restore()
        bed2(c, 120, 1500, lump=0.0) if False else None
        # blanket front edge over the double's legs
        blanket = skia.Path(); blanket.moveTo(130, 1370); blanket.quadTo(500, 1340, 900, 1360); blanket.lineTo(900, 1520); blanket.lineTo(130, 1520); blanket.close()
        c.drawPath(blanket, skia.Paint(AntiAlias=True, Color=col("#55607e")))
        nora.draw(c, 720, 1800, 112, pose=merge(SIT, breathe(t, scared=1)), face={"brow": "fear", "wide": 1, "gaze": (-0.4, 0.2),
                                                                                  "blink": 0.0, "turn": 0.1}, light=MOON)
        Lighting(col("#3a4668")).point(880, 420, 850, col("#8fa8e0"), 0.9).point(330, 1200, 420, col("#c8d8ff"), 0.6).apply(c, cam, t)
        c.restore()
    else:
        # final: the double's face, too close, grinning into the lens
        tt = t - (T - 1.6)
        Hc = 620
        j = nora.skeleton({}, Hc)
        c.drawPaint(skia.Paint(Color=col("#05060a")))
        z = 1.0 + 0.15 * ease(tt / 1.6)
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        nora.draw(c, 520 - j["head"][0], 980 - j["head"][1], Hc, pose={"head": 6}, face={"grin": 1.0, "pinprick": True, "wide": 1,
                                                                                      "gaze": (0.0, 0.0), "blink": 0.0},
                  light=Light(0.0, 1.0, rim=col("#c8d8ff"), rim_k=0.7, shadow=0.35))
        Lighting(col("#141a28")).point(540, 1400, 900, col("#b8c8f0"), 1.1).apply(c)
        c.restore()


SHOTS = [
    {"line": 0, "draw": s_hook, "grain": 26},
    {"line": 0, "at": 0.62, "draw": s_asleep},
    {"line": 1, "draw": s_keys, "grain": 26},
    {"line": 2, "draw": s_search},
    {"line": 3, "draw": s_watch, "fade_in": 0.25},
    {"line": 4, "draw": s_smile, "grain": 28},
    {"line": 5, "draw": s_history},
    {"line": 6, "draw": s_montage, "grain": 26},
    {"line": 7, "draw": s_never_out},
    {"line": 8, "draw": s_creak},
    {"line": 9, "draw": s_reveal, "fade_out": 0.35},
]

SFX = [
    (0, 0.05, "el:smartphone notification chime in a silent dark bedroom|1", 0.7),
    (1, 0.3, "el:keys jingling, then shoes wiping on a doormat outside a front door at night|3", 0.8),
    (2, 0.1, "el:slow footsteps on a wooden floor in a dark house|3", 0.6),
    (4, 2.3, "el:sudden low horror impact hit with distorted whoosh|1.5", 0.9),
    (8, 0.4, "el:old bed frame creaking slowly in a silent room|2", 1.0),
    (9, 0.4, "el:bed sheets rustling as someone sits up slowly|2", 0.8),
]
AMBIENCE = [("interior", 0.7)]
MUSIC = [(0, "creep"), (4, "dread"), (8, "dread")]
STINGERS = [(4, 2.3, "sting"), (7, 0.2, "heartbeat"), (9, 1.4, "sting")]
SILENCE = []

"""LIVE. Original Maplewick horror short (fiction, stalker).

Hook: chat spams "Who's behind you?" while she streams alone.
Escalation: her own stream crashed ten minutes ago, so what are they watching?
Twist (shown): a link to a live stream of her, filmed through the slats of her closet.
Ending: on that stream, the closet door behind her starts to slide open. She can see it. She doesn't turn.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine2d"))
import skia  # noqa: E402

import cast  # noqa: E402
from anim import Blinker, breathe, ease, merge  # noqa: E402
from fx import Cam, Lighting, W, H  # noqa: E402
from rig import Light, col  # noqa: E402
from sets import rect  # noqa: E402
from scenes2 import phone_frame, text, UI  # noqa: E402
from scenes3 import chat_overlay, desk, streamer_room  # noqa: E402

SLUG = "007-live"
TITLE = "My Stream Crashed. Chat Kept Watching."
SEED = 77
VOICES = {"ella": cast.VOICES["ella"]}

LINES = [
    {"voice": "ella", "tag": "[nervous laugh]", "text": "I was streaming alone in my apartment when chat started spamming: \"Who's behind you?\"", "pause": 0.3},
    {"voice": "ella", "text": "I turned around. Nothing. Just my closet.", "pause": 0.3},
    {"voice": "ella", "tag": "[uneasy]", "text": "They kept typing. \"He's in your closet.\" \"He's watching you.\"", "pause": 0.3},
    {"voice": "ella", "text": "Then I noticed my stream had crashed. Ten minutes ago.", "pause": 0.3},
    {"voice": "ella", "tag": "[scared]", "text": "My camera was offline. So what were they still watching?", "pause": 0.3},
    {"voice": "ella", "text": "Someone posted a link. I clicked it.", "pause": 0.25},
    {"voice": "ella", "tag": "[horrified whisper]", "text": "It was a live stream. Of me. Sitting at my desk, staring at my phone.", "pause": 0.3},
    {"voice": "ella", "tag": "[whispers]", "text": "Filmed from inside my closet.", "pause": 0.45},
    {"voice": "ella", "tag": "[terrified whisper]", "text": "And on that stream, the closet door behind me... was sliding open.", "pause": 0.2},
]
TAIL = 1.6
CAPTION_STYLE = {"y": 1500}
EMPHASIS = {"behind", "closet", "watching", "crashed", "offline", "link", "me", "inside", "open"}

ella = cast.get("ella")
blink = Blinker(71)
blink_scared = Blinker(73, scared=True)
GLOW = Light(0.9, -0.1, rim=col("#c08aff"), rim_k=0.6, shadow=0.5)
SIT = {"near_hip": -84, "far_hip": -80, "near_knee": -84, "far_knee": -80, "bob": 1.76, "lean": 6,
       "near_shoulder": -62, "near_elbow": -70, "near_grip": 0.4, "far_shoulder": -50, "far_elbow": -60}
SPAM = [("kayla_x", "who's behind you??", 0.2, 0xFFFF7AB6), ("dr3w", "WHO IS THAT", 0.6, 0xFF7AD0FF), ("m00nlite", "behind you", 0.9, 0xFFFFD27A),
        ("jjj", "LOOK BEHIND YOU", 1.2, 0xFF9AFF7A), ("xoxo_b", "turn around", 1.5, 0xFFFF7A7A), ("kayla_x", "omg", 1.8, 0xFFFF7AB6)]
SPAM2 = [("dr3w", "he's in your closet", 0.1, 0xFF7AD0FF), ("m00nlite", "hes watching you", 0.6, 0xFFFFD27A), ("t_rex", "the slats", 1.0, 0xFFB0A0FF),
         ("jjj", "HE'S WATCHING YOU", 1.4, 0xFF9AFF7A), ("xoxo_b", "get out", 1.8, 0xFFFF7A7A), ("kayla_x", "pls", 2.2, 0xFFFF7AB6)]


def room(c, t, cam, pose=None, face=None, closet=0.0, phone=False, hand=0.0):
    c.save(); cam.apply(c, t)
    streamer_room(c, t, {"closet": closet})
    if hand:  # pale fingers curling round the closet door edge, eyes in the gap
        a = int(255 * hand)
        for k in range(4):
            c.drawRoundRect(skia.Rect(300 - 150 * closet + 26, 820 + k * 34, 300 - 150 * closet + 60, 846 + k * 34), 10, 10,
                            skia.Paint(AntiAlias=True, Color=skia.Color(214, 200, 188, a)))
        c.drawOval(skia.Rect(200, 700, 236, 718), skia.Paint(AntiAlias=True, Color=skia.Color(235, 230, 222, a)))
        c.drawCircle(218, 709, 6, skia.Paint(AntiAlias=True, Color=skia.Color(8, 8, 8, a)))
    ella.draw(c, 560, 1640, 118, pose=pose or merge(SIT, breathe(t)), face=face or {}, light=GLOW,
              props={"phone": "lit"} if phone else None)
    rect(c, 470, 1390, 660, 1430, col("#3a2e4a"), 3)  # chair seat edge
    desk(c, t)
    Lighting(col("#4a4060")).point(880, 1080, 700, col("#d0c0ff"), 1.1).point(540, 300, 900, col("#b04aff"), 0.45).apply(c, cam, t)
    c.restore()


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    room(c, t, Cam(520, 1100, 1.15 + 0.08 * ease(t / T), seed=1),
         face={"smile": 0.4 - 0.4 * ease((t - 2.5) / 0.5), "gaze": (1, 0.1), "blink": blink(t), "brow": "neutral"})
    chat_overlay(c, skia.Rect(80, 120, 1000, 760), t, SPAM)


def s_turn(c, t, T, ctx):
    turn = ease((t - 0.2) / 0.5)
    push = ease((t - 0.8) / (T - 0.8))
    room(c, t, Cam(520 - 200 * push, 1100 - 100 * push, 1.15 + 0.9 * push, seed=2),
         face={"brow": "worry", "gaze": (1 - 2 * turn, 0.0), "turn": -0.6 * turn, "blink": blink(t)},
         pose=merge(SIT, breathe(t), {"head": -4 * turn, "lean": 6 - 10 * turn}))


def s_chat(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#0c0a12")))
    c.save(); c.translate(W / 2, H / 2); z = 1.25 + 0.15 * ease(t / T); c.scale(z, z); c.translate(-W / 2, -H / 2)
    chat_overlay(c, skia.Rect(120, 360, 960, 1300), t, SPAM2)
    c.restore()


def s_offline(c, t, T, ctx):
    # her monitor: STREAM OFFLINE, disconnected 10 min ago
    c.drawPaint(skia.Paint(Color=col("#08080c")))
    scr = skia.Rect(80, 520, 1000, 1240)
    c.drawRect(scr, skia.Paint(Color=col("#14121c")))
    text(c, "STREAM OFFLINE", 540, 820, UI(92, True), 0xFFFF4A5A, center=True)
    text(c, "Disconnected 10 min ago", 540, 900, UI(48), 0xFFB8B0C8, center=True)
    if int(t * 2) % 2 == 0:
        c.drawCircle(540, 1030, 22, skia.Paint(AntiAlias=True, Color=0xFFFF4A5A))
    c.drawRect(scr, skia.Paint(AntiAlias=True, Color=0xFF000000, Style=skia.Paint.kStroke_Style, StrokeWidth=28))
    Lighting(col("#4a4060")).point(540, 880, 700, col("#ffb0b8"), 0.9).apply(c)


def face_close(c, t, face):
    Hc = 470
    j = ella.skeleton({}, Hc)
    c.drawPaint(skia.Paint(Color=col("#100c18")))
    z = 1.0 + 0.1 * ease(t / 3)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    ella.draw(c, 560 - j["head"][0], 1060 - j["head"][1], Hc, pose=breathe(t, scared=1), face=face,
              light=Light(0.7, 0.4, rim=col("#c08aff"), rim_k=0.6, shadow=0.45))
    Lighting(col("#2c2440")).point(960, 1000, 800, col("#d0c0ff"), 1.1).apply(c)
    c.restore()


def s_watching(c, t, T, ctx):
    face_close(c, t, {"brow": "fear", "wide": 0.6, "gaze": (0.9, 0.3), "blink": blink_scared(t), "tired": 1})


def s_link(c, t, T, ctx):
    msgs = [("anon_47", "watch.live/c1oset", 0.2, 0xFFA0A0A0)]
    c.drawPaint(skia.Paint(Color=col("#05060a")))

    def screen(cc, r, tt):
        cc.drawRect(r, skia.Paint(Color=col("#0c0a12")))
        chat_overlay(cc, skia.Rect(r.left() + 10, r.top() + 120, r.right() - 10, r.top() + 700), tt, SPAM2[:3] + msgs, title="CHAT")
        if t > 1.1:  # tap ripple on the link
            u = min(1.0, (t - 1.1) / 0.4)
            cc.drawCircle(r.left() + 200, r.top() + 120 + (r.width() / 16) * (3.1 + 3 * 1.55) - 12, 20 + 60 * u,
                          skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(120 * (1 - u)))))
    phone_frame(c, 540, 960, 1.3, screen, t)


def through_slats(c, t, img, z=1.0, sway=True):
    """her room seen through closet louvres: the image is cut into thin bright bands"""
    c.drawPaint(skia.Paint(Color=col("#040306")))
    dy = 6 * math.sin(t * 1.3) if sway else 0
    c.save()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2 + dy)
    c.drawImage(img, 0, 0)
    c.restore()
    p = skia.Paint(Color=col("#0a080c"))
    y = -40
    while y < H:
        c.drawRect(skia.Rect(0, y, W, y + 26), p)
        c.drawRect(skia.Rect(0, y + 26, W, y + 34), skia.Paint(Color=skia.Color(10, 8, 12, 140)))
        y += 96


def scene_img(t, closet=0.0, hand=0.0, face=None):
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    room(g, t, Cam(640, 1150, 1.25), face=face or {"brow": "fear", "gaze": (0.6, 0.8), "blink": blink_scared(t)},
         phone=True, closet=closet, hand=hand)
    return sub.makeImageSnapshot()


def s_stream_of_me(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    img = scene_img(t)

    def screen(cc, r, tt):
        cc.drawRect(r, skia.Paint(Color=col("#000000")))
        sub = skia.Surface(W, H)
        through_slats(sub.getCanvas(), t, img)
        cc.drawImageRect(sub.makeImageSnapshot(), r, skia.SamplingOptions(skia.FilterMode.kLinear))
        cc.drawRoundRect(skia.Rect(r.left() + 20, r.top() + 90, r.left() + 210, r.top() + 140), 14, 14, skia.Paint(AntiAlias=True, Color=0xFFE53935))
        text(cc, "LIVE  1,204", r.left() + 36, r.top() + 128, UI(30, True))
    phone_frame(c, 540, 960, 1.3 + 0.1 * ease(t / T), screen, t)


def s_closet_pov(c, t, T, ctx):
    # full screen: the closet's point of view, breathing slightly, pushing toward her
    through_slats(c, t, scene_img(t), z=1.0 + 0.25 * ease(t / T))


def s_door(c, t, T, ctx):
    # the stream (through the slats would hide it) cuts to her real room: behind her the closet slides open
    op = ease((t - 0.4) / (T - 1.2))
    room(c, t, Cam(450, 1100, 1.35 + 0.15 * ease(t / T), seed=9), closet=op * 0.8, hand=ease((t - 1.4) / 0.6),
         face={"brow": "fear", "wide": 1.0, "gaze": (0.3, 0.9), "blink": 0.0, "gasp": 0.3}, phone=True,
         pose=merge(SIT, breathe(t, scared=1), {"near_shoulder": -80, "near_elbow": -95, "near_grip": 0.9}))


SHOTS = [
    {"line": 0, "draw": s_hook},
    {"line": 1, "draw": s_turn},
    {"line": 2, "draw": s_chat},
    {"line": 3, "draw": s_offline},
    {"line": 4, "draw": s_watching},
    {"line": 5, "draw": s_link},
    {"line": 6, "draw": s_stream_of_me},
    {"line": 7, "draw": s_closet_pov, "grain": 26},
    {"line": 8, "draw": s_door, "fade_out": 0.4},
]

SFX = [
    (0, 0.2, "el:rapid chat notification pings|2.5", 0.5),
    (1, 0.1, "el:office chair creak as someone turns around|1", 0.7),
    (3, 0.2, "el:computer error tone, soft|1", 0.6),
    (5, 1.1, "el:phone screen tap|0.5", 0.6),
    (7, 0.0, "el:slow breathing very close to a microphone in a small closet|3", 0.7),
    (8, 0.6, "el:sliding closet door rolling slowly open|2.5", 1.0),
]
AMBIENCE = [("interior", 0.6)]
MUSIC = [(0, "creep"), (3, "dread"), (7, "dread")]
STINGERS = [(3, 0.0, "sting"), (7, 0.0, "heartbeat"), (8, 2.2, "sting")]

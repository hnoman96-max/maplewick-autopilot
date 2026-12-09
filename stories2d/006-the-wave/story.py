"""THE WAVE. Original Maplewick horror short (fiction, disturbing neighbour).

Hook: the neighbour has waved every morning for eight months; police say he died in March.
Twist (shown): a zoomed photo shows his eyes closed and someone crouched behind the chair holding
his arm up. Someone has been making him wave.
Ending: tonight a stranger knocks and, through the peephole, gives her the same little wave.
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
from sets import rect  # noqa: E402
from scenes2 import phone_frame, text, UI  # noqa: E402
from scenes3 import house_front, my_window_frame, neighbor_window, peephole, window_across  # noqa: E402

SLUG = "006-the-wave"
TITLE = "My Neighbor Waved at Me Every Morning. He Died in March."
SEED = 66
VOICES = {"mia": cast.VOICES["mia"]}

LINES = [
    {"voice": "mia", "tag": "[unsettled]", "text": "My neighbor waved at me every morning for eight months. Yesterday, police said he died in March.", "pause": 0.3},
    {"voice": "mia", "text": "Same window. Same chair. Same little wave.", "pause": 0.25},
    {"voice": "mia", "tag": "[confused]", "text": "I told them that's impossible. He waved at me this morning.", "pause": 0.25},
    {"voice": "mia", "text": "They looked at each other... and asked me to prove it.", "pause": 0.2},
    {"voice": "mia", "text": "So I zoomed into a photo I took of his window last week.", "pause": 0.3},
    {"voice": "mia", "tag": "[horrified, quiet]", "text": "His eyes were closed. And behind the chair, someone was crouched down... holding his arm up.", "pause": 0.4},
    {"voice": "mia", "tag": "[shaken]", "text": "For eight months, someone had been making him wave.", "pause": 0.45},
    {"voice": "mia", "tag": "[whispers]", "text": "Tonight, someone knocked on my door.", "pause": 0.4},
    {"voice": "mia", "tag": "[terrified whisper]", "text": "Through the peephole, a stranger smiled... and gave me the same little wave.", "pause": 0.2},
]
TAIL = 1.5
CAPTION_STYLE = {"y": 1470}
EMPHASIS = {"waved", "died", "march", "impossible", "prove", "closed", "crouched", "arm", "making", "knocked", "wave"}

mia, walt, cop, cop2, stranger = cast.get("mia"), cast.get("walt"), cast.get("cop"), cast.get("cop2"), cast.get("hider")
blink = Blinker(61)
blink_scared = Blinker(67, scared=True)
DAY = Light(-0.6, -0.6, rim=col("#fff2d0"), rim_k=0.3, shadow=0.68)


def across(c, t, cam, wave=0.0, crouched=0.0, eyes_closed=False, police=0.0, mia_at=None, mia_pose=None, mia_face=None, day=True):
    c.save(); cam.apply(c, t)
    window_across(c, t, {"day": day})
    neighbor_window(c, t, walt, {"wave": wave, "crouched": crouched, "eyes_closed": eyes_closed})
    if police:
        ph = int(t * 6) % 2
        rect(c, 640, 1200, 1000, 1330, col("#e8ecf2"), 4)
        c.drawRect(skia.Rect(760, 1180, 880, 1200), skia.Paint(Color=col("#ff3030") if ph else col("#3060ff")))
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(255, 40, 40, 30) if ph else skia.Color(40, 80, 255, 30)))
    my_window_frame(c)
    if mia_at:
        mia.draw(c, mia_at[0], mia_at[1], 130, pose=mia_pose or breathe(t), face=mia_face or {}, light=DAY)
    Lighting(col("#b8b4ac") if day else col("#3a4258")).point(540, 300, 1300, col("#fff2d8"), 0.7).apply(c, cam, t, glow=False)
    c.restore()


# ---------------------------------------------------------------- shots

def s_hook(c, t, T, ctx):
    # morning: he waves from his window across the street; she waves back with her coffee
    w = 0.5 + 0.5 * math.sin(t * 5)
    across(c, t, Cam(540, 1000, 1.0 + 0.12 * ease(t / T), seed=1), wave=0.8 + 0.2 * w,
           mia_at=(170, 2080), mia_pose=merge(breathe(t), {"near_shoulder": -150 + 12 * math.sin(t * 6), "near_elbow": -25, "near_spread": 0.7}),
           mia_face={"smile": 0.5, "gaze": (1, -0.4), "blink": blink(t)})


def s_police(c, t, T, ctx):
    across(c, t, Cam(620, 1150, 1.45, shake=1, seed=2), wave=0.0, police=1.0)


def s_window_close(c, t, T, ctx):
    w = 0.5 + 0.5 * math.sin(t * 5)
    across(c, t, Cam(430, 830, 2.7 + 0.25 * ease(t / T), seed=3), wave=0.8 + 0.2 * w)


def door_talk(c, t, cam, mia_face, cop_face=None, cop2_face=None, look=0.0):
    c.save(); cam.apply(c, t)
    house_front(c, t, {"door": 0.9, "poster": False, "porch_light": 0.0})
    c.drawRect(skia.Rect(444, 984, 636, 1396), skia.Paint(Color=skia.Color(230, 220, 200, 120)))
    mia.draw(c, 560, 1400, 50, pose=breathe(t), face=mia_face, light=DAY, facing=-1)
    cop.draw(c, 360, 1520, 56, pose=breathe(t), face=cop_face or {"brow": "neutral", "gaze": (1, -0.3), "blink": blink(t + 1),
                                                                   "turn": -0.5 * look}, light=DAY)
    cop2.draw(c, 260, 1540, 54, pose=breathe(t + 1), face=cop2_face or {"brow": "neutral", "gaze": (1, -0.3), "blink": blink(t + 3)}, light=DAY)
    Lighting(col("#b8b4ac")).point(540, 600, 1300, col("#fff2d8"), 0.6).apply(c, cam, t, glow=False)
    c.restore()


def s_impossible(c, t, T, ctx):
    door_talk(c, t, Cam(440, 1250, 2.6, seed=4), {"brow": "worry", "gaze": (-1, 0.1), "blink": blink(t), "mouth": "C" if (t * 6) % 2 < 1 and t < T - 0.5 else "X"})


def s_look(c, t, T, ctx):
    look = ease((t - 0.3) / 0.4) - ease((t - 1.6) / 0.4)
    door_talk(c, t, Cam(330, 1240, 3.4, seed=5), {"brow": "worry", "gaze": (-1, 0.1), "blink": blink(t)},
              cop_face={"brow": "worry", "gaze": (1.0 - 2.0 * look, -0.2), "blink": blink(t + 1), "turn": -0.6 * look},
              cop2_face={"brow": "worry", "gaze": (1.0, -0.2 - 0.2 * look), "blink": blink(t + 3)})


def photo(c, r, t, zoom=1.0, crouched=0.0, eyes_closed=False, focus=(430, 830)):
    """the photo she took, rendered from the same scene so it matches, with pinch zoom"""
    sub = skia.Surface(W, H)
    g = sub.getCanvas()
    across(g, 0.0, Cam(focus[0], focus[1], zoom), wave=0.9, crouched=crouched, eyes_closed=eyes_closed)
    c.drawImageRect(sub.makeImageSnapshot(), r, skia.SamplingOptions(skia.FilterMode.kLinear))


def s_photo(c, t, T, ctx):
    c.drawPaint(skia.Paint(Color=col("#05060a")))
    z = 1.0 + 3.2 * ease((t - 0.8) / (T - 1.0))
    phone_frame(c, 540, 960, 1.3, lambda cc, r, tt: photo(cc, r, tt, zoom=z, crouched=0.25 * ease((t - 1.5) / 1.0)), t)


def s_reveal(c, t, T, ctx):
    # the zoomed photo: eyes closed; behind the chair, a crouched figure holding his arm up. Red circle.
    z = 3.3 + 0.3 * ease(t / 1.8)
    c.save()
    photo(c, skia.Rect(0, 0, W, H), t, zoom=z, crouched=ease((t - 1.2) / 0.8), eyes_closed=True, focus=(470, 820))
    c.restore()
    if t > 2.0:
        a = int(255 * ease((t - 2.0) / 0.3))
        c.drawCircle(890, 1160, 190, skia.Paint(AntiAlias=True, Color=skia.Color(230, 30, 40, a), Style=skia.Paint.kStroke_Style, StrokeWidth=12))


def s_montage(c, t, T, ctx):
    k = min(3, int(t / (T / 4)))
    days = ["DAY 12", "DAY 97", "DAY 180", "DAY 241"]
    w = 0.5 + 0.5 * math.sin(t * 5)
    across(c, t, Cam(430, 830, 2.9, seed=7 + k), wave=0.8 + 0.2 * w, crouched=0.85, eyes_closed=True, day=k % 2 == 0)
    text(c, days[k], 60, 260, UI(60, True), 0xFFFFFFFF)


def s_knock(c, t, T, ctx):
    # night: her front door from inside, three knocks; the light under the door breaks with feet
    c.drawPaint(skia.Paint(Color=col("#141826")))
    z = 1.0 + 0.15 * ease(t / T)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    rect(c, 260, 300, 820, 1560, col("#4a3a30"), 6)
    for py0, py1 in ((380, 900), (960, 1480)):
        rect(c, 330, py0, 750, py1, col("#433428"), 3)
    c.drawCircle(540, 620, 18, skia.Paint(AntiAlias=True, Color=0xFF8A8A8A))  # peephole
    c.drawCircle(720, 960, 24, skia.Paint(AntiAlias=True, Color=0xFFB8A070))
    c.drawRect(skia.Rect(260, 1556, 820, 1570), skia.Paint(Color=col("#d8c8a0")))
    for fx in (420, 600):
        c.drawRect(skia.Rect(fx, 1556, fx + 70, 1570), skia.Paint(Color=skia.Color(0, 0, 0, int(230 * ease((t - 0.3) / 0.3)))))
    knock = any(0 <= t - k < 0.12 for k in (0.6, 1.0, 1.4))
    if knock:
        c.translate(6, 0)
    Lighting(col("#2a3046")).point(540, 1600, 600, col("#e8d8b0"), 0.9).apply(c)
    c.restore()


def s_peephole(c, t, T, ctx):
    def fig(cc, tt):
        wave = ease((tt - 1.2) / 0.4)
        smile = ease((tt - 0.6) / 0.6)
        stranger.draw(cc, 520, 2860, 300, pose={"near_shoulder": -150 * wave + 8 * math.sin(tt * 6) * wave - 5 * (1 - wave),
                                                "near_elbow": -20 * wave, "near_spread": 0.6 * wave, "head": 4},
                      face={"grin": 0.6 * smile, "pinprick": False, "wide": 0.6, "gaze": (0.0, 0.0), "blink": 0.0, "brow": "blank"},
                      light=Light(0.0, -1.0, rim=col("#ffd890"), rim_k=0.5, shadow=0.45))
        Lighting(col("#5a6278")).point(540, 500, 700, col("#ffd890"), 1.2).apply(cc, None, tt, glow=False)
    peephole(c, t, fig)


SHOTS = [
    {"line": 0, "draw": s_hook},
    {"line": 0, "at": 0.52, "draw": s_police},
    {"line": 1, "draw": s_window_close},
    {"line": 2, "draw": s_impossible},
    {"line": 3, "draw": s_look},
    {"line": 4, "draw": s_photo},
    {"line": 5, "draw": s_reveal},
    {"line": 6, "draw": s_montage},
    {"line": 7, "draw": s_knock, "fade_in": 0.2},
    {"line": 8, "draw": s_peephole, "fade_out": 0.4},
]

SFX = [
    (0, 0.0, "el:quiet suburban morning, distant birds, a coffee mug set down|3", 0.5),
    (0, 2.6, "el:police radio chatter and a single short siren whoop|2", 0.6),
    (4, 1.0, "el:phone camera zoom, soft digital clicks|1.5", 0.5),
    (5, 1.0, "el:low horror drone swell|3", 0.6),
    (7, 0.6, "el:three slow knocks on a wooden front door at night|1.5", 1.0),
    (8, 0.2, "el:floorboard creak as someone leans to a peephole|1", 0.6),
]
AMBIENCE = [("interior", 0.6)]
MUSIC = [(0, "warm"), (2, "creep"), (5, "dread")]
STINGERS = [(0, 2.4, "sting"), (5, 2.0, "sting"), (8, 2.2, "heartbeat")]

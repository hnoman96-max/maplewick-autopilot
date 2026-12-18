"""TWO ISLANDS, 4 KM APART, 21 HOURS APART. Atlas of Why, map series (Short).

Facts: Diomede Islands in the Bering Strait. Big Diomede (Russia), Little Diomede (USA, Alaska), ~3.8 km (2.4 mi)
apart at their closest; the US-Russia border and the International Date Line run between them; Big Diomede on
Kamchatka time (UTC+12), Little Diomede on Alaska time (UTC-9): 21 h apart in standard time (20 in Alaska summer).
Nicknames Tomorrow Island / Yesterday Island. Little Diomede has a small Alaska Native village; Big Diomede has no
permanent residents (Russian military station). In winter the strait between them can freeze. Sources: Wikipedia
"Diomede Islands" and sources cited; NASA Earth Observatory "Yesterday and Tomorrow Islands". Maps: Natural Earth.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-007-diomede-islands"
TITLE = "Two Islands 4 km Apart, but 21 Hours Apart"
SEED = 207
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"21", "hours", "Tomorrow", "Yesterday", "Russia", "America", "four", "Tuesday", "Monday"}
TAIL = 0.8
O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
HL = {"USA": (B, 210), "RUS": (R, 210)}
BIG, LIT = (-169.06, 65.78), (-168.93, 65.76)
DL = ([(-168.98, 64.9), (-168.97, 64.9), (-168.97, 66.6), (-168.98, 66.6)], Y, None, True)

S = [
    ("These two islands are less than four kilometers apart, but they're almost a whole day apart in time.",
     {"cam": [(-170, 62, 2.0), (-169.0, 65.77, 14.0)], "move": 2.2, "hl": HL, "circle": (*BIG, 18, R),
      "text": [("big", "21 HOURS", 1.6, Y), ("sub", "apart in time", 1.9, None)]}),
    ("They sit in the Bering Strait, right between Russia and Alaska.",
     {"cam": (-169.5, 65.5, 7.0), "hl": HL, "labels": [(-175, 66.3, "Russia", 0.3), (-162, 65.2, "Alaska", 1.0)]}),
    ("The big one, Big Diomede, belongs to Russia. The small one, Little Diomede, belongs to the United States.",
     {"cam": (-169.0, 65.77, 18.0), "hl": HL, "circle": (*BIG, 16, R),
      "labels": [(-169.06, 66.3, "Big Diomede (Russia)", 0.3), (-168.93, 65.25, "Little Diomede (USA)", 2.8)]}),
    ("And the border between them is also the International Date Line.",
     {"cam": (-169.0, 65.77, 14.0), "hl": HL, "poly": DL, "text": [("pill", "DATE LINE", 0.6, Y)]}),
    ("Big Diomede runs on Russian time. Little Diomede runs on Alaska time. That puts them twenty-one hours apart.",
     {"cam": (-169.0, 65.77, 16.0), "hl": HL, "poly": DL, "text": [("big", "UTC+12", 0.4, R), ("big", "UTC\u22129", 2.4, B)]}),
    ("So when it's Monday morning on Little Diomede, it's already Tuesday on Big Diomede.",
     {"cam": (-169.0, 65.77, 18.0), "hl": HL, "poly": DL,
      "labels": [(-169.06, 66.3, "TUESDAY", 1.6), (-168.93, 65.25, "MONDAY", 0.3)]}),
    ("That's why people call them Tomorrow Island and Yesterday Island.",
     {"cam": (-169.0, 65.77, 18.0), "hl": HL, "circle": (*BIG, 16, R),
      "labels": [(-169.06, 66.3, "Tomorrow Island", 0.4), (-168.93, 65.25, "Yesterday Island", 1.6)]}),
    ("In winter, the sea between them can freeze solid. You could almost walk from today into tomorrow, but crossing is not allowed.",
     {"cam": (-169.0, 65.77, 16.0), "hl": {"USA": ("#e6eef8", 255), "RUS": ("#e6eef8", 255)}, "snow": True, "poly": DL}),
    ("Which island would you rather live on: Yesterday, or Tomorrow?",
     {"cam": [(-169.0, 65.77, 16.0), (-170, 62, 2.0)], "move": 2.4, "hl": HL, "text": [("big", "TOMORROW", 0.2, R), ("big", "or YESTERDAY?", 1.0, B)]}),
]
LINES = [{"voice": "nar", "text": t, "pause": 0.2} for t, _s in S]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
       (3, 0.2, "el:clock ticking, single soft tick tock|1.5", 0.4),
       (7, 0.0, "el:arctic wind howling over ice|3", 0.4),
       (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6)]
AMBIENCE = []
MUSIC = [(0, "mystery")]
MUSIC_LIB = [(0, "curious"), (4, "wonder")]
STINGERS = []

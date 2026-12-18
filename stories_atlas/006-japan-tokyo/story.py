"""ONE IN THREE PEOPLE IN JAPAN LIVE AROUND TOKYO. Atlas of Why, map series (Short).

Facts: CIA World Factbook (Japan): population ~123.2M (2024 est.); Tokyo urban area ~37.1M (2023);
"one third of the population resides in and around Tokyo on the central plain (Kanto Plain)".
Terrain "mostly rugged and mountainous"; about three quarters of Japan is mountainous (Japan Ministry of Land,
Infrastructure, Transport and Tourism; Britannica). The Kanto Plain is Japan's largest plain (Britannica).
Edo (Tokyo) became the seat of the Tokugawa shogunate in 1603 and the imperial capital in 1868. Maps: Natural Earth.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-006-japan-tokyo"
TITLE = "1 in 3 People in Japan Live Around ONE City"
SEED = 206
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"Tokyo", "three", "third", "37", "mountains", "flat", "Kanto", "1600s"}
TAIL = 0.8
O, Y, B, G_ = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
JP = {"JPN": ("#e9dcc0", 255)}
MTN = {"JPN": ("#b98a5a", 255)}
KANTO = (139.6, 35.9, 95)

S = [
    ("One in three people in Japan lives in and around just one city.",
     {"cam": [(150, 30, 1.2), (138, 36.5, 6.0)], "move": 2.0, "hl": JP,
      "text": [("big", "1 in 3", 0.8, Y), ("sub", "live around ONE city", 1.1, None)]}),
    ("Tokyo. Around 37 million people live in its urban area, one of the biggest on Earth.",
     {"cam": (139.7, 35.7, 16.0), "hl": JP, "night": True, "cities": [("JPN", 1000000, 1)],
      "text": [("big", "37M", 1.2, Y), ("sub", "Greater Tokyo", 1.5, None)]}),
    ("Japan has about 123 million people, and roughly a third of them live here.",
     {"cam": (137.5, 37, 6.5), "hl": JP, "circle": (*KANTO, Y), "cities": [("JPN", 1000000, 0)],
      "text": [("big", "~1/3", 0.8, Y), ("sub", "of 123 million", 1.1, None)]}),
    ("Why here? Look at the land. About three quarters of Japan is mountains.",
     {"cam": (137.5, 37, 6.5), "hl": MTN, "text": [("big", "~75%", 1.2, O), ("sub", "mountains", 1.5, None)]}),
    ("Steep, forested slopes that are hard to farm and hard to build on. So people crowd onto the few flat plains by the coast.",
     {"cam": [(137.5, 37, 6.5), (136.5, 35.2, 8.5)], "hl": MTN, "cities": [("JPN", 1000000, 4)], "cities_in": 2.5,
      "text": [("pill", "FLAT LAND IS RARE", 0.4, O)]}),
    ("The biggest of those plains is the Kanto Plain. And right in the middle of it sits Tokyo.",
     {"cam": (139.8, 35.9, 15.0), "hl": MTN, "circle": (*KANTO, G_), "cities": [("JPN", 1000000, 2)],
      "labels": [(140.3, 36.6, "Kanto Plain", 0.8)], "text": [("pill", "KANTO PLAIN", 0.3, G_)]}),
    ("Flat land, a sheltered bay, and the seat of power since the 1600s. That's how it grew so big.",
     {"cam": (139.8, 35.6, 17.0), "hl": JP, "night": True, "cities": [("JPN", 1000000, 1)],
      "text": [("big", "1603", 0.4, Y), ("sub", "Edo becomes the seat of power", 0.7, None)]}),
    ("Japan's other big cities, like Osaka and Nagoya, line up along the same narrow strip of coast.",
     {"cam": [(139.8, 35.6, 14.0), (136.6, 35.0, 9.0)], "hl": MTN, "cities": [("JPN", 3000000, 4)], "cities_in": 1.5}),
    ("Could you live in a city of 37 million people?",
     {"cam": [(136.6, 35.0, 9.0), (139.7, 35.7, 16.0)], "move": 2.2, "hl": JP, "night": True, "cities": [("JPN", 1000000, 1)],
      "text": [("big", "37 MILLION", 0.2, Y)]}),
]
LINES = [{"voice": "nar", "text": t, "pause": 0.2} for t, _s in S]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
       (1, 0.0, "el:busy city night ambience, distant traffic|3", 0.3),
       (5, 0.0, "el:soft magical shimmer reveal|1.5", 0.4),
       (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6)]
AMBIENCE = []
MUSIC = [(0, "mystery"), (5, "reveal")]
MUSIC_LIB = [(0, "drive"), (5, "wonder")]
STINGERS = []

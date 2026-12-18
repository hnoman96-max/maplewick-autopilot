"""94% OF CHINA LIVES ON ONE SIDE OF THIS LINE. Atlas of Why, map series (Short).

Facts: the Hu Line (Heihe-Tengchong line) was proposed by geographer Hu Huanyong in 1935; east of it, on
roughly 43% of China's land, live about 94% of the population (Hu 1935; later census analyses, e.g. Chinese
Academy of Sciences studies of the 2000/2010 censuses, found the split almost unchanged).
CIA World Factbook: "overwhelming majority of the population is found in the eastern half of the country; the west,
with its vast mountainous and desert areas, remains sparsely populated". Maps: Natural Earth.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-004-china-hu-line"
TITLE = "94% of China Lives on One Side of This Line"
SEED = 204
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"94%", "line", "1935", "east", "half", "west", "monsoon", "century"}
TAIL = 0.8
O, Y, B, G_ = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
HU = [(98.5, 25.0), (127.5, 50.2), (140, 54), (140, 15), (98.5, 15)]
HU_W = [(98.5, 25.0), (127.5, 50.2), (127.5, 56), (70, 56), (70, 20), (98.5, 20)]

S = [
    ("Draw one line across China, and about 94% of its people live on one side of it.",
     {"cam": [(100, 32, 1.4), (104, 35, 2.3)], "move": 1.6, "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", True),
      "text": [("big", "94%", 0.6, None), ("sub", "on ONE side", 0.9, None)]}),
    ("It's called the Hu Line. A geographer drew it in 1935, from Heihe in the north to Tengchong in the south.",
     {"cam": (106, 37, 2.5), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", True),
      "labels": [(127.5, 50.2, "Heihe", 0.6), (98.5, 25.0, "Tengchong", 1.6)], "text": [("pill", "HU LINE \u00b7 1935", 0.3, "#c0392b")]}),
    ("East of the line: less than half of China's land, but almost all of its people.",
     {"cam": (108, 34, 2.4), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", False),
      "text": [("big", "~43%", 0.3, B), ("sub", "of the land", 0.6, None), ("big", "~94%", 1.6, Y), ("sub", "of the people", 1.9, None)]}),
    ("Beijing, Shanghai, Guangzhou, Shenzhen. Every one of China's giant cities is on this side.",
     {"cam": (113, 32, 3.0), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", False), "cities": [("CHN", 5000000, 6)], "cities_in": 2.0}),
    ("West of it: the Tibetan Plateau, and the Gobi and Taklamakan deserts.",
     {"cam": [(113, 32, 3.0), (88, 36, 2.6)], "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU_W, "#d8843a", "CHN", False),
      "labels": [(88, 32, "Tibetan Plateau", 0.8), (83, 39, "Taklamakan", 1.6), (104, 42, "Gobi", 2.4)]}),
    ("Thin air, very little rain, and freezing winters. Some of the hardest places on Earth to farm.",
     {"cam": (88, 36, 2.6), "hl": {"CHN": ("#e6eef8", 255)}, "poly": (HU_W, "#cfe0f2", "CHN", False), "snow": True}),
    ("The east gets the summer monsoon rains, and the great river plains of the Yangtze and the Yellow River.",
     {"cam": [(88, 36, 2.6), (112, 31, 3.0)], "hl": {"CHN": (G_, 150)}, "rivers": ["Yangtze", "Chang Jiang", "Huang"], "river_glow": 1.0,
      "text": [("pill", "MONSOON RAIN", 0.4, B)]}),
    ("Almost a century later, the line still splits China in almost exactly the same way.",
     {"cam": (104, 35, 2.3), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", True), "night": True, "cities": [("CHN", 1000000, 0)],
      "text": [("big", "1935 \u2192 today", 0.6, None)]}),
    ("Did you know about this line?",
     {"cam": [(104, 35, 2.3), (100, 32, 1.4)], "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", True), "text": [("big", "DID YOU KNOW?", 0.2, None)]}),
]
LINES = [{"voice": "nar", "text": t, "pause": 0.2} for t, _s in S]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
SHOTS.insert(1, {"line": 0, "at": 0.55, "draw": _mk({"cam": (110, 34, 3.0), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": (HU, Y, "CHN", False),
                                                    "cities": [("CHN", 2000000, 0)], "night": True, "text": [("big", "94%", 0.0, None), ("sub", "live EAST of it", 0.2, None)]}),
                     "grain": 4, "vignette": 0.25})
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
       (0, 0.3, "el:marker pen drawing a line on paper, quick|1.5", 0.5),
       (5, 0.0, "el:arctic wind howling over ice|3", 0.4),
       (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6)]
AMBIENCE = []
MUSIC = [(0, "mystery"), (5, "sad"), (7, "reveal")]
STINGERS = []

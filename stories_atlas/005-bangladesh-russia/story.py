"""THIS TINY COUNTRY HAS MORE PEOPLE THAN RUSSIA. Atlas of Why, map series (Short).

Facts (CIA World Factbook, 2024-2025 estimates): Bangladesh population ~174.4M (other estimates ~170M+),
area 148,460 km2; Russia population ~140.1M, area 17,098,242 km2 -> Bangladesh is ~0.87% of Russia's area.
Iowa: 145,746 km2, population 3,190,369 (US Census 2020). Bangladesh lies mostly on the Ganges-Brahmaputra
delta, one of the largest river deltas in the world (Britannica: "Ganges-Brahmaputra delta"); annual monsoon
floods deposit silt that keeps the soil fertile; rice is grown in up to three seasons (aus, aman, boro;
Bangladesh Rice Research Institute). Maps: Natural Earth.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-005-bangladesh-russia"
TITLE = "This Tiny Country Has More People Than Russia"
SEED = 205
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"Russia", "Bangladesh", "170", "Iowa", "rivers", "delta", "three", "crowded", "one"}
TAIL = 0.8
O, Y, B, G_ = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
BD = {"BGD": (O, 255)}
RIV = ["Ganges", "Brahmaputra", "Padma", "Jamuna", "Meghna"]

S = [
    ("This tiny country has more people than all of Russia.",
     {"cam": [(75, 45, 1.0), (88, 35, 1.5)], "move": 2.2, "hl": {"RUS": ("#9db7d6", 255), "BGD": (O, 255)},
      "text": [("big", "RUSSIA", 0.2, B), ("sub", "140 million", 0.5, None)]}),
    ("Russia has about 140 million people. Bangladesh has over 170 million.",
     {"cam": (90, 26, 4.6), "hl": BD, "cities": [("BGD", 1000000, 2)],
      "text": [("big", "170M+", 1.4, Y), ("sub", "in Bangladesh", 1.7, None)]}),
    ("And it squeezes them into less than one percent of Russia's land.",
     {"cam": [(90, 26, 4.6), (85, 45, 1.3)], "move": 2.0, "hl": {"RUS": ("#9db7d6", 255), "BGD": (O, 255)},
      "text": [("big", "<1%", 1.0, Y), ("sub", "of Russia's area", 1.3, None)]}),
    ("It's about the size of the US state of Iowa. Iowa has around three million people.",
     {"cam": (90.2, 23.9, 8.5), "hl": BD, "cities": [("BGD", 500000, 4)],
      "text": [("pill", "\u2248 IOWA", 0.3, B), ("big", "3M vs 170M", 1.8, None)]}),
    ("So why do so many people live here? Look at the rivers.",
     {"cam": (90.2, 23.9, 8.5), "hl": {"BGD": ("#e9dcc0", 255)}, "rivers": RIV, "river_glow": 0.55}),
    ("The Ganges and the Brahmaputra meet here and build one of the largest river deltas in the world.",
     {"cam": [(90.2, 23.9, 8.5), (89.5, 25, 5.5)], "hl": {"BGD": (G_, 170)}, "rivers": RIV, "river_glow": 0.55,
      "labels": [(88.6, 24.2, "Ganges", 0.8), (89.9, 26.2, "Brahmaputra", 1.8)], "text": [("pill", "RIVER DELTA", 0.3, G_)]}),
    ("Every monsoon, floods spread fresh silt across the land, and that makes the soil incredibly fertile.",
     {"cam": (90.2, 23.8, 8.8), "hl": {"BGD": (G_, 200)}, "rivers": RIV, "river_glow": 0.55, "snow": False,
      "text": [("pill", "MONSOON FLOODS", 0.3, B)]}),
    ("Farmers can grow rice up to three times a year. More food has meant room for more people.",
     {"cam": (90.2, 23.9, 8.5), "hl": {"BGD": (G_, 230)}, "rivers": RIV, "cities": [("BGD", 300000, 0)], "cities_in": 2.4,
      "text": [("big", "3x", 0.4, Y), ("sub", "rice harvests a year", 0.7, None)]}),
    ("Would you guess Bangladesh has more people than Russia?",
     {"cam": [(90.2, 23.9, 8.5), (85, 42, 1.3)], "move": 2.4, "hl": {"RUS": ("#9db7d6", 255), "BGD": (O, 255)},
      "text": [("big", "DID YOU KNOW?", 0.2, None)]}),
]
LINES = [{"voice": "nar", "text": t, "pause": 0.2} for t, _s in S]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
SHOTS.insert(1, {"line": 0, "at": 0.5, "draw": _mk({"cam": (90, 24, 5.0), "hl": BD, "cities": [("BGD", 500000, 1)], "night": True,
                                                   "text": [("big", "BANGLADESH", 0.0, O)]}), "grain": 4, "vignette": 0.25})
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
       (3, 0.0, "el:whoosh pulling back into space|1.5", 0.5),
       (7, 0.0, "el:heavy monsoon rain on leaves|3", 0.35),
       (9, 0.0, "el:whoosh pulling back into space|1.5", 0.6)]
AMBIENCE = []
MUSIC = [(0, "mystery"), (5, "reveal")]
STINGERS = []

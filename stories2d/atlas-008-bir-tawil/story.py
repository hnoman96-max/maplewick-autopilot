"""THE LAND NO COUNTRY WANTS. Atlas of Why, map series (Short).

Facts: Bir Tawil, ~2,060 km2 between Egypt and Sudan, claimed by neither: 1899 political boundary along 22 N vs 1902
administrative boundary. Under the 1899 line the Halaib Triangle (~20,580 km2, on the Red Sea) is Egyptian and Bir
Tawil Sudanese; under the 1902 line the reverse. Egypt asserts 1899, Sudan asserts 1902, so both claim Halaib and
neither claims Bir Tawil. No permanent population. Sources: Wikipedia "Bir Tawil", "Halaib Triangle" and sources
cited. Maps: Natural Earth; Bir Tawil / Halaib outlines approximate.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-008-bir-tawil"
TITLE = "The Land No Country Wants"
SEED = 208
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1560, "hl": (255, 209, 102)}
EMPHASIS = {"nobody", "no", "1899", "1902", "both", "Halaib", "coast", "neither"}
TAIL = 0.8
O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
HL = {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}
BT = [(33.18, 22.0), (34.08, 22.0), (33.95, 21.86), (33.72, 21.72), (33.48, 21.76), (33.30, 21.88)]
HAL = [(34.08, 22.0), (36.88, 22.0), (35.62, 23.14), (35.2, 22.95), (34.95, 22.86)]
L1899 = ([(31.0, 22.0), (37.2, 22.0), (37.2, 21.99), (31.0, 21.99)], Y, None, True)

S = [
    ("This patch of desert is one of the only places on Earth that no country wants.",
     {"cam": [(30, 20, 1.4), (33.63, 21.86, 85.0)], "move": 2.4, "hl": HL, "poly": (BT, "#ffd400", None, False),
      "text": [("big", "NO COUNTRY", 1.6, Y), ("sub", "claims this land", 1.9, None)]}),
    ("It's called Bir Tawil. About two thousand square kilometers between Egypt and Sudan.",
     {"cam": (33.63, 21.9, 90.0), "hl": HL, "poly": (BT, "#ffd400", None, False), "labels": [(33.63, 21.66, "Bir Tawil", 0.4)],
      "text": [("big", "2,060 km\u00b2", 1.2, Y)]}),
    ("The problem is that there are two borders. In 1899, the British drew a straight line along the 22nd parallel.",
     {"cam": (34.3, 22.2, 9.0), "hl": HL, "poly": L1899, "text": [("pill", "1899 LINE", 0.4, Y)]}),
    ("In 1902, they drew a second line for local administration, which bends around the land differently.",
     {"cam": (35.0, 22.4, 16.0), "hl": HL, "poly": (HAL, O, None, False), "text": [("pill", "1902 LINE", 0.4, O)]}),
    ("Using the 1899 line, the Halaib Triangle on the Red Sea coast belongs to Egypt. Using the 1902 line, it belongs to Sudan.",
     {"cam": (35.45, 22.5, 24.0), "hl": HL, "poly": (HAL, O, None, False), "labels": [(35.6, 22.5, "Halaib Triangle", 0.6)],
      "text": [("big", "20,580 km\u00b2", 2.4, O)]}),
    ("Halaib is about ten times bigger, and it has the coast. So both countries claim it.",
     {"cam": (35.45, 22.5, 24.0), "hl": HL, "poly": (HAL, O, None, False), "text": [("big", "BOTH", 1.6, O), ("sub", "claim Halaib", 1.9, None)]}),
    ("But whichever line gives you Halaib, gives Bir Tawil to the other side. Claiming the empty desert would mean giving up the coast.",
     {"cam": (34.2, 22.05, 34.0), "hl": HL, "poly": (BT, "#ffd400", None, False)}),
    ("So neither country claims it. Hot, dry and empty, Bir Tawil belongs to nobody at all.",
     {"cam": (33.63, 21.86, 95.0), "hl": HL, "poly": (BT, "#ffd400", None, False), "text": [("title", "NO MAN'S LAND", 0.5, None)]}),
    ("If you could claim it, what would you call your new country?",
     {"cam": [(33.63, 21.86, 85.0), (30, 20, 1.4)], "move": 2.4, "hl": HL, "poly": (BT, "#ffd400", None, False),
      "text": [("big", "YOUR COUNTRY?", 0.2, Y)]}),
]
LINES = [{"voice": "nar", "text": t, "pause": 0.2} for t, _s in S]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.7),
       (2, 0.3, "el:marker pen drawing a line on paper, quick|1.5", 0.5),
       (7, 0.0, "el:desert wind blowing over sand|3", 0.4),
       (8, 0.0, "el:whoosh pulling back into space|1.5", 0.6)]
AMBIENCE = []
MUSIC = [(0, "mystery")]
MUSIC_LIB = [(0, "curious"), (6, "somber")]
STINGERS = []

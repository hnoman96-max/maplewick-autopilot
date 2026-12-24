"""WHY EVERY WORLD MAP IS WRONG. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1.

Facts (checked 2026-12-18): a sphere cannot be flattened onto a plane without distortion (Gauss, Theorema Egregium,
1827). Gerardus Mercator published his projection in 1569; it is conformal, so lines of constant compass bearing
(rhumb lines) are straight, which made it ideal for navigation; scale grows with latitude (area factor sec^2 lat),
and the poles cannot be shown at all. Areas (km2): Greenland 2,166,086 (Statistics Greenland); Africa ~30.37M
(Britannica) -> ~14x; Alaska 1,717,856 vs Brazil 8,515,767 (~5x); Russia 17,098,242 vs Africa (~1.8x);
Norway+Sweden+Finland ~1.2M vs India 3.29M; USA 9.83M + China 9.6M + India 3.29M = 22.7M < Africa (Kai Krause,
'The True Size of Africa', 2010). Gall-Peters (James Gall 1855, promoted by Arno Peters from 1973) is equal-area but
distorts shapes; Boston Public Schools began adopting it in 2017. National Geographic used the Robinson projection
from 1988 and switched to the Winkel tripel in 1998. Hajime Narukawa's AuthaGraph won Japan's Good Design Grand
Award in 2016. Web maps use Web Mercator because it keeps local shapes and angles; Google Maps on desktop added a
3D globe view when zoomed out in 2018.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from flat import continent  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-L004-maps-are-wrong"
TITLE = "Why Every World Map Is Wrong"
SEED = 304
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
AF = {k: (G_, 255) for k in continent("Africa")}
GRL = {"GRL": (B, 255)}
SCAN = {k: (B, 255) for k in ["NOR", "SWE", "FIN"]}
FLAT = (10, 20, 300)
WORLD = (10, 10, 300)


def gc(a, b, n=60):
    """great-circle points between (lon,lat) a and b"""
    import math
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    x1, y1, z1 = math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)
    x2, y2, z2 = math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2)
    d = math.acos(max(-1, min(1, x1 * x2 + y1 * y2 + z1 * z2)))
    out = []
    for k in range(n + 1):
        f = k / n
        A, Bc = math.sin((1 - f) * d) / math.sin(d), math.sin(f * d) / math.sin(d)
        x, y, z = A * x1 + Bc * x2, A * y1 + Bc * y2, A * z1 + Bc * z2
        out.append((math.degrees(math.atan2(y, x)), math.degrees(math.atan2(z, math.hypot(x, y)))))
    return out


NYC, TYO = (-74.0, 40.7), (139.7, 35.7)


def flat(cam=WORLD, **kw):
    d = {"cam": cam}
    d.update(kw)
    return d


S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


# ---------------------------------------------------------------- intro
L("This is probably the map of the world you grew up with.",
  {"flat": flat((10, 20, 260)), "hl": {}})
L("It's on classroom walls, in atlases, and on almost every phone. And it's lying to you.",
  {"flat": flat((10, 20, 300)), "hl": dict(AF, **GRL), "text": [("title", "THIS MAP LIES", 2.4, O)]})
L("Greenland looks about as big as Africa. Russia looks like it covers half the planet. And Antarctica looks like a continent-sized smear along the bottom.",
  {"flat": flat((10, 0, 230)), "hl": dict(AF, GRL=(B, 255), RUS=(R, 230), ATA=("#ffffff", 255)), "labels": [(-41, 74, "Greenland", 0.4), (95, 62, "Russia", 3.0)]})
L("Today: why every flat map of the world is wrong, which ones are less wrong, and why we still use the most misleading one of all.",
  {"cam": [(10, 20, 0.9), (20, 10, 1.0)], "hl": dict(AF, **GRL), "text": [("title", "WHY EVERY MAP IS WRONG", 0.4, Y)]})

# ---------------------------------------------------------------- 1. the orange peel
L("The problem starts with a simple fact. The Earth is round. Paper is flat.",
  {"cam": (20, 20, 1.0), "text": [("title", "ROUND \u2192 FLAT", 1.6, Y)]})
L("Try peeling an orange and pressing the peel flat on a table. It tears, stretches, or wrinkles. There's no way to make it lie perfectly flat.",
  {"cam": [(20, 20, 1.0), (20, 20, 0.7)], "move": 5.0, "text": [("pill", "THE ORANGE PEEL PROBLEM", 0.6, O)]})
L("In 1827, the mathematician Carl Friedrich Gauss proved it: you cannot flatten a sphere without distorting something.",
  {"cam": (20, 20, 0.8), "text": [("big", "1827", 0.6, None), ("sub", "Gauss: a sphere can't go flat", 1.0, Y)]})
L("The way a mapmaker flattens the globe is called a projection. There are hundreds of them, and each one distorts the world in its own way.",
  {"flat": flat(WORLD, mix=(0.0, 1.0), move=6.0), "hl": {}, "text": [("pill", "PROJECTIONS", 0.6, B)]})
L("So every flat map has to choose what to get wrong. Sizes, shapes, distances, or directions. You can keep some of them, but never all of them at once.",
  {"flat": flat(WORLD), "hl": {}, "text": [("pill", "SIZE", 0.8, O), ("pill", "SHAPE", 1.6, B), ("pill", "DISTANCE", 2.4, G_), ("pill", "DIRECTION", 3.2, Y)]})

# ---------------------------------------------------------------- 2. Mercator
L("The most famous choice was made in 1569, by a Flemish mapmaker called Gerardus Mercator.",
  {"flat": flat((10, 30, 260)), "hl": {"BEL": (O, 255), "NLD": (O, 255)}, "text": [("big", "1569", 0.6, None), ("sub", "Gerardus Mercator", 1.0, Y)]})
L("Mercator was making a map for sailors. And sailors cared about one thing above all: direction.",
  {"flat": flat((-30, 30, 320)), "hl": {}, "text": [("pill", "FOR SAILORS", 0.6, B)]})
L("On his map, if you draw a straight line between two ports, that line is a constant compass bearing. Set your course, hold it, and you'll get there.",
  {"flat": flat((-30, 30, 320)), "hl": {}, "lines": [([(-9.1, 38.7), (-43.2, -22.9)], Y, 7, 1.0, 2.0)], "labels": [(-9.1, 41.0, "Lisbon", 0.6), (-43.2, -20.5, "Rio", 2.6)]})
L("It arrived just as European ships were crossing the oceans more than ever before. For centuries, it became the standard map for charts at sea, and many nautical charts still use it today.",
  {"flat": flat((-30, 20, 300)), "hl": {}, "lines": [([(-9.1, 38.7), (-17.0, 14.7), (-34.9, -8.0)], B, 6, 0.6, 2.4), ([(-9.1, 38.7), (-61.0, 14.6)], B, 6, 2.0, 2.0)]})
L("To make that work, Mercator had to stretch the map. And the further you get from the equator, the more he stretched it.",
  {"flat": flat((10, 20, 280)), "hl": {}, "text": [("pill", "STRETCHED NEAR THE POLES", 0.6, O)]})
L("Near the equator, sizes are almost right. Near the poles, they're blown up enormously. At the poles themselves, the stretch becomes infinite, which is why Mercator maps simply cut them off.",
  {"flat": flat((10, 40, 260)), "hl": {"ATA": ("#ffffff", 255)}, "text": [("big", "\u221e", 3.6, Y), ("sub", "stretch at the poles", 3.9, None)]})

# ---------------------------------------------------------------- 3. the size lies
L("Mercator knew this. His map was a tool for one job, steering a ship, not a picture of how big places really are.",
  {"flat": flat((-30, 30, 320)), "hl": {}, "text": [("title", "A TOOL, NOT A PICTURE", 0.6, Y)]})
L("So let's see what that stretching does. Here's Greenland. On this map, it looks about the size of Africa.",
  {"flat": flat((0, 30, 280)), "hl": dict(AF, **GRL), "labels": [(-41, 74, "Greenland", 0.6), (18, 5, "Africa", 1.6)]})
L("Now watch what happens if we slide Greenland down to the equator, onto the same latitude as Africa.",
  {"flat": flat((10, 25, 280), ghosts=[{"iso": "GRL", "dlat": -72, "dlon": 62, "color": B, "at": 1.0, "dur": 4.0}]), "hl": AF})
L("It shrinks. In reality, Africa is about fourteen times bigger than Greenland.",
  {"flat": flat((15, 5, 330), ghosts=[{"iso": "GRL", "dlat": -72, "dlon": 62, "color": B, "at": 0.0, "dur": 0.01}]), "hl": AF,
   "text": [("big", "14\u00d7", 0.8, G_), ("sub", "Africa vs Greenland", 1.1, None)]})
L("It's not just Greenland. Alaska looks almost as big as Brazil. Brazil is actually about five times bigger.",
  {"flat": flat((-90, 20, 280), ghosts=[{"iso": "USA", "dlat": 0, "dlon": 0, "color": B, "at": 0.0, "dur": 0.01}]), "hl": {"USA": (B, 255), "BRA": (G_, 255)},
   "text": [("big", "5\u00d7", 3.0, G_), ("sub", "Brazil vs Alaska", 3.3, None)]})
L("Canada looks far bigger than the United States. In reality, they're almost exactly the same size.",
  {"flat": flat((-100, 50, 300)), "hl": {"CAN": (R, 230), "USA": (B, 230)}, "text": [("pill", "CANADA 9.98M km\u00b2", 1.6, R), ("pill", "USA 9.83M km\u00b2", 2.4, B)]})
L("Alaska also looks much bigger than Mexico. But Mexico is actually the larger of the two.",
  {"flat": flat((-115, 40, 320)), "hl": {"USA": (B, 230), "MEX": (G_, 255)}, "text": [("pill", "MEXICO 1.96M km\u00b2", 1.4, G_), ("pill", "ALASKA 1.72M km\u00b2", 2.2, B)]})
L("Russia looks gigantic, bigger than Africa. In fact, Africa is almost twice the size of Russia.",
  {"flat": flat((60, 30, 260)), "hl": dict(AF, RUS=(R, 230)), "text": [("big", "~1.8\u00d7", 2.4, G_), ("sub", "Africa vs Russia", 2.7, None)]})
L("Europe gets a boost too. On this map, Europe looks about as big as South America. In reality, South America is close to twice its size.",
  {"flat": flat((-20, 20, 260)), "hl": dict({k: (B, 230) for k in __import__("flat").continent("Europe") if k != "RUS"}, **{k: (G_, 255) for k in __import__("flat").continent("South America")}),
   "text": [("big", "~1.75\u00d7", 2.8, G_), ("sub", "South America vs Europe", 3.1, None)]})
L("Even a single African country beats Greenland. The Democratic Republic of the Congo is larger than Greenland, but on this map it looks tiny next to it.",
  {"flat": flat((0, 30, 280)), "hl": {"COD": (G_, 255), "GRL": (B, 255)}, "labels": [(23.6, -2.9, "DR Congo", 1.6), (-41, 74, "Greenland", 0.6)]})
L("Norway, Sweden and Finland together look bigger than India. Slide them down to India's latitude, and India is almost three times larger.",
  {"flat": flat((50, 35, 300), ghosts=[{"iso": k, "dlat": -45, "dlon": 58, "color": B, "at": 2.6, "dur": 3.0} for k in ["NOR", "SWE", "FIN"]]),
   "hl": {"IND": (O, 255)}, "text": [("big", "~3\u00d7", 5.6, O), ("sub", "India vs Scandinavia", 5.9, None)]})
L("And Antarctica, which looks like the biggest landmass on the map, is actually smaller than Asia, Africa, or the Americas.",
  {"flat": flat((10, -40, 260)), "hl": {"ATA": ("#ffffff", 255)}, "text": [("pill", "SMALLER THAN IT LOOKS", 1.4, B)]})

# ---------------------------------------------------------------- 4. true size of Africa
L("Mercator also bends distances. The shortest route between two places on a globe, a great circle, looks curved on a flat map.",
  {"flat": flat((-170, 45, 260)), "hl": {}, "lines": [(gc(NYC, TYO), Y, 7, 1.0, 2.4)], "dots": [(*NYC, B, 0.6), (*TYO, R, 0.8)], "labels": [(-74.0, 46.0, "New York", 0.8), (139.7, 41.0, "Tokyo", 1.0)]})
L("That's why a flight from New York to Tokyo heads north, over Canada and Alaska, instead of flying straight across on the map.",
  {"cam": (-170, 60, 1.2), "lines": [(gc(NYC, TYO), Y, 7, 0.4, 2.4)], "dots": [(*NYC, B, 0.2), (*TYO, R, 0.4)], "text": [("pill", "SHORTEST = CURVED", 2.8, Y)]})
L("The country that suffers most from this map is the one that sits right across the middle: Africa.",
  {"cam": [(20, 10, 1.0), (20, 5, 1.4)], "move": 3.0, "hl": AF})
L("Africa covers more than thirty million square kilometers. You could fit the United States, China and India inside it, and still have room to spare.",
  {"cam": (20, 5, 1.4), "hl": AF, "text": [("big", "30M+ km\u00b2", 0.6, G_), ("pill", "USA 9.8M", 3.0, B), ("pill", "CHINA 9.6M", 3.8, R), ("pill", "INDIA 3.3M", 4.6, O)]})
L("In 2010, the designer Kai Krause made a famous map that packed the United States, China, India and much of Europe inside the outline of Africa, to show just how big it is.",
  {"cam": (20, 5, 1.4), "hl": AF, "text": [("big", "2010", 0.6, None), ("sub", "The True Size of Africa", 1.0, G_)]})
L("Yet on the most common world map, it looks barely larger than Greenland. Many people never get to see how big it really is.",
  {"flat": flat((0, 30, 280)), "hl": dict(AF, **GRL)})

# ---------------------------------------------------------------- 5. alternatives
L("So, are there better maps? Yes. But every one of them makes a different trade.",
  {"cam": (20, 15, 0.95), "text": [("title", "BETTER MAPS?", 0.4, Y)]})
L("This is the Gall-Peters projection. It keeps every country's size correct. Africa finally looks as big as it really is.",
  {"flat": flat((10, 0, 300), mix=(0.0, 1.0), move=4.0), "hl": dict(AF, **GRL), "text": [("pill", "GALL-PETERS", 0.4, G_), ("pill", "SIZES: CORRECT", 4.4, G_)]})
L("The idea isn't new. A Scottish clergyman called James Gall first described this kind of map in 1855. It became famous more than a century later, when the historian Arno Peters promoted it in the 1970s.",
  {"flat": flat((10, 0, 340), proj="gall"), "hl": {"GBR": (B, 255), "DEU": (O, 255)}, "text": [("big", "1855", 0.6, None), ("sub", "James Gall", 1.0, B), ("big", "1973", 4.0, None), ("sub", "Arno Peters", 4.4, O)]})
L("But look at the shapes. Africa and South America are stretched tall and thin. To get the sizes right, the shapes go wrong.",
  {"flat": flat((10, 0, 340), proj="gall"), "hl": dict(AF, BRA=(G_, 200)), "text": [("pill", "SHAPES: STRETCHED", 1.6, O)]})
L("In 2017, public schools in Boston started switching their classroom maps to Gall-Peters, so students would see the real sizes of continents.",
  {"flat": flat((-40, 20, 340), proj="gall"), "hl": {"USA": (B, 255)}, "dots": [], "text": [("big", "2017", 0.6, None), ("sub", "Boston schools switch", 1.0, Y)]})
L("Scientists often use equal-area maps too, whenever they compare things like forests, farmland or population across the world.",
  {"flat": flat((10, 0, 300), proj="gall"), "hl": {"BRA": (G_, 255), "COD": (G_, 255), "IDN": (G_, 255)}, "text": [("pill", "EQUAL AREA = FAIR COMPARISONS", 0.6, G_)]})
L("Most modern atlases use a compromise. National Geographic used the Robinson projection from 1988, then switched to one called the Winkel tripel in 1998.",
  {"cam": (20, 10, 0.95), "text": [("pill", "ROBINSON 1988", 0.6, B), ("pill", "WINKEL TRIPEL 1998", 3.4, G_)]})
L("These maps get nothing perfectly right, but they keep everything only a little bit wrong.",
  {"cam": (20, 10, 0.95), "hl": dict(AF, **GRL), "text": [("title", "A LITTLE WRONG, EVERYWHERE", 0.6, Y)]})
L("And in Japan, an architect called Hajime Narukawa designed a map called the AuthaGraph, which folds the globe into triangles and keeps areas remarkably close to the truth. It won one of Japan's top design awards in 2016.",
  {"cam": [(20, 10, 0.95), (138, 36, 2.2)], "move": 3.0, "hl": {"JPN": (R, 255)}, "text": [("pill", "AUTHAGRAPH", 3.2, R), ("big", "2016", 5.0, None)]})
L("In 1943, the American inventor Buckminster Fuller went further. His Dymaxion map unfolds a many-sided globe, with no up or down at all.",
  {"cam": [(-100, 40, 1.4), (20, 60, 0.9)], "move": 3.6, "text": [("big", "1943", 0.6, None), ("sub", "Fuller's Dymaxion map", 1.0, Y)]})
L("The only truly accurate map of the world is a globe.",
  {"cam": [(138, 36, 1.2), (20, 20, 0.95)], "move": 3.0, "hl": dict(AF, **GRL), "text": [("title", "ONLY A GLOBE IS TRUE", 2.0, Y)]})

# ---------------------------------------------------------------- 6. why Mercator survives
L("So if Mercator is so misleading, why is it still everywhere?",
  {"flat": flat((10, 20, 280)), "hl": {}, "text": [("title", "WHY STILL MERCATOR?", 0.4, O)]})
L("Because when you zoom in, it's brilliant. Mercator keeps local shapes and angles correct. A street corner is a right angle, a city looks like a city, and north is always straight up.",
  {"flat": flat((-3.5, 54.0, 3200)), "hl": {"GBR": (B, 230), "IRL": (G_, 230)}, "text": [("pill", "SHAPES CORRECT UP CLOSE", 0.8, G_)]})
L("That's why online maps use a version of it. For finding your way around a town, it's nearly perfect.",
  {"flat": flat((-1.5, 52.5, 5200)), "hl": {"GBR": (B, 230)}, "dots": [(-0.13, 51.5, Y, 0.6), (-2.24, 53.48, Y, 1.0), (-1.9, 52.48, Y, 1.4)]})
L("In 2005, Google Maps adopted this kind of Mercator map, and most web maps followed.",
  {"flat": flat((-100, 40, 900)), "hl": {"USA": (B, 220)}, "text": [("big", "2005", 0.6, None), ("sub", "web maps go Mercator", 1.0, Y)]})
L("Mercator also fits neatly into square tiles, with north always pointing up. That makes the map fast to load as you scroll and zoom.",
  {"flat": flat((-100, 40, 900)), "hl": {"USA": (B, 220)}, "text": [("pill", "SQUARE TILES, NORTH UP", 0.6, B)]})
L("The trouble only starts when you zoom out to the whole world, and use a navigation map to compare the size of countries.",
  {"flat": {"cam": [(-1.5, 52.5, 5200), (10, 20, 280)], "move": 4.0}, "hl": dict(AF, **GRL)})
L("Some map apps have quietly fixed this. Zoom all the way out on Google Maps on a computer, and since 2018, the flat map turns into a globe.",
  {"cam": [(10, 20, 2.0), (10, 20, 0.9)], "move": 4.0, "hl": dict(AF, **GRL), "text": [("big", "2018", 2.4, None), ("sub", "flat map \u2192 globe", 2.8, Y)]})

# ---------------------------------------------------------------- outro
L("So no flat map is perfect. Each one is a choice about what to get wrong.",
  {"flat": flat((10, 0, 300), mix=(1.0, 0.0), move=5.0), "hl": dict(AF, **GRL)})
L("Next time you look at a world map, ask what it's hiding. Is that country really that big? Or is it just close to the pole?",
  {"flat": flat((10, 30, 280)), "hl": dict(AF, **GRL), "text": [("title", "WHAT IS IT HIDING?", 1.8, Y)]})
L("The map in your head was probably drawn by Mercator. Now you know how big Africa really is.",
  {"cam": (20, 5, 1.2), "hl": AF, "text": [("big", "30M+ km\u00b2", 0.8, G_)]})
L("A map isn't the world. It's a choice about how to draw it.",
  {"cam": (20, 15, 0.95), "hl": dict(AF, **GRL), "text": [("title", "A MAP IS A CHOICE", 0.6, Y)]})
L("Which size surprised you the most? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(20, 20, 0.95), (20, 20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("The problem starts", "The most famous choice", "So let's see what", "The country that suffers", "So, are there better", "So if Mercator", "So no flat map")
LINES = [{"voice": "nar", "text": t, "pause": (2.4 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.8))}
         for i, (t, _s, p) in enumerate(S)]

for _i, _p in {42: 2.369750566893451, 47: 1.881519274376429}.items():  # keeps every later shot at its original time
    LINES[_i]["pause"] = _p


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(spec), "grain": 3, "vignette": 0.2} for i, (_t, spec, _p) in enumerate(S)]
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.6)]
for i, (_t, spec, _p) in enumerate(S):
    if isinstance(spec.get("cam"), list) and spec.get("move"):
        SFX.append((i, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.45))
AMBIENCE = []
STINGERS = []
_secs = [i for i, (t, _s, _p) in enumerate(S) if t.startswith(SECTION_STARTS)]
_lib = ["curious", "drive", "wonder", "somber", "curious", "drive", "wonder"]
MUSIC_LIB = [(0, "curious")] + [(i, _lib[k % len(_lib)]) for k, i in enumerate(_secs)]
MUSIC = [(0, "mystery")]

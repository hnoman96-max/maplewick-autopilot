"""WHY IS THE SAHARA A DESERT? Atlas of Why long-form (16:9). Render with FORCE_KOKORO=1 ATLAS_LANDSCAPE=1 (free voice, whole video).

Facts (checked 2026-12-21): Sahara ~9.2M km2 (Britannica), USA ~9.8M km2; spans Algeria, Chad, Egypt, Libya, Mali,
Mauritania, Morocco, Niger, Sudan, Tunisia and Western Sahara. Subtropical deserts cluster near 30 N/S under the
descending branch of the Hadley circulation (NOAA/NASA). Harmattan: dry NE wind over West Africa, Nov-Mar. Atlas
Mountains rain shadow; cold Canary Current. Eastern Sahara (e.g. Aswan) averages ~1 mm rain/yr. Only ~25% of the
Sahara is sand (ergs); Tibesti's Emi Koussi 3,415 m. African Humid Period ~11,000-5,000 years ago (with earlier onset
~14,500 BP), driven by orbital precession (~19-23 kyr) strengthening the West African monsoon (deMenocal et al.;
Tierney et al. 2017); Lake Mega-Chad ~340,000-400,000 km2 (Caspian ~371,000). Rock art: Tassili n'Ajjer (UNESCO);
'Cave of Swimmers', Gilf Kebir, Egypt. Bodele Depression (Chad), former Mega-Chad bed, is the largest single dust
source; NASA CALIPSO study (Yu et al. 2015): ~182M t dust/yr leaves the Sahara, ~27.7M t falls on the Amazon, carrying
~22,000 t phosphorus. Tuareg nomads; trans-Saharan caravan trade (gold, salt, manuscripts), Timbuktu. African
Union's Great Green Wall launched 2007 along the Sahel.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from flat import continent  # noqa: E402
from scenes import render_spec  # noqa: E402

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


SLUG = "atlas-L008-why-sahara-is-a-desert"
TITLE = "Why Is the Sahara a Desert?"
SEED = 308
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 6.0

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
SAND = "#e8b04a"
SAHARA = [(-16.5, 19.5), (-15, 24), (-12.5, 27.5), (-8.5, 29), (-4, 31.2), (-1, 32.2), (3, 32.6), (8, 32.4), (10.5, 31.4), (13, 30.8), (16.5, 30.9),
          (19.5, 30.4), (22, 30.9), (25.5, 30.4), (29, 29.8), (31.5, 28.6), (33.5, 26.8), (35.2, 23.6), (37.2, 20.2), (36.4, 17.2), (33.2, 16.2),
          (29, 15.6), (24.5, 15.3), (20.5, 16.1), (16.5, 16.8), (13, 17.2), (9, 17.8), (5, 18.3), (1.5, 17.4), (-2, 16.3), (-6, 16.6), (-10.5, 16.2), (-14, 17.2)]
MEGACHAD = [(12.0, 12.0), (12.5, 15.5), (14.5, 18.0), (17.5, 19.0), (19.5, 18.0), (19.0, 15.0), (17.0, 12.5), (14.5, 11.0)]
BODELE = (17.8, 16.8)
TASSILI = (8.0, 25.5)
GILF = (25.7, 23.4)
TIMBUKTU = (-3.0, 16.77)


def band(lat0, lat1, n=72):
    """a ring around the globe between two latitudes (for the desert belts)"""
    return [(-180 + 5 * i, lat0) for i in range(n + 1)] + [(180 - 5 * i, lat1) for i in range(n + 1)]


S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


# ---------------------------------------------------------------- intro
L("The Sahara is the largest hot desert on Earth. It covers more than nine million square kilometers, almost as much as the whole United States.",
  {"cam": [(10, 30, 1.0), (12, 22, 1.5)], "move": 4.0, "poly": (SAHARA, SAND, None, False), "text": [("big", "9.2M km\u00b2", 2.4, SAND)]})
L("It stretches across more than ten countries, from the Atlantic coast to the Red Sea.",
  {"cam": (12, 22, 1.5), "poly": (SAHARA, SAND, None, False), "hl": {k: (Y, 140) for k in ["MAR", "ESH", "MRT", "DZA", "MLI", "NER", "TUN", "LBY", "TCD", "EGY", "SDN"]}})
L("But here's the strange part. Not that long ago, this desert was green. There were lakes, grasslands, hippos and crocodiles.",
  {"cam": (12, 22, 1.5), "hl": {k: (G_, 230) for k in ["MAR", "ESH", "MRT", "DZA", "MLI", "NER", "TUN", "LBY", "TCD", "EGY", "SDN"]}, "text": [("title", "THE GREEN SAHARA", 2.0, G_)]})
L("So why is the Sahara a desert? And why wasn't it always one?",
  {"cam": [(12, 22, 1.5), (20, 15, 0.95)], "move": 3.0, "poly": (SAHARA, SAND, None, False), "text": [("title", "WHY A DESERT?", 0.6, Y)]})

# ---------------------------------------------------------------- 1. the belt
L("Start with where it is. Look at the world's great deserts, and many sit in two belts, around thirty degrees north and thirty degrees south of the equator.",
  {"cam": (20, 15, 0.95), "lines": [([(-55 + 5 * i, 30) for i in range(31)], Y, 4, 1.0, 2.0), ([(-55 + 5 * i, -30) for i in range(31)], Y, 4, 2.0, 2.0)],
   "poly": (SAHARA, SAND, None, False), "text": [("pill", "30\u00b0N", 3.0, Y), ("pill", "30\u00b0S", 4.0, Y)]})
L("The Sahara and the Arabian Desert in the north. The Kalahari, the Australian deserts and the Atacama in the south.",
  {"cam": [(20, 15, 0.95), (100, -10, 0.95)], "move": 5.0, "hl": {"SAU": (Y, 220), "BWA": (Y, 220), "NAM": (Y, 220), "AUS": (Y, 200), "CHL": (Y, 220)}, "poly": (SAHARA, SAND, None, False)})
L("That's no coincidence. It's caused by the way air moves around the planet.",
  {"cam": (20, 10, 0.95), "text": [("pill", "THE AIR MACHINE", 1.0, B)]})
L("Near the equator, the sun heats the ground hard. Warm, wet air rises, cools, and drops its water as heavy rain. That's why there are rainforests along the equator.",
  {"cam": (20, 0, 1.4), "hl": {k: (G_, 230) for k in ["COD", "COG", "GAB", "CMR", "CAF"]}, "lines": [([(-20, 0), (50, 0)], R, 4, 0.4, 1.4)], "text": [("pill", "RISING AIR = RAIN", 2.4, B)]})
L("High up, that air, now dry, flows away toward the north and south. Around thirty degrees, it sinks back down.",
  {"cam": (10, 15, 1.3), "lines": [([(10, 0), (10, 28)], B, 6, 0.4, 2.4), ([(10, 0), (10, -28)], B, 6, 0.4, 2.4)], "text": [("pill", "DRY AIR SINKS ~30\u00b0", 3.0, Y)]})
L("Sinking air warms up and becomes even drier. It stops clouds from forming, so it hardly ever rains. Scientists call this loop the Hadley cell.",
  {"cam": (10, 22, 1.5), "poly": (SAHARA, SAND, None, False), "text": [("pill", "NO CLOUDS, NO RAIN", 1.6, O), ("pill", "THE HADLEY CELL", 6.0, B)]})

# ---------------------------------------------------------------- 2. extra reasons
L("And the Sahara has a few extra things working against it.",
  {"cam": (5, 25, 1.8), "poly": (SAHARA, SAND, None, False), "text": [("title", "EXTRA DRY", 1.0, O)]})
L("First, size. North Africa is enormously wide at these latitudes. Most of the Sahara is a very long way from any ocean that could bring moisture.",
  {"cam": (12, 22, 1.5), "poly": (SAHARA, SAND, None, False), "text": [("pill", "FAR FROM THE SEA", 1.6, B)]})
L("Second, the winds. For much of the year, dry winds blow from the northeast, across land, not sea. In West Africa, a hot, dusty wind called the Harmattan blows out of the desert in winter.",
  {"cam": (0, 18, 1.8), "poly": (SAHARA, SAND, None, False), "lines": [([(20, 28), (8, 20), (-5, 12)], O, 7, 0.8, 2.6)], "text": [("pill", "THE HARMATTAN", 6.0, O)]})
L("Third, mountains. In the northwest, the Atlas Mountains catch much of the rain coming off the Atlantic, leaving the land behind them dry.",
  {"cam": (-5, 31, 4.0), "hl": {"MAR": (G_, 200), "DZA": (Y, 200)}, "lines": [([(-9.5, 30.5), (-6, 32), (-2, 33.5), (3, 35.5), (8, 35.5)], W, 8, 0.8, 2.0)], "text": [("pill", "THE ATLAS MOUNTAINS", 1.6, Y)]})
L("And fourth, the ocean along its west coast is cold. Cold water cools the air above it, which makes it harder for rain clouds to form.",
  {"cam": (-15, 24, 3.0), "lines": [([(-14, 33), (-17, 25), (-18, 18)], B, 8, 0.8, 2.0)], "text": [("pill", "COLD CANARY CURRENT", 1.6, B)]})
L("The result: parts of the eastern Sahara get only a few millimeters of rain a year. Summer days can pass forty-five degrees, while winter nights in the desert can drop close to freezing.",
  {"cam": (28, 24, 2.4), "hl": {"EGY": (Y, 220), "LBY": (Y, 200), "SDN": (Y, 200)}, "text": [("big", "~1 mm", 0.8, O), ("sub", "of rain a year in places", 1.1, None), ("pill", "45\u00b0C+ DAYS", 5.6, R), ("pill", "NEAR-FREEZING NIGHTS", 7.6, B)]})
L("For decades, the world's hottest temperature on record was fifty-eight degrees, measured in Libya in 1922. But in 2012, the World Meteorological Organization threw it out as a mistake.",
  {"cam": (13, 32, 4.0), "hl": {"LBY": (Y, 220)}, "dots": [(13.0, 32.5, R, 1.0)], "text": [("big", "58\u00b0C?", 1.6, R), ("pill", "REJECTED IN 2012", 7.0, B)]})
L("And despite the pictures, most of it isn't sand. Only about a quarter is sand dunes. The rest is rocky plateaus, gravel plains and mountains, rising to more than three thousand meters in the Tibesti range.",
  {"cam": (18, 21, 3.0), "poly": (SAHARA, "#c9a26a", None, False), "dots": [(18.53, 19.79, W, 6.0)], "labels": [(18.53, 21.0, "Tibesti", 6.2)], "text": [("pill", "~1/4 SAND", 2.4, SAND), ("big", "3,415 m", 8.6, W)]})

L("Beneath the sand and rock lies water, though. The Nubian Sandstone Aquifer, under Egypt, Libya, Sudan and Chad, is one of the largest stores of ancient groundwater on Earth.",
  {"cam": (25, 22, 2.2), "hl": {"EGY": (B, 200), "LBY": (B, 200), "SDN": (B, 200), "TCD": (B, 200)}, "text": [("pill", "FOSSIL WATER", 2.6, B)]})
L("Libya pumps some of it through huge pipelines to its coastal cities. It's called the Great Man-Made River. But that water fell as rain thousands of years ago, and it isn't being refilled.",
  {"cam": (18, 28, 3.0), "hl": {"LBY": (Y, 220)}, "lines": [([(22.5, 24.5), (21.0, 28.0), (20.1, 32.1)], B, 8, 1.0, 2.0), ([(14.5, 25.5), (13.7, 29.0), (13.2, 32.9)], B, 8, 1.6, 2.0)], "text": [("pill", "NOT BEING REFILLED", 7.4, R)]})
# ---------------------------------------------------------------- 3. Green Sahara
L("Now, the green Sahara. Between roughly eleven thousand and five thousand years ago, North Africa was much wetter than it is today.",
  {"cam": (12, 22, 1.5), "hl": {k: (G_, 230) for k in ["MAR", "ESH", "MRT", "DZA", "MLI", "NER", "TUN", "LBY", "TCD", "EGY", "SDN"]}, "text": [("big", "11,000\u20135,000", 2.0, G_), ("sub", "years ago", 2.4, None)]})
L("Scientists call it the African Humid Period. Grasslands and scattered trees covered land that is bare desert now.",
  {"cam": (12, 22, 1.5), "hl": {k: (G_, 230) for k in ["MAR", "ESH", "MRT", "DZA", "MLI", "NER", "TUN", "LBY", "TCD", "EGY", "SDN"]}, "text": [("pill", "THE AFRICAN HUMID PERIOD", 1.4, G_)]})
L("Lake Chad, which is small today, swelled into a giant lake that scientists call Mega-Chad. It may have been roughly as big as the Caspian Sea is now.",
  {"cam": (16, 15, 3.0), "hl": {"TCD": (Y, 200), "NER": (Y, 160), "NGA": (Y, 160), "CMR": (Y, 160)}, "poly": (MEGACHAD, B, None, False), "text": [("pill", "MEGA-CHAD", 2.4, B)]})
L("Its old shorelines can still be traced today, in satellite images of the desert.",
  {"cam": (16, 15, 3.4), "hl": {"TCD": (Y, 200)}, "lines": [(MEGACHAD + MEGACHAD[:1], B, 5, 0.4, 2.4)], "text": [("pill", "OLD SHORELINES", 1.2, B)]})
L("Fossils of hippos, crocodiles and huge fish have been found deep in today's desert. At a site called Gobero, in Niger, archaeologists found around two hundred human graves beside an ancient lake.",
  {"cam": (9.6, 17.0, 6.0), "hl": {"NER": (G_, 200)}, "dots": [(9.6, 16.9, Y, 3.4)], "labels": [(9.6, 18.1, "Gobero", 3.6)], "text": [("pill", "HIPPOS + CROCODILES", 1.0, G_), ("big", "~200", 6.4, Y), ("sub", "graves by a lost lake", 6.7, None)]})
L("We know people lived there, because they painted it. In the mountains of Tassili n'Ajjer, in Algeria, rock art shows herds of cattle, giraffes and elephants.",
  {"cam": (8, 25, 5.0), "hl": {"DZA": (G_, 200)}, "dots": [(*TASSILI, Y, 0.8)], "labels": [(8.0, 26.6, "Tassili n'Ajjer", 1.0)], "text": [("pill", "CATTLE + GIRAFFES", 5.0, Y)]})
L("And in a cave in the far southwest of Egypt, ancient paintings seem to show people swimming. It's known today as the Cave of Swimmers.",
  {"cam": (25.7, 23.4, 6.0), "hl": {"EGY": (G_, 200)}, "dots": [(*GILF, B, 0.8)], "labels": [(25.7, 24.6, "Cave of Swimmers", 1.0)], "text": [("pill", "SWIMMERS IN THE DESERT", 3.6, B)]})

# ---------------------------------------------------------------- 4. why it changed
L("So what turned it green, and then dry again? The answer is in space.",
  {"cam": [(25, 23, 3.0), (20, 15, 0.9)], "move": 3.0, "text": [("title", "THE ANSWER IS IN SPACE", 1.4, Y)]})
L("Earth wobbles slowly as it spins, like a spinning top. Over roughly twenty thousand years, that wobble changes how much summer sunshine reaches the Northern Hemisphere.",
  {"cam": (20, 20, 0.85), "text": [("pill", "EARTH'S WOBBLE", 1.0, B), ("pill", "~20,000-YEAR CYCLE", 4.6, Y)]})
L("When summers in the north were stronger, the land heated more, and pulled the monsoon rains from the Atlantic much further north, deep into what is now desert.",
  {"cam": (5, 15, 1.6), "hl": {k: (G_, 200) for k in ["MRT", "MLI", "NER", "TCD", "SDN"]}, "lines": [([(-20, 2), (-5, 10), (5, 18), (15, 24)], B, 8, 0.8, 3.0)], "text": [("pill", "MONSOON MOVES NORTH", 3.0, B)]})
L("As the wobble shifted, the rains retreated south. Around five thousand years ago, the Sahara dried out, and many people moved away, some of them toward the Nile.",
  {"cam": (20, 22, 1.6), "poly": (SAHARA, SAND, None, False), "rivers": ["Nile"], "river_glow": 1.0, "text": [("big", "~5,000", 0.8, SAND), ("sub", "years ago: dry again", 1.1, None), ("pill", "TOWARD THE NILE", 6.0, B)]})
L("Because the wobble keeps going, the Sahara has turned green and back to desert many times. Scientists expect it to green again one day, but thousands of years from now.",
  {"cam": (12, 22, 1.5), "poly": (SAHARA, SAND, None, False), "text": [("pill", "GREEN, DRY, GREEN, DRY\u2026", 1.6, G_)]})

# ---------------------------------------------------------------- 5. the dust
L("Even as a desert, the Sahara still shapes the world far beyond Africa. Through its dust.",
  {"cam": [(12, 22, 1.5), (-30, 10, 0.9)], "move": 3.6, "poly": (SAHARA, SAND, None, False), "text": [("title", "THE DUST", 2.0, SAND)]})
L("One of the dustiest places on Earth is the Bodélé Depression in Chad. It's the dried-out bed of that ancient giant lake.",
  {"cam": (17.8, 16.8, 6.0), "hl": {"TCD": (Y, 200)}, "dots": [(*BODELE, O, 0.8)], "labels": [(17.8, 18.1, "Bod\u00e9l\u00e9 Depression", 1.0)], "text": [("pill", "OLD LAKE BED", 4.6, B)]})
L("Winds lift its dust high into the sky, and carry it right across the Atlantic Ocean.",
  {"cam": (-30, 12, 1.0), "lines": [([(17.8, 16.8), (0, 17), (-20, 15), (-40, 10), (-60, 0)], SAND, 12, 0.6, 3.0)], "text": [("pill", "ACROSS THE ATLANTIC", 2.6, SAND)]})
L("Most of it falls into the ocean on the way. But what's left is still enough to matter.",
  {"cam": (-30, 12, 1.0), "lines": [([(17.8, 16.8), (0, 17), (-20, 15), (-40, 10), (-60, 0)], SAND, 12, 0.0, 0.01)]})
L("Some summers, huge dust clouds reach the Caribbean and the southern United States, turning skies hazy. That hot, dry, dusty air can even help weaken hurricanes as they form.",
  {"cam": (-55, 20, 1.2), "lines": [([(17.8, 16.8), (0, 18), (-30, 18), (-60, 18), (-80, 25)], SAND, 10, 0.6, 3.0)], "text": [("pill", "HAZY CARIBBEAN SKIES", 2.6, SAND), ("pill", "WEAKER HURRICANES", 7.6, B)]})
L("Using satellite measurements, NASA scientists estimated that about twenty-eight million tons of Saharan dust fall on the Amazon every year.",
  {"cam": (-45, 0, 1.3), "hl": {"BRA": (G_, 230)}, "lines": [([(17.8, 16.8), (0, 17), (-20, 15), (-40, 10), (-60, 0)], SAND, 12, 0.0, 0.01)], "text": [("big", "~28M tons", 1.6, SAND), ("sub", "of dust on the Amazon each year", 2.0, None)]})
L("That dust carries phosphorus, a nutrient the rainforest's soils badly need. In a way, the desert helps feed the rainforest.",
  {"cam": (-60, -5, 1.6), "hl": {"BRA": (G_, 255), "PER": (G_, 200), "COL": (G_, 200)}, "text": [("pill", "PHOSPHORUS", 1.6, Y), ("pill", "DESERT FEEDS FOREST", 4.6, G_)]})

# ---------------------------------------------------------------- 6. people
L("And people still live in the Sahara today: in oasis towns, along the Nile, and as nomads like the Tuareg.",
  {"cam": (10, 22, 1.6), "poly": (SAHARA, SAND, None, False), "dots": [(25.52, 29.2, G_, 1.4), (5.77, 26.72, G_, 1.8)], "rivers": ["Nile"], "river_glow": 0.8, "text": [("pill", "OASES", 1.4, G_), ("pill", "THE TUAREG", 4.0, O)]})
L("The Nile is the great exception: a green ribbon running right through the desert. It's why ancient Egypt could rise here, and why almost all Egyptians still live along it.",
  {"cam": (31, 26, 3.0), "hl": {"EGY": (Y, 200)}, "rivers": ["Nile"], "river_glow": 1.0, "text": [("pill", "A RIVER THROUGH A DESERT", 1.6, B)]})
L("For centuries, camel caravans crossed it, trading gold, salt and books. Cities like Timbuktu, on its southern edge, grew rich from that trade.",
  {"cam": (-3, 20, 2.6), "poly": (SAHARA, SAND, None, False), "dots": [(*TIMBUKTU, Y, 2.4)], "labels": [(-3.0, 15.5, "Timbuktu", 2.6)], "lines": [([(-3.0, 16.77), (-4.0, 22.0), (-6.0, 27.0), (-7.6, 31.6)], Y, 6, 0.6, 2.6)]})
L("In 1324, Mansa Musa, the ruler of the Mali Empire, crossed the Sahara on a pilgrimage to Mecca, carrying so much gold that his journey became legendary.",
  {"cam": (10, 22, 1.4), "hl": {"MLI": (Y, 230)}, "lines": [([(-3.0, 16.77), (5, 22), (20, 27), (31.2, 30.0), (39.8, 21.4)], Y, 7, 0.8, 3.6)], "text": [("big", "1324", 0.6, None), ("sub", "Mansa Musa", 1.0, Y)]})
L("Camels made that possible. They became common in the Sahara around two thousand years ago, and can go for days without drinking.",
  {"cam": (-3, 20, 2.6), "poly": (SAHARA, SAND, None, False), "text": [("pill", "DAYS WITHOUT WATER", 2.4, SAND)]})
L("Today, African countries are planting a Great Green Wall, a band of trees and restored land along the Sahara's southern edge, to hold back the desert and help farmers.",
  {"cam": (5, 14, 1.6), "lines": [([(-16, 15), (-5, 14.5), (5, 14), (15, 14), (25, 13.5), (38, 14)], G_, 12, 0.6, 3.0)], "text": [("pill", "THE GREAT GREEN WALL", 1.6, G_)]})

L("Just south of the desert lies the Sahel, a long band of dry grassland between the Sahara and the tropics, home to tens of millions of people.",
  {"cam": (5, 14, 1.6), "hl": {k: (O, 200) for k in ["SEN", "MRT", "MLI", "BFA", "NER", "TCD", "SDN"]}, "text": [("pill", "THE SAHEL", 1.8, O)]})
L("And the desert's edge isn't fixed. Satellites show its southern border moving north and south from year to year, following the rains.",
  {"cam": (5, 15, 1.6), "lines": [([(-16, 16), (0, 16.5), (15, 16), (35, 15)], SAND, 8, 0.6, 2.0), ([(-16, 14), (0, 14.5), (15, 14), (35, 13)], O, 6, 2.6, 2.0)], "text": [("pill", "A MOVING EDGE", 2.0, O)]})
# ---------------------------------------------------------------- outro
L("So the Sahara is a desert because of where it sits: under sinking, dry air, far from the sea, behind mountains and beside a cold ocean.",
  {"cam": (12, 22, 1.5), "poly": (SAHARA, SAND, None, False)})
L("But it hasn't always been one. And one day, thousands of years from now, it may be green again.",
  {"cam": (12, 22, 1.5), "hl": {k: (G_, 200) for k in ["MAR", "ESH", "MRT", "DZA", "MLI", "NER", "TUN", "LBY", "TCD", "EGY", "SDN"]}, "text": [("title", "GREEN AGAIN?", 2.6, G_)]})
L("So the next time you see a photo of endless dunes, remember: you're looking at one moment in a very long story.",
  {"cam": (12, 24, 2.0), "poly": (SAHARA, SAND, None, False), "text": [("title", "ONE MOMENT IN A LONG STORY", 2.4, Y)]})
L("Would you rather have seen the green Sahara, or the desert today? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(20, 15, 0.95), (20, 15, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("Start with where it is", "And the Sahara has a few", "Now, the green Sahara", "So what turned it green", "Even as a desert", "And people still live", "So the Sahara is a desert")
LINES = [{"voice": "nar", "text": t, "pause": (2.4 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.8))}
         for i, (t, _s, p) in enumerate(S)]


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

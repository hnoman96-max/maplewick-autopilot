"""WHY SOME COUNTRIES HAVE SUCH WEIRD SHAPES. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1.
Narrated entirely with the free Kokoro voice (af_heart): FORCE_KOKORO=1 ATLAS_LANDSCAPE=1. Never mix voices.

Facts (checked 2026-12-21): Chile ~4,300 km long, average width ~177 km; Boundary Treaty of 1881 with Argentina set
the line along the highest peaks dividing the waters; War of the Pacific 1879-1884 gave Chile Antofagasta (Bolivia)
and Tarapaca (Peru), leaving Bolivia landlocked (it still claims sea access). The Gambia: <50 km wide, smallest
country on mainland Africa, border agreed by Britain and France in 1889 along the river; the 'cannon-shot' origin is
an unproven popular story. Caprivi Strip: Heligoland-Zanzibar Treaty 1890 (Britain ceded Heligoland to Germany;
Germany dropped Zanzibar claims and got the strip for Zambezi access); Victoria Falls downstream blocks navigation;
named for chancellor Leo von Caprivi; renamed Zambezi Region in 2013. Wakhan Corridor: ~350 km long, 13-65 km wide,
borders China; set in the 1890s (Durand Line 1893, Pamir agreement 1895) as a buffer between British India and the
Russian Empire (the Great Game). Vietnam ~1,650 km N-S, ~50 km wide in Quang Binh; Annamite Range to the west;
southward expansion (Nam tien) to the Mekong Delta. Croatia: Habsburg-Ottoman frontier; Neum-Klek ceded by the
Republic of Ragusa to the Ottomans in 1699 (Karlowitz) as a buffer against Venice; Bosnia's coast ~20-24 km;
Peljesac Bridge opened July 2022. Croatia: 1,000+ islands and islets.
Senegambia Bridge opened January 2019. Kazungula: Namibia, Botswana, Zambia and Zimbabwe nearly meet on the Zambezi.
Chile: Atacama in the north, Patagonian ice fields and fjords in the south. Oklahoma panhandle: Missouri Compromise line 36 30 N (1820); Texas (state 1845)
ceded the land north of it in the Compromise of 1850; 'No Man's Land' until Oklahoma Territory in 1890. Berlin
Conference 1884-85. DR Congo coastline ~37-40 km at the Congo mouth; Cabinda is an Angolan exclave north of it.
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


SLUG = "atlas-L006-weird-country-shapes"
TITLE = "Why Some Countries Have Such Weird Shapes"
SEED = 306
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
CHL = {"CHL": (R, 255)}
CAPRIVI = (23.3, -17.8)
VICFALLS = (25.86, -17.92)
WAKHAN = (72.6, 36.9)
NEUM, DUBROVNIK, PELJESAC = (17.62, 42.92), (18.09, 42.65), (17.58, 42.95)
PANHANDLE = [(-103.0, 37.0), (-100.0, 37.0), (-100.0, 36.5), (-103.0, 36.5), (-103.0, 37.0)]
CONGO_MOUTH = (12.35, -6.0)

S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


def flat(cam, **kw):
    d = {"cam": cam}
    d.update(kw)
    return d


# ---------------------------------------------------------------- intro
L("Look at a world map long enough, and some countries start to look very strange.",
  {"flat": flat((10, 20, 260)), "hl": {"CHL": (R, 255), "GMB": (O, 255), "VNM": (Y, 255), "HRV": (B, 255), "NAM": (G_, 255)}})
L("A country that's a ribbon thousands of kilometers long. A country that's just a river. A long thin arm reaching out into nowhere.",
  {"cam": [(-70, -30, 1.3), (25, -15, 1.4)], "move": 5.0, "hl": {"CHL": (R, 255), "GMB": (O, 255), "NAM": (G_, 255)}, "dots": [(*CAPRIVI, Y, 4.0)]})
L("These shapes aren't random. Every strange border has a story: a mountain range, a river, a war, or a deal made by people who had never seen the land.",
  {"cam": (20, 10, 1.0), "text": [("pill", "MOUNTAINS", 1.4, B), ("pill", "RIVERS", 2.4, G_), ("pill", "WARS", 3.4, R), ("pill", "DEALS", 4.4, Y)]})
L("Today, we'll look at seven of the weirdest country shapes in the world, and find out why they look the way they do.",
  {"cam": (20, 10, 0.95), "text": [("title", "WEIRD SHAPES", 0.4, Y)]})

# ---------------------------------------------------------------- 1. Chile
L("Let's start with the most famous one. Chile.",
  {"cam": [(20, 10, 0.95), (-70, -35, 1.4)], "move": 3.0, "hl": CHL, "labels": [(-66.0, -30.0, "Chile", 1.6)]})
L("Chile is about four thousand three hundred kilometers long, but on average, it's less than two hundred kilometers wide.",
  {"cam": (-70, -38, 1.5), "hl": CHL, "text": [("big", "~4,300 km", 0.8, R), ("sub", "long", 1.1, None), ("big", "< 200 km", 4.4, Y), ("sub", "wide, on average", 4.7, None)]})
L("If you laid it over Europe, it would stretch from the top of Norway almost to the coast of Libya.",
  {"flat": flat((10, 50, 340), ghosts=[{"iso": "CHL", "dlat": 88.6, "dlon": 95, "color": R, "at": 0.6, "dur": 3.0}]), "hl": {}})
L("The reason is mostly one thing: the Andes. Some of the highest mountains in the Americas run along Chile's entire eastern edge.",
  {"cam": (-68, -30, 2.0), "hl": dict(CHL, ARG=(B, 200)), "text": [("pill", "THE ANDES", 0.8, B)]})
L("Being so long also gives Chile almost every climate. In the north is the Atacama, one of the driest deserts on Earth. In the far south, there are glaciers and fjords.",
  {"cam": [(-70, -22, 2.6), (-73, -50, 2.6)], "move": 6.0, "hl": CHL, "text": [("pill", "ATACAMA DESERT", 0.8, O), ("pill", "GLACIERS + FJORDS", 5.6, B)]})
L("In 1881, Chile and Argentina signed a treaty that drew the border along the highest peaks that divide the waters. Rain falling on one side flows to the Pacific, and that side became Chile.",
  {"cam": (-68, -40, 2.0), "hl": dict(CHL, ARG=(B, 200)), "text": [("big", "1881", 0.6, None), ("sub", "Chile-Argentina treaty", 1.0, Y), ("pill", "WATER FLOWS WEST = CHILE", 6.0, R)]})
L("The north of the country came later. In a war from 1879 to 1884, Chile took a stretch of desert coast from Peru and Bolivia.",
  {"cam": (-69, -22, 3.0), "hl": dict(CHL, BOL=(Y, 230), PER=(G_, 200)), "text": [("big", "1879\u20131884", 0.6, None), ("sub", "the War of the Pacific", 1.0, O)]})
L("That desert was rich in minerals. And it left Bolivia without a coastline, which Bolivia still wants back today.",
  {"cam": (-66, -20, 2.4), "hl": dict(CHL, BOL=(Y, 255)), "text": [("pill", "BOLIVIA: NO COAST", 2.4, Y)]})

# ---------------------------------------------------------------- 2. The Gambia
L("Our second shape is in West Africa. This is The Gambia.",
  {"cam": [(-68, -22, 1.4), (-15.5, 13.5, 1.6)], "move": 3.4, "hl": {"GMB": (O, 255), "SEN": (B, 200)}, "labels": [(-15.3, 14.6, "The Gambia", 2.4)]})
L("It's a thin strip of land, almost completely surrounded by Senegal, and it follows one river, the Gambia River, from the Atlantic deep into the continent.",
  {"cam": [(-15.3, 13.5, 6.0), (-15.3, 13.5, 9.6)], "move": 8.0, "hl": {"GMB": (O, 255), "SEN": (B, 200)}, "text": [("pill", "ONE RIVER, ONE COUNTRY", 2.4, O)]})
L("At its widest, it's less than fifty kilometers across. It's the smallest country on mainland Africa.",
  {"cam": (-15.3, 13.5, 7.0), "hl": {"GMB": (O, 255), "SEN": (B, 200)}, "text": [("big", "< 50 km", 0.8, Y), ("sub", "at its widest", 1.1, None)]})
L("In the nineteenth century, Britain controlled trade along the river, while France held the land all around it. In 1889, the two empires agreed a border that hugged the river on both banks.",
  {"cam": (-15.3, 13.5, 6.0), "hl": {"GMB": (R, 255), "SEN": (B, 220)}, "text": [("big", "1889", 0.6, None), ("pill", "BRITAIN: THE RIVER", 3.0, R), ("pill", "FRANCE: THE REST", 4.6, B)]})
L("There's a popular story that the border was set by how far a British gunboat's cannon could fire from the river. It's a great story, but there's no real evidence for it.",
  {"cam": (-15.3, 13.5, 6.5), "hl": {"GMB": (O, 255), "SEN": (B, 200)}, "text": [("pill", "THE CANNON STORY?", 0.8, O), ("pill", "NO EVIDENCE", 6.0, B)]})

L("Today, The Gambia and Senegal work closely together. In 2019, they opened the Senegambia Bridge across the Gambia River, replacing a slow ferry crossing.",
  {"cam": [(-15.5, 13.4, 8.0), (-15.6, 13.4, 16.0)], "move": 8.5, "hl": {"GMB": (O, 255), "SEN": (B, 200)}, "dots": [(-15.62, 13.43, Y, 1.0)], "text": [("big", "2019", 1.6, None), ("sub", "the Senegambia Bridge", 2.0, Y)]})
# ---------------------------------------------------------------- 3. Caprivi
L("Our third shape is an arm. Look at the top of Namibia, in southern Africa. There's a long, thin strip reaching east.",
  {"cam": [(-15, 13, 1.4), (20, -20, 2.0)], "move": 3.4, "hl": {"NAM": (G_, 255)}, "dots": [(*CAPRIVI, Y, 4.0)]})
L("It's called the Caprivi Strip. And it exists because of a trade between empires that included an island in the North Sea.",
  {"cam": (22, -18, 3.4), "hl": {"NAM": (G_, 255)}, "labels": [(23.3, -16.4, "Caprivi Strip", 0.6)]})
L("In 1890, Germany and Britain signed a deal. Britain handed Heligoland, a small island off Germany's coast, to Germany. Germany gave up its claims to Zanzibar, and it also got this strip of land.",
  {"cam": (20, 10, 1.0), "hl": {"NAM": (G_, 255), "TZA": (B, 220), "DEU": (O, 255)}, "dots": [(7.89, 54.18, O, 2.0), (39.2, -6.16, B, 5.0)],
   "labels": [(7.89, 56.0, "Heligoland", 2.2), (39.2, -4.0, "Zanzibar", 5.2)], "text": [("big", "1890", 0.6, None)]})
L("Germany wanted to reach the Zambezi River, hoping to sail it all the way to the Indian Ocean.",
  {"cam": (28, -17, 2.4), "hl": {"NAM": (G_, 255)}, "rivers": ["Zambezi"], "river_glow": 0.8, "lines": [([(23.5, -17.6), (25.86, -17.92), (30.0, -16.0), (35.5, -18.5)], B, 7, 0.8, 3.0)]})
L("There was just one problem. Downstream, the Zambezi plunges over Victoria Falls, one of the largest waterfalls on Earth. No ship was ever going to sail through that.",
  {"cam": (25.9, -17.9, 6.0), "hl": {"NAM": (G_, 255)}, "dots": [(*VICFALLS, R, 0.6)], "labels": [(25.86, -16.9, "Victoria Falls", 2.0)], "text": [("pill", "DEAD END", 5.8, R)]})
L("The strip was named after the German chancellor at the time, Leo von Caprivi. Since 2013, Namibia has officially called it the Zambezi Region.",
  {"cam": (22, -18, 3.4), "hl": {"NAM": (G_, 255)}, "text": [("pill", "TODAY: ZAMBEZI REGION", 2.8, G_)]})

L("Today, its eastern tip is a crossroads. Namibia, Botswana, Zambia and Zimbabwe all come within a few hundred meters of each other there.",
  {"cam": (25.3, -17.8, 7.0), "hl": {"NAM": (G_, 255), "BWA": (B, 230), "ZMB": (O, 230), "ZWE": (R, 230)}, "dots": [(25.26, -17.79, Y, 1.0)], "text": [("pill", "FOUR COUNTRIES", 2.4, Y)]})
# ---------------------------------------------------------------- 4. Wakhan
L("Our fourth shape is another arm, high in the mountains of Central Asia. This is the Wakhan Corridor, in Afghanistan.",
  {"cam": [(22, -18, 1.4), (71.5, 36.5, 7.0)], "move": 3.4, "hl": {"AFG": (O, 255)}, "labels": [(72.8, 37.6, "Wakhan Corridor", 2.6)]})
L("It's around three hundred and fifty kilometers long, and in places only about fifteen kilometers wide. At its far end, it touches China.",
  {"cam": (72.8, 37.0, 16.0), "hl": {"AFG": (O, 255), "CHN": (R, 200), "TJK": (B, 200), "PAK": (G_, 200)}, "text": [("big", "~350 km", 0.8, O), ("sub", "long", 1.1, None)]})
L("In the late eighteen hundreds, the British Empire in India and the Russian Empire were competing for control of Central Asia. It was called the Great Game.",
  {"cam": (70, 38, 1.8), "hl": {"RUS": (R, 200), "IND": (B, 220), "PAK": (B, 220)}, "text": [("pill", "THE GREAT GAME", 0.8, Y)]})
L("Neither empire wanted its borders to touch the other's. So in the 1890s, they agreed to leave this narrow strip to Afghanistan, as a buffer between them.",
  {"cam": (72.5, 37.0, 12.0), "hl": {"AFG": (O, 255), "TJK": (R, 200), "PAK": (B, 200)}, "text": [("pill", "A BUFFER ZONE", 2.0, O)]})
L("It's still one of the most remote parts of Afghanistan, home to farming and herding communities living thousands of meters above sea level.",
  {"cam": (72.8, 37.0, 18.0), "hl": {"AFG": (O, 255)}, "snow": True})

# ---------------------------------------------------------------- 5. Vietnam
L("Some shapes come from nature and history working together. Look at Vietnam.",
  {"cam": [(72, 37, 1.4), (106, 16, 2.2)], "move": 3.4, "hl": {"VNM": (Y, 255)}})
L("It runs more than fifteen hundred kilometers from north to south, but in the middle, it narrows to only about fifty kilometers across.",
  {"cam": (106.3, 17.0, 7.0), "hl": {"VNM": (Y, 255), "LAO": (B, 200)}, "lines": [([(106.15, 17.45), (106.62, 17.47)], R, 7, 3.6, 1.0)], "text": [("big", "~50 km", 4.4, R), ("sub", "at the narrowest", 4.7, None)]})
L("To the west are the Annamite Mountains. To the east is the sea. In between is a narrow strip of coastal plain, where people could farm.",
  {"cam": (106, 16, 3.0), "hl": {"VNM": (Y, 255), "LAO": (B, 200)}, "text": [("pill", "MOUNTAINS", 0.8, B), ("pill", "SEA", 2.4, B)]})
L("Over many centuries, Vietnamese kingdoms expanded south along that coast, one plain after another, until they reached the Mekong Delta. The country's shape follows that path.",
  {"cam": [(106, 20, 2.2), (106, 10, 2.2)], "move": 6.0, "hl": {"VNM": (Y, 255)}, "text": [("pill", "MARCHING SOUTH", 1.0, Y)]})

# ---------------------------------------------------------------- 6. Croatia and Neum
L("Our sixth shape is a crescent, wrapped around another country. This is Croatia.",
  {"cam": [(106, 15, 1.4), (16.5, 44.3, 9.0)], "move": 3.4, "hl": {"HRV": (B, 255), "BIH": (O, 230)}, "labels": [(15.3, 45.9, "Croatia", 2.4), (18.2, 43.7, "Bosnia", 3.0)]})
L("Its curve follows centuries of history: for a long time, this was the frontier between the Habsburg and Ottoman empires.",
  {"cam": (16.5, 44.3, 9.0), "hl": {"HRV": (B, 255), "BIH": (O, 230)}, "text": [("pill", "HABSBURG", 1.0, B), ("pill", "OTTOMAN", 3.0, O)]})
L("Croatia's long, jagged coast also holds more than a thousand islands and islets, which makes the shape even more complicated.",
  {"cam": (16.2, 43.8, 11.0), "hl": {"HRV": (B, 255), "BIH": (O, 230)}, "text": [("big", "1,000+", 1.4, B), ("sub", "islands and islets", 1.7, None)]})
L("But look closely at the coast. Croatia is cut in two by a tiny strip of Bosnia and Herzegovina, around the town of Neum. It's only about twenty kilometers of coastline.",
  {"cam": (17.7, 42.95, 55.0), "hl": {"HRV": (B, 255), "BIH": (O, 255)}, "dots": [(*NEUM, Y, 3.0)], "labels": [(17.62, 43.0, "Neum", 3.2)], "text": [("big", "~20 km", 6.0, O), ("sub", "Bosnia's coast", 6.3, None)]})
L("That strip goes back to 1699. The Republic of Ragusa, today's Dubrovnik, handed it to the Ottoman Empire, so its rival Venice could not reach its border.",
  {"cam": (17.85, 42.8, 40.0), "hl": {"HRV": (B, 255), "BIH": (O, 255)}, "dots": [(*DUBROVNIK, Y, 1.4), (*NEUM, O, 0.0)], "labels": [(18.09, 42.5, "Dubrovnik", 1.6)],
   "text": [("big", "1699", 0.6, None), ("pill", "A BUFFER AGAINST VENICE", 4.0, Y)]})
L("For decades, driving to Dubrovnik meant crossing a border twice. In 2022, Croatia opened a bridge to the Pelješac peninsula that skips the Bosnian strip entirely.",
  {"cam": (17.55, 42.95, 70.0), "hl": {"HRV": (B, 255), "BIH": (O, 255)}, "lines": [([(17.47, 42.99), (17.58, 42.95)], Y, 8, 3.6, 1.6)], "text": [("big", "2022", 3.6, None), ("sub", "the Pelješac Bridge", 4.0, Y)]})

# ---------------------------------------------------------------- 7. panhandles and lines
L("Our last shapes come from the simplest tool of all: a ruler.",
  {"cam": [(17, 43, 1.4), (-98, 38, 1.6)], "move": 3.4, "hl": {"USA": (B, 220)}, "text": [("title", "THE RULER", 2.0, Y)]})
L("In the United States, look at Oklahoma's panhandle, a straight-edged strip sticking out to the west. It exists because of a line drawn in 1820, at 36 degrees 30 minutes north.",
  {"cam": (-100, 36.5, 5.0), "hl": {"USA": (B, 220)}, "poly": (PANHANDLE, O, None, False), "lines": [([(-125, 36.5), (-89, 36.5)], R, 5, 3.0, 2.0)], "text": [("big", "1820", 4.0, None), ("sub", "36\u00b030\u2032 north", 4.4, R)]})
L("Under a deal called the Missouri Compromise, slavery was banned north of that line. Texas had joined the Union as a slave state, and in 1850 it gave up its land north of that line.",
  {"cam": (-100, 34, 3.6), "hl": {"USA": (B, 220)}, "poly": (PANHANDLE, O, None, False), "lines": [([(-125, 36.5), (-89, 36.5)], R, 5, 0.0, 0.01)], "text": [("big", "1850", 5.0, None)]})
L("That leftover strip belonged to no state or territory for decades. People called it No Man's Land, until it became part of Oklahoma Territory in 1890.",
  {"cam": (-101.5, 36.7, 7.0), "hl": {"USA": (B, 220)}, "poly": (PANHANDLE, O, None, False), "text": [("pill", "NO MAN'S LAND", 1.0, O), ("big", "1890", 6.0, None)]})
L("Rulers shaped Africa too. At the Berlin Conference in 1884 and 1885, European powers agreed the rules for claiming African land. In the years that followed, many borders were drawn as straight lines across places the negotiators had never seen.",
  {"cam": (15, 5, 1.4), "hl": {"EGY": (O, 220), "LBY": (Y, 220), "SDN": (B, 200), "DZA": (G_, 200), "MLI": (R, 200), "NER": (B, 220)}, "text": [("big", "1884", 0.6, None), ("sub", "the Berlin Conference", 1.0, Y)]})
L("Deals from that era are why the Democratic Republic of the Congo, one of the biggest countries in Africa, ended up with only about forty kilometers of coast, squeezed along the mouth of the Congo River.",
  {"cam": (13, -6, 6.0), "hl": {"COD": (G_, 255), "AGO": (O, 220)}, "dots": [(*CONGO_MOUTH, Y, 1.4)], "text": [("big", "~40 km", 3.0, Y), ("sub", "of coastline", 3.3, None)]})
L("And that thin corridor cuts Angola in two. North of it sits Cabinda, a piece of Angola that has no land border with the rest of the country.",
  {"cam": (13, -6, 5.0), "hl": {"COD": (G_, 255), "AGO": (O, 255)}, "labels": [(12.4, -4.6, "Cabinda", 1.4)]})

# ---------------------------------------------------------------- outro
L("So that's why some countries look so strange. Chile follows a mountain range. The Gambia follows a river. Caprivi and Wakhan were bargains between empires.",
  {"cam": [(13, -6, 1.4), (20, 10, 0.95)], "move": 5.0, "hl": {"CHL": (R, 255), "GMB": (O, 255), "NAM": (G_, 255), "AFG": (O, 255)}})
L("Vietnam grew along a coast. Neum was a buffer against Venice. And the Oklahoma panhandle was left over by a line about slavery.",
  {"cam": (20, 20, 0.95), "hl": {"VNM": (Y, 255), "HRV": (B, 255), "BIH": (O, 255), "USA": (B, 200)}})
L("A border looks permanent on a map. But every line was drawn by someone, for a reason.",
  {"cam": (20, 15, 0.95), "text": [("title", "EVERY LINE, A REASON", 0.6, Y)]})
L("Which country's shape do you think is the strangest? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(20, 20, 0.95), (20, 20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("Let's start with the most famous", "Our second shape", "Our third shape", "Our fourth shape", "Some shapes come from", "Our sixth shape", "Our last shapes", "So that's why some")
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

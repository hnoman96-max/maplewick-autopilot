"""THE MOST REMOTE PLACES ON EARTH. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1.

Facts (checked 2026-12-21): Point Nemo 48°52.6'S 123°23.6'W, ~2,688 km from Ducie Island (Pitcairn Is.), Motu Nui
(Easter Island) and Maher Island (Antarctica); first computed 1992 by Hrvoje Lukatela; ISS orbits ~400 km up; the
South Pacific Ocean Uninhabited Area is used as a spacecraft cemetery (Mir deorbited there March 2001; 260+ objects
by 2016; NASA plans to deorbit the ISS around 2030). Bouvet Island: Norwegian dependency (claimed 1927, nature reserve, automated weather station), uninhabited, ~93% glacier,
~1,700 km from Queen Maud Land; discovered 1739 by Bouvet with a wrong position, not sighted again until 1808.
Tristan da Cunha: ~2,437 km from Saint Helena, ~2,787 km from Cape Town; population under 300, settlement Edinburgh
of the Seven Seas below Queen Mary's Peak (2,062 m); no airstrip, reached by ship from Cape Town (~6-7 days); 1961 eruption, evacuation to UK, most
returned 1963. Rapa Nui ~3,500 km off Chile, ~2,075 km from Pitcairn; 887 catalogued moai. Mataveri runway extended with NASA funding (1987) as a Shuttle contingency landing site. Pitcairn settled 1790 by
Bounty mutineers and Tahitians; population under 50. Eurasian pole of inaccessibility 46°17'N 86°40'E, ~2,500 km
from coast; Urumqi (pop. 4M+) ~280 km away, cited by Guinness as the city farthest from the sea. Perth to Adelaide
~2,130 km, to Jakarta ~3,010 km, to Sydney ~3,290 km (great circle). Southern pole of inaccessibility: Soviet station
1958 with a Lenin bust, still visible above the snow on visits in 2007 and later. London-Moscow ~2,500 km.
Kerguelen (France, TAAF): Cook named them 'Islands of Desolation' (1776); >3,000 km from Madagascar; no permanent
residents, Port-aux-Francais base with ~45-100 staff; Marion Dufresne supply ship ~4 visits/year. Ittoqqortoormiit
(~350 people): sea ice about nine months a year, short summer shipping window. Supai, Arizona (Havasupai): no road,
reached on foot, horse or helicopter; USPS delivers mail by mule. Amundsen-Scott station: winter crew of a few dozen,
six months of darkness, no regular flights from about February to October.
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


SLUG = "atlas-L005-most-remote-places"
TITLE = "The Most Remote Places on Earth"
SEED = 305
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
NEMO = (-123.39, -48.88)
NEAR = [(-124.79, -24.67), (-109.45, -27.20), (-126.0, -72.9)]  # Ducie, Motu Nui, Maher Island
TRISTAN, HELENA, CAPE = (-12.28, -37.11), (-5.70, -15.95), (18.42, -33.92)
BOUVET, QML = (3.36, -54.42), (3.0, -70.0)
RAPA, PITC, VALPO = (-109.35, -27.11), (-130.10, -25.07), (-71.62, -33.05)
EPIA, URUMQI = (86.67, 46.28), (87.62, 43.83)
PERTH, ADEL = (115.86, -31.95), (138.60, -34.93)
SPIA = (54.97, -82.10)
KERG, MADA = (69.35, -49.35), (49.3, -25.0)
ITTOQ, SUPAI, SPOLE = (-21.97, 70.49), (-112.69, 36.24), (0.0, -90.0)

S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


def seg(a, b, col=Y, at=0.6, dur=2.0, w=6):
    return (gc(a, b), col, w, at, dur)


# ---------------------------------------------------------------- intro
L("Somewhere in the South Pacific, there's a spot where the closest human beings are often not on Earth at all.",
  {"cam": [(-100, -20, 0.9), (-123, -45, 1.5)], "move": 4.0, "dots": [(*NEMO, O, 3.0)]})
L("They're astronauts, passing overhead on the International Space Station.",
  {"cam": (-123, -46, 1.6), "dots": [(*NEMO, O, 0.0)], "text": [("big", "~400 km", 1.0, B), ("sub", "straight up", 1.3, None)]})
L("Today we're going to the most remote places on Earth: the loneliest point in the ocean, the most isolated island, the people who live farther from anyone than almost anyone else, and the city that sits farthest from any sea.",
  {"cam": [(-123, -46, 1.6), (40, -10, 0.9)], "move": 5.0, "dots": [(*NEMO, O, 0.0), (*TRISTAN, Y, 1.0), (*BOUVET, W, 1.6), (*RAPA, Y, 2.2), (*URUMQI, R, 2.8)],
   "text": [("title", "MOST REMOTE PLACES", 0.4, Y)]})

L("But what makes a place remote? It can be distance from the nearest land, from the nearest neighbor, or from the sea. We'll look at all three, and at places that are cut off by the seasons.",
  {"cam": (40, -10, 0.9), "dots": [(*NEMO, O, 0.0), (*TRISTAN, Y, 0.0), (*BOUVET, W, 0.0), (*RAPA, Y, 0.0), (*URUMQI, R, 0.0)], "text": [("pill", "LAND", 2.6, B), ("pill", "NEIGHBORS", 3.6, Y), ("pill", "THE SEA", 4.6, G_)]})
# ---------------------------------------------------------------- 1. Point Nemo
L("Let's start with that spot in the Pacific. It's called Point Nemo, and it's the place in the ocean that's farthest from any land.",
  {"cam": (-123, -45, 1.5), "dots": [(*NEMO, O, 0.0)], "labels": [(-123.39, -44.0, "Point Nemo", 1.4)], "text": [("pill", "POLE OF INACCESSIBILITY", 3.6, O)]})
L("The nearest land is about two thousand six hundred and eighty-eight kilometers away, in three directions.",
  {"cam": (-120, -45, 1.4), "dots": [(*NEMO, O, 0.0)] + [(a, b, Y, 0.8 + 0.4 * k) for k, (a, b) in enumerate(NEAR)], "circle": (*NEMO, 2688, Y),
   "text": [("big", "2,688 km", 1.2, Y), ("sub", "to the nearest land", 1.5, None)]})
L("To the north, Ducie Island, part of the Pitcairn Islands. To the northeast, a tiny islet off Easter Island. And to the south, Maher Island, off the coast of Antarctica.",
  {"cam": (-120, -45, 1.4), "dots": [(*NEMO, O, 0.0)] + [(a, b, Y, 0.0) for a, b in NEAR], "circle": (*NEMO, 2688, Y),
   "lines": [seg(NEMO, NEAR[0], Y, 0.4, 1.4), seg(NEMO, NEAR[1], Y, 3.0, 1.4), seg(NEMO, NEAR[2], Y, 6.0, 1.4)],
   "labels": [(-124.79, -21.5, "Ducie Island", 0.8), (-109.45, -24.0, "Easter Island", 3.4), (-126.0, -69.5, "Maher Island", 6.4)]})
L("Nobody had even pinned it down until 1992, when a survey engineer called Hrvoje Lukatela used a computer to calculate it. He named it after Captain Nemo, the submarine captain in Jules Verne's novel.",
  {"cam": (-123, -48, 2.2), "dots": [(*NEMO, O, 0.0)], "text": [("big", "1992", 0.6, None), ("sub", "first calculated", 1.0, Y), ("pill", "NEMO = 'NO ONE' IN LATIN", 6.0, B)]})
L("Because it's so empty, space agencies use the waters around it as a spacecraft cemetery. Old satellites and cargo ships are steered down here, so whatever survives re-entry falls far from anyone.",
  {"cam": (-123, -48, 1.9), "dots": [(*NEMO, O, 0.0)], "circle": (*NEMO, 1200, O), "text": [("pill", "SPACECRAFT CEMETERY", 0.6, O)]})
L("More than a hundred spacecraft have ended up here, including the Russian space station Mir in 2001. And the International Space Station is planned to follow it, around 2030.",
  {"cam": (-123, -48, 1.9), "dots": [(*NEMO, O, 0.0)], "circle": (*NEMO, 1200, O), "text": [("big", "2001", 0.6, None), ("sub", "Mir comes down", 1.0, O), ("big", "~2030", 5.8, None), ("sub", "the ISS is next", 6.2, B)]})

# ---------------------------------------------------------------- 2. Bouvet
L("Point Nemo is just water. But what's the most remote piece of land?",
  {"cam": [(-123, -48, 1.6), (0, -50, 1.4)], "move": 3.4, "text": [("title", "THE LONELIEST ISLAND", 1.8, Y)]})
L("Meet Bouvet Island, in the far South Atlantic. It belongs to Norway, it's almost entirely covered by a glacier, and nobody lives there.",
  {"cam": (3, -55, 3.0), "circle": (*BOUVET, 300, W), "dots": [(*BOUVET, W, 0.4)], "labels": [(3.36, -51.8, "Bouvet Island", 0.6)], "text": [("pill", "NORWAY", 3.2, R), ("pill", "NO RESIDENTS", 5.6, B)]})
L("Norway claimed it in 1927. Today, it's a nature reserve, home mostly to seals and seabirds, and its only building is an automated weather station.",
  {"cam": (3.4, -54.4, 5.0), "circle": (*BOUVET, 180, W), "dots": [(*BOUVET, W, 0.0)], "text": [("big", "1927", 0.6, None), ("sub", "claimed by Norway", 1.0, R), ("pill", "SEALS + SEABIRDS", 4.0, B)]})
L("The nearest land is the coast of Antarctica, more than fifteen hundred kilometers to the south. It's often called the most remote island on Earth.",
  {"cam": (3, -62, 2.2), "dots": [(*BOUVET, W, 0.0)], "lines": [seg(BOUVET, QML, W, 0.6, 2.0)], "hl": {"ATA": (W, 255)}, "text": [("big", "1,500+ km", 1.6, B), ("sub", "to the nearest land", 1.9, None)]})
L("Landing there is so hard that scientists usually arrive by helicopter, from a ship waiting offshore. When it was first spotted, in 1739, its position was recorded so badly that nobody managed to find it again for almost seventy years.",
  {"cam": [(1.5, -53.5, 3.0), (3.4, -54.4, 6.0)], "move": 9.0, "circle": (*BOUVET, 220, W), "dots": [(*BOUVET, W, 0.0)], "text": [("pill", "SHEER ICE CLIFFS", 1.2, B), ("big", "1739", 6.0, None)]})

L("Bouvet has a bigger, gloomier cousin in the southern Indian Ocean: the Kerguelen Islands. When Captain James Cook visited in 1776, he called them the Islands of Desolation.",
  {"cam": (69, -49, 3.0), "hl": {"ATF": (B, 255)}, "dots": [(*KERG, B, 0.4)], "labels": [(69.35, -46.8, "Kerguelen", 0.8)], "text": [("big", "1776", 3.4, None), ("sub", "'Islands of Desolation'", 3.8, B)]})
L("They belong to France, and they're more than three thousand kilometers from Madagascar, the nearest place where anyone lives permanently.",
  {"cam": (60, -38, 1.6), "hl": {"ATF": (B, 255), "FRA": (B, 200), "MDG": (G_, 230)}, "dots": [(*KERG, B, 0.0)], "lines": [seg(KERG, MADA, G_, 1.6, 2.0)], "text": [("pill", "3,000+ km", 2.6, G_)]})
L("No one is born there and no one stays for good. A small research base hosts a few dozen scientists and staff at a time, and a supply ship calls only a few times a year.",
  {"cam": (69.3, -49.3, 6.0), "hl": {"ATF": (B, 255)}, "dots": [(*KERG, Y, 0.0)], "text": [("pill", "A FEW DOZEN PEOPLE", 0.8, Y), ("pill", "A SHIP A FEW TIMES A YEAR", 4.6, B)]})

# ---------------------------------------------------------------- 3. Tristan da Cunha
L("Now, what about remote places where people actually live?",
  {"cam": [(3, -54, 2.0), (-12, -37, 1.4)], "move": 3.0, "text": [("title", "THE LONELIEST PEOPLE", 1.4, Y)]})
L("The most remote inhabited island group in the world is Tristan da Cunha, in the middle of the South Atlantic.",
  {"cam": (-12, -37, 2.0), "dots": [(*TRISTAN, Y, 0.4)], "labels": [(-12.28, -34.4, "Tristan da Cunha", 0.8)]})
L("Its nearest inhabited neighbor is the island of Saint Helena, roughly two thousand four hundred kilometers away. The nearest mainland city is Cape Town, about two thousand eight hundred kilometers away.",
  {"cam": (0, -30, 1.4), "dots": [(*TRISTAN, Y, 0.0), (*HELENA, B, 0.6), (*CAPE, G_, 4.0)], "lines": [seg(TRISTAN, HELENA, B, 0.6, 1.6), seg(TRISTAN, CAPE, G_, 4.0, 1.8)],
   "labels": [(-5.7, -13.3, "Saint Helena", 1.4), (18.42, -31.3, "Cape Town", 4.6)], "text": [("pill", "~2,400 km", 2.0, B), ("pill", "~2,800 km", 5.6, G_)]})
L("Fewer than three hundred people live there, in one small village called Edinburgh of the Seven Seas.",
  {"cam": (-12.3, -37.1, 6.0), "circle": (*TRISTAN, 150, Y), "dots": [(*TRISTAN, Y, 0.0)], "text": [("big", "< 300", 0.6, Y), ("sub", "residents", 0.9, None)]})
L("The village sits on a narrow strip of flat land, squeezed between the ocean and a volcano that rises more than two thousand meters above it.",
  {"cam": (-12.3, -37.1, 9.0), "circle": (*TRISTAN, 100, Y), "dots": [(*TRISTAN, Y, 0.0)], "text": [("big", "2,062 m", 1.8, O), ("sub", "Queen Mary's Peak", 2.1, None)]})
L("There's no airport. To get there, you take a fishing or supply ship from Cape Town, and the trip usually takes about a week.",
  {"cam": (3, -35, 1.8), "dots": [(*TRISTAN, Y, 0.0), (*CAPE, G_, 0.0)], "lines": [seg(CAPE, TRISTAN, Y, 0.8, 4.0)], "text": [("pill", "NO AIRPORT", 0.6, O), ("pill", "~1 WEEK BY SHIP", 3.2, B)]})
L("In 1961, the island's volcano erupted, and the entire population was evacuated to Britain. Two years later, most of them chose to go back.",
  {"cam": (-12.3, -37.1, 6.0), "circle": (*TRISTAN, 150, Y), "dots": [(*TRISTAN, R, 0.0)], "text": [("big", "1961", 0.6, None), ("sub", "the volcano erupts", 1.0, R), ("big", "1963", 5.0, None), ("sub", "most return home", 5.4, G_)]})

# ---------------------------------------------------------------- 4. Pacific islands
L("The Pacific has its own lonely islands. Easter Island, or Rapa Nui, sits about three thousand five hundred kilometers off the coast of Chile, the country it belongs to.",
  {"cam": (-95, -28, 1.5), "hl": {"CHL": (R, 230)}, "dots": [(*RAPA, Y, 0.4), (*VALPO, R, 2.0)], "lines": [seg(VALPO, RAPA, Y, 2.0, 2.4)],
   "labels": [(-109.35, -24.4, "Rapa Nui", 0.6)], "text": [("pill", "~3,500 km TO CHILE", 3.6, Y)]})
L("Its people carved nearly nine hundred giant stone statues called moai, and somehow moved many of them across the island.",
  {"cam": (-109.35, -27.1, 7.0), "circle": (*RAPA, 130, Y), "dots": [(*RAPA, Y, 0.0)], "text": [("big", "~900", 0.6, Y), ("sub", "moai statues", 0.9, None)]})
L("Its isolation once made it useful to space travel too. NASA paid to lengthen the island's runway, so it could serve as an emergency landing site for the Space Shuttle.",
  {"cam": (-109.35, -27.1, 7.0), "circle": (*RAPA, 130, Y), "dots": [(*RAPA, Y, 0.0)], "text": [("pill", "SHUTTLE BACKUP RUNWAY", 2.4, B)]})
L("Its nearest inhabited neighbor is Pitcairn Island, around two thousand kilometers to the west.",
  {"cam": (-120, -26, 2.0), "hl": {"PCN": (B, 255)}, "dots": [(*RAPA, Y, 0.0), (*PITC, B, 0.6)], "lines": [seg(RAPA, PITC, B, 0.8, 2.0)],
   "labels": [(-130.1, -22.4, "Pitcairn", 1.2)]})
L("Pitcairn was settled in 1790 by mutineers from the British ship Bounty, together with people from Tahiti. Today, fewer than fifty people live there, which makes it one of the least populated territories in the world.",
  {"cam": [(-127.0, -24.0, 3.2), (-130.1, -25.1, 7.0)], "move": 12.0, "hl": {"PCN": (B, 255)}, "circle": (*PITC, 150, B), "dots": [(*PITC, B, 0.0)], "text": [("big", "1790", 0.6, None), ("sub", "the Bounty mutineers", 1.0, O), ("big", "< 50", 7.4, B), ("sub", "residents", 7.7, None)]})

# ---------------------------------------------------------------- 5. far from the sea
L("Remote doesn't only mean surrounded by water. Some places are as far from the ocean as you can get.",
  {"cam": [(-130, -25, 1.4), (80, 40, 1.4)], "move": 4.0, "text": [("title", "FARTHEST FROM THE SEA", 2.0, Y)]})
L("In the middle of Asia, near the western edge of China, is the continental pole of inaccessibility. It's about two thousand five hundred kilometers from the nearest coastline.",
  {"cam": (86, 42, 1.6), "hl": {"CHN": (R, 220)}, "dots": [(*EPIA, O, 0.6)], "circle": (*EPIA, 2500, Y),
   "text": [("big", "~2,500 km", 2.6, Y), ("sub", "to the nearest coast", 2.9, None)]})
L("And less than three hundred kilometers from it is Ürümqi, a city of millions. It's often called the farthest major city from any sea.",
  {"cam": (87, 44, 4.0), "hl": {"CHN": (R, 220)}, "dots": [(*EPIA, O, 0.0), (*URUMQI, Y, 0.6)], "labels": [(87.62, 42.6, "\u00dcr\u00fcmqi", 1.0)]})
L("For millions of people there, the nearest beach is about as far away as Moscow is from London.",
  {"cam": (87, 44, 2.0), "hl": {"CHN": (R, 220)}, "dots": [(*URUMQI, Y, 0.0)], "text": [("pill", "NEAREST BEACH: 2,000+ km", 1.0, B)]})

# ---------------------------------------------------------------- 6. lonely cities
L("Then there's Perth, on the west coast of Australia. It's often called the most isolated big city on Earth.",
  {"cam": (125, -28, 1.6), "hl": {"AUS": (O, 220)}, "dots": [(*PERTH, Y, 0.6)], "labels": [(115.86, -29.6, "Perth", 0.8)]})
L("The nearest city with over a million people is Adelaide, more than two thousand kilometers away. In fact, Perth is closer to Jakarta, in Indonesia, than it is to Sydney.",
  {"cam": (125, -22, 1.3), "hl": {"AUS": (O, 220)}, "dots": [(*PERTH, Y, 0.0), (*ADEL, B, 0.6), (106.85, -6.2, G_, 4.4), (151.21, -33.87, R, 5.6)], "lines": [seg(PERTH, ADEL, B, 0.6, 1.8), seg(PERTH, (106.85, -6.2), G_, 4.4, 1.6), seg(PERTH, (151.21, -33.87), R, 5.6, 1.6)],
   "labels": [(136.0, -38.6, "Adelaide", 1.2), (106.85, -3.8, "Jakarta", 5.0), (151.21, -31.3, "Sydney", 6.2)], "text": [("pill", "2,000+ km", 2.4, B)]})

# ---------------------------------------------------------------- 6b. cut off
L("Some places aren't that far away on a map. They're remote because, for much of the year, you simply can't reach them.",
  {"cam": [(115, -32, 1.4), (-25, 65, 1.4)], "move": 4.0, "text": [("title", "CUT OFF", 2.0, Y)]})
L("On the east coast of Greenland is Ittoqqortoormiit, a town of a few hundred people. For about nine months of the year, the sea around it is frozen, and supply ships can only get in during a short summer window.",
  {"cam": (-22, 70.5, 3.6), "hl": {"GRL": (W, 255)}, "dots": [(*ITTOQ, Y, 0.4)], "labels": [(-21.97, 71.6, "Ittoqqortoormiit", 0.8)], "snow": True,
   "text": [("pill", "SEA ICE ~9 MONTHS", 4.0, B)]})
L("In the United States, at the bottom of a side canyon of the Grand Canyon, is the village of Supai. There are no roads to it. You walk, ride a horse, or take a helicopter, and the mail still arrives by mule.",
  {"cam": (-112.7, 36.2, 8.0), "hl": {"USA": (O, 220)}, "dots": [(*SUPAI, Y, 0.4)], "labels": [(-112.69, 37.0, "Supai", 0.8)], "text": [("pill", "NO ROADS", 2.4, O), ("pill", "MAIL BY MULE", 7.6, Y)]})
L("And at the Amundsen-Scott South Pole Station, a few dozen people stay through the winter. For months, the sun doesn't rise, and planes can't safely land. Once winter starts, they're on their own until spring.",
  {"cam": (0, -88, 2.4), "hl": {"ATA": (W, 255)}, "dots": [(0.0, -89.99, R, 0.6)], "labels": [(0.0, -86.0, "South Pole", 1.0)], "snow": True, "night": True,
   "text": [("pill", "NO SUN FOR MONTHS", 3.0, B), ("pill", "NO FLIGHTS ALL WINTER", 6.0, O)]})

# ---------------------------------------------------------------- 7. Antarctica
L("But the most remote place you can actually stand on is deep in Antarctica.",
  {"cam": [(120, -30, 1.3), (55, -75, 1.3)], "move": 4.0, "hl": {"ATA": (W, 255)}, "snow": True, "text": [("title", "THE ICE", 1.8, B)]})
L("Antarctica has its own pole of inaccessibility: the point farthest from the Southern Ocean, high on the ice sheet.",
  {"cam": (55, -78, 1.8), "hl": {"ATA": (W, 255)}, "dots": [(*SPIA, B, 0.6)], "labels": [(54.97, -79.0, "Pole of Inaccessibility", 1.0)], "snow": True})
L("In 1958, a Soviet expedition built a small research station there, and put a bust of Lenin on its roof, looking toward Moscow.",
  {"cam": (55, -80, 2.6), "hl": {"ATA": (W, 255)}, "dots": [(*SPIA, R, 0.0)], "snow": True, "text": [("big", "1958", 0.6, None), ("sub", "a Soviet station", 1.0, R)]})
L("The station has since been buried by snow. But decades later, visitors found the bust still poking out of the ice.",
  {"cam": (55, -80, 3.2), "hl": {"ATA": (W, 255)}, "dots": [(*SPIA, R, 0.0)], "snow": True, "text": [("pill", "STILL THERE", 2.6, B)]})

# ---------------------------------------------------------------- outro
L("So that's the map of loneliness. A point in the ocean nobody lives near, an island nobody lives on, a village a week from anywhere, and a city two thousand kilometers from the beach.",
  {"cam": [(55, -70, 1.2), (-30, -30, 0.9)], "move": 5.0, "dots": [(*NEMO, O, 0.4), (*BOUVET, W, 1.2), (*TRISTAN, Y, 2.0), (*URUMQI, R, 2.8)]})
L("We've mapped almost every corner of this planet. But there are still places where the nearest person might be in orbit.",
  {"cam": (-123, -40, 1.1), "dots": [(*NEMO, O, 0.0)], "text": [("title", "NEAREST HUMAN: IN ORBIT", 2.6, Y)]})
L("And these places matter. They're where scientists measure some of the cleanest air on Earth, track the climate, and see what the planet looks like with almost no people on it.",
  {"cam": [(-123, -40, 1.1), (-30, -20, 1.0)], "move": 4.0, "dots": [(*NEMO, O, 0.0), (*BOUVET, W, 0.4), (*KERG, B, 0.8), (0.0, -89.99, R, 1.2)], "text": [("pill", "CLEAN AIR", 1.6, B), ("pill", "CLIMATE", 2.6, G_), ("pill", "WILD PLANET", 3.6, Y)]})
L("Which of these places would you visit, if you could? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(-30, -20, 0.95), (-30, -20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("Let's start with that spot", "Point Nemo is just water", "Now, what about remote", "The Pacific has its own", "Remote doesn't only", "Then there's Perth", "Some places aren't that far", "But the most remote place", "So that's the map")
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

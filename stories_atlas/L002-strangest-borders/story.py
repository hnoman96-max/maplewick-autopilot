"""THE WORLD'S STRANGEST BORDERS. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1.

Facts (checked 2026-12-18; Wikipedia articles and the sources they cite, plus the outlets named):
Baarle-Hertog / Baarle-Nassau: Belgian exclaves inside the Netherlands (22 per Wikipedia; counts vary 16-26 by
source and method), 7 Dutch counter-exclaves inside them; houses belong to the country of their front door
("voordeurregel"); one house on Loveren Street carries both a Belgian and a Dutch number.
Llivia: Treaty of the Pyrenees (1659) ceded 33 "villages" of Cerdanya to France; Llivia counted as a town (vila),
stayed Spanish (confirmed by the Treaty of Llivia, 1660); ~1,500 people (2023).
Pheasant Island (Bidasoa river, Irun/Hendaye): condominium; Spain 1 Feb-31 Jul, France 1 Aug-31 Jan; the 1659 treaty
was signed there; ~0.68 ha.
India-Bangladesh enclaves: >100 Indian enclaves inside Bangladesh and dozens of Bangladeshi enclaves inside India,
with counter-enclaves; Dahala Khagrabari was the world's only third-order enclave (India in Bangladesh in India in
Bangladesh), a jute field; 162 enclaves exchanged at midnight, 31 Jul/1 Aug 2015 (Land Boundary Agreement);
residents chose citizenship (Migration Policy Institute; Brookings).
Bir Tawil: ~2,060 km2 claimed by neither Egypt nor Sudan: 1899 straight line on 22 N vs 1902 administrative line;
Halaib Triangle ~20,580 km2 claimed by both; claiming Bir Tawil would undercut the claim to Halaib.
Point Roberts, Washington: US land reachable by road from the rest of the US only through Canada (~40 km), pop. 1,191
(2020 census). Northwest Angle, Minnesota: only part of the contiguous US north of the 49th parallel (bar survey
errors), from a boundary drawn with an inaccurate map (Treaty of Paris 1783; Convention of 1818); Angle Inlet 54
residents (2020).
Diomede Islands: Big Diomede (Russia) and Little Diomede (US) ~3.8 km (2.4 mi) apart; 21 h apart in standard time
(UTC+12 vs UTC-9); "Tomorrow Island" and "Yesterday Island".
Lesotho: entirely surrounded by South Africa; with Vatican City and San Marino one of three countries entirely
surrounded by another. Kaliningrad: Russian exclave between Poland and Lithuania, German Konigsberg until 1945.
Maps: Natural Earth (public domain). Small places are marked at their coordinates, not drawn to survey precision.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-L002-strangest-borders"
TITLE = "The World's Strangest Borders, Explained"
SEED = 302
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 3.0

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
BEL, NLD = ("#f2c14e", 255), ("#ff8a3d", 255)
BAARLE = (4.93, 51.44)
LLIVIA = (1.98, 42.46)
PHEASANT = (-1.765, 43.343)
COOCH = (89.0, 26.25)
DAHALA = (88.85, 26.27)
BIRTAWIL = [(33.18, 22.0), (34.08, 22.0), (33.95, 21.86), (33.72, 21.72), (33.48, 21.76), (33.30, 21.88)]
HALAIB = [(34.08, 22.0), (36.88, 22.0), (35.62, 23.14), (35.2, 22.95), (34.95, 22.86)]
PTROB = (-123.06, 48.98)
NWANGLE = (-95.15, 49.33)
DIOM_BIG, DIOM_LITTLE = (-169.06, 65.78), (-168.93, 65.76)

S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


# ---------------------------------------------------------------- intro
L("Most borders are boring. A line on a map, a fence, maybe a river.",
  {"cam": [(10, 30, 0.9), (10, 48, 1.6)], "hl": {"FRA": ("#e9dcc0", 255), "ESP": ("#e9dcc0", 255)}})
L("But some borders are so strange, they cut through living rooms, switch countries twice a year, or leave land that nobody on Earth wants.",
  {"cam": [(10, 48, 1.6), (30, 30, 1.2)], "hl": {"BEL": BEL, "NLD": NLD, "EGY": O, "SDN": B},
   "text": [("title", "STRANGE BORDERS", 0.4, None), ("sub", "and why they exist", 0.9, Y)]})
L("Today we'll visit seven of the strangest borders on the planet, and find out how each one happened.",
  {"cam": [(30, 30, 1.2), (5, 50, 2.4)], "text": [("big", "7", 0.3, Y), ("sub", "borders, explained", 0.6, None)]})
L("Some of them are centuries old. One of them changed overnight, less than ten years ago.",
  {"cam": [(5, 50, 2.4), (60, 30, 1.6)], "hl": {"IND": (O, 220), "BGD": (G_, 230)}})
L("And every one of them comes down to the same thing: a few words on old paper, that nobody could ever take back.",
  {"cam": (5, 50, 2.4), "hl": {"BEL": BEL, "NLD": NLD}})

# ---------------------------------------------------------------- 1. Baarle
L("Our first border is in a small town on the line between Belgium and the Netherlands.",
  {"cam": [(5, 50, 2.4), (4.9, 51.2, 9.0)], "move": 3.0, "hl": {"BEL": BEL, "NLD": NLD},
   "labels": [(4.4, 50.85, "Belgium", 1.2), (5.3, 52.0, "Netherlands", 1.8)], "text": [("pill", "BORDER 1", 0.2, O)]})
L("Its name is Baarle. And it is really two towns at once: Baarle-Hertog, which is Belgian, and Baarle-Nassau, which is Dutch.",
  {"cam": (4.93, 51.4, 18.0), "hl": {"BEL": BEL, "NLD": NLD}, "circle": (*BAARLE, 22, Y), "labels": [(*BAARLE, "Baarle", 0.5)]})
L("Belgium's part isn't one piece of land. It's a scatter of more than twenty separate patches, sitting inside the Netherlands.",
  {"cam": (4.93, 51.44, 28.0), "hl": {"NLD": NLD}, "circle": (*BAARLE, 18, BEL[0]),
   "text": [("big", "20+", 0.5, Y), ("sub", "pieces of Belgium", 0.8, None)]})
L("And inside some of those Belgian patches, there are seven tiny pieces of the Netherlands again.",
  {"cam": (4.93, 51.44, 28.0), "hl": {"NLD": NLD}, "circle": (*BAARLE, 18, BEL[0]),
   "text": [("big", "7", 0.5, O), ("sub", "Dutch pieces inside them", 0.8, None)]})
L("The border runs through streets, shops, and even houses. So how do you know which country your house is in?",
  {"cam": (4.93, 51.44, 30.0), "hl": {"NLD": NLD}, "circle": (*BAARLE, 18, Y)})
L("Even the pavement is marked. Small crosses and letters set into the street show exactly where Belgium ends and the Netherlands begins.",
  {"cam": (4.93, 51.44, 30.0), "hl": {"NLD": NLD}, "circle": (*BAARLE, 18, Y), "text": [("pill", "B | NL", 0.6, Y)]})
L("Simple. Look at your front door. Whichever country your front door stands in, that's where your house belongs.",
  {"cam": (4.93, 51.44, 30.0), "hl": {"NLD": NLD}, "circle": (*BAARLE, 18, Y),
   "text": [("title", "FRONT DOOR RULE", 0.4, Y)]})
L("One house on Loveren Street has its door right on the line, so it has two house numbers: one Belgian, one Dutch.",
  {"cam": (4.93, 51.44, 30.0), "hl": {"NLD": NLD}, "text": [("pill", "BELGIAN No. 2", 0.6, BEL[0]), ("pill", "DUTCH No. 19", 1.8, O)]})
L("This patchwork goes back centuries, to medieval land deals between local lords. When the modern border was drawn in the 1800s, nobody could agree on who got each field, so they simply kept the old plots.",
  {"cam": [(4.93, 51.44, 30.0), (4.9, 51.3, 12.0)], "hl": {"BEL": BEL, "NLD": NLD}})

# ---------------------------------------------------------------- 2. Llivia and Pheasant Island
L("Border number two is high in the Pyrenees mountains, between Spain and France.",
  {"cam": [(4.9, 51.3, 12.0), (1.5, 42.8, 9.0)], "move": 3.0, "hl": {"ESP": ("#e3b26a", 255), "FRA": (B, 200)},
   "labels": [(-1.5, 41.5, "Spain", 1.4), (2.6, 44.2, "France", 1.8)], "text": [("pill", "BORDER 2", 0.2, O)]})
L("Here sits Llívia, a Spanish town of about fifteen hundred people. It's completely surrounded by France.",
  {"cam": (1.98, 42.5, 24.0), "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)}, "circle": (*LLIVIA, 14, Y), "labels": [(*LLIVIA, "Llívia", 0.6)],
   "text": [("big", "1,500", 1.2, Y), ("sub", "Spaniards inside France", 1.5, None)]})
L("In 1659, Spain and France signed a peace treaty. Spain handed France thirty-three villages in this valley.",
  {"cam": (1.98, 42.5, 20.0), "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)},
   "text": [("big", "1659", 0.3, None), ("sub", "33 villages to France", 0.7, B)]})
L("But Llívia wasn't a village. Officially, it was a town. So it stayed Spanish, and it has been an island of Spain ever since.",
  {"cam": (1.98, 42.46, 26.0), "hl": {"FRA": (B, 200)}, "circle": (*LLIVIA, 14, "#e3b26a"),
   "text": [("title", "TOWN, NOT VILLAGE", 0.6, Y)]})
L("That same treaty was signed on a tiny island in a river on the border, a little further west. It's called Pheasant Island.",
  {"cam": [(1.98, 42.46, 20.0), (-1.76, 43.34, 26.0)], "move": 3.0, "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)},
   "circle": (*PHEASANT, 18, Y), "labels": [(*PHEASANT, "Pheasant Island", 2.4)]})
L("And to this day, it belongs to both countries. Not at the same time, though. They take turns.",
  {"cam": (-1.765, 43.343, 30.0), "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)}, "circle": (*PHEASANT, 18, Y)})
L("From February to July, it's Spanish. From August to January, it's French. Every six months, the island changes country.",
  {"cam": (-1.765, 43.343, 30.0), "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)}, "circle": (*PHEASANT, 18, Y),
   "text": [("pill", "FEB - JUL: SPAIN", 0.3, "#e3b26a"), ("pill", "AUG - JAN: FRANCE", 2.2, B)]})
L("It's one of the oldest shared territories in the world, and it's smaller than a football stadium.",
  {"cam": (-1.765, 43.343, 30.0), "hl": {"FRA": (B, 200), "ESP": ("#e3b26a", 255)}, "circle": (*PHEASANT, 18, Y)})

# ---------------------------------------------------------------- 3. India and Bangladesh
L("Border number three was once the most complicated border on Earth, between India and Bangladesh.",
  {"cam": [(-1.76, 43.34, 6.0), (89.5, 25.5, 5.0)], "move": 3.2, "hl": {"IND": (O, 220), "BGD": (G_, 230)},
   "text": [("pill", "BORDER 3", 0.2, O)]})
L("Along one stretch of it, there were over a hundred little pieces of India scattered inside Bangladesh, and dozens of pieces of Bangladesh inside India.",
  {"cam": (89.0, 26.1, 18.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)}, "circle": (*COOCH, 70, Y),
   "text": [("big", "100+", 0.6, O), ("sub", "Indian enclaves", 0.9, None)]})
L("Some of those pieces even had pieces of the other country inside them.",
  {"cam": (89.0, 26.1, 18.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)}, "circle": (*COOCH, 70, Y)})
L("And one of them, called Dahala Khagrabari, was the only place in the world like it.",
  {"cam": (88.85, 26.27, 30.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)}, "circle": (*DAHALA, 18, Y), "labels": [(*DAHALA, "Dahala Khagrabari", 0.6)]})
L("A patch of India, inside a patch of Bangladesh, inside a patch of India, inside Bangladesh. And it was a jute field.",
  {"cam": (88.85, 26.27, 34.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)},
   "circle": (*DAHALA, 18, G_), "text": [("big", "3 LAYERS", 0.4, Y), ("sub", "India \u203a Bangladesh \u203a India \u203a Bangladesh", 0.8, None)]})
L("For decades, people living in these enclaves were cut off. To reach a school, a hospital, or a police station of their own country, they had to cross a foreign border.",
  {"cam": [(88.85, 26.27, 34.0), (89.0, 26.1, 14.0)], "hl": {"IND": (O, 220), "BGD": (G_, 230)}})
L("Some families lived like this for generations. The enclaves were old local holdings, but when the region was divided in 1947, they suddenly became pieces of different countries.",
  {"cam": (89.0, 26.1, 14.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)}, "text": [("big", "1947", 0.5, None), ("sub", "partition", 0.8, None)]})
L("Then, at midnight on the first of August, 2015, the two countries simply swapped them. One hundred and sixty-two enclaves changed hands in a single night.",
  {"cam": (89.0, 26.1, 14.0), "hl": {"IND": (O, 220), "BGD": (G_, 230)}, "night": True,
   "text": [("big", "162", 0.8, Y), ("sub", "enclaves swapped in one night", 1.1, None)]})
L("Residents got to choose which country they wanted to belong to, and the world's strangest border became an ordinary one.",
  {"cam": [(89.0, 26.1, 14.0), (89.5, 25.5, 5.0)], "hl": {"IND": (O, 220), "BGD": (G_, 230)}})

# ---------------------------------------------------------------- 4. Bir Tawil
L("Border number four leaves behind something almost impossible today: land that no country wants.",
  {"cam": [(89.5, 25.5, 5.0), (33, 23, 3.5)], "move": 3.2, "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)},
   "text": [("pill", "BORDER 4", 0.2, O)]})
L("Between Egypt and Sudan lies a patch of desert called Bir Tawil. It's about two thousand square kilometers, and no country claims it.",
  {"cam": (33.65, 21.9, 45.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}, "poly": (BIRTAWIL, Y, None, False),
   "labels": [(33.6, 21.55, "Bir Tawil", 1.0)], "text": [("big", "2,060 km\u00b2", 1.6, None), ("sub", "claimed by nobody", 1.9, Y)]})
L("The reason is two different lines. In 1899, the British drew a straight border along the 22nd parallel.",
  {"cam": (34.5, 22.3, 7.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)},
   "poly": ([(31.0, 22.0), (37.0, 22.0), (37.0, 21.98), (31.0, 21.98)], Y, None, True), "text": [("pill", "1899 LINE", 0.4, Y)]})
L("Then in 1902, they drew a second, wigglier line for local administration, based on which tribes used which land.",
  {"cam": (34.5, 22.3, 7.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)},
   "poly": (HALAIB, O, None, False), "text": [("pill", "1902 LINE", 0.4, O)]})
L("Under one line, a valuable coastal area called the Halaib Triangle belongs to Egypt. Under the other, it belongs to Sudan. So both countries claim it.",
  {"cam": (35.4, 22.5, 14.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}, "poly": (HALAIB, O, None, False),
   "labels": [(35.6, 22.5, "Halaib Triangle", 0.6)], "text": [("big", "20,580 km\u00b2", 2.0, O), ("sub", "claimed by BOTH", 2.3, None)]})
L("But whichever line gives you Halaib, gives Bir Tawil to the other side. Claiming the empty desert would mean giving up the coast.",
  {"cam": (34.4, 22.2, 13.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}, "poly": (BIRTAWIL, Y, None, False)})
L("So neither country claims it, and Bir Tawil remains one of the only places on Earth that belongs to nobody at all.",
  {"cam": (33.62, 21.88, 60.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}, "poly": (BIRTAWIL, Y, None, False),
   "text": [("title", "NO MAN'S LAND", 0.6, None)]})

# ---------------------------------------------------------------- 5. North America
L("It's hot, almost waterless, and has no permanent residents. That's a big part of why nobody has ever fought over it.",
  {"cam": (33.62, 21.88, 60.0), "hl": {"EGY": ("#e3b26a", 255), "SDN": (B, 200)}, "poly": (BIRTAWIL, Y, None, False), "snow": False})
L("Border number five is the longest border between two countries in the world: the one between the United States and Canada.",
  {"cam": [(33.6, 21.85, 6.0), (-100, 50, 2.2)], "move": 3.2, "hl": {"USA": (B, 210), "CAN": (R, 210)},
   "text": [("pill", "BORDER 5", 0.2, O)]})
L("For much of the way, it's a straight line along the 49th parallel. But at its western end, the line cuts off the tip of a small peninsula.",
  {"cam": (-123.0, 49.0, 22.0), "hl": {"USA": (B, 210), "CAN": (R, 210)},
   "poly": ([(-124.0, 49.0), (-122.0, 49.0), (-122.0, 48.995), (-124.0, 48.995)], Y, None, True)})
L("That tip is Point Roberts, Washington. About twelve hundred Americans live there, and to drive anywhere else in America, they have to go through Canada.",
  {"cam": (-123.06, 49.0, 40.0), "hl": {"USA": (B, 210), "CAN": (R, 210)}, "circle": (*PTROB, 6, Y), "labels": [(*PTROB, "Point Roberts", 0.6)],
   "text": [("big", "1,191", 1.6, Y), ("sub", "people, 2020 census", 1.9, None)]})
L("Older students even ride a school bus through two international border crossings every school day, just to reach their high school in Washington.",
  {"cam": (-123.0, 49.0, 18.0), "hl": {"USA": (B, 210), "CAN": (R, 210)}, "circle": (*PTROB, 8, Y), "text": [("big", "2", 0.5, Y), ("sub", "border crossings to school", 0.8, None)]})
L("Further east, on a lake called the Lake of the Woods, there's a piece of Minnesota that sticks up into Canada. It's called the Northwest Angle.",
  {"cam": [(-123.06, 49.0, 10.0), (-95.1, 49.2, 26.0)], "move": 3.0, "hl": {"USA": (B, 210), "CAN": (R, 210)},
   "circle": (*NWANGLE, 14, Y), "labels": [(*NWANGLE, "Northwest Angle", 2.8)]})
L("It exists because the treaty that ended the American Revolution was drawn using a map that got this lake wrong.",
  {"cam": (-95.1, 49.2, 26.0), "hl": {"USA": (B, 210), "CAN": (R, 210)}, "text": [("big", "1783", 0.4, None), ("sub", "a map with an error", 0.7, None)]})
L("When surveyors finally fixed the line, this corner was left behind. It's the only part of the lower 48 states north of the 49th parallel.",
  {"cam": (-95.1, 49.3, 30.0), "hl": {"USA": (B, 210), "CAN": (R, 210)}, "circle": (*NWANGLE, 14, Y),
   "poly": ([(-96.0, 49.0), (-94.5, 49.0), (-94.5, 48.995), (-96.0, 48.995)], Y, None, True)})

# ---------------------------------------------------------------- 6. Diomede
L("Border number six is between two islands in the icy Bering Strait.",
  {"cam": [(-95.1, 49.3, 6.0), (-169, 65.8, 9.0)], "move": 3.2, "hl": {"USA": (B, 210), "RUS": (R, 210)},
   "text": [("pill", "BORDER 6", 0.2, O)]})
L("Big Diomede belongs to Russia. Little Diomede belongs to the United States. At their closest, they're less than four kilometers apart.",
  {"cam": (-169.0, 65.77, 22.0), "hl": {"USA": (B, 210), "RUS": (R, 210)},
   "circle": (*DIOM_BIG, 16, R), "labels": [(-169.06, 66.32, "Big Diomede (Russia)", 0.4), (-168.93, 65.22, "Little Diomede (USA)", 1.8)],
   "text": [("big", "3.8 km", 3.0, Y)]})
L("But the border between them is also the International Date Line. And the two islands keep different clocks: one on Russian time, one on Alaska time.",
  {"cam": (-169.0, 65.77, 22.0), "hl": {"USA": (B, 210), "RUS": (R, 210)},
   "poly": ([(-168.98, 65.5), (-168.97, 65.5), (-168.97, 66.1), (-168.98, 66.1)], Y, None, True)})
L("So when it's Monday morning on Little Diomede, it's already Tuesday on Big Diomede. They're twenty-one hours apart.",
  {"cam": (-169.0, 65.77, 22.0), "hl": {"USA": (B, 210), "RUS": (R, 210)},
   "text": [("big", "21 HOURS", 0.4, Y), ("sub", "apart, less than 4 km away", 0.8, None)]})
L("That's why people call them Tomorrow Island and Yesterday Island.",
  {"cam": (-169.0, 65.77, 22.0), "hl": {"USA": (B, 210), "RUS": (R, 210)},
   "circle": (*DIOM_BIG, 16, R), "labels": [(-169.06, 66.32, "Tomorrow Island", 0.3), (-168.93, 65.22, "Yesterday Island", 1.2)]})

# ---------------------------------------------------------------- 7. countries inside countries
L("Little Diomede is home to a small Alaska Native village. Big Diomede has no permanent residents at all, only a Russian military station.",
  {"cam": (-169.0, 65.77, 22.0), "hl": {"USA": (B, 210), "RUS": (R, 210)}, "circle": (*DIOM_LITTLE, 14, B)})
L("And our seventh border is the most extreme of all: a whole country, completely surrounded by another one.",
  {"cam": [(-169, 65.8, 4.0), (27, -29, 4.0)], "move": 3.2, "hl": {"ZAF": (G_, 200), "LSO": (Y, 255)},
   "text": [("pill", "BORDER 7", 0.2, O)]})
L("This is Lesotho, a mountain kingdom of around two million people, entirely inside South Africa.",
  {"cam": (28.2, -29.6, 9.0), "hl": {"ZAF": (G_, 200), "LSO": (Y, 255)}, "labels": [(28.2, -29.6, "Lesotho", 0.6)]})
L("It's so mountainous that even its lowest point is about fourteen hundred meters above sea level, the highest low point of any country on Earth.",
  {"cam": (28.2, -29.6, 11.0), "hl": {"ZAF": (G_, 200), "LSO": ("#b98a5a", 255)}, "text": [("big", "1,400 m", 0.5, Y), ("sub", "its LOWEST point", 0.8, None)]})
L("Only three countries in the world are like this. The other two are tiny: San Marino and Vatican City, both inside Italy.",
  {"cam": [(28.2, -29.6, 9.0), (12.4, 42.6, 6.0)], "move": 3.0, "hl": {"ITA": (B, 200), "LSO": (Y, 255)},
   "labels": [(12.45, 43.94, "San Marino", 3.2), (12.45, 41.9, "Vatican City", 3.8)], "text": [("big", "3", 0.4, Y), ("sub", "fully surrounded countries", 0.7, None)]})
L("And then there's Kaliningrad, a piece of Russia on the Baltic Sea, cut off from the rest of the country between Poland and Lithuania.",
  {"cam": [(12.4, 42.6, 6.0), (20.6, 54.7, 11.0)], "move": 3.0, "hl": {"RUS": (R, 230), "POL": ("#e9dcc0", 255), "LTU": ("#e9dcc0", 255)},
   "labels": [(20.6, 54.75, "Kaliningrad", 3.0)]})
L("Until 1945, it was the German city of Königsberg. After the Second World War, it became part of the Soviet Union, and today it's Russian land you can't reach without crossing another country or the sea.",
  {"cam": (20.6, 54.7, 14.0), "hl": {"RUS": (R, 230), "POL": ("#e9dcc0", 255), "LTU": ("#e9dcc0", 255)}, "text": [("big", "1945", 0.4, None), ("sub", "Königsberg becomes Kaliningrad", 0.8, None)]})

# ---------------------------------------------------------------- outro
L("So that's seven strange borders. And notice what they all have in common.",
  {"cam": [(20.8, 54.7, 3.0), (20, 35, 1.1)], "hl": {"BEL": BEL, "ESP": ("#e3b26a", 255), "BGD": (G_, 230), "EGY": ("#e3b26a", 255), "USA": (B, 210), "LSO": (Y, 255), "RUS": (R, 210)}})
L("A medieval land deal. One word in a treaty. A map with a mistake. A line drawn with a ruler. People made every one of these borders, and once they were written down, they stuck, sometimes for centuries.",
  {"cam": [(20, 35, 1.1), (60, 25, 1.0)], "text": [("title", "WORDS ON OLD PAPER", 0.6, Y)]})
L("And as India and Bangladesh showed, even the strangest border can be fixed, if both sides agree.",
  {"cam": [(60, 25, 1.0), (89.5, 25.5, 4.0)], "hl": {"IND": (O, 220), "BGD": (G_, 230)}})
L("Which of these borders would you most like to visit? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(60, 25, 1.0), (20, 20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("Our first border", "Border number", "And our seventh border", "So that's seven")
LINES = [{"voice": "nar", "text": t, "pause": (1.9 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.55))}
         for i, (t, _s, p) in enumerate(S)]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(spec), "grain": 3, "vignette": 0.2} for i, (_t, spec, _p) in enumerate(S)]

SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.6)]
for i, (_t, spec, _p) in enumerate(S):
    if isinstance(spec["cam"], list) and spec.get("move"):
        SFX.append((i, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.45))
AMBIENCE = []
STINGERS = []
_secs = [i for i, (t, _s, _p) in enumerate(S) if t.startswith(SECTION_STARTS)]
_lib = ["curious", "wonder", "drive", "somber", "curious", "drive", "wonder", "curious"]
MUSIC_LIB = [(0, "curious")] + [(i, _lib[k % len(_lib)]) for k, i in enumerate(_secs)]
MUSIC = [(0, "mystery")]

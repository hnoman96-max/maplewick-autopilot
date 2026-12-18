"""WHERE DOES EVERYONE ACTUALLY LIVE? 6 MAPS THAT EXPLAIN OUR PLANET. Atlas of Why long-form (16:9).
Render with ATLAS_LANDSCAPE=1.

Facts (CIA World Factbook via factbook.json mirror, fetched 2026-12-18 unless noted):
world 8,057,236,243 (2024 est.); India 1,419,316,933; China 1,407,181,209 (both 2025 est.) -> >1/3 of humanity
China: "overwhelming majority of the population is found in the eastern half"; Indonesia 283.6M, Java "one of the
most densely populated places on earth"; Pakistan 257M, "the Indus River ... attract most of the settlement";
Bangladesh 174.4M, area 148,460 km2 (Iowa 145,746 km2, US Census); Japan: "one third of the population resides in
and around Tokyo". Egypt: 112.9M; ~95% within 20 km of the Nile; 4.1% agricultural land; Cairo ~25 mm rain/yr.
Canada: 39.2M; 9,984,670 km2; vast majority within ~300 km of the US border; territories ~40% of area, <1% of people
(Statistics Canada). Russia: 140.1M; 17,098,242 km2; 11 time zones; "heavily concentrated in the westernmost fifth ...
from the Baltic Sea south to the Caspian"; Moscow 12.68M; Trans-Siberian Railway ~9,289 km.
Australia: 27.5M; 7,741,220 km2 (contiguous US ~8.08M km2); population "primarily located on the periphery ...
east and southeast ... secondary centre around Perth"; Melbourne 5.235M, Sydney 5.121M; Canberra 472,000.
Mongolia: 3.28M; Ulaanbaatar 1.673M; area 1,564,116 km2; dzud (UN OCHA / IFRC reporting).
"More people live inside this circle than outside it": the Valeriepieris circle (~4,000 km radius centred near
Myanmar), widely reproduced since 2013 and checked by later analyses.
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-L001-where-everyone-lives"
TITLE = "Where Does Everyone Actually Live? 6 Maps That Explain Our Planet"
SEED = 301
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 3.0

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
CIRCLE = (99.0, 23.0, 4000, Y)

S = []  # (text, spec)


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


# ---------------------------------------------------------------- intro
L("There are about eight billion people on Earth. But look at where they actually live, and most of the planet is almost empty.",
  {"cam": [(20, 20, 0.85), (60, 25, 1.0)], "night": True, "cities": [("CHN", 3000000, 0), ("IND", 3000000, 0), ("USA", 3000000, 0), ("BRA", 3000000, 0), ("EGY", 1000000, 0), ("NGA", 2000000, 0)],
   "cities_in": 3.0, "text": [("big", "8 BILLION", 0.3, None), ("sub", "people on Earth", 0.6, None)]})
L("If you could light up every home on the planet at night, you'd see bright clusters, thin glowing lines, and huge dark spaces in between.",
  {"cam": [(60, 25, 1.0), (80, 30, 1.1)], "night": True, "cities": [("CHN", 1000000, 0), ("IND", 1000000, 0), ("EGY", 300000, 0), ("RUS", 1000000, 0), ("IDN", 1000000, 0), ("PAK", 1000000, 0)], "cities_in": 2.5})
L("And today, for the first time in history, more than half of all people live in cities.",
  {"cam": (80, 30, 1.1), "night": True, "cities": [("CHN", 1000000, 0), ("IND", 1000000, 0), ("JPN", 1000000, 0), ("IDN", 1000000, 0)], "cities_in": 0.1, "text": [("big", "> 50%", 0.3, None), ("sub", "live in cities", 0.7, None)]})
L("Some countries are bigger than entire continents, and yet nearly everyone lives in one tiny corner.",
  {"cam": [(60, 25, 1.0), (100, 60, 1.25)], "hl": {"RUS": O, "CAN": O, "AUS": O, "MNG": O}})
L("Today, we're going to look at six maps that show where humanity really lives, and the surprisingly simple reasons why.",
  {"cam": [(100, 60, 1.25), (40, 25, 1.0)], "text": [("title", "6 MAPS", 0.2, None), ("sub", "where humanity really lives", 0.6, Y)]})

# ---------------------------------------------------------------- 1. the circle
L("Let's start with the most surprising map of all. Look at this circle.",
  {"cam": [(40, 25, 1.0), (98, 24, 1.35)], "circle": CIRCLE, "text": [("pill", "MAP 1", 0.2, O)]})
L("More people live inside this circle than outside of it.",
  {"cam": (98, 24, 1.35), "circle": CIRCLE, "text": [("big", "> 50%", 0.4, None), ("sub", "of all humans live inside", 0.8, None)]})
L("It holds India, with around 1.4 billion people, and China, with almost exactly the same.",
  {"cam": (95, 28, 1.7), "circle": CIRCLE, "hl": {"IND": O, "CHN": B}, "text": [("big", "1.42B", 0.2, O), ("big", "1.41B", 1.6, B)]})
L("Those two countries alone are home to more than a third of everyone alive today.",
  {"cam": (95, 28, 1.7), "hl": {"IND": O, "CHN": O}, "text": [("big", "> 1/3", 0.3, None), ("sub", "of humanity", 0.7, None)]})
L("Add Indonesia, Pakistan, Bangladesh and Japan, and you start to see how crowded this part of the world really is.",
  {"cam": [(95, 28, 1.7), (105, 15, 1.5)], "circle": CIRCLE, "hl": {"IND": O, "CHN": O, "IDN": Y, "PAK": Y, "BGD": Y, "JPN": Y},
   "labels": [(117, -3, "Indonesia 284M", 0.5), (69, 30, "Pakistan 257M", 1.2), (90, 24, "Bangladesh 174M", 1.9), (138, 37, "Japan 123M", 2.6)]})
L("The circle also holds Vietnam, the Philippines, Thailand, Myanmar and Nepal. Outside it sits everything else: all of Europe, all of Africa, and all of the Americas.",
  {"cam": [(105, 15, 1.5), (60, 20, 0.95)], "circle": CIRCLE, "hl": {"VNM": Y, "PHL": Y, "THA": Y, "MMR": Y, "NPL": Y}})
L("Bangladesh alone fits about 174 million people into an area roughly the size of the US state of Iowa.",
  {"cam": (90, 23.8, 8.0), "hl": {"BGD": Y}, "cities": [("BGD", 300000, 3)], "text": [("big", "174M", 0.3, None), ("sub", "\u2248 the size of Iowa", 0.8, None)]})
L("So why here? It comes down to three things: water, warmth, and flat, fertile land.",
  {"cam": (95, 25, 1.6), "circle": CIRCLE, "text": [("pill", "WATER", 0.3, B), ("pill", "WARMTH", 1.0, O), ("pill", "FLAT LAND", 1.7, G_)]})
L("Every summer, monsoon rains roll in from the ocean, and great rivers like the Ganges, the Yangtze and the Indus carry that water across wide, flat plains.",
  {"cam": [(95, 25, 1.6), (100, 28, 2.2)], "rivers": ["Ganges", "Yangtze", "Chang Jiang", "Indus", "Brahmaputra", "Huang"], "river_glow": 1.0, "hl": {"IND": (G_, 120), "CHN": (G_, 120), "PAK": (G_, 120), "BGD": (G_, 120)}})
L("And those plains are perfect for a crop that can feed an enormous number of people: rice.",
  {"cam": (100, 28, 2.2), "rivers": ["Ganges", "Yangtze", "Chang Jiang", "Indus", "Brahmaputra"], "river_glow": 0.8, "hl": {"IND": (G_, 160), "CHN": (G_, 160), "BGD": (G_, 200)},
   "text": [("title", "RICE", 0.3, Y)]})
L("A flooded rice paddy can produce a huge amount of food from a small piece of land. That let dense villages grow, then towns, then some of the biggest cities on Earth.",
  {"cam": (100, 28, 2.2), "hl": {"IND": (G_, 160), "CHN": (G_, 160), "BGD": (G_, 200)}, "cities": [("IND", 3000000, 0), ("CHN", 3000000, 0), ("BGD", 1000000, 0)], "cities_in": 2.5}, pause=0.6)
L("Even inside these giants, people cluster. In China, the overwhelming majority live in the east. The west, full of mountains and desert, is almost empty.",
  {"cam": [(100, 28, 2.2), (104, 34, 2.4)], "hl": {"CHN": (B, 170)}, "cities": [("CHN", 2500000, 5)], "cities_in": 2.0})
L("Geographers even draw a line across it, called the Hu Line. East of it, on less than half of China's land, live about 94% of its people.",
  {"cam": (104, 34, 2.4), "hl": {"CHN": ("#e9dcc0", 255)}, "poly": ([(98.5, 25.0), (127.5, 50.2), (140, 54), (140, 15), (98.5, 15)], Y, "CHN", True), "text": [("big", "~94%", 0.9, None), ("sub", "east of the Hu Line", 1.3, None)]})
L("In Japan, a third of the whole country lives in and around just one city: Tokyo.",
  {"cam": (138.5, 36.5, 7.0), "hl": {"JPN": O}, "cities": [("JPN", 1000000, 4)], "text": [("big", "1/3", 0.5, None), ("sub", "lives around Tokyo", 0.9, None)]})

# ---------------------------------------------------------------- 2. Egypt
L("Which brings us to map number two, and maybe the most extreme one of all. Egypt.",
  {"cam": [(138.5, 36.5, 2.0), (30.5, 26.5, 4.0)], "move": 2.5, "hl": {"EGY": O}, "rivers": ["Nile"], "river_glow": 1.0, "text": [("pill", "MAP 2", 0.3, O)]})
L("Over 112 million people live in Egypt. And about 95% of them live within 20 kilometers of a single river.",
  {"cam": (30.5, 26.5, 4.4), "hl": {"EGY": (O, 200)}, "rivers": ["Nile"], "river_glow": 1.0, "cities": [("EGY", 100000, 0)],
   "text": [("big", "95%", 0.4, None), ("sub", "within 20 km of the Nile", 0.8, None)]})
L("That green strip along the river is often only a few kilometers wide. Step off it, and you're standing in the Sahara.",
  {"cam": (31.0, 27.5, 9.0), "hl": {"EGY": ("#e3b26a", 255)}, "rivers": ["Nile"], "river_glow": 1.0, "text": [("pill", "SAHARA", 1.4, "#b2542a")]})
L("Egypt is huge, almost as big as Texas and California combined. But only about four percent of it is farmland.",
  {"cam": (30.5, 26.5, 4.4), "hl": {"EGY": ("#e3b26a", 255)}, "rivers": ["Nile"], "text": [("big", "4%", 0.8, G_), ("sub", "farmland", 1.1, G_)]})
L("It barely ever rains. Cairo gets around 25 millimeters a year, about one inch. So almost all of the country's water comes from one place: the Nile.",
  {"cam": [(30.5, 26.5, 4.4), (31.5, 26.5, 6.0)], "hl": {"EGY": ("#e3b26a", 255)}, "rivers": ["Nile"], "river_glow": 1.0, "text": [("big", "~25 mm", 0.3, B), ("sub", "of rain a year in Cairo", 0.7, None)]})
L("That's why Egypt's cities, Aswan, Luxor, Giza and Cairo, line up along the river like beads on a string.",
  {"cam": (31.5, 26.5, 6.0), "hl": {"EGY": ("#e3b26a", 255)}, "rivers": ["Nile"], "river_glow": 0.8, "cities": [("EGY", 150000, 6)], "cities_in": 2.5})
L("For thousands of years, the river flooded every summer and refreshed the soil. Since the Aswan High Dam was finished in 1970, that flood has been controlled.",
  {"cam": (32.9, 23.9, 9.0), "hl": {"EGY": ("#e3b26a", 255)}, "rivers": ["Nile"], "river_glow": 1.0, "labels": [(32.88, 23.97, "Aswan High Dam", 0.6)]})
L("Ancient Egyptians even had a name for it. They called the fertile land along the river the black land, and the desert around it, the red land.",
  {"cam": (31.5, 26.5, 6.0), "hl": {"EGY": ("#c9743a", 255)}, "rivers": ["Nile"], "river_glow": 1.0, "text": [("pill", "BLACK LAND", 0.6, "#2a2a2a"), ("pill", "RED LAND", 1.8, "#b23a2a")]})
L("At night, from space, you can still see that divide. A glowing flower on a thin stem. The stem is the valley. The flower is the delta, where the capital, Cairo, sits.",
  {"cam": [(31.5, 26.5, 6.0), (31.0, 29.5, 7.5)], "night": True, "cities": [("EGY", 100000, 2)], "rivers": ["Nile"], "river_glow": 1.0})

# ---------------------------------------------------------------- 3. Canada
L("Map number three takes us to the opposite extreme. Not heat, but cold. Canada.",
  {"cam": [(31.0, 29.5, 2.0), (-96, 58, 2.6)], "move": 2.5, "hl": {"CAN": O}, "text": [("pill", "MAP 3", 0.3, O)]})
L("Canada is the second biggest country on Earth, nearly ten million square kilometers. But only about 39 million people live there.",
  {"cam": (-96, 58, 2.6), "hl": {"CAN": O}, "text": [("big", "#2", 0.3, None), ("sub", "biggest country", 0.6, None), ("big", "39M", 1.8, B), ("sub", "people", 2.1, None)]})
L("And the vast majority of them live within roughly 300 kilometers of the border with the United States.",
  {"cam": (-96, 56, 2.6), "band": (30, 51.5, -141, -52, Y, "CAN"), "text": [("pill", "\u2248 300 km", 0.8, O)]})
L("Toronto, Montreal, Vancouver, Ottawa. Almost every major Canadian city hugs the south.",
  {"cam": (-97, 50, 3.3), "band": (30, 51.5, -141, -52, Y, "CAN"), "cities": [("CAN", 1000000, 6)]})
L("Part of the reason is history. Canada's first big cities grew along the St. Lawrence River and the Great Lakes, the easiest way for ships to reach the interior.",
  {"cam": (-78, 45, 6.0), "hl": {"CAN": ("#e9dcc0", 255)}, "rivers": ["St. Lawrence"], "river_glow": 1.0, "cities": [("CAN", 500000, 4)]})
L("And part of it is trade. The United States is right next door, and it's Canada's biggest trading partner by far.",
  {"cam": (-90, 47, 3.2), "hl": {"CAN": ("#e9dcc0", 255), "USA": (B, 120)}, "band": (30, 51.5, -141, -52, Y, "CAN")})
L("Go north and the land changes. Long, brutal winters. Rocky ground. And soil that stays frozen all year round, called permafrost.",
  {"cam": [(-97, 50, 3.3), (-105, 64, 3.0)], "hl": {"CAN": ("#e6eef8", 255)}, "snow": True, "text": [("pill", "PERMAFROST", 1.2, "#4a78b8")]})
L("Canada's three northern territories cover almost 40% of the country. But less than one percent of Canadians live there.",
  {"cam": (-96, 60, 2.6), "band": (60, 84, -150, -40, "#7fb2e6", "CAN"), "text": [("big", "~40%", 0.4, B), ("sub", "of the land", 0.7, None), ("big", "<1%", 2.0, Y), ("sub", "of the people", 2.3, None)]})

# ---------------------------------------------------------------- 4. Russia
L("Map number four is Russia. It's the same story as Canada, just on an even bigger scale.",
  {"cam": [(-96, 60, 1.6), (90, 60, 1.9)], "move": 2.5, "hl": {"RUS": O}, "text": [("pill", "MAP 4", 0.3, O)]})
L("Russia is the largest country in the world. Over 17 million square kilometers, stretching across eleven time zones.",
  {"cam": (90, 60, 1.9), "hl": {"RUS": O}, "text": [("big", "17.1M km\u00b2", 0.3, None), ("sub", "11 time zones", 1.2, None)]})
L("But most of its 140 million people live in the westernmost fifth of the country, from the Baltic Sea down to the Caspian.",
  {"cam": [(90, 60, 1.9), (50, 56, 2.6)], "hl": {"RUS": ("#e9dcc0", 255)}, "band": (40, 72, 20, 60, Y, "RUS"), "text": [("big", "140M", 0.3, None)]})
L("Moscow alone is home to more than twelve million people.",
  {"cam": (37.6, 55.7, 8.0), "hl": {"RUS": ("#e9dcc0", 255)}, "cities": [("RUS", 1000000, 4)], "text": [("big", "12.7M", 0.4, Y), ("sub", "in Moscow", 0.8, None)]})
L("Add Saint Petersburg, and those two cities alone hold more than 18 million people.",
  {"cam": (34, 57.5, 5.5), "hl": {"RUS": ("#e9dcc0", 255)}, "cities": [("RUS", 3000000, 2)], "text": [("big", "18M+", 0.5, Y)]})
L("Russia's Asian part makes up roughly three quarters of its land. But only around a quarter of its people live there.",
  {"cam": (90, 60, 1.9), "band": (40, 82, 60, 190, B, "RUS"), "text": [("big", "~75%", 0.4, B), ("sub", "of the land", 0.7, None), ("big", "~25%", 2.2, Y), ("sub", "of the people", 2.5, None)]})
L("East of the Ural Mountains lies Siberia. Endless forests, frozen ground, and winters that can drop below minus fifty degrees.",
  {"cam": [(60, 58, 2.6), (110, 62, 2.4)], "hl": {"RUS": ("#e6eef8", 255)}, "snow": True, "text": [("big", "-50\u00b0C", 1.0, B)]})
L("Siberia alone covers over 13 million square kilometers, and much of its ground is permafrost, which can soften and buckle when it thaws, making roads and buildings hard to keep standing.",
  {"cam": (100, 63, 2.4), "hl": {"RUS": ("#e6eef8", 255)}, "snow": True, "text": [("big", "13M km\u00b2", 0.5, None)]})
L("The towns that do exist out there mostly sit in a thin line along the south, close to the Trans-Siberian Railway, which runs for over 9,000 kilometers.",
  {"cam": (100, 55, 2.4), "hl": {"RUS": ("#e9dcc0", 255)}, "cities": [("RUS", 500000, 4)], "band": (49, 57, 60, 135, "#ffb86b", "RUS"), "text": [("pill", "9,289 km railway", 1.5, O)]})

# ---------------------------------------------------------------- 5. Australia
L("Map number five flips the problem again. Australia's challenge isn't cold. It's dryness.",
  {"cam": [(100, 55, 1.6), (134, -26, 3.0)], "move": 2.5, "hl": {"AUS": O}, "text": [("pill", "MAP 5", 0.3, O)]})
L("Australia is almost as big as the lower 48 United States, but only about 27 million people live there.",
  {"cam": (134, -26, 3.0), "hl": {"AUS": O}, "text": [("big", "27M", 0.4, None), ("sub", "people", 0.8, None)]})
L("It's the driest inhabited continent on Earth.",
  {"cam": (134, -26, 3.0), "hl": {"AUS": ("#d8843a", 255)}, "text": [("title", "DRIEST", 0.3, O), ("sub", "inhabited continent", 0.6, None)]})
L("Most of the interior, the outback, is arid. Hot, dry, and with very little reliable water.",
  {"cam": (134, -25, 3.2), "hl": {"AUS": ("#d8843a", 255)}, "text": [("pill", "THE OUTBACK", 0.5, "#b2542a")]})
L("In parts of the outback, you can drive for hundreds of kilometers without passing a single town.",
  {"cam": [(134, -25, 3.2), (132, -24, 5.0)], "hl": {"AUS": ("#d8843a", 255)}})
L("So Australians live on the edges. Mostly along the east and southeast coasts, with a second hub around Perth, in the far west.",
  {"cam": (134, -27, 3.2), "hl": {"AUS": ("#e3b26a", 255)}, "cities": [("AUS", 400000, 6)], "cities_in": 2.0})
L("Almost every big Australian city sits right on the coast. Perth is so isolated that the nearest big city, Adelaide, is more than two thousand kilometers away.",
  {"cam": (128, -32, 4.0), "hl": {"AUS": ("#e3b26a", 255)}, "cities": [("AUS", 1000000, 5)], "text": [("big", "2,100 km", 1.6, Y), ("sub", "Perth \u2192 Adelaide", 2.0, None)]})
L("Melbourne and Sydney each have more than five million people. The capital, Canberra, has less than half a million.",
  {"cam": (148, -35, 9.0), "hl": {"AUS": ("#e3b26a", 255)}, "cities": [("AUS", 300000, 4)], "text": [("big", "5M+", 0.3, None), ("sub", "Melbourne & Sydney", 0.6, None)]})

# ---------------------------------------------------------------- 6. Mongolia
L("And our sixth map might be the strangest of them all. Mongolia.",
  {"cam": [(148, -35, 2.0), (103.5, 46.5, 5.0)], "move": 2.5, "hl": {"MNG": O}, "text": [("pill", "MAP 6", 0.3, O)]})
L("Mongolia is more than twice the size of Texas, with only about 3.3 million people. That makes it the most sparsely populated country on Earth.",
  {"cam": (103.5, 46.5, 5.0), "hl": {"MNG": O}, "text": [("big", "3.3M", 0.3, None), ("sub", "~2 people per km\u00b2", 1.2, None)]})
L("For centuries, many Mongolians lived as nomadic herders, moving their round felt tents, called gers, across the open steppe.",
  {"cam": (103.5, 46.5, 6.0), "hl": {"MNG": ("#c9b46a", 255)}, "text": [("pill", "GER", 0.6, O)]})
L("But brutal winters, known as dzud, have killed millions of animals. And when a family loses its herd, it often loses everything.",
  {"cam": (103.5, 46.5, 6.0), "hl": {"MNG": ("#d8e6f4", 255)}, "snow": True, "text": [("pill", "DZUD", 0.6, "#4a78b8")]})
L("So many moved to the capital, Ulaanbaatar. Today, around 1.7 million people live there. About half of the entire country.",
  {"cam": [(103.5, 46.5, 6.0), (106.9, 47.9, 12.0)], "hl": {"MNG": O}, "cities": [("MNG", 0, 1)], "text": [("big", "~50%", 0.6, None), ("sub", "in one city", 1.0, None)]})

# ---------------------------------------------------------------- outro
L("Around the city, many newcomers still live in their gers, in sprawling neighborhoods known as ger districts. In a city often called the coldest capital in the world.",
  {"drift": 1.7, "cam": (106.9, 47.9, 12.0), "hl": {"MNG": ("#d8e6f4", 255)}, "cities": [("MNG", 0, 1)], "snow": True, "text": [("pill", "GER DISTRICTS", 0.6, O)]})
L("Put all six maps together, and a pattern appears.",
  {"cam": [(106.9, 47.9, 2.0), (60, 25, 0.95)], "move": 2.2, "hl": {"EGY": O, "CAN": O, "RUS": O, "AUS": O, "MNG": O, "IND": Y, "CHN": Y}})
L("People don't spread out evenly. We gather wherever there's water, a livable climate, and land that can feed us.",
  {"cam": (60, 25, 0.95), "night": True, "cities": [("CHN", 2000000, 0), ("IND", 2000000, 0), ("EGY", 500000, 0), ("RUS", 1000000, 0), ("CAN", 1000000, 0), ("AUS", 1000000, 0)], "cities_in": 2.0})
L("A river in the desert. A warm strip along a border. A rainy plain full of rice.",
  {"cam": [(60, 25, 0.95), (90, 25, 1.1)], "hl": {"EGY": O, "CAN": B, "IND": G_}, "text": [("pill", "RIVER", 0.2, B), ("pill", "BORDER", 1.2, O), ("pill", "RICE", 2.2, G_)]})
L("Water decided where the first cities rose thousands of years ago. And it still decides where most of us live today.",
  {"cam": [(90, 25, 1.1), (30, 25, 1.0)], "rivers": ["Nile", "Ganges", "Yangtze", "Chang Jiang", "Indus", "St. Lawrence"], "river_glow": 1.0})
L("Next time, we'll look at some of the strangest borders on Earth, and the stories behind them.",
  {"cam": [(30, 25, 1.0), (10, 45, 1.3)], "text": [("pill", "NEXT: STRANGE BORDERS", 0.4, O)]})
L("Which map surprised you the most? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(90, 25, 1.1), (20, 20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("Which brings us to map", "Map number", "And our sixth map", "Put all six maps", "Let's start with the most")
LINES = [{"voice": "nar", "text": t, "pause": (1.3 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.4))}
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
MUSIC = None  # computed below from section starts
STINGERS = []


_secs = [i for i, (t, _s, _p) in enumerate(S) if t.startswith(SECTION_STARTS)]
_moods = ["mystery", "calm", "mystery", "sad", "calm", "mystery", "calm", "reveal"]
MUSIC = [(0, "mystery")] + [(i, _moods[(k + 1) % len(_moods)]) for k, i in enumerate(_secs)]

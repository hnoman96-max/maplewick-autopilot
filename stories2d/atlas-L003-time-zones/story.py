"""TIME ZONES ARE WEIRDER THAN YOU THINK. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1.

Facts (checked 2026-12-18): before standard time, towns kept local solar time; British railways adopted GMT on
1 Dec 1847; US/Canadian railroads adopted standard time zones on 18 Nov 1883; the 1884 International Meridian
Conference in Washington recommended Greenwich as the prime meridian (Wikipedia; NIST). The Earth turns 15 degrees an
hour, so 24 x 15-degree zones in theory. China spans ~5 solar zones but uses Beijing Time (UTC+8) since 1949; in
Xinjiang sunrise can be ~10 a.m.; unofficial Xinjiang Time UTC+6 (Wikipedia; timeanddate). France: 12 time zones
(13 with Antarctica) thanks to overseas territories; Russia and the US 11 each (timeanddate; Guinness). Offsets:
India +5:30, Nepal +5:45 (Gauri Shankar meridian), Iran +3:30, Afghanistan +4:30, Newfoundland -3:30, South
Australia and Northern Territory +9:30, Chatham Islands +12:45. Spain: on GMT from 1901, moved to CET on 16 Mar 1940
and kept it; it lies roughly in line with the UK and Portugal, and the Greenwich meridian crosses eastern Spain
(timeanddate; NPR 2013; Euronews 2026 notes the 'Nazi time' framing is disputed). Kiribati moved the date line on
1 Jan 1995 (Wikipedia). Samoa skipped Friday 30 Dec 2011, moving from UTC-11 to UTC+13 to align with Australia and
New Zealand for trade (Wikipedia 'Time in Samoa'; Al Jazeera). Amundsen-Scott South Pole Station keeps New Zealand time
because its flights go via Christchurch (timeanddate; Wikipedia).
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from scenes import render_spec  # noqa: E402

SLUG = "atlas-L003-time-zones"
TITLE = "Time Zones Are Weirder Than You Think"
SEED = 303
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 3.0

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
GW = (0.0, 51.48)
def merid(lo, col="#ffffff", w=4, at=0.3, dur=0.8, la0=-70, la1=75):
    return ([(lo, la0), (lo, la1)], col, w, at, dur)
ZONES = [merid(lo, "#9fb4d8", 2, 0.2 + 0.05 * k, 0.6) for k, lo in enumerate(range(-172, 181, 15))]
CN_Z = [merid(lo, "#ffffff", 4, 0.3 + 0.3 * k, 0.6, 15, 55) for k, lo in enumerate([82.5, 97.5, 112.5, 127.5])]
FR = {k: (B, 255) for k in ["FRA", "PYF", "NCL", "WLF", "SPM", "ATF"]}
FR_DOTS = [(lo, la, B, 0.2) for lo, la in [(-61.5, 16.2), (-61.0, 14.6), (-53.2, 4.0), (-56.3, 46.9), (55.5, -21.1), (45.1, -12.8),
                                           (165.6, -21.3), (-149.5, -17.6), (-176.2, -13.3), (69.5, -49.3), (-109.2, 10.3)]]
KI_DOTS = [(lo, la, O, 0.2) for lo, la in [(173.0, 1.4), (174.4, -1.0), (-171.7, -3.7), (-157.4, 1.9), (-159.4, 3.9), (-150.2, -9.9)]]
OLD_DL = [(180.0, 40.0), (180.0, -40.0)]
NEW_DL = [(180.0, 40.0), (180.0, 6.0), (-150.0, 6.0), (-150.0, -12.0), (180.0, -12.0), (180.0, -40.0)]

S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


# ---------------------------------------------------------------- intro
L("Right now, somewhere on Earth, it's already tomorrow. Somewhere else, it's still yesterday.",
  {"cam": [(0, 20, 0.85), (150, 10, 0.95)], "move": 4.0, "night": True, "cities": [("USA", 3000000, 0), ("CHN", 3000000, 0), ("IND", 3000000, 0), ("BRA", 3000000, 0)], "cities_in": 2.0})
L("And the lines that decide what time it is where you live are much stranger than they look.",
  {"cam": [(150, 10, 0.95), (20, 20, 0.95)], "lines": ZONES, "text": [("title", "TIME ZONES", 0.6, Y), ("sub", "are weirder than you think", 1.1, None)]})
L("A country as wide as America with one single clock. A country with twelve time zones. Clocks set by a mountain. And a nation that deleted an entire day from its calendar.",
  {"cam": [(20, 20, 0.95), (100, 30, 1.2)], "hl": {"CHN": (R, 230), "FRA": (B, 255), "NPL": (O, 255), "WSM": (Y, 255)}})
L("Some of these lines were drawn for trains, some for trade, and one was drawn to follow a mountain.",
  {"cam": (100, 30, 1.2), "hl": {"NPL": (O, 255)}, "dots": [(86.34, 27.95, Y, 1.6)]})
L("Let's start at the beginning: why do time zones exist at all?",
  {"cam": [(100, 30, 1.2), (0, 50, 2.0)], "move": 3.0})

# ---------------------------------------------------------------- 1. sun time
L("For most of history, every town told time by the sun. When the sun was highest in the sky, it was noon.",
  {"cam": (0, 50, 2.4), "text": [("big", "12:00", 0.6, Y), ("sub", "= sun at its highest", 1.0, None)], "pill": None})
L("That meant every town had its own slightly different time. A city a little to the west would be a few minutes behind its neighbor.",
  {"cam": (-2, 52, 5.0), "hl": {"GBR": (B, 230)}, "cities": [("GBR", 300000, 4)], "cities_in": 1.5})
L("In England, Bristol kept its clocks about ten minutes behind London, because the sun reaches its highest point there about ten minutes later.",
  {"cam": (-1.4, 51.5, 22.0), "hl": {"GBR": (B, 230)}, "dots": [(-2.59, 51.45, O, 0.6), (-0.13, 51.5, Y, 1.4)], "labels": [(-2.59, 51.05, "Bristol", 0.8), (-0.13, 51.95, "London", 1.6)],
   "text": [("big", "−10 min", 2.6, O)]})
L("Nobody cared, until the railways arrived. Suddenly, trains needed timetables, and every station had a different clock.",
  {"cam": (-2, 52, 5.0), "hl": {"GBR": (B, 230)}, "lines": [([(-0.13, 51.5), (-1.9, 52.48), (-2.24, 53.48), (-3.19, 55.95)], Y, 6, 0.6, 2.4)],
   "text": [("pill", "RAILWAYS", 0.4, O)]})
L("In 1847, British railways started using one time for the whole network: Greenwich time, from the Royal Observatory in London.",
  {"cam": (-1, 52, 6.0), "hl": {"GBR": (B, 230)}, "dots": [(*GW, Y, 0.6)], "labels": [(0.0, 52.3, "Greenwich", 1.0)], "text": [("big", "1847", 0.4, None)]})
L("In 1883, railroads in the United States and Canada split North America into a handful of standard time zones.",
  {"cam": [(-1, 52, 3.0), (-95, 42, 1.8)], "move": 3.0, "hl": {"USA": (B, 220), "CAN": (R, 210)},
   "lines": [merid(lo, "#ffffff", 4, 3.0 + 0.3 * k, 0.6, 25, 60) for k, lo in enumerate([-67.5, -82.5, -97.5, -112.5])], "text": [("big", "1883", 3.2, None)]})
L("And in 1884, at a conference in Washington, most of the world agreed to count longitude, and time, from Greenwich.",
  {"cam": [(-95, 42, 1.8), (0, 30, 1.0)], "move": 3.0, "lines": [merid(0, Y, 6, 2.6, 1.2)], "text": [("big", "1884", 3.0, None), ("sub", "prime meridian: Greenwich", 3.4, Y)]})
L("The Earth turns fifteen degrees every hour. So in theory, the planet splits neatly into twenty-four slices, each one hour apart.",
  {"cam": (0, 20, 0.95), "lines": ZONES, "text": [("big", "24", 1.6, Y), ("sub", "zones, 15\u00b0 each", 1.9, None)]})
L("In practice, almost nothing about it is neat.",
  {"cam": (60, 30, 1.0), "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in ZONES], "hl": {"CHN": (R, 230), "IND": (O, 230), "RUS": (B, 200)}})

# ---------------------------------------------------------------- 2. China
L("Even inside a single US state, clocks can disagree. Most of Arizona skips daylight saving time. The Navajo Nation, inside Arizona, uses it. And the Hopi Reservation, surrounded by the Navajo Nation, skips it again.",
  {"cam": (-111.5, 34.5, 9.0), "hl": {"USA": (B, 220)}, "dots": [(-109.5, 36.2, O, 3.4), (-110.6, 35.8, Y, 6.4)], "labels": [(-111.7, 33.4, "Arizona: no DST", 0.6), (-109.5, 36.9, "Navajo Nation: DST", 3.6), (-110.6, 35.3, "Hopi: no DST", 6.6)]})
L("Weird time zone number one: China.",
  {"cam": [(60, 30, 1.0), (104, 35, 2.0)], "move": 2.4, "hl": {"CHN": (R, 230)}, "text": [("pill", "#1 CHINA", 0.4, O)]})
L("China is about as wide as the continental United States. By the sun, it stretches across about five time zones.",
  {"cam": (104, 36, 2.1), "hl": {"CHN": (R, 230)}, "lines": CN_Z, "text": [("big", "~5", 2.2, Y), ("sub", "solar time zones", 2.5, None)]})
L("For comparison, the mainland United States uses four main time zones across a similar width.",
  {"cam": [(104, 36, 2.1), (-97, 39, 2.0)], "move": 2.4, "hl": {"USA": (B, 220)}, "lines": [merid(lo, "#ffffff", 4, 2.4 + 0.3 * k, 0.6, 25, 50) for k, lo in enumerate([-82.5, -97.5, -112.5])],
   "text": [("big", "4", 2.6, B), ("sub", "zones in the mainland US", 2.9, None)]})
L("But since 1949, the whole country has officially run on a single clock: Beijing time.",
  {"cam": (104, 36, 2.1), "hl": {"CHN": (R, 230)}, "dots": [(116.4, 39.9, Y, 0.4)], "labels": [(116.4, 41.6, "Beijing", 0.6)], "text": [("big", "1", 1.4, Y), ("sub", "official clock", 1.7, None)]})
L("In the east, that works fine. But out in Xinjiang, in the far west, the sun can rise as late as ten in the morning.",
  {"cam": [(112, 37, 2.6), (82, 41, 3.6)], "move": 3.0, "hl": {"CHN": (R, 230)}, "night": True, "dots": [(75.99, 39.47, O, 3.2)], "labels": [(76.0, 41.0, "Kashgar: sunrise ~10:00", 3.4)]})
L("So many people there quietly live by an unofficial local time, two hours behind Beijing. Some shops, schools and even TV channels follow one clock, and some follow the other.",
  {"cam": (84, 41, 3.6), "hl": {"CHN": (R, 230)}, "text": [("pill", "BEIJING TIME (UTC+8)", 0.4, Y), ("pill", "XINJIANG TIME (UTC+6)", 2.0, O)]})
L("One country, one clock, and a sun that doesn't agree.",
  {"cam": (104, 36, 2.1), "hl": {"CHN": (R, 230)}, "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in CN_Z]})

# ---------------------------------------------------------------- 3. France
L("Weird time zone number two: the country with the most time zones in the world.",
  {"cam": [(104, 36, 2.1), (60, 55, 1.4)], "move": 2.4, "hl": {"RUS": (B, 210)}, "text": [("pill", "#2 MOST TIME ZONES", 0.4, O)]})
L("You might guess Russia, which stretches across eleven. Or the United States, which also has eleven, if you count its territories.",
  {"cam": [(60, 55, 1.4), (-150, 45, 1.2)], "move": 3.4, "hl": {"RUS": (R, 210), "USA": (R, 210)}, "text": [("big", "11", 0.8, O), ("big", "11", 3.6, O)]})
L("But the winner is France. Mainland France has just one time zone.",
  {"cam": [(-150, 45, 1.2), (2.5, 46.5, 4.0)], "move": 2.6, "hl": {"FRA": (B, 255)}, "text": [("big", "12", 2.6, Y), ("sub", "France", 2.9, None)]})
L("But France still governs islands and territories all over the world: in the Caribbean, South America, the Indian Ocean, and across the Pacific.",
  {"cam": [(2.5, 46.5, 2.0), (-40, 0, 0.8)], "move": 3.0, "hl": FR, "dots": FR_DOTS})
L("Some of those time zones are home to just a few thousand people, like Saint Pierre and Miquelon, a pair of French islands off the coast of Canada.",
  {"cam": (-58, 47, 7.0), "hl": dict(FR, CAN=(R, 200)), "dots": [(-56.3, 46.9, B, 0.6)], "labels": [(-56.3, 47.6, "Saint Pierre & Miquelon", 1.0)]})
L("Count every one, and France spans twelve time zones. When it's midnight in Paris, it's already late morning in Wallis and Futuna, and still the previous afternoon in Tahiti.",
  {"cam": (-40, 0, 0.8), "hl": FR, "dots": FR_DOTS, "text": [("pill", "PARIS 00:00", 1.4, B), ("pill", "WALLIS 11:00", 3.2, Y), ("pill", "TAHITI 13:00 (yesterday)", 5.4, O)]})

# ---------------------------------------------------------------- 4. odd offsets
L("Weird time zone number three: clocks that aren't even on the hour.",
  {"cam": [(-40, 0, 0.8), (75, 28, 1.6)], "move": 2.6, "hl": {"IND": (O, 230)}, "text": [("pill", "#3 OFF THE HOUR", 0.4, O)]})
L("India, home to more than a billion people, runs five and a half hours ahead of Greenwich.",
  {"cam": (79, 22, 2.6), "hl": {"IND": (O, 230)}, "text": [("big", "+5:30", 0.6, O)]})
L("India is wide enough for two time zones. Instead, it uses one for the whole country, set roughly halfway between its east and its west.",
  {"cam": (80, 22, 2.6), "hl": {"IND": (O, 230)}, "lines": [([(82.5, 7.0), (82.5, 33.0)], Y, 5, 1.6, 1.2)], "text": [("pill", "ONE CLOCK, 82.5°E", 2.4, Y)]})
L("Next door, Nepal goes further. It's five hours and forty-five minutes ahead.",
  {"cam": (84, 28, 4.6), "hl": {"IND": (O, 200), "NPL": (R, 255)}, "text": [("big", "+5:45", 0.6, R)]})
L("Why? Nepal set its clocks by a mountain. Its official time follows the meridian through Gauri Shankar, a Himalayan peak east of Kathmandu. That keeps its clocks close to the real sun.",
  {"cam": (85.8, 28.0, 11.0), "hl": {"NPL": (R, 255)}, "lines": [([(86.25, 25.5), (86.25, 30.8)], Y, 5, 1.6, 1.2)],
   "dots": [(85.32, 27.71, B, 2.2), (86.34, 27.95, Y, 3.0)], "labels": [(85.32, 27.3, "Kathmandu", 2.4), (86.34, 28.55, "Gauri Shankar", 3.2)]})
L("Half-hour clocks are surprisingly common. Iran is three and a half hours ahead. Afghanistan, four and a half.",
  {"cam": (60, 33, 2.6), "hl": {"IRN": (G_, 230), "AFG": (Y, 230)}, "labels": [(53.5, 32.0, "+3:30", 1.0), (66.0, 34.0, "+4:30", 2.6)]})
L("In Canada, Newfoundland is three and a half hours behind. And in Australia, the middle of the country sits half an hour off its neighbors.",
  {"cam": [(-57, 49, 4.0), (134, -25, 2.0)], "move": 3.6, "hl": {"CAN": (R, 210), "AUS": ("#e3b26a", 255)},
   "labels": [(-56.0, 48.6, "Newfoundland -3:30", 0.6), (134.0, -24.0, "+9:30", 4.4)]})
L("And the strangest of all, out in the Pacific: New Zealand's Chatham Islands, twelve hours and forty-five minutes ahead.",
  {"cam": [(134, -25, 2.0), (-176.5, -44.0, 5.0)], "move": 3.0, "hl": {"NZL": (B, 255)}, "dots": [(-176.5, -44.0, Y, 2.8)], "labels": [(-176.5, -42.6, "Chatham Islands +12:45", 3.0)]})

# ---------------------------------------------------------------- 5. Spain
L("Weird time zone number four: a country living an hour away from where the sun says it should be.",
  {"cam": [(-176.5, -44.0, 2.0), (-4, 40, 3.0)], "move": 3.2, "hl": {"ESP": ("#e3b26a", 255)}, "text": [("pill", "#4 THE WRONG ZONE?", 0.4, O)]})
L("Look at Spain. It sits roughly in line with Britain and Portugal. The Greenwich meridian itself runs right through the east of the country.",
  {"cam": (-4, 45, 3.2), "hl": {"ESP": ("#e3b26a", 255), "GBR": (B, 230), "PRT": (B, 230)}, "lines": [merid(0, Y, 6, 1.6, 1.2, 35, 58)]})
L("Britain and Portugal use Greenwich time. Spain doesn't. Its clocks run an hour ahead, on the same time as Germany, Italy and Poland.",
  {"cam": (5, 46, 2.6), "hl": {"ESP": (O, 255), "GBR": (B, 230), "PRT": (B, 230), "DEU": (O, 230), "ITA": (O, 230), "POL": (O, 230)},
   "text": [("pill", "UTC+0", 0.4, B), ("pill", "UTC+1", 1.8, O)]})
L("So Portugal, right next door, is an hour behind Spain.",
  {"cam": (-6, 40, 5.0), "hl": {"ESP": (O, 255), "PRT": (B, 230)}, "text": [("pill", "PORTUGAL 11:00", 0.4, B), ("pill", "SPAIN 12:00", 1.2, O)]})
L("Spain used Greenwich time until 1940. That year it moved its clocks forward to match much of central Europe, and it never moved them back.",
  {"cam": (-4, 40, 3.4), "hl": {"ESP": (O, 255)}, "text": [("big", "1940", 0.4, None), ("sub", "clocks move forward, for good", 0.8, Y)]})
L("So in Spain, the sun rises and sets later by the clock than you'd expect from its place on the map, and there are still debates about switching back.",
  {"cam": (-4, 40, 3.4), "hl": {"ESP": (O, 255)}, "night": True, "cities": [("ESP", 500000, 3)]})

# ---------------------------------------------------------------- 6. date line
L("Weird time zone number five: the line where today becomes tomorrow.",
  {"cam": [(-4, 40, 1.6), (180, 0, 1.4)], "move": 3.2, "lines": [(OLD_DL, R, 8, 2.6, 1.4)], "text": [("pill", "#5 THE DATE LINE", 0.4, O)]})
L("Halfway around the world from Greenwich, in the middle of the Pacific, runs the International Date Line. Cross it heading west, and you jump forward a whole day.",
  {"cam": (180, 0, 1.6), "lines": [(OLD_DL, R, 8, 0.0, 0.01)], "labels": [(170.0, 20.0, "TOMORROW", 2.4), (-170.0, 20.0, "TODAY", 2.8)]})
L("But the line isn't straight. It zigzags, because countries get to choose which side they want to be on.",
  {"cam": (-170, -5, 2.0), "hl": {"KIR": (O, 255)}, "dots": KI_DOTS, "lines": [(NEW_DL, R, 9, 0.6, 2.4)]})
L("The island nation of Kiribati once had the line running straight through it. Its eastern islands were a whole day behind its western ones.",
  {"cam": (-165, -2, 2.2), "hl": {"KIR": (O, 255)}, "dots": KI_DOTS, "lines": [(OLD_DL, R, 8, 0.0, 0.01)], "labels": [(174.0, -6.0, "TUESDAY", 1.6), (-157.0, -6.0, "MONDAY", 2.2)]})
L("So in 1995, Kiribati simply moved the line, bending it east around all of its islands.",
  {"cam": (-165, -2, 2.2), "hl": {"KIR": (O, 255)}, "dots": KI_DOTS, "lines": [(OLD_DL, "#7a8aa8", 5, 0.0, 0.01), (NEW_DL, R, 9, 1.0, 2.4)], "text": [("big", "1995", 0.4, None)]})
L("Thanks to that change, Kiribati's easternmost islands are now among the very first places on Earth to start each new day.",
  {"cam": (-152, -6, 3.6), "hl": {"KIR": (O, 255)}, "dots": KI_DOTS, "lines": [(NEW_DL, R, 9, 0.0, 0.01)], "night": True})
L("Then in 2011, Samoa did something even bolder. It jumped from one side of the line to the other, to be on the same day as its trading partners, Australia and New Zealand.",
  {"cam": (-172.1, -13.8, 26.0), "hl": {"WSM": (Y, 255)}, "dots": [(-171.76, -13.83, Y, 0.2), (-172.4, -13.6, Y, 0.4)], "labels": [(-172.1, -13.2, "Samoa", 0.6)], "text": [("big", "2011", 1.6, None)]})
L("To make the switch, the whole country skipped a day. Thursday, December the twenty-ninth, was followed directly by Saturday, December the thirty-first.",
  {"cam": (-172.1, -13.8, 26.0), "hl": {"WSM": (Y, 255)}, "dots": [(-171.76, -13.83, Y, 0.2), (-172.4, -13.6, Y, 0.4)], "text": [("pill", "THU 29 DEC", 0.4, B), ("pill", "FRI 30 DEC: SKIPPED", 2.4, R), ("pill", "SAT 31 DEC", 4.4, G_)]})
L("For everyone in Samoa, Friday the thirtieth of December, 2011, simply never happened.",
  {"cam": (-172.1, -13.8, 30.0), "hl": {"WSM": (Y, 255)}, "dots": [(-171.76, -13.83, Y, 0.2), (-172.4, -13.6, Y, 0.4)], "text": [("big", "FRI 30 DEC", 0.6, R), ("sub", "never happened in Samoa", 0.9, None)]})

# ---------------------------------------------------------------- 7. poles
L("And Samoa went from being one of the last countries to see each new year, to one of the very first.",
  {"cam": [(-172.1, -13.8, 30.0), (-175, -15, 3.0)], "move": 4.0, "hl": {"WSM": (Y, 255)}, "dots": [(-171.76, -13.83, Y, 0.2), (-172.4, -13.6, Y, 0.4)], "text": [("pill", "LAST → FIRST", 0.6, Y)]})
L("And our last weird time zone is at the bottom of the world.",
  {"cam": [(-172, -14, 1.6), (0, -80, 1.2)], "move": 3.2, "text": [("pill", "#6 THE SOUTH POLE", 0.4, O)]})
L("At the South Pole, every line of longitude meets at a single point. Every time zone on Earth touches it. So which time is it?",
  {"cam": (0, -90, 1.3), "lines": ZONES})
L("The North Pole is even simpler. There's no land there at all, just floating sea ice, so it has no official time zone.",
  {"cam": (0, 90, 1.3), "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in ZONES], "text": [("pill", "NO OFFICIAL TIME", 1.6, Y)]})
L("Officially, any of them. In practice, the American research station at the pole uses New Zealand time.",
  {"cam": (0, -90, 1.3), "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in ZONES], "dots": [(0, -90, Y, 1.4)], "text": [("pill", "NEW ZEALAND TIME", 2.0, B)]})
L("Why? Because almost every flight that supplies the station leaves from Christchurch, in New Zealand. So the pole simply keeps the time of the place its planes come from.",
  {"cam": [(0, -90, 1.3), (172, -60, 1.4)], "move": 3.4, "hl": {"NZL": (B, 255)}, "dots": [(172.6, -43.5, Y, 3.0), (166.7, -77.8, B, 3.4)],
   "lines": [([(172.6, -43.5), (166.7, -77.8), (0, -90)], Y, 6, 3.4, 2.4)], "labels": [(172.6, -41.8, "Christchurch", 3.2)]})

# ---------------------------------------------------------------- outro
L("Other Antarctic research stations often keep the time of the country that runs them, so neighbors on the same ice can be hours apart.",
  {"cam": (60, -80, 1.6), "dots": [(lo, la, Y, 0.3 + 0.3 * k) for k, (lo, la) in enumerate([(166.7, -77.8), (-68.1, -67.6), (77.9, -69.4), (123.3, -75.1), (-0.0, -70.7), (110.5, -66.3)])]})
L("So time zones aren't really about the sun. They're about trains, trade, history, and which neighbors a country wants to keep in step with.",
  {"cam": [(172, -60, 1.0), (20, 20, 0.95)], "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in ZONES], "text": [("title", "TIME IS A CHOICE", 2.4, Y)]})
L("Every one of those lines was drawn by people, and they keep moving them.",
  {"cam": (60, 20, 0.95), "lines": ZONES})
L("Which time zone surprised you the most? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(60, 20, 0.95), (20, 20, 0.85)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("For most of history", "Weird time zone number", "And our last weird", "So time zones aren't")
LINES = [{"voice": "nar", "text": t, "pause": (2.2 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.7))}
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
_lib = ["curious", "drive", "wonder", "curious", "somber", "drive", "wonder", "curious"]
MUSIC_LIB = [(0, "wonder")] + [(i, _lib[k % len(_lib)]) for k, i in enumerate(_secs)]
MUSIC = [(0, "mystery")]

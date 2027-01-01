"""8 TIMES THE WORLD MAP ALMOST CHANGED. Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1, free Kokoro voice (queue mode long-free).

Every story checked online 2027-01-01:
1 Western Australia: referendum 8 April 1933, 66% for leaving (Parliament of Australia, PEO, Electoral Commission WA); petition refused in London in 1935 because only the Commonwealth of Australia could ask (Hansard, aph.gov.au).
2 Newfoundland: 3 June 1948 responsible government 44.6%, confederation 41.1%; 22 July 1948 confederation 52.3% (78,323 to 71,334 = 6,989 votes); Economic Union Party wanted close ties with the USA (heritage.nf.ca, Canadian Encyclopedia). Tenth province on 31 March 1949.
3 Yucatan: governor Mendez offered sovereignty to the USA, Britain and Spain in late March 1848 during the Maya uprising; President Polk's message to Congress 29 April 1848 (presidency.ucsb.edu); rejoined Mexico in 1848 (yucatanmagazine.com).
4 Malta: referendum February 1956, 77% yes, 59% turnout, boycott (Wikipedia, Hansard, University of Malta); independence September 1964.
5 Franco-British Union: declaration of 16 June 1940 "no longer be two nations, but one Franco-British Union" (National Archives, LSE, ibiblio); Reynaud resigned the same evening. Guy Mollet, 10 September 1956, union, then the Commonwealth with the Queen; papers reported by BBC Radio 4 in January 2007 (NBC, Mail & Guardian, The Register).
6 Greenland: Secretary of State Byrnes to Foreign Minister Rasmussen, 14 December 1946, 100 million dollars in gold (NPR fact check; AP 1991). 2.17 million km2 = about 46 dollars per km2. Bases stayed.
7 Qattara Depression: about 19,600 km2, 60 m below the sea on average; Bassler plan with 213 nuclear devices; Egypt refused them (Christian Science Monitor 1981); new study announced in 2023 (Wikipedia, IAEA). Kuwait 17,818 km2.
8 Atlantropa: Herman Soergel, architect, from the 1920s to his death in 1952; dam near Gibraltar, sea up to 200 m lower, more than half a million km2 of new land (environmentandsociety.org, Wikipedia, Big Think). Dry seabed on the map = today's depth less than 200 m."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"), os.path.join(os.path.dirname(__file__), "..", "..", "engine2d")]
from rulekit import *  # noqa: E402,F401,F403
from scenes import render_spec  # noqa: E402

SLUG = "atlas-L010-map-almost-changed"
TITLE = "8 Times the World Map Almost Changed"
SEED = 310
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5
MIN_SECONDS = 270   # dense 5-6 minute format; under 8 minutes there are no ads in the middle
SAND = "#c2a565"


def dry(at, dur, a=0, b=200):
    return {"field": ("med", a, b, at, dur, SAND, 235)}


S = [
 # ---- intro
 line("In nineteen forty-six, America secretly offered a hundred million dollars in gold for Greenland.", paint(("GRL", B, 0.1)), cam(-30, 62, 420, 470), who("USA", "I'LL TAKE IT!", "smug", x=1480, y=720, w=560, h=400, say_at=-0.35), big("$100 MILLION", "@hundred", "in gold")),
 line("In nineteen forty, Britain offered to become one single country with France.", paint(("GBR", B, 0.1), ("FRA", B, "@france")), cam(0, 50, 1500, 1650), duo(ch("GBR", "MARRY ME?", "sad", say_at=0.8), ch("FRA", "EXCUSE ME?!", "shock", at=0.15, say_at="@france"))),
 line("And one man spent more than twenty years trying to drain the Mediterranean Sea.", paint(dim=40, **dry(2.6, 2.0)), cam(16, 38.5, 1900, 2000), big("-200 m", "@drain", col=R)),
 line("None of this is a joke. These are eight real plans that almost changed the world map. Some were stopped by a few votes, some by a war. And one of them needed two hundred and thirteen nuclear bombs.", paint(("GRL", B, 0.3), ("WA", R, 0.9), ("YUC", G, 1.5), ("FRA", Y, 2.1), ("GBR", Y, 2.1), ("EGY", O, 2.7), ("NL", O, 3.3)), cam(20, 20, 320, 345), pill("8 REAL PLANS", "@eight")),
 line("The craziest one comes last. So let's start with a place that actually voted to leave.", cam(100, 0, 380, 460), paint(("WA", R, "@leave"))),
 # ---- 1 WA
 line("Number one. Western Australia. It's a third of the whole country, with a giant desert between it and the capital.", paint(("WA", R, 0.3)), cam(134, -27, 900, 980), title("1. VOTED TO LEAVE", 0.2), tags((149.1, -35.3, "Canberra", "@capital"), (115.9, -31.95, "Perth", 0.8))),
 line("In nineteen thirty-three, people here were asked a simple question. Do you want to leave Australia? Almost two out of three said yes.", paint(("WA", R, -1)), cam(122, -26, 1250, 1350), big("66%", "@two out", "said yes")),
 line("So they sent a team all the way to London, to ask for their own country.", duo(ch("AUS", "WHERE ARE YOU GOING?", "shock", say_at="@london"), ch("GBR", "TEA?", "smug", at="@london", say_at="@their own")), cam(70, 10, 360)),
 line("And London said, sorry. We can only do that if Australia asks us. Of course, Australia did not ask. And that was the end of it.", duo(ch("AUS", "WE'RE NOT ASKING.", "smug", say_at="@of course"), ch("GBR", "NOT MY JOB.", "smug", say_at="@sorry")), cam(70, 10, 380)),
 # ---- 2 NL
 line("Number two. Newfoundland. Today it's part of Canada. But until nineteen forty-nine, it wasn't.", paint(("NL", O, 0.3)), cam(-60, 52.5, 1600, 1750), title("2. SEVEN THOUSAND VOTES", 0.2)),
 line("In nineteen forty-eight the people voted on their future. And in the first round, the winner was to govern themselves. Without Canada.", paint(("NL", O, -1)), cam(-66, 52.5, 1500, 1600), who("CAN", "OH...", "sad", x=1480, y=680, w=560, h=480, at="@without", say_at="@canada"), pill("ROUND 1: NO CANADA", "@first")),
 line("Some of them even wanted a special deal with the United States.", duo(ch("USA", "HEY, NEIGHBOR!", "happy", say_at="@special"), ch("CAN", "NO! SORRY! NO!", "shock", at=0.1, say_at="@united")), cam(-75, 46, 700)),
 line("Then came round two. Canada won, with fifty-two percent. About seven thousand votes made the difference. That's how close Canada came to losing a whole province.", paint(("CAN", R, "@canada won"), ("NL", R, "@canada won")), cam(-75, 54, 520, 560), who("CAN", "PHEW.", "happy", x=1450, y=720, w=560, h=440, at="@seven", say_at="@close"), big("52%", "@fifty", "said Canada")),
 # ---- 3 Yucatan
 line("Number three. Yucatán. The corner of Mexico with Cancún, white beaches, and the great Maya pyramids.", paint(("YUC", G, 0.3)), cam(-90, 20, 4200, 4500), title("3. THREE LETTERS", 0.2), tags((-85.6, 21.3, "Cancún", "@cancún"), (-89.2, 19.6, "Chichén Itzá", "@pyramids"))),
 line("In eighteen forty-eight it had broken away from Mexico, and it was losing a war against a Maya uprising. So its governor wrote three letters.", paint(("YUC", G, -1)), cam(-90, 20, 3600, 3800), pill("1848", 0.3)),
 line("One to America, one to Britain, one to Spain. And all three said the same thing. Help us, and you can have the whole place.", trio(ch("USA", "HMM...", "smug", say_at="@help"), ch("GBR", "NO, THANKS.", "angry", at="@britain", say_at="@whole"), ch("ESP", "BUSY!", "shock", at="@spain", say_at="@you can")), cam(-50, 30, 420)),
 line("The American president took it straight to Congress. They argued for weeks, and nothing came of it. That same year, Yucatán went back to Mexico.", paint(("MEX", G, "@mexico"), ("YUC", G, -1)), cam(-96, 24, 900, 960), who("MEX", "WELCOME HOME.", "happy", x=1480, y=700, w=520, h=420, at="@that same", say_at="@mexico")),
 # ---- 4 Malta
 line("Number four. Malta. In nineteen fifty-six, this tiny island voted on becoming part of Britain. Not a colony. A real part, with its own seats in the parliament in London.", paint(("MLT", R, 0.3)), go_to((14.4, 36.2, 1500), (14.4, 35.95, 9000), 5.0), title("4. BRITAIN WITH SUNSHINE", 0.2)),
 line("Seventy-seven percent said yes! Imagine that. A piece of Britain with sunshine.", who("GBR", "WHAT IS 'SUN'?", "shock", x=960, y=640, w=440, h=560, say_at="@sunshine"), who("MLT", "YOU'LL LIKE IT.", "smug", x=1490, y=660, w=520, h=480, at=0.15, say_at=1.2), cam(8, 42, 900), big("77%", 0.3, "said yes")),
 line("But many people stayed home in protest. Then the two sides fought about money. And eight years later, Malta became its own country instead.", one("MLT", "MORE SUN FOR ME.", "smug", w=620, h=520, say_at="@instead", hat="party", hat_at="@its own"), cam(14.4, 37, 2600)),
 # ---- 5 France Britain
 line("Number five. It's June, nineteen forty. German troops have just marched into Paris. And London sends France an offer that nobody expected.", paint(("FRA", B, 0.5)), cam(-3, 50, 2100, 2250), title("5. FRANCE + BRITAIN", 0.2), tags((2.35, 48.86, "Paris", "@paris"), (-0.12, 51.5, "London", "@london"))),
 line("France and Great Britain shall no longer be two nations, but one. Every French citizen becomes British. And every British citizen becomes French.", paint(("FRA", Y, "@but one"), ("GBR", Y, "@but one")), cam(0, 50, 1450, 1550), duo(ch("GBR", "BONJOUR?", "shock", say_at="@becomes french"), ch("FRA", "TEA?!", "shock", say_at="@becomes british"))),
 line("But it was too late. The French government turned it down, and that same evening its leader resigned.", paint(("FRA", B, "@turned"), ("GBR", R, "@turned")), cam(0, 50, 1550, 1450), who("FRA", "NON.", "sad", x=1400, y=640, w=480, h=520, at=0.1, say_at="@turned")),
 line("And here's the strange part. Sixteen years later, a French prime minister brought the idea back. Britain said no. So he asked if France could join the Commonwealth instead. With the British Queen on top.", who("FRA", "DON'T TELL ANYONE.", "sad", x=930, y=650, w=480, h=500, say_at="@queen"), who("GBR", "HOW CUTE.", "smug", x=1500, y=650, w=440, h=560, at="@britain said", say_at="@on top", hat="crown", hat_at="@queen"), cam(0, 49, 1300), pill("1956", "@sixteen")),
 line("Almost nobody knew about it, until a BBC radio reporter told the story from the old papers, fifty years later.", cam(-3, 52, 1500, 1650), paint(("FRA", B, -1), ("GBR", R, -1)), pill("50 YEARS LATER", "@fifty")),
 # ---- 6 Greenland
 line("Number six. Greenland, the biggest island on Earth. After World War Two, America really wanted it.", paint(("GRL", B, 0.3)), cam(-42, 62, 440, 480), title("6. $100 MILLION IN GOLD", 0.2)),
 line("So in December nineteen forty-six, its top diplomat made Denmark an offer. A hundred million dollars, in gold. That's about forty-six dollars for every square kilometer.", who("USA", "CASH OR GOLD?", "smug", x=960, y=700, w=560, h=420, say_at="@offer"), who("DNK", "IS THIS A JOKE?", "shock", x=1560, y=680, w=480, h=480, at="@denmark", say_at="@gold"), cam(-25, 60, 560), big("$46", "@forty-six dollars", "per km²")),
 line("Denmark said no. But America kept its military bases there anyway, without buying anything. And for decades, hardly anyone knew the offer was ever made.", paint(("GRL", R, "@denmark"), ("DNK", R, "@denmark")), cam(-20, 62, 470, 500), who("DNK", "NOT FOR SALE.", "angry", x=1450, y=700, w=420, h=420, at=0.1, say_at="@no")),
 # ---- 7 Qattara
 line("Number seven. A brand new sea, in the middle of Egypt. Close to the coast there's a giant hole in the desert, called the Qattara Depression.", paint(("QAT", O, "@giant")), cam(28.9, 30.2, 8200, 9000), title("7. A SEA IN THE SAHARA", 0.2), tags((31.24, 30.04, "Cairo", 1.0), (28.95, 30.83, "El Alamein", 1.3))),
 line("It's bigger than Kuwait, and on average sixty meters below the level of the sea.", paint(("QAT", O, -1)), cam(27.9, 29.9, 10000, 11000), big("-60 m", "@sixty", "below sea level")),
 line("The idea is beautiful. Dig a canal, let the Mediterranean fall in, and make electricity from the falling water. The desert sun dries up the lake, so it never gets full.", paint(("QAT", B, "@fall in")), cam(28.2, 30.4, 8600, 8000), pill("FREE ENERGY, FOREVER?", "@electricity")),
 line("There was only one problem. Somebody had to dig that canal. And a German engineer had a plan for it. Two hundred and thirteen nuclear bombs.", one("EGY", "WAIT, WHAT?!", "shock", x=1150, w=640, h=560, say_at="@nuclear"), cam(28.5, 29, 1900), big("213", "@two hundred", "nuclear bombs", R)),
 line("Egypt said no to the bombs. But the idea never died. In twenty twenty-three, Egypt ordered a new study. No explosions this time.", one("EGY", "WITH SHOVELS.", "smug", w=640, h=560, say_at="@explosions"), cam(28.5, 29, 2100)),
 # ---- 8 Atlantropa
 line("And number eight is the craziest of them all. What if you could pull the plug on the Mediterranean?", paint(dim=30), cam(16, 38.5, 1500, 1620), title("8. NO MORE MEDITERRANEAN", 0.2)),
 line("In the nineteen twenties, a German architect called Herman Sörgel noticed something. The sun takes more water out of this sea than all its rivers bring in. The Atlantic has to refill it, through one narrow gap. Gibraltar.", paint(dim=30), go_to((16, 38.5, 1500), (-5.4, 36, 9500), 10.0), tags((-5.35, 36.0, "Gibraltar", "@gibraltar"))),
 line("So he wanted to close the gap, with one gigantic dam.", paint(("DAM", R, "@with"), dim=30), go_to((-5.5, 35.97, 14000), (-5.5, 35.95, 24000), 2.5), tags((-5.1, 35.97, "the dam", "@gigantic"), (-5.75, 36.35, "Spain", 0.3), (-5.75, 35.6, "Morocco", 0.3))),
 line("Then the sea would slowly sink. By up to two hundred meters.", paint(dim=30, **dry(0.8, 2.6)), cam(13, 38.5, 1600, 1720), big("-200 m", "@two hundred")),
 line("More than half a million square kilometers of new land would come out of the water. That's about as big as France. And look at the sea next to Italy. Half of it is just gone.", paint(dim=30, **dry(-1, 1)), go_to((11, 38.5, 1500), (15.5, 42.5, 2600), 7.0), who("ITA", "MY BEACH!", "shock", x=1560, y=660, w=380, h=480, at="@look", say_at="@half of it")),
 line("Venice would sit on dry land, hundreds of kilometers from the sea.", paint(dim=30, **dry(-1, 1)), cam(14.5, 43.3, 3600, 3900), tags((12.33, 45.43, "Venice", 0.2)), who("ITA", "MY GONDOLA!", "sad", x=1560, y=660, w=380, h=480, say_at="@hundreds")),
 line("Europe and Africa would grow together into one new continent. He called it Atlantropa. And he believed it would bring peace, because everybody would be too busy building.", paint(dim=30, **dry(-1, 1)), cam(14, 37, 1700, 1500), pill("ATLANTROPA", "@atlantropa")),
 line("He worked on it until he died, in nineteen fifty-two. Nobody ever started building. Probably for the best.", paint(dim=30, **dry(1.5, 3.0, 200, 0)), cam(14, 38.5, 1550, 1650)),
 # ---- outro
 line("So remember this the next time you look at a map. Every line on it could have been somewhere else. A few thousand more votes. One more letter. One very, very big dam.", paint(("GRL", B, 0.3), ("WA", R, 0.7), ("YUC", G, 1.1), ("FRA", Y, 1.5), ("GBR", Y, 1.5), ("NL", O, 1.9), ("MLT", R, 2.2), ("QAT", B, 2.4)), cam(20, 20, 330, 350), pill("IT WAS THAT CLOSE", "@somewhere")),
 line("Which of these eight would you have said yes to? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.", paint(("GRL", B, -1), ("WA", R, -1), ("YUC", G, -1), ("FRA", Y, -1), ("GBR", Y, -1), ("NL", O, -1)), cam(20, 15, 335, 320), {"text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}),
]

SECTION_STARTS = ("Number", "And number eight", "So remember this")
LINES = [{"voice": "nar", "text": t, "pause": (1.8 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else 0.5)} for i, (t, _s) in enumerate(S)]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(spec), "grain": 3, "vignette": 0.2} for i, (_t, spec) in enumerate(S)]
SFX = [(0, 0.0, WHOOSH_IN, 0.6)]
_secs = [i for i, (t, _s) in enumerate(S) if t.startswith(SECTION_STARTS)]
SFX += [(i, 0.0, WHOOSH_IN, 0.45) for i in _secs]
for _i, (_t, _sp) in enumerate(S):
    _last = -1
    for _a in sorted({round(max(0.05, q[k]), 2) for q in _sp.get("chars", []) for k in ("at", "say_at", "hat_at") if q.get(k) and (k != "say_at" or q.get("say"))}):
        if _a - _last > 0.25:
            SFX.append((_i, _a, POP, 0.7))
            _last = _a
AMBIENCE = []
STINGERS = []
_lib = ["drive", "curious", "wonder", "drive", "curious", "wonder", "drive"]
MUSIC_LIB = [(0, "curious")] + [(i, _lib[k % len(_lib)]) for k, i in enumerate(_secs)]
MUSIC = [(0, "mystery")]

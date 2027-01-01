"""WHAT IF ONE STRANGE RULE REDREW THE WORLD MAP? Atlas of Why long-form (16:9). Render with ATLAS_LANDSCAPE=1, free Kokoro voice (queue mode long-free).

All numbers calculated 2026-12-31 and 2027-01-01 with Natural Earth map data; land = 135.3 million km2 without Antarctica. Details and sources are in the Shorts 150-159:
ten smallest countries (nearest capital: KNA 26.6%, MDV 22.9%, MLT 18.9%, LIE 14.6% with 66% of Russia, VAT 0.2%); five most populous countries (USA 35.0%, PAK 32.6%, CHN 14.5%, IND 9.0%, IDN 8.9%; London-Washington 5,898 km, London-Islamabad 6,034);
GDP 2024 (World Bank: USA 26.4% = 35.8 million km2, Africa 30.3, Germany 5.80 > India 4.59, Italy 2.92 > Russia 2.67, Singapore 0.70 = Texas, Mongolia 98% less); oil reserves (CIA: Venezuela 24.2 > South America 17.8, Kuwait 8.09 > Australia 7.69, USA -68%, Morocco 54 km2 < Manhattan 59);
coastline (CIA: Canada 202,080 km = 37.2 million km2, more than Indonesia, Russia, the Philippines and Japan together; Norway 4.6 > USA 3.7; Mongolia, Kazakhstan, Switzerland none); land neighbours (CIA: 629 border ends, China and Russia 14 each and both shrink, Austria 8 = x20, Luxembourg 3 = 0.645 > USA 2 = 0.43 million km2);
monarchies (27 capitals: Morocco 17.3%, Norway 10.3%; Los Angeles-Oslo 8,577 km, New York-London 5,572, Paris-Brussels 262); sea by nearest coast (USA 10.2%, France 9.7%, UK 9.1%, Kiribati 6.05 > India 3.67 million km2, Portugal 6.1, China 1.2).
Venezuela's heavy oil in the Orinoco Belt; Norway's fjords; the great circle from Los Angeles to Oslo crosses Canada and Greenland."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"), os.path.join(os.path.dirname(__file__), "..", "..", "engine2d")]
from rulekit import *  # noqa: E402,F401,F403
from scenes import render_spec  # noqa: E402

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
MONEY, OIL, COAST, NEXT = (shares(D[k]) for k in ("gdp", "oil", "coast", "neighbors"))
SLUG = "atlas-L009-strange-rules-world-map"
TITLE = "What If One Strange Rule Redrew the World Map?"
SEED = 309
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5
MIN_SECONDS = 270   # dense 5-6 minute format; under 8 minutes there are no ads in the middle
WORLD = cam(20, 18, 320, 335)
US, FR, UK = "United States of America", "France", "United Kingdom"

S = [
 # ---- intro
 line("What if the ten smallest countries on Earth took over the whole world?", rulers("tiny10", -1.1, 2.8), WORLD, who("LIE", "MINE!", "smug", x=960, y=600, w=420, h=640, hat="crown", say_at=-0.35)),
 line("What if money could buy land, and Singapore grew to the size of Texas?", rule(MONEY, 0.1, 2.6), WORLD, who("SGP", "YEEHAW!", "happy", x=1000, y=620, w=640, h=460, say_at="@texas")),
 line("And what if you had to obey the nearest king? Hollywood would belong to Norway.", rulers("kings", -0.3, 2.4), WORLD, who("NOR", "ACTION!", "smug", x=960, y=590, w=560, h=640, hat="crown", say_at="@hollywood")),
 line("Today we give the world eight strange new rules. Every map is real math, with real numbers. And in every single one, somebody you'd never expect wins.", rulers("landlocked"), cam(30, 20, 320, 360), pill("8 RULES, 8 NEW WORLDS", "@eight")),
 line("So keep one question in your head the whole time. What happens to your country?", cam(20, 18, 330, 350), trio(ch("IND", at=0.1), ch("BRA", "ME?", at=0.25, say_at="@what"), ch("DEU", at=0.4, mood="shock")), rule(MONEY)),
 # ---- 1 tiny
 line("Rule number one. The ten smallest countries rule the world.", cam(20, 25, 330, 420), rulers("tiny10"), title("RULE 1: TINY BOSSES", 0.2)),
 line("Nobody fights. Every place on Earth simply goes to the closest of the ten.", rulers("tiny10"), cam(40, 20, 330, 360), pill("CLOSEST ONE WINS", "@closest")),
 line("Liechtenstein doesn't even have an army. Now it owns two thirds of Russia, all of Germany, and all of Britain.", rulers("tiny10", only=["LIE"]), cam(62, 46, 460, 500), who("LIE", "PRIVET!", "smug", x=1560, y=730, w=300, h=420, at=0.1, say_at="@russia"), big("66%", "@two thirds", "of Russia")),
 line("The Maldives is a chain of islands so low that most of it sits barely above the waves. It takes India, Pakistan, and most of China. About three billion people.", rulers("tiny10", only=["MDV"]), cam(88, 24, 480, 530), tags((73.5, 4.2, "Maldives", 0.2)), big("3 BILLION", "@three billion", "new people")),
 line("Vatican City comes last. It sits inside Rome, with San Marino, Monaco, and Malta all close by. So it can't even keep Italy.", rulers("tiny10", only=["VAT"], rest=70), cam(13, 42.6, 2400, 2700), who("VAT", "OH, COME ON!", "angry", x=1480, y=640, w=420, h=420, at=0.1, say_at="@can't"), big("0.2%", "@last", "of the world")),
 line("The winner? Saint Kitts and Nevis, two islands in the Caribbean with forty-seven thousand people. It has the Americas almost to itself, so it gets more than a quarter of all land.", rulers("tiny10", only=["KNA"]), go_to((-62.7, 17.3, 2200), (-85, 22, 400), 5.0), who("KNA", "WHO, US?!", "shock", x=1420, y=650, w=480, h=480, at=0.1, hat="crown", hat_at=1.2, say_at="@americas"), big("27%", "@quarter", "of all land")),
 # ---- 2 five biggest
 line("Rule number two. Same game, but now with the five countries that have the most people.", rulers("pop5", 0.4, 2.4), cam(60, 20, 330, 360), title("RULE 2: FIVE GIANTS", 0.2)),
 line("India, China, America, Indonesia, and Pakistan. India has the most people, so India should win, right?", rulers("pop5"), cam(70, 22, 360, 400), who("IND", "EASY.", "smug", x=420, y=640, w=480, h=520, at=0.1, say_at="@right", hat="crown", hat_at="@should")),
 line("Well, America takes all of North and South America. And then it takes Britain. London is a little closer to Washington than to Islamabad.", rulers("pop5", only=["USA"]), cam(-50, 30, 400, 430), duo(ch("USA", "MISS ME?", "smug", say_at="@then it"), ch("GBR", "NOT AGAIN...", "shock", at="@britain", say_at="@london"))),
 line("Pakistan gets almost a third of the planet. Paris, Rome, Moscow, and most of Africa.", rulers("pop5", only=["PAK"]), cam(45, 28, 400, 440), who("PAK", "HELLO, PARIS!", "happy", x=1480, y=690, w=440, h=440, at=0.1, hat="crown", hat_at="@third", say_at="@paris"), big("33%", "@third", "of all land")),
 line("And India? Only nine percent. Pakistan is right next door on one side, China and Indonesia on the other. In this game, neighbors are the enemy.", rulers("pop5", only=["IND"]), cam(88, 18, 620, 680), who("IND", "SERIOUSLY?", "angry", x=1540, y=650, w=440, h=480, at=0.1, say_at="@only"), big("9%", "@nine", "of all land")),
 # ---- 3 money
 line("Rule number three. Money buys land. The bigger your economy, the bigger your country.", rule(MONEY, 0.6, 2.6), WORLD, title("RULE 3: MONEY = LAND", 0.2)),
 line("America makes about a quarter of all the money in the world. So it gets a quarter of all the land, and it's bigger than Africa.", rule(MONEY, 0.4, 2.0, ["USA"], B), cam(-80, 28, 420, 340), big("26%", "@quarter", "of all land")),
 line("Russia shrinks by eighty-four percent. The biggest country on Earth is suddenly smaller than Italy.", duo(ch("RUS", "NO WAY!", "angry", say_at="@suddenly"), ch("ITA", "CIAO!", "happy", say_at="@italy"), y=90), cam(40, 48, 620), pill("RUSSIA: -84%", "@eighty")),
 line("And all the countries of Africa together get less land than Germany alone. That's not a joke, that's how unequal the world economy is.", sized({"DEU": (1180, 620)}, {"DEU": 5.8}, 210, DEU=dict(say="UM... SORRY?", say_at="@alone", mood="shock")), cam(15, 8, 420), pill("GERMANY > AFRICA", "@less")),
 line("But nobody grows like Singapore. Today it's smaller than New York City. Now it's twelve hundred times bigger.", one("SGP", "HOWDY!", "happy", w=900, h=520, scale=0.1, to=(10, "@now", 1.4), say_at="@bigger"), cam(104, 2, 1300), big("x1,200", "@twelve")),
 # ---- 4 oil
 line("Rule number four. Forget money. Now only oil counts.", rule(OIL, 0.6, 2.4), WORLD, title("RULE 4: OIL = LAND", 0.2)),
 line("Most of Europe almost disappears. Japan is gone. Morocco has so little oil, it would fit inside Manhattan.", rule(OIL), cam(20, 40, 620, 680), who("MAR", "WHERE AM I?", "shock", x=380, y=680, w=440, h=440, at="@morocco", say_at="@fit")),
 line("Little Kuwait, smaller than New Jersey, becomes bigger than Australia.", one("KWT", "G'DAY!", "happy", w=900, h=600, scale=0.1, to=(10, "@becomes", 1.4), say_at="@australia"), cam(47.5, 29, 1300), big("x450", "@bigger")),
 line("But the winner is Venezuela. It has more proven oil than Saudi Arabia, more than anyone. Most of it is thick and heavy, and very hard to pump. But on this map, it's bigger than all of South America.", rule(OIL, 3.0, 2.0, ["VEN"], Y), cam(-62, 2, 520, 400), who("VEN", "SURPRISE!", "happy", x=1400, y=680, w=440, h=440, at=0.1, hat="crown", hat_at=0.8, say_at="@anyone"), big("x27", "@bigger")),
 # ---- 5 coast
 line("Rule number five. Your country is only as big as its coast.", rule(COAST, 0.6, 2.4), WORLD, title("RULE 5: COAST = LAND", 0.2)),
 line("No sea? No country. Mongolia, Switzerland, and giant Kazakhstan are simply gone.", trio(ch("MNG", "HEY!", "shock", say_at="@mongolia"), ch("CHE", "WE HAVE LAKES!", "sad", at=0.15, say_at="@switzerland"), ch("KAZ", mood="angry", at=0.3)), cam(60, 40, 620)),
 line("Norway beats America. And the reason is the fjords. Every time the sea cuts into the land, the coast gets longer. Norway is basically one very long zigzag.", duo(ch("NOR", "ZIGZAG!", "smug", say_at="@zigzag"), ch("USA", "NORWAY?!", "shock", at=0.1, say_at="@america")), cam(10, 64, 900)),
 line("And Canada wins everything. It has more coast than Indonesia, Russia, the Philippines and Japan put together. Sorry!", rule(COAST, 0.4, 2.2, ["CAN"], R), cam(-90, 42, 420, 360), who("CAN", "SORRY!", "sad", x=1480, y=760, w=460, h=380, at=0.1, hat="crown", hat_at=0.8, say_at="@sorry"), big("202,080 km", "@coast", "of coast")),
 # ---- 6 neighbors
 line("Rule number six. You get land for every neighbor you have.", rule(NEXT, 0.6, 2.4), WORLD, title("RULE 6: NEIGHBORS = LAND", 0.2)),
 line("Now it's the islands that disappear. Goodbye Australia, Japan, and New Zealand.", trio(ch("AUS", "BYE, MATE!", "sad", say_at="@australia"), ch("JPN", mood="shock", at="@japan"), ch("NZL", "AS USUAL.", "angry", at="@new zealand", say_at="@zealand")), cam(150, -5, 560)),
 line("America has only two neighbors. Luxembourg has three. So Luxembourg is bigger.", sized({"LUX": (600, 620), "USA": (1330, 660)}, {"LUX": 0.645, "USA": 0.43}, 500, LUX=dict(say="HI, TINY!", say_at=4.3, mood="smug", at=0), USA=dict(mood="shock", at=0.2)), cam(-30, 45, 900)),
 line("First place is a tie. China and Russia, with fourteen neighbors each. And they still both shrink, because they were just that big before.", sized({"CHN": (600, 620), "RUS": (1330, 660)}, {"CHN": 3.01, "RUS": 3.01}, 230, CHN=dict(mood="smug"), RUS=dict(say="WHAT?!", say_at=5.0, mood="shock")), cam(95, 44, 560), big("14", "@fourteen", "neighbors each")),
 # ---- 7 kings
 line("Rule number seven. You have to obey the nearest king.", rulers("kings", 0.4, 2.4), cam(30, 25, 330, 360), title("RULE 7: NEAREST KING", 0.2)),
 line("Twenty-seven countries still have a king, a queen, an emperor, or another royal ruler.", rulers("kings"), cam(40, 30, 380, 440), big("27", "@twenty", "royal countries")),
 line("New York goes back to London. But Los Angeles goes to Norway. That looks wrong on a flat map, because the shortest way from California to Europe goes up, over Canada and Greenland.", rulers("kings", only=["GBR", "NOR"]), cam(-85, 42, 620, 560), tags((-74, 40.7, "New York", "@new york"), (-118.2, 34, "Los Angeles", "@los")), pill("THE EARTH IS ROUND", "@shortest")),
 line("Paris once cut off its king's head. Now it gets a new one, from Belgium.", duo(ch("FRA", "NOT AGAIN...", "shock", say_at="@now"), ch("BEL", "WAFFLE?", "smug", say_at="@belgium", hat="crown", hat_at="@new one")), cam(4, 49, 2000)),
 line("And the biggest kingdom of all belongs to Morocco. There are no kings left in South America, so Peru, Colombia, and most of Brazil look across the Atlantic.", rulers("kings", only=["MAR"]), cam(-35, 8, 420, 460), who("MAR", "GOOOAL!", "happy", x=1480, y=690, w=440, h=440, at=0.1, hat="crown", hat_at=0.8, say_at="@brazil"), big("17%", "@biggest", "of all land")),
 # ---- 8 sea
 line("And the last rule is my favorite. Every country owns the ocean closest to it.", sea(0.2, 2.8), cam(-30, 10, 320, 340), title("RULE 8: SHARE THE SEA", 0.2)),
 line("China has one point four billion people, and gets almost nothing. Too many islands in the way. Portugal gets five times more, thanks to the Azores and Madeira.", sea(only=["China", "Portugal"]), cam(45, 32, 330, 350), duo(ch("PRT", "OLÁ!", "smug", say_at="@portugal"), ch("CHN", "HOW?!", "shock", say_at="@five"))),
 line("Kiribati, a country most people have never heard of, owns more ocean than India.", sea(only=["Kiribati"]), cam(-170, 2, 560, 620), who("KIR", "ALL MINE!", "happy", x=960, y=800, w=520, h=300, at=0.1, say_at="@owns")),
 line("Britain is third. France is second, because France still has islands in almost every ocean.", sea(only=[UK, FR]), cam(-60, 0, 320, 330), duo(ch("GBR", "WHAT ISLANDS?", "smug", say_at=0.6), ch("FRA", "OUI.", "smug", say_at="@almost"))),
 line("And America wins, with Hawaii, Alaska, and a handful of tiny dots you could walk across in an afternoon.", sea(only=[US]), cam(-150, 25, 420, 460), who("USA", "OF COURSE!", "happy", x=1480, y=760, w=480, h=340, at=0.1, hat="crown", hat_at=0.5, say_at="@tiny"), big("10%", "@wins", "of the ocean")),
 # ---- outro
 line("So, eight rules, and eight completely different worlds. Big countries vanished. Tiny ones became empires.", rulers("tiny10"), cam(20, 20, 330, 350), trio(ch("KNA", "BOSS!", at=0.1, hat="crown", say_at=1.2), ch("KWT", at=0.25, mood="smug"), ch("LUX", at=0.4))),
 line("The map you grew up with is just one more strange rule. Whoever got there first, and drew the line.", cam(20, 20, 330, 350), rulers("landlocked", 2.5, 2.5), pill("ONE MORE STRANGE RULE", "@strange")),
 line("Which rule is the best for your country, and which one is a disaster? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.", sea(), cam(20, 15, 335, 320), {"text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}),
]

SECTION_STARTS = ("Rule number", "And the last rule", "So, eight rules")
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

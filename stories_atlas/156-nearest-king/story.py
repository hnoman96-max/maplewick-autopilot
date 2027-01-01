"""Every place on land (without Antarctica) given to the nearest capital of a hereditary or royal monarchy (27: GBR NLD BEL LUX DNK SWE NOR ESP MCO LIE MAR JOR SAU BHR QAT ARE KWT OMN BTN THA KHM BRN JPN TON LSO SWZ MYS; Vatican City and Andorra left out; other Commonwealth realms have the same king in London), great-circle distance, calculated 2027-01-01 with build_rulers.py. Morocco 17.3% of land: BRA 89%, PER, COL, VEN 100%. Norway 10.3%: CAN 75%, USA 38%. New York-London 5,572 km (Madrid 5,770), Los Angeles-Oslo 8,577 (Nuku'alofa 8,599), Seattle-Oslo 7,328. Paris-Brussels 262. Moscow-Stockholm 1,225. Beijing-Tokyo 2,098. Islamabad-Thimphu 1,734 (Muscat 1,795), Delhi-Thimphu 1,227. Buenos Aires-Maseru 7,868.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
Z = "kings"
S = [
 line("What if you had to obey the closest king on Earth?", rulers(Z, -0.75, 2.8), one("GBR", "KNEEL!", "smug", w=620, h=800, y=1080, hat="crown", say_at=-0.35), cam(10, 25, 430, 470)),
 line("Twenty-seven countries still have a king, a queen, or an emperor. And the biggest winner is not Britain.", rulers(Z), cam(20, 25, 430, 520), big("27", "@twenty", "royal countries")),
 line("America gets split. New York goes back to London. But Seattle and Hollywood go to Norway.", rulers(Z, only=["GBR", "NOR"]), cam(-97, 36, 680, 720), tags((-74, 40.7, "New York", "@new york"), (-118.2, 34, "Hollywood", "@hollywood"), (-122.3, 47.6, "Seattle", "@seattle")), pill("VIKINGS IN L.A.", "@norway")),
 line("Paris cut off its king's head. Now it gets a new one, from Belgium.", duo(ch("FRA", "NOT AGAIN...", "shock", say_at="@now"), ch("BEL", "WAFFLE?", "smug", say_at="@belgium", hat="crown", hat_at="@new one")), cam(4, 49, 2400)),
 line("Beijing has to listen to the emperor of Japan.", rulers(Z, only=["JPN"]), cam(122, 40, 760, 820), duo(ch("JPN", mood="smug", hat="crown"), ch("CHN", "NO.", "angry", at=0.2, say_at="@japan"))),
 line("India's capital and Pakistan's capital finally share one boss. Tiny Bhutan.", rulers(Z, only=["BTN"]), cam(82, 32, 900, 1000), trio(ch("PAK", mood="shock"), ch("IND", "WHO?!", "shock", at=0.15, say_at="@tiny"), ch("BTN", "HI!", "happy", at="@tiny", hat="crown", say_at="@bhutan"))),
 line("And the winner is Morocco! Its king gets Peru, Colombia, and almost all of Brazil.", rulers(Z, only=["MAR"]), go_to((-7, 32, 1500), (-38, 2, 480), 3.4), who("MAR", "GOOOAL!", "happy", x=800, y=1180, w=440, h=480, at=0.1, hat="crown", hat_at=0.8, say_at="@brazil"), big("17%", "@peru", "of all land")),
 line("So which king do you have to obey now?", rulers(Z), cam(40, 20, 470, 430), trio(ch("GBR", at=0.1, hat="crown"), ch("MAR", "ME?", at=0.25, hat="crown", say_at=0.9), ch("JPN", at=0.4, hat="crown", mood="smug")), title("YOUR NEW KING?")),
]
HOOK = ["OBEY THE", "NEAREST KING!"]
META = meta("What If You Had to Obey the NEAREST KING?", "27 countries still have a king, a queen or an emperor. If every place had to obey the closest one, Hollywood goes to Norway, Paris gets a king from Belgium, and the biggest winner is a surprise. Who is your new king?", "Own calculation: great-circle distance to the capitals of 27 monarchies, Natural Earth map data.", ["what if", "kings", "monarchy", "world map", "morocco", "norway", "country characters"], ["OBEY THE", "NEAREST KING"], (0, 2.4))
I18N = names(es=("¿Y si tuvieras que obedecer al REY más cercano?", "¿Quién sería tu nuevo rey?"), pt=("E se você tivesse que obedecer ao REI mais próximo?", "Quem seria o seu novo rei?"), hi=("अगर आपको सबसे पास के राजा की बात माननी पड़े?", "आपका नया राजा कौन होगा?"), id=("Bagaimana Jika Kamu Harus Patuh pada RAJA Terdekat?", "Siapa raja barumu?"), fr=("Et si tu devais obéir au ROI le plus proche ?", "Qui serait ton nouveau roi ?"), de=("Was, wenn du dem nächsten KÖNIG gehorchen müsstest?", "Wer wäre dein neuer König?"))
go(globals(), "156-nearest-king", emphasis=("king", "winner", "London", "Norway", "Belgium", "Japan", "Bhutan", "Morocco"))

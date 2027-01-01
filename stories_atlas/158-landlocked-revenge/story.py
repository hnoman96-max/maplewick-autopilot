"""Every place on land (without Antarctica) given to the nearest capital of the landlocked countries (44 with Kosovo and Vatican City), great-circle distance, calculated 2027-01-01 with build_rulers.py. Mongolia 17.60 million km2 and Bolivia 17.53 (13.0% each, a virtual tie), Laos 15.0: AUS, IDN, THA 100%. Luxembourg 13.5: CAN 83%, GBR, IRL 100%, New York 6,059 km. Bolivia: MEX, PER, COL 100%, USA 58%; Miami 4,880, Los Angeles 7,718. Mongolia: JPN 99%, KOR, PRK 100%, RUS 54%, Alaska (Anchorage 6,091); Beijing 1,170. Bolivia lost its coast to Chile in the War of the Pacific (1879-1884). Delhi-Kathmandu 801 km.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
Z = "landlocked"
S = [
 line("What if the countries with no ocean took over everything?", rulers(Z, -0.75, 2.8), one("MNG", "BEACH TIME!", "happy", w=900, h=640, y=1090, say_at=-0.35), cam(60, 25, 430, 470)),
 line("Forty-four countries have no coast at all. Today, they get revenge.", rulers(Z), cam(40, 20, 430, 520), big("44", "@forty", "countries, no beach")),
 line("Luxembourg gets London, New York, and most of Canada.", rulers(Z, only=["LUX"]), go_to((-10, 46, 900), (-38, 36, 480), 1.3), who("LUX", "FANCY!", "smug", x=780, y=1260, w=360, h=480, at=0.1, say_at="@canada"), tags((-0.1, 51.5, "London", "@london"), (-74, 40.7, "New York", "@new york"))),
 line("Nepal gets India's capital. And finally, a beach.", rulers(Z, only=["NPL"]), cam(81, 20, 1000, 1100), who("NPL", "SURF'S UP!", "happy", x=780, y=1260, w=460, h=340, at=0.1, say_at="@beach"), tags((77.2, 28.6, "New Delhi", "@india"))),
 line("Laos gets every single kangaroo.", rulers(Z, only=["LAO"]), cam(122, -10, 620, 680), duo(ch("LAO", "SO CUTE!", "happy", say_at="@kangaroo"), ch("AUS", "MATE?!", "shock", at=0.2, say_at="@every"))),
 line("Mongolia takes Japan, Korea, half of Russia, and even Alaska.", rulers(Z, only=["MNG"]), cam(135, 34, 480, 520), who("MNG", "WE'RE BACK!", "smug", x=540, y=1280, w=620, h=340, at=0.1, say_at="@alaska"), big("13%", "@half", "of all land")),
 line("And Bolivia? It lost its coast in a war with Chile. Now it owns Miami, Hollywood, and all of Mexico.", rulers(Z, only=["BOL"]), go_to((-66, -17, 1200), (-90, 12, 520), 2.8), who("BOL", "WORTH IT.", "smug", x=800, y=1230, w=440, h=440, at=0.1, hat="crown", hat_at="@owns", say_at="@mexico"), tags((-80.2, 25.8, "Miami", "@miami"), (-118.2, 34, "Hollywood", "@hollywood"))),
 line("So who just stole your country?", rulers(Z), cam(40, 20, 470, 430), trio(ch("LUX", at=0.1), ch("BOL", "GUESS!", at=0.25, say_at=0.8), ch("MNG", at=0.4, mood="smug")), title("WHO STOLE YOU?")),
]
HOOK = ["COUNTRIES WITH NO SEA", "TAKE REVENGE"]
META = meta("What If Landlocked Countries Took REVENGE?", "44 countries have no coast. If every place on Earth went to the nearest of them, Luxembourg gets New York, Laos gets Australia, and Bolivia gets Hollywood. Who just stole your country?", "Own calculation: great-circle distance to the capitals of 44 landlocked countries, Natural Earth map data.", ["what if", "landlocked", "world map", "mongolia", "bolivia", "luxembourg", "country characters"], ["NO BEACH?", "REVENGE!"], (0, 2.4))
I18N = names(es=("¿Y si los países SIN MAR se vengaran?", "¿Quién se quedó con tu país?"), pt=("E se os países SEM MAR se vingassem?", "Quem ficou com o seu país?"), hi=("अगर बिना समुद्र वाले देश बदला लें?", "आपका देश किसने ले लिया?"), id=("Bagaimana Jika Negara TANPA LAUT Balas Dendam?", "Siapa yang mengambil negaramu?"), fr=("Et si les pays SANS MER se vengeaient ?", "Qui a pris ton pays ?"), de=("Was, wenn Länder OHNE MEER sich rächen?", "Wer hat dein Land bekommen?"))
go(globals(), "158-landlocked-revenge", emphasis=("ocean", "revenge", "London", "beach", "kangaroo", "Alaska", "Bolivia", "stole"))

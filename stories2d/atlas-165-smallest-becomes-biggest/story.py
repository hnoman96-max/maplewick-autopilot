"""194 countries (193 UN members and Vatican City) sorted by area and flipped: the smallest gets the area of the biggest (calculated 2027-01-01, assets/geo/swaps.json "flip"). Vatican City (0.49 km2, 882 residents per vaticanstate.va; CIA about 1,000) gets Russia's 17.1 million km2; Monaco gets Canada; Nauru gets the USA; Tuvalu gets China. Russia gets 0.49 km2 (about 850 m by 1,050 m, 10 minutes on foot); USA gets Nauru's 21 km2 = 8 square miles for about 340 million people. The two in the middle, Eritrea (97th) and Malawi (98th), swap with each other and hardly change.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

G_TO = json.load(open(os.path.join(GEO_DIR, "swaps.json")))
K = {k: AREA.get(G_TO["flip"][k], 2) / v if k in G_TO["flip"] else 1e-6 for k, v in AREA.items() if k != "ATA"}
K["RUS"] = K["CAN"] = K["USA"] = K["CHN"] = 1e-6
S = [
 line("What if the smallest country became the biggest?", rule(K, 0.1, 2.2), one("VAT", "FINALLY!", "happy", w=800, h=740, y=1080, say_at=-0.35, hat="crown", hat_at=-0.3), cam(60, 22, 430, 460)),
 line("America is huge. So it's safe, right? Wrong. It gets eight square miles. For everybody.", one("USA", "I'M FINE.", "smug", w=940, h=620, to=(0.14, "@eight", 1.0), say_at="@so it", mood2=("shock", "@wrong"), say2=("STOP PUSHING!", "@eight")), cam(-97, 38, 620), big("8", "@eight", "square miles", R)),
 line("Vatican City gets the size of Russia. It has fewer than a thousand people. Who's cutting the grass?", duo(ch("VAT", "NOT ME.", "smug", say_at="@grass"), ch("RUS", "MY LAND!", "shock", at=0.15, say_at="@russia")), cam(80, 30, 480)),
 line("Monaco gets the size of Canada. And it still can't find parking.", one("MCO", "VROOM!", "happy", w=900, h=640, scale=0.16, to=(5.5, "@canada", 1.3), say_at="@parking"), cam(-60, 40, 620)),
 line("Tuvalu gets the size of China. Before, you could cycle around it. Now you need a plane.", one("TUV", "WE'RE HUGE!", "shock", w=760, h=820, y=1060, scale=0.2, to=(4.2, "@china", 1.3), say_at="@now"), cam(150, 0, 620)),
 line("And Russia? It's so small, you can walk across it in ten minutes.", one("RUS", "I'M OVER HERE!", "angry", w=940, h=620, to=(0.14, "@small", 1.2), say_at="@walk"), cam(95, 40, 620), big("10 MIN", "@ten", "on foot", R)),
 line("And right in the middle, Eritrea and Malawi just swap. Nobody notices.", duo(ch("ERI", "SAME?", "smug", say_at="@swap"), ch("MWI", "SAME.", "smug", at=0.15, say_at="@nobody")), cam(36, 4, 900)),
 line("So flip your country. Is it a giant now, or a dot?", rule(K), cam(30, 20, 470, 430), title("GIANT OR DOT?")),
]
HOOK = ["SMALLEST", "= BIGGEST"]
META = meta("What If the SMALLEST Country Became the BIGGEST?", "Every country on Earth is flipped: the smallest gets the biggest area, the biggest gets the smallest. Vatican City becomes Russia, Monaco becomes Canada, and America has to fit into eight square miles. Is your country a giant now, or a dot?", "CIA World Factbook and Natural Earth (area); World Bank (population); own ranking of 194 countries.", ["what if", "smallest country", "biggest country", "world map", "vatican city", "russia", "country characters"], ["SMALLEST", "= BIGGEST"], (0, 2.0))
I18N = names(es=("¿Y si el país más PEQUEÑO fuera el más GRANDE?", "¿Tu país es un gigante o un punto?"), pt=("E se o MENOR país virasse o MAIOR?", "O seu país vira um gigante ou um ponto?"), hi=("अगर सबसे छोटा देश सबसे बड़ा बन जाए?", "आपका देश विशाल होगा या एक बिंदु?"), id=("Bagaimana Jika Negara TERKECIL Jadi TERBESAR?", "Negaramu jadi raksasa atau titik?"), fr=("Et si le plus PETIT pays devenait le plus GRAND ?", "Ton pays devient un géant ou un point ?"), de=("Was, wenn das KLEINSTE Land das GRÖSSTE wäre?", "Ist dein Land jetzt ein Riese oder ein Punkt?"))
go(globals(), "165-smallest-becomes-biggest", emphasis=("smallest", "biggest", "Russia", "Canada", "China", "ten", "eight", "swap", "giant"))

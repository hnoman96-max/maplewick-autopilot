"""Hispaniola: Haiti (French and Haitian Creole) and the Dominican Republic (Spanish). Borneo: Indonesia, Malaysia, Brunei. Indonesia also shares New Guinea with Papua New Guinea and Timor with East Timor. Ireland: Ireland and the United Kingdom. Saint Martin: France and the Kingdom of the Netherlands, open border.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("These countries have to share an island. Like roommates who never chose each other.", duo(ch("HTI", "MY SIDE!", "angry", say_at=-0.35, w=520), ch("DOM", "NO, MINE!", "angry", say_at=1.3, w=520)), cam(-71.5, 19, 2400)),
 line("Haiti and the Dominican Republic share one room. But they don't even speak the same language.", duo(ch("HTI", "BONJOUR?", say_at="@don't", say_dur=1.6), ch("DOM", "\u00bfQU\u00c9?", "shock", say_at="@same")), cam(-71.5, 19, 2400)),
 line("Borneo has three roommates. Indonesia, Malaysia, and tiny Brunei.", trio(ch("IDN", at="@indonesia"), ch("MYS", at="@malaysia"), ch("BRN", "I PAY RENT!", "happy", at="@brunei", say_at="@brunei", w=220)), big("3", "@three", "on one island"), cam(114, 1, 1500)),
 line("Indonesia shares two more islands, with Papua New Guinea and with East Timor. It really can't live alone.", one("IDN", "THE MORE,\nTHE MERRIER", "smug", w=960, say_at="@it really"), cam(120, -3, 800)),
 line("Ireland shares with the United Kingdom. Let's not ask who does the dishes.", duo(ch("IRL", "YOUR TURN.", "angry", say_at="@who"), ch("GBR", mood="shock"))),
 line("And on tiny Saint Martin, France and the Netherlands are neighbors in the Caribbean. With no fence at all.", duo(ch("FRA", "NICE BEACH", say_at="@caribbean", say_dur=1.5), ch("NLD", "OUR BEACH", "smug", say_at="@no fence")), cam(-63.05, 18.08, 4200)),
 line("Which country would you pick as a roommate? And which one steals your food?", trio(ch("ITA", at=0.1), ch("USA", "YOU GONNA\nEAT THAT?", at=0.3, say_at="@steals"), ch("MEX", at=0.5, mood="smug")), title("PICK A ROOMMATE"), cam(-40, 25, 480)),
]
HOOK = ["COUNTRIES THAT", "SHARE AN ISLAND"]
META = meta("Countries That Have to SHARE an Island", "Haiti and the Dominican Republic, three countries on Borneo, and France and the Netherlands on one tiny Caribbean beach. Which country would you pick as a roommate?", "CIA World Factbook; Encyclopaedia Britannica.", ["shared islands", "borneo", "hispaniola", "saint martin", "funny geography", "country characters"], ["MY SIDE!", "NO, MINE!"], (0, 1.9))
I18N = names(es=("Países que COMPARTEN una isla", "Haití y República Dominicana, y tres países en Borneo."), pt=("Países que DIVIDEM uma ilha", "Haiti e República Dominicana, e três países em Bornéu."), hi=("देश जो एक ही द्वीप साझा करते हैं", "बोर्नियो पर तीन देश हैं।"), id=("Negara yang BERBAGI Pulau", "Tiga negara ada di Kalimantan."), fr=("Ces pays PARTAGENT une île", "Haïti et la République dominicaine, et trois pays à Bornéo."), de=("Länder, die sich eine INSEL teilen", "Haiti und die Dominikanische Republik, und drei Länder auf Borneo."))
go(globals(), "140-countries-share-an-island")

"""Russia 11% of land; Lesotho is completely inside South Africa; Vatican City about 0.44-0.49 km2, many 18-hole golf courses are larger; Liechtenstein is doubly landlocked; New Zealand is often left off world maps; Nauru 21 km2.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("If countries played hide and seek, who would win?", one("RUS", "YOU CAN'T\nSEE ME!", "smug", w=1040, say_at=-0.35)),
 line("Russia lasts one second. It's eleven percent of all the land on Earth.", one("RUS", "HOW?!", "shock", w=980, say_at=0.8, say_dur=2.0), big("11%", "@eleven", "of all land")),
 line("Lesotho hides inside South Africa. No, really. It's completely inside.", one("ZAF", "WHERE IS HE?", "angry", y=1080, w=940, say_at=0.5, face=(0.36, 0.50)), who("LSO", "SHH!", "shock", x=672, y=1120, w=190, h=190, at=0.9, say_at="@no, really", bub=(150, 300), limbs=False)),
 line("Vatican City hides inside Rome. The whole country is smaller than many golf courses.", one("VAT", "NOBODY\nLOOKS HERE", "happy", w=480, h=480, say_at="@the whole"), cam(12.45, 41.9, 4200)),
 line("Liechtenstein hides so deep, you have to cross two borders just to reach the sea.", one("LIE", "TOO FAR\nFOR YOU?", "smug", h=640, say_at="@just"), big("2 borders", "@two", "to the sea")),
 line("New Zealand has the best trick. People keep leaving it off the world map.", one("NZL", "BEST HIDER\nEVER!", "happy", h=700, mood2=("angry", "@leaving"), say_at="@people")),
 line("But the winner is Nauru. Twenty-one square kilometers, alone in the Pacific. You'd fly right past it.", who("NRU", "STILL HERE!", "happy", w=460, h=460, at=0.5, say_at="@you'd", hat="crown", hat_at="@winner"), big("21 km\u00b2", "@twenty"), cam(166.9, -0.5, 900)),
 line("Where is your country hiding? Type its name, and see who has heard of it.", trio(ch("LUX", at=0.1), ch("ISL", at=0.3, mood="smug"), ch("SMR", at=0.5, mood="shock")), title("FOUND YOU!"), cam(10, 30, 520)),
]
HOOK = ["COUNTRIES PLAY", "HIDE AND SEEK"]
META = meta("If Countries Played HIDE AND SEEK", "Russia is found in one second, Lesotho hides inside South Africa, and New Zealand isn't even on the map. Who wins? The game is made up, the facts are real.", "CIA World Factbook; UN Statistics.", ["hide and seek", "smallest countries", "nauru", "lesotho", "funny geography", "country characters"], ["HIDE", "AND SEEK"], (2, 2.6))
I18N = names(es=("Si los países jugaran al ESCONDITE", "Rusia dura un segundo y Lesoto se esconde dentro de Sudáfrica."), pt=("Se os países brincassem de ESCONDE-ESCONDE", "A Rússia dura um segundo e o Lesoto se esconde dentro da África do Sul."), hi=("अगर देश लुका-छिपी खेलते तो?", "रूस एक सेकंड में पकड़ा जाता है।"), id=("Jika Negara Bermain PETAK UMPET", "Rusia ketahuan dalam satu detik."), fr=("Si les pays jouaient à CACHE-CACHE", "La Russie tient une seconde, le Lesotho se cache dans l'Afrique du Sud."), de=("Wenn Länder VERSTECKEN spielen würden", "Russland hält eine Sekunde durch, Lesotho versteckt sich in Südafrika."))
go(globals(), "135-hide-and-seek")

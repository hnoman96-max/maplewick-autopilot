"""Land borders: Portugal only Spain; South Korea only North Korea (closed border); The Gambia only Senegal; San Marino only Italy (San Marino dates itself to 301, Italy united 1861); Canada only the USA until it split Hans Island with Denmark in 2022; China 14 neighbours.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("Some countries have fourteen neighbors. This one has exactly one.", one("PRT", "JUST ONE?!", "sad", h=860, y=1090, say_at=-0.35)),
 line("Portugal has Spain. That's it. That's the whole list.", duo(ch("PRT", mood="sad"), ch("ESP", "HOLA!", at="@spain", say_at="@that's it")), cam(-4, 40, 2600)),
 line("South Korea only has North Korea. And that door is closed.", duo(ch("KOR", "HELLO?", say_at=0.5, say_dur=1.7), ch("PRK", "NO.", "angry", at="@north", say_at="@closed")), cam(127.5, 38, 3000)),
 line("The Gambia only has Senegal. On the left. On the right. Everywhere.", duo(ch("SEN", "HI AGAIN!", "happy", say_at="@on the right"), ch("GMB", mood="sad", mood2=("angry", "@everywhere"))), cam(-15, 13.5, 2800)),
 line("San Marino is completely surrounded by Italy. But San Marino says it was there first.", duo(ch("ITA", "SINCE WHEN?", "shock", say_at="@but"), ch("SMR", "THE YEAR 301", "smug", w=330, say_at="@first"))),
 line("Canada only had America. Then in twenty twenty-two, it split a tiny island with Denmark. Now it has two!", trio(ch("USA", mood="sad"), ch("CAN", "TWO FRIENDS!", "happy", say_at="@now"), ch("DNK", at="@denmark")), big("2022", "@twenty"), cam(-66, 50, 680)),
 line("Meanwhile, China has fourteen.", one("CHN", "IT'S SO LOUD!", "shock", w=940, say_at="@fourteen"), big("14", "@fourteen", "neighbors")),
 line("How many neighbors does your country have? No googling!", trio(ch("FRA", at=0.1), ch("BRA", at=0.3), ch("IND", at=0.5)), title("NO GOOGLING!"), cam(20, 25, 480)),
]
HOOK = ["COUNTRIES WITH", "ONLY 1 NEIGHBOR"]
META = meta("Countries With Only ONE Neighbor", "Portugal has Spain, The Gambia has Senegal everywhere, and Canada got a second neighbor in 2022. How many neighbors does your country have?", "CIA World Factbook; Government of Canada (Hans Island agreement, 2022).", ["country borders", "neighbors", "portugal spain", "hans island", "gambia senegal", "country characters"], ["ONLY ONE", "NEIGHBOR"], (1, 2.6))
I18N = names(es=("Países con UN solo vecino", "Portugal solo tiene a España."), pt=("Países com UM só vizinho", "Portugal só tem a Espanha."), hi=("देश जिनका सिर्फ़ एक पड़ोसी है", "पुर्तगाल के पास सिर्फ़ स्पेन है।"), id=("Negara dengan SATU Tetangga", "Portugal hanya punya Spanyol."), fr=("Ces pays n'ont qu'UN voisin", "Le Portugal n'a que l'Espagne."), de=("Länder mit nur EINEM Nachbarn", "Portugal hat nur Spanien."))
go(globals(), "141-only-one-neighbor")

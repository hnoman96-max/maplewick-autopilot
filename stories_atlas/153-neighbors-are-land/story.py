"""All land without Antarctica (135.3 million km2 on this map) shared out by number of land neighbours (CIA World Factbook border lists; 629 border ends of 155 countries, so one neighbour = 215,000 km2). USA 2 = 430,000 km2, 95% less than today; Vatican City 1 = 215,000; Luxembourg 3 = 645,000; Austria 8 = 1.72 million, x20; Germany 9 = 1.94 million, x5.4; China and Russia 14 each = 3.01 million, 68% and 82% less than today. No land neighbour: Australia, Japan, New Zealand, Iceland, Madagascar, Philippines... New opening 2027-01-02: Russia 14 = most, tied with China, and loses 82%; Vatican City grows x4,676.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["neighbors"])
S = [
 line("What if countries only got land for having neighbors?", rule(K, 0.1, 2.4), one("AUS", "UH-OH.", "shock", w=820, h=720, y=1080, say_at=-0.35), cam(60, 18, 430, 460)),
 line("Russia has fourteen neighbors. Nobody on Earth has more. So it grows, right? Wrong. It loses eighty-two percent.", one("RUS", "I KNOW EVERYBODY!", "smug", w=960, h=620, y=1080, to=(0.42, "@loses", 1.1), say_at="@nobody", mood2=("shock", "@wrong"), say2=("BUT... WHY?!", "@wrong")), cam(95, 36, 560), big("-82%", "@eighty", col=R)),
 line("No neighbors? No land. Goodbye Australia, Japan, and New Zealand.", trio(ch("AUS", "BYE, MATE!", "sad", say_at="@australia"), ch("JPN", mood="shock", at="@japan"), ch("NZL", "AS USUAL.", "angry", at="@new zealand", say_at="@zealand")), cam(150, -5, 560)),
 line("America has only two. It loses ninety-five percent of its land.", rule(K, 0.5, 2.0, ["USA"], B), cam(-98, 39, 900, 1000), big("-95%", "@ninety", col=R)),
 line("Luxembourg has three. So now it's bigger than America.", sized({"LUX": (290, 1060), "USA": (775, 1120)}, {"LUX": 0.645, "USA": 0.43}, 500, LUX=dict(say="HI, TINY!", say_at="@bigger", mood="smug", at=0), USA=dict(mood="shock", at=0.2)), cam(-30, 45, 900)),
 line("Austria has eight. It grows twenty times bigger. And still no beach.", one("AUT", "ALMOST!", "shock", w=940, h=700, scale=0.24, to=(4.1, "@grows", 1.2), say_at="@still"), cam(14, 47.5, 1500), big("x20", "@twenty")),
 line("But the biggest winner has just one neighbor.", rule(K), cam(40, 20, 430, 460), pill("GUESS WHO", "@just")),
 line("Vatican City! It grows more than four thousand times. Now it's half as big as America.", sized({"VAT": (270, 1120), "USA": (740, 1110)}, {"VAT": 0.215, "USA": 0.43}, 560, VAT=dict(say="SO SPACIOUS!", say_at="@now", mood="smug", hat="crown", hat_at=0.5), USA=dict(mood="shock", at=0.15)), cam(12, 42, 900), big("x4,676", "@four")),
 line("So how many neighbors do you have? Count them, and see if you survive.", rule(K), cam(20, 15, 470, 430), title("DO YOU SURVIVE?")),
]
HOOK = ["NO NEIGHBORS?", "NO LAND!"]
META = meta("What If Every NEIGHBOR Gave You More Land?", "All the land on Earth shared out by how many neighbors each country has. Islands vanish, Luxembourg beats America, and first place is a tie. How many neighbors do you have, and would you survive?", "CIA World Factbook (land boundaries); own calculation with Natural Earth map data.", ["what if", "borders", "neighbors", "world map", "luxembourg", "country characters"], ["NO NEIGHBORS", "= NO LAND"], (0, 0.9))
I18N = names(es=("¿Y si cada VECINO te diera más tierra?", "¿Cuántos vecinos tiene tu país?"), pt=("E se cada VIZINHO desse mais terra?", "Quantos vizinhos o seu país tem?"), hi=("अगर हर पड़ोसी से ज़मीन मिलती?", "आपके देश के कितने पड़ोसी हैं?"), id=("Bagaimana Jika Setiap TETANGGA Memberi Tanah?", "Berapa tetangga negaramu?"), fr=("Et si chaque VOISIN donnait plus de terres ?", "Combien de voisins a ton pays ?"), de=("Was, wenn jeder NACHBAR mehr Land bringt?", "Wie viele Nachbarn hat dein Land?"))
go(globals(), "153-neighbors-are-land", emphasis=('neighbors', 'wrong', 'no', 'two', 'America', 'twenty', 'Vatican', 'survive'))

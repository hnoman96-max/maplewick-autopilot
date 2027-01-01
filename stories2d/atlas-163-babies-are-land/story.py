"""All land without Antarctica (135.3 million km2 on this map) shared out by babies born in a year (World Bank birth rate x population, latest year 2023-2024, 134 million births). India 23.4 million babies = 23.6 million km2, x7.4, Russia today 17.1. China x1.02, the same size as today. Nigeria 7.7 million = 7.8 million km2, Australia today 7.69; more than all of Europe together (6.0 million, Russia included). Australia 295,000 = 298,000 km2, Italy today 301,000. Russia 93% less. Canada 96% less. Vatican City: no births.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["births"])
S = [
 line("What if every new baby made your country bigger?", rule(K, 0.1, 2.4), one("NGA", "WAAAH!", "happy", w=820, h=720, y=1080, say_at=-0.35), cam(50, 20, 430, 460)),
 line("Vatican City has no babies at all. So it's gone.", one("VAT", "FAIR ENOUGH.", "sad", w=620, h=620, y=1080, to=(0.02, "@gone", 0.9), say_at="@no babies"), cam(12.5, 41.9, 3000), big("0", "@no babies", "babies")),
 line("Russia loses ninety-three percent. Canada loses ninety-six.", duo(ch("RUS", "NYET!", "angry", say_at="@percent"), ch("CAN", "TOO COLD!", "sad", at="@canada", say_at="@ninety-six")), cam(0, 32, 470), big("-96%", "@ninety-six", "Canada", R)),
 line("Australia shrinks to the size of Italy.", sized({"AUS": (290, 1100), "ITA": (760, 1090)}, {"AUS": 0.298, "ITA": 0.301}, 620, AUS=dict(say="MATE!", say_at=1.0, mood="shock"), ITA=dict(mood="smug", at=0.2)), cam(80, 0, 480)),
 line("And guess who's as big as Australia was? Nigeria. It has more babies than all of Europe together.", rule(K, 1.9, 1.6, ["NGA"], G), cam(10, 20, 720, 640), big("7.7 MILLION", "@more babies", "babies a year"), who("NGA", "BEAT THAT!", "smug", x=800, y=1260, w=440, h=380, at="@nigeria", say_at="@europe")),
 line("China doesn't change at all. It's exactly the same size.", one("CHN", "PERFECT.", "smug", w=900, h=720, say_at="@exactly"), cam(104, 36, 760), big("x1", "@exactly")),
 line("And the winner is India. Twenty-three million babies a year. Now it's much bigger than Russia ever was.", rule(K, 0.3, 2.0, ["IND"], O), cam(79, 28, 620, 500), who("IND", "NO SLEEP.", "shock", x=800, y=1290, w=420, h=380, at=0.1, hat="crown", hat_at=0.8, say_at="@much"), big("x7", "@bigger")),
 line("So is your country growing up, or shrinking?", rule(K), cam(30, 20, 470, 430), title("GROWING OR SHRINKING?")),
]
HOOK = ["MORE BABIES", "= MORE LAND"]
META = meta("What If Every BABY Made Your Country Bigger?", "All the land on Earth shared out by babies born each year. Russia and Canada nearly vanish, Nigeria beats all of Europe, one giant doesn't change at all, and the winner is seven times bigger. Is your country growing or shrinking?", "World Bank (birth rate and population, latest year); own calculation with Natural Earth map data.", ["what if", "population", "babies", "world map", "india", "nigeria", "country characters"], ["BABIES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si cada BEBÉ hiciera más grande a tu país?", "¿Tu país crece o se encoge?"), pt=("E se cada BEBÊ deixasse o seu país maior?", "O seu país cresce ou encolhe?"), hi=("अगर हर बच्चा आपके देश को बड़ा कर दे?", "आपका देश बढ़ेगा या सिकुड़ेगा?"), id=("Bagaimana Jika Setiap BAYI Memperluas Negaramu?", "Negaramu membesar atau mengecil?"), fr=("Et si chaque BÉBÉ agrandissait ton pays ?", "Ton pays grandit ou rétrécit ?"), de=("Was, wenn jedes BABY dein Land größer macht?", "Wächst oder schrumpft dein Land?"))
go(globals(), "163-babies-are-land", emphasis=("baby", "gone", "Italy", "Nigeria", "Europe", "China", "India", "shrinking"))

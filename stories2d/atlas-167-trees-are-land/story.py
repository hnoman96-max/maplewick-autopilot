"""All land without Antarctica (135.3 million km2 on this map) shared out by forest area (World Bank / FAO, latest year, 41.3 million km2 of forest). Russia 8.33 million km2 of forest (20% of all) = 27.3 million km2, x1.6, more than North America's 24.7. Brazil 4.86 = 15.9 million, x1.9. Finland 225,430 = 739,000 km2, x2.2, metropolitan France 551,000. Suriname 146,742 of about 156,000 km2 of land (94%) is the biggest grower among countries, x3.35. Australia 44% less. Egypt 41 km2 of forest: 99.99% less. Iceland 98% less. Greenland almost no forest.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores2.json")))
K = shares(D["forest"])
S = [
 line("What if trees decided how big your country is?", rule(K, 0.1, 2.2), one("EGY", "TREES? UH-OH.", "shock", w=800, h=740, y=1080, say_at=-0.35), cam(50, 22, 430, 460)),
 line("Brazil has the Amazon. Nobody can beat that. Except, somebody does. Brazil only comes second.", rule(K, 0.3, 1.8, ["BRA"], G), cam(-50, 2, 560, 520), who("BRA", "TOO EASY.", "smug", mood2=("shock", "@except"), say2=("SECOND?!", "@second"), x=800, y=1240, w=420, h=380, at=0.1, say_at="@nobody"), big("2nd", "@second")),
 line("Egypt has pyramids, a river, and almost no forest. It's gone.", one("EGY", "I HAVE PALM TREES!", "sad", w=760, h=760, y=1080, to=(0.05, "@gone", 0.9), say_at="@almost"), cam(30, 27, 1300)),
 line("Iceland loses ninety-eight percent. Lost in a forest there? Just stand up.", one("ISL", "VERY FUNNY.", "angry", w=860, h=640, y=1080, say_at="@just"), cam(-19, 64, 1900), big("-98%", "@ninety", col=R)),
 line("Australia loses almost half. The koalas are not happy.", rule(K, 0.4, 1.6, ["AUS"], R), cam(134, -34, 700, 760), who("AUS", "SORRY, KOALAS!", "sad", x=540, y=1290, w=460, h=360, at=0.1, say_at="@koalas"), big("-44%", "@half", col=R)),
 line("Finland doubles. Now it's bigger than France.", duo(ch("FIN", "SAUNA FOR ALL!", "happy", say_at="@bigger"), ch("FRA", "HOW?!", "shock", at="@bigger", say_at="@france")), cam(15, 52, 1200), big("x2", "@doubles")),
 line("Little Suriname is ninety-four percent forest. No country grows more.", one("SUR", "WHO'S LITTLE?", "smug", h=840, y=1060, scale=0.35, to=(1.84, "@no country", 1.2), say_at="@grows"), cam(-56, 4, 1300), big("x3", "@grows")),
 line("So who beats Brazil? The biggest country of all. Russia has one fifth of the world's forest. So it gets even bigger.", rule(K, 0.4, 2.0, ["RUS"], R), cam(95, 30, 470, 440), who("RUS", "MORE? OKAY.", "smug", x=540, y=1290, w=680, h=360, at=0.1, hat="crown", hat_at=0.6, say_at="@even")),
 line("So does your country have enough trees to survive?", rule(K), cam(30, 20, 470, 430), title("ENOUGH TREES?")),
]
HOOK = ["MORE TREES", "= MORE LAND"]
META = meta("What If TREES Decided How Big Your Country Is?", "All the land on Earth shared out by forest. Egypt is gone, Iceland has to stand up, Finland beats France, and the winner is already the biggest country of all. Does your country have enough trees to survive?", "World Bank / FAO (forest area); own calculation with Natural Earth map data.", ["what if", "trees", "forest", "world map", "russia", "finland", "country characters"], ["TREES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los ÁRBOLES decidieran el tamaño de tu país?", "¿Tu país tiene suficientes árboles?"), pt=("E se as ÁRVORES decidissem o tamanho do seu país?", "O seu país tem árvores suficientes?"), hi=("अगर पेड़ तय करें कि आपका देश कितना बड़ा है?", "क्या आपके देश में काफ़ी पेड़ हैं?"), id=("Bagaimana Jika POHON Menentukan Luas Negaramu?", "Apakah pohon di negaramu cukup?"), fr=("Et si les ARBRES décidaient de la taille de ton pays ?", "Ton pays a-t-il assez d'arbres ?"), de=("Was, wenn BÄUME bestimmen, wie groß dein Land ist?", "Hat dein Land genug Bäume?"))
go(globals(), "167-trees-are-land", emphasis=("trees", "gone", "stand", "half", "France", "forest", "second", "Russia", "survive"))

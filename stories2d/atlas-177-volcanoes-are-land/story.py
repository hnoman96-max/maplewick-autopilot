"""All land without Antarctica (135.3 million km2 on this map) shared out by volcanoes active in about the last 12,000 years (Smithsonian Global Volcanism Program, Holocene list, 76 countries; a shared volcano counts for each). USA 165 = 1st, 83 of them in Alaska (our count by latitude) = 18.4 million km2, x1.9 (Russia today 16.9). Japan 105, without the Kuril Islands. Brazil none. United Kingdom 14, all overseas: Ascension, Tristan da Cunha, Montserrat, South Sandwich Islands... x6. Iceland 35 = 3.9 million km2, x37 (India today 3.17). Tonga 22 with undersea ones = 2.46 million km2, x2,500 (Greenland today 2.17). Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["volcano"])
S = [
 line("What if volcanoes decided how big your country is?", rule(K, 0.1, 2.4), one("ISL", "IT'S GETTING HOT!", "shock", w=900, h=660, y=1090, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Japan has more than a hundred. That has to be the record. Wrong! Somebody has a hundred and sixty-five.", one("JPN", "I'M ON FIRE!", "smug", w=780, h=800, y=1070, say_at="@that", mood2=("shock", "@wrong"), say2=("WHO?!", "@somebody")), cam(138, 37, 1000), big("165", "@sixty", "someone else has", R)),
 line("Brazil has zero. Goodbye, giant of South America.", one("BRA", "NOT EVEN ONE?", "sad", w=860, h=780, y=1070, to=(0.13, "@goodbye", 1.0), say_at="@zero"), cam(-54, -12, 620), big("0", "@zero", "volcanoes", R)),
 line("Britain has fourteen. And not one of them is in Britain. They're all on faraway islands.", one("GBR", "I OWN ISLANDS!", "smug", h=780, y=1050, scale=0.5, to=(2.0, "@fourteen", 1.1), say_at="@faraway"), cam(-2, 53, 1100), big("14", "@fourteen", "volcanoes")),
 line("Iceland grows thirty-seven times. Now it's bigger than India.", duo(ch("ISL", "LAVA YOU!", "happy", at=0.1, say_at="@bigger"), ch("IND", "HOW?!", "shock", w=390, h=400, at="@now", say_at="@india")), cam(20, 34, 480), big("x37", "@thirty")),
 line("And tiny Tonga? Twenty-five hundred times. Now it's bigger than Greenland.", one("TON", "KABOOM!", "happy", w=920, h=680, scale=0.13, to=(7.5, "@twenty", 1.3), say_at="@now"), cam(-175, -20, 1300), big("x2,500", "@twenty")),
 line("So who has the most? About half of them are hiding in the snow.", rule(K), cam(60, 20, 430, 460), pill("GUESS WHO", "@hiding")),
 line("America! Half of its volcanoes are in Alaska. Now it's bigger than Russia was.", rule(K, 0.0, 2.0, ["USA"], B), cam(-105, 40, 540, 470), who("USA", "HOT STUFF!", "happy", x=540, y=1290, w=620, h=380, at=0.1, hat="crown", hat_at=0.5, say_at="@now"), big("165", "@half", "volcanoes")),
 line("So would your country erupt, or just disappear?", rule(K), cam(30, 16, 470, 430), title("ERUPT OR VANISH?")),
]
HOOK = ["MORE VOLCANOES", "= MORE LAND"]
META = meta("What If VOLCANOES Decided How Big Your Country Is?", "All the land on Earth shared out by who has the most volcanoes. Japan does not win, Brazil is gone, tiny Tonga is bigger than Greenland, and half of the winner's volcanoes are hiding in the snow. Would your country erupt or disappear?", "Smithsonian Global Volcanism Program; own calculation with Natural Earth map data.", ['what if', 'volcanoes', 'world map', 'japan', 'iceland', 'tonga', 'country characters'], ['VOLCANOES', '= LAND'], (0, 2.0))
I18N = names(es=("¿Y si los VOLCANES decidieran el tamaño de tu país?", "¿Tu país entraría en erupción o desaparecería?"), pt=("E se os VULCÕES decidissem o tamanho do seu país?", "O seu país entraria em erupção ou sumiria?"), hi=("अगर ज्वालामुखियों से तय हो कि देश कितना बड़ा है?", "आपका देश फटेगा या गायब हो जाएगा?"), id=("Bagaimana Jika GUNUNG BERAPI Menentukan Luas Negaramu?", "Negaramu meletus atau hilang?"), fr=("Et si les VOLCANS décidaient de la taille de ton pays ?", "Ton pays entre en éruption ou disparaît ?"), de=("Was, wenn VULKANE bestimmen, wie groß dein Land ist?", "Bricht dein Land aus oder verschwindet es?"))
go(globals(), "177-volcanoes-are-land", emphasis=("volcanoes", "wrong", "zero", "faraway", "India", "Greenland", "Alaska", "erupt"))

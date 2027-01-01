"""All land without Antarctica (135.3 million km2 on this map) shared out by length of railway (CIA World Factbook, 1.29 million km, 135 countries). USA 293,564 km = 30.8 million km2, Africa today 30.3. China 150,000 = 15.7. Russia 85,494 = 9.0 million, 47% less. Germany 39,379 = 4.13 million, x11.6, India today 3.29. Switzerland 5,296 = 556,000 km2, x14, metropolitan France 551,000. Japan 27,311 = 2.87 million, x7. Iceland, Bhutan and Malta have no railway (also European Environment Agency and worldatlas lists). China's fast lines passed 50,000 km at the end of 2025, more than all other countries together (UIC, WAM; checked 2027-01-01).
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["rail"])
S = [
 line("What if railways decided how big your country is?", rule(K, 0.1, 2.4), one("JPN", "CHOO CHOO!", "happy", w=860, h=740, y=1080, say_at=-0.35), cam(60, 22, 430, 460)),
 line("Russia has the longest railway line on Earth. So it gets the most land, right? Nope. It loses almost half.", rule(K, "@loses", 1.4, ["RUS"], R), cam(95, 32, 470, 490), big("-47%", "@half", col=R), who("RUS", "EASY WIN!", "smug", mood2=("shock", "@nope"), say2=("WAIT, WHAT?!", "@nope"), x=540, y=1290, w=680, h=360, at=0.1, say_at="@so it gets")),
 line("No trains? No land. Goodbye Iceland, Bhutan, and Malta.", trio(ch("ISL", "WE HAVE HORSES!", "sad", say_at="@iceland"), ch("BTN", mood="shock", at=0.15), ch("MLT", "WE'RE TINY!", "angry", at=0.3, say_at="@malta")), cam(20, 40, 620)),
 line("Switzerland grows fourteen times. Now it's bigger than France. And it's on time.", duo(ch("CHE", "09:00.", "smug", say_at="@on time"), ch("FRA", "STRIKE!", "angry", at="@france", say_at="@france")), cam(5, 47, 2000), big("x14", "@fourteen")),
 line("Germany gets bigger than India. But it arrives forty minutes late.", one("DEU", "SORRY FOR THE DELAY.", "sad", w=860, h=820, scale=0.3, to=(3.2, 0.2, 1.4), say_at="@late"), cam(10, 50, 1700), big("x11", "@bigger")),
 line("China comes second. And it has more fast trains than everyone else together.", rule(K, 0.2, 1.8, ["CHN"], R), cam(104, 30, 620, 560), big("2nd", "@second"), who("CHN", "WATCH ME.", "smug", x=540, y=1290, w=460, h=360, at=0.1, say_at="@together")),
 line("But number one is a country where almost everybody drives.", rule(K), cam(50, 25, 470, 500), pill("GUESS WHO", "@almost")),
 line("America! Its tracks are mostly for cargo. And now it's as big as Africa.", rule(K, 0.0, 2.0, ["USA"], B), cam(-97, 22, 560, 450), who("USA", "I DROVE HERE.", "smug", x=540, y=1290, w=620, h=380, at=0.1, hat="crown", hat_at=0.5, say_at="@cargo"), big("23%", "@as big", "of all land")),
 line("So did your country catch the train, or miss it?", rule(K), cam(30, 20, 470, 430), title("CATCH IT OR MISS IT?")),
]
HOOK = ["MORE TRAINS", "= MORE LAND"]
META = meta("What If TRAINS Decided How Big Your Country Is?", "All the land on Earth shared out by length of railway. Iceland is gone, Switzerland beats France, Germany is late, and number one is a country where almost everybody drives. Did your country catch the train or miss it?", "CIA World Factbook (railways, route length); own calculation with Natural Earth map data.", ["what if", "trains", "railway", "world map", "switzerland", "germany", "country characters"], ["TRAINS", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los TRENES decidieran el tamaño de tu país?", "¿Tu país toma el tren o lo pierde?"), pt=("E se os TRENS decidissem o tamanho do seu país?", "O seu país pega o trem ou perde?"), hi=("अगर रेलवे से तय हो कि देश कितना बड़ा है?", "आपके देश की ट्रेन छूटी या मिली?"), id=("Bagaimana Jika KERETA Menentukan Luas Negaramu?", "Negaramu naik kereta atau ketinggalan?"), fr=("Et si les TRAINS décidaient de la taille de ton pays ?", "Ton pays prend le train ou le rate ?"), de=("Was, wenn ZÜGE bestimmen, wie groß dein Land ist?", "Erwischt dein Land den Zug oder verpasst es ihn?"))
go(globals(), "164-trains-are-land", emphasis=("railways", "trains", "half", "Switzerland", "India", "second", "America", "Africa"))

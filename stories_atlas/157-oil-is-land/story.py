"""All land without Antarctica (135.3 million km2 on this map) shared out by proven crude oil reserves (CIA World Factbook, 1.697 trillion barrels, 98 countries). Venezuela 303.8 billion barrels = 24.2 million km2 (South America today 17.8). Kuwait 101.5 = 8.09 million, about 450 times today's size, Australia 7.69. Iran 208.6 = 16.6 million, Russia today 17.1. USA 38.2 = 3.05 million, 68% less. Japan 44 million barrels = 3,500 km2, 99% less. Morocco 684,000 barrels = 54 km2, Manhattan 59. New opening 2027-01-02: Saudi Arabia 258.6 billion barrels = 2nd, x10.7.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["oil"])
S = [
 line("What if your country was only as big as its oil?", rule(K, 0.1, 2.6), one("KWT", "HELLOOO!", "smug", w=800, h=720, y=1080, say_at=-0.35), cam(40, 20, 430, 460)),
 line("Saudi Arabia is basically floating on oil. So it wins, right? Almost! It comes second.", one("SAU", "I'M NUMBER ONE!", "smug", w=880, h=760, y=1080, say_at="@so it", mood2=("shock", "@almost"), say2=("WHO BEAT ME?!", "@second")), cam(45, 24, 800), big("2nd", "@second", col=R)),
 line("America thinks it's rich in oil. It loses two thirds of its land.", rule(K, 0.6, 1.8, ["USA"], B), cam(-98, 39, 880, 940), big("-68%", "@loses", col=R), who("USA", "HEY!", "angry", x=540, y=1290, w=560, h=360, at=0.1, say_at="@thirds")),
 line("Japan loses ninety-nine percent. And Morocco gets so small, it fits inside Manhattan.", duo(ch("JPN", "...", "sad", say_at="@ninety"), ch("MAR", "WHERE AM I?", "shock", at="@morocco", say_at="@fits")), cam(0, 30, 520)),
 line("Kuwait is smaller than New Jersey. Now it's bigger than Australia.", one("KWT", "G'DAY!", "happy", w=900, h=760, scale=0.1, to=(10, "@now", 1.4), say_at="@australia"), cam(47.5, 29, 1500), big("x450", "@bigger")),
 line("But number one is not in the Middle East.", rule(K), cam(45, 25, 560, 600), pill("WHO IS IT?", 0.4)),
 line("It's Venezuela! Now it's bigger than all of South America.", rule(K, 0.1, 1.8, ["VEN"], "#ffd166"), cam(-62, 2, 620, 500), who("VEN", "SURPRISE!", "happy", x=800, y=1230, w=460, h=460, at=0.1, hat="crown", hat_at=0.5, say_at="@now"), big("x27", "@bigger")),
 line("So would your country grow, or disappear?", rule(K), cam(30, 20, 470, 430), title("GROW OR VANISH?")),
]
HOOK = ["MORE OIL", "= MORE LAND"]
META = meta("What If OIL Decided How Big Your Country Is?", "All the land on Earth shared out by oil reserves. America shrinks, Morocco fits inside Manhattan, Kuwait gets bigger than Australia, and number one is not in the Middle East. Would your country grow or disappear?", "CIA World Factbook (crude oil reserves); own calculation with Natural Earth map data.", ["what if", "oil", "world map", "kuwait", "venezuela", "biggest countries", "country characters"], ["OIL", "= LAND"], (0, 2.2))
I18N = names(es=("¿Y si el PETRÓLEO decidiera el tamaño de tu país?", "¿Tu país crecería o desaparecería?"), pt=("E se o PETRÓLEO decidisse o tamanho do seu país?", "O seu país cresceria ou sumiria?"), hi=("अगर तेल से तय हो कि देश कितना बड़ा है?", "आपका देश बढ़ेगा या गायब होगा?"), id=("Bagaimana Jika MINYAK Menentukan Luas Negaramu?", "Negaramu membesar atau hilang?"), fr=("Et si le PÉTROLE décidait de la taille de ton pays ?", "Ton pays grandirait ou disparaîtrait ?"), de=("Was, wenn ÖL bestimmt, wie groß dein Land ist?", "Würde dein Land wachsen oder verschwinden?"))
go(globals(), "157-oil-is-land", emphasis=('oil', 'second', 'two', 'Manhattan', 'Australia', 'not', 'Venezuela', 'disappear'))

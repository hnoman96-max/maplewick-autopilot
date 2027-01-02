"""All land without Antarctica (135.3 million km2 on this map) shared out by number of airports and airfields (CIA World Factbook 2025, 47,180 in 226 countries and territories). USA 16,116 = 34% = 46.2 million km2, Asia today 44.6. Brazil 5,297 = 15.2 million, x1.8, nearly as big as Russia today. Russia 905 = 2.6 million, 85% less. China 552 = 1.58 million, 83% less, Mongolia today 1.56. UK 1,057 = 3.0 million, x12, India today 3.29. Maldives x230. Monaco, San Marino, Liechtenstein, Andorra and Vatican City have no airport. New opening 2027-01-02: China 552 airports = 16th, 83% less.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["airports"])
S = [
 line("What if your country was only as big as its airports?", rule(K, 0.1, 2.6), one("GBR", "FLIGHT DELAYED!", "angry", w=640, h=800, y=1080, say_at=-0.35), cam(40, 20, 430, 460)),
 line("China has over a billion people. So it must have the most airports. Wrong! It loses eighty-three percent.", one("CHN", "ALL ABOARD!", "smug", w=880, h=760, y=1080, to=(0.41, "@loses", 1.1), say_at="@so it", mood2=("shock", "@wrong"), say2=("CANCELLED?!", "@wrong")), cam(104, 34, 700), big("-83%", "@eighty", col=R)),
 line("No airport? You're gone. Goodbye Monaco, Andorra, and Liechtenstein.", trio(ch("MCO", "MY YACHT!", "shock", say_at="@monaco"), ch("AND", mood="sad", at=0.15), ch("LIE", "WE'LL WALK.", "angry", at=0.3, say_at="@liechtenstein")), cam(9, 45, 1800)),
 line("Russia loses eighty-five percent of its land.", rule(K, 0.4, 1.8, ["RUS"], R), cam(95, 32, 470, 490), big("-85%", "@eighty", col=R), who("RUS", "NYET!", "angry", x=540, y=1290, w=680, h=360, at=0.1, say_at="@percent")),
 line("Britain grows twelve times. It's almost the size of India. And it's still raining.", one("GBR", "LOVELY WEATHER.", "smug", h=880, y=1050, scale=0.28, to=(3.5, "@grows", 1.3), say_at="@still"), cam(-2, 54, 1700), big("x12", "@twelve")),
 line("Brazil has more than five thousand airports. Now it's nearly as big as Russia used to be.", rule(K, 0.2, 1.8, ["BRA"], G), cam(-54, -14, 620, 540), big("5,297", "@five", "airports")),
 line("But number one has three times more than Brazil.", rule(K), cam(50, 25, 470, 500), pill("GUESS WHO", 0.5)),
 line("America! Sixteen thousand airports. Now it's bigger than all of Asia.", rule(K, 0.0, 2.0, ["USA"], B), cam(-97, 22, 560, 440), who("USA", "GATE 16,000!", "happy", x=540, y=1290, w=620, h=380, at=0.1, hat="crown", hat_at=0.5, say_at="@airports"), big("34%", "@bigger", "of all land")),
 line("So did your country take off, or crash?", rule(K), cam(20, 20, 470, 430), title("TAKE OFF OR CRASH?")),
]
HOOK = ["MORE AIRPORTS", "= MORE LAND"]
META = meta("What If AIRPORTS Decided How Big Your Country Is?", "All the land on Earth shared out by number of airports and airfields. Monaco is gone, Russia shrinks by 85 percent, and number one ends up bigger than all of Asia. Did your country take off or crash?", "CIA World Factbook (airports, including small airfields); own calculation with Natural Earth map data.", ["what if", "airports", "planes", "world map", "usa", "brazil", "country characters"], ["AIRPORTS", "= LAND"], (0, 2.2))
I18N = names(es=("¿Y si los AEROPUERTOS decidieran el tamaño de tu país?", "¿Tu país despega o se estrella?"), pt=("E se os AEROPORTOS decidissem o tamanho do seu país?", "O seu país decola ou cai?"), hi=("अगर एयरपोर्ट से तय हो कि देश कितना बड़ा है?", "आपका देश उड़ेगा या गिरेगा?"), id=("Bagaimana Jika BANDARA Menentukan Luas Negaramu?", "Negaramu lepas landas atau jatuh?"), fr=("Et si les AÉROPORTS décidaient de la taille de ton pays ?", "Ton pays décolle ou s'écrase ?"), de=("Was, wenn FLUGHÄFEN bestimmen, wie groß dein Land ist?", "Hebt dein Land ab oder stürzt es ab?"))
go(globals(), "160-airports-are-land", emphasis=('airports', 'wrong', 'gone', 'eighty-five', 'twelve', 'five', 'three', 'America'))

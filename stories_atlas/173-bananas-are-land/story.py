"""All land without Antarctica (135.3 million km2 on this map) shared out by bananas grown (FAO 2024 via Our World in Data, 120 countries; plantains not counted). India 37.6 million t = 27.0% = 36.5 million km2 (Africa today 30.3). Ecuador 7.6 million t = 4th, but the biggest exporter with 5.7 million t (FAOSTAT 2024 via FreshPlaza). USA 3,561 t = 3,500 km2, about Rhode Island (4,001 km2 with water, 2,678 km2 land). Russia none. Rwanda x94. Costa Rica x46 = 2.55 million km2 (Algeria today 2.38). Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["banana"])
S = [
 line("What if bananas decided how big your country is?", rule(K, 0.1, 2.4), one("DEU", "I HAVE... NONE.", "shock", w=820, h=780, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Ecuador sells more bananas than anyone. So it wins, right? Wrong. It comes fourth.", one("ECU", "PEEL THE WIN!", "smug", w=820, h=760, y=1070, say_at="@so it", mood2=("shock", "@wrong"), say2=("FOURTH?!", "@fourth")), cam(-78, 0, 1300), big("4th", "@fourth", col=R)),
 line("America loves bananas. But it grows almost none. Now it's about as big as Rhode Island.", one("USA", "MY SMOOTHIE!", "shock", w=920, h=620, to=(0.14, "@now", 1.0), say_at="@rhode"), cam(-80, 36, 700)),
 line("And Russia grows zero. Goodbye, biggest country on Earth.", one("RUS", "IT'S COLD HERE!", "sad", w=940, h=600, to=(0.13, "@goodbye", 1.0), say_at=0.5), cam(95, 34, 560), big("0", "@zero", col=R)),
 line("Rwanda even makes beer from bananas. It gets ninety-four times bigger.", one("RWA", "CHEERS!", "happy", w=880, h=740, scale=0.16, to=(6, "@it gets", 1.3), say_at="@ninety", hat="party", hat_at="@beer"), cam(30, -2, 1300), big("x94", "@ninety")),
 line("Costa Rica grows forty-six times. Now it's bigger than Algeria.", duo(ch("CRI", "PURA VIDA!", "happy", at=0.1, say_at="@forty"), ch("DZA", "I HAVE DATES!", "angry", w=390, h=400, at="@bigger", say_at="@algeria")), cam(-40, 18, 480), big("x46", "@forty")),
 line("Number one grows one in four bananas on Earth. And eats almost all of them.", rule(K), cam(-50, 14, 430, 460), pill("GUESS WHO", "@eats")),
 line("India! Now it's bigger than Africa. That's one giant banana split.", rule(K, 0.0, 2.0, ["IND"], O), cam(80, 6, 460, 430), who("IND", "NO SHARING.", "smug", x=820, y=1260, w=420, h=420, at=0.1, hat="crown", hat_at=0.5, say_at="@banana"), big("27%", "@bigger", "of all land")),
 line("So is your country the banana king, or just the peel?", rule(K), cam(30, 16, 470, 430), title("KING OR PEEL?")),
]
HOOK = ["MORE BANANAS", "= MORE LAND"]
META = meta("What If BANANAS Decided How Big Your Country Is?", "All the land on Earth shared out by who grows the bananas. Ecuador only comes fourth, Russia is gone, Rwanda gets ninety-four times bigger, and number one eats almost all of its own. Is your country the king or the peel?", "FAO banana production 2024 (via Our World in Data); FAOSTAT exports; own calculation with Natural Earth map data.", ["what if", "bananas", "world map", "ecuador", "india", "rwanda", "country characters"], ["BANANAS", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los PLÁTANOS decidieran el tamaño de tu país?", "¿Tu país es el rey o la cáscara?"), pt=("E se as BANANAS decidissem o tamanho do seu país?", "O seu país é o rei ou a casca?"), hi=("अगर केलों से तय हो कि देश कितना बड़ा है?", "आपका देश केलों का राजा है या छिलका?"), id=("Bagaimana Jika PISANG Menentukan Luas Negaramu?", "Negaramu raja pisang atau cuma kulitnya?"), fr=("Et si les BANANES décidaient de la taille de ton pays ?", "Ton pays est le roi ou juste la peau ?"), de=("Was, wenn BANANEN bestimmen, wie groß dein Land ist?", "Ist dein Land der König oder nur die Schale?"))
go(globals(), "173-bananas-are-land", emphasis=("bananas", "fourth", "Rhode", "zero", "ninety-four", "Algeria", "Africa", "king"))

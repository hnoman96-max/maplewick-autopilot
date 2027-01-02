"""All land without Antarctica (135.3 million km2 on this map) shared out by green coffee grown (FAO 2024 via Our World in Data, 79 countries). Brazil 3.39 million t = 30.0% = 40.6 million km2 (Africa today 30.3). Vietnam 2.02 million t = 24.2 million km2, x73 (Russia today 17.1). Ethiopia x6.1. USA 3,817 t = 0.05 million km2, 99.5% less (grown mostly in Hawaii). Italy and Finland: no coffee harvest in FAO data. Finland drinks the most per person, about 12 kg a year (International Coffee Organization; checked 2027-01-02).
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["coffee"])
S = [
 line("What if coffee decided how big your country is?", rule(K, 0.1, 2.4), one("GBR", "BUT... TEA!", "shock", h=800, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Italy runs on espresso. So it wins, right? Nope. It drinks coffee, but it doesn't grow it. It gets nothing.", one("ITA", "TOO EASY.", "smug", w=800, h=780, y=1070, to=(0.13, "@nothing", 0.9), say_at="@so it wins", mood2=("shock", "@nope"), say2=("MAMMA MIA!", "@but it")), cam(12, 40, 1700), big("0", "@it gets", "tons of coffee", R)),
 line("Finland drinks the most coffee per person. It's gone, too. Good morning!", one("FIN", "I CAN'T WAKE UP.", "sad", h=800, y=1070, to=(0.15, "@gone", 0.9), say_at="@good"), cam(20, 50, 1100)),
 line("America grows a little, mostly in Hawaii. It loses ninety-nine percent.", one("USA", "ALOHA?", "shock", w=920, h=620, to=(0.14, "@loses", 1.0), say_at="@ninety"), cam(-120, 30, 700), big("-99%", "@ninety", col=R)),
 line("Ethiopia is where coffee comes from. It gets six times bigger.", one("ETH", "YOU'RE WELCOME.", "smug", w=900, h=760, scale=0.42, to=(2.4, "@gets", 1.1), say_at="@six"), cam(40, 8, 1300), big("x6", "@six")),
 line("Vietnam grows seventy-three times. Now it's bigger than Russia.", duo(ch("VNM", "WHO'S BIG NOW?", "happy", say_at="@bigger"), ch("RUS", "HEY!", "angry", at="@russia", say_at="@russia")), cam(106, 20, 640), big("x73", "@seventy")),
 line("But number one is so big, it could swallow Africa.", rule(K), cam(48, 14, 430, 460), pill("GUESS WHO", "@so big")),
 line("Brazil! It gets thirty percent of all land. And it still can't sleep.", rule(K, 0.0, 2.0, ["BRA"], G), cam(-55, -2, 470, 430), who("BRA", "ONE MORE CUP!", "happy", x=800, y=1250, w=480, h=420, at=0.1, hat="crown", hat_at=0.5, say_at="@still"), big("30%", "@thirty", "of all land")),
 line("So is your country wide awake, or gone?", rule(K), cam(30, 16, 470, 430), title("AWAKE OR GONE?")),
]
HOOK = ["GROW COFFEE", "= GET LAND"]
META = meta("What If COFFEE Decided How Big Your Country Is?", "All the land on Earth shared out by who grows the coffee. Italy gets nothing, Finland can't wake up, Vietnam beats Russia, and number one could swallow Africa. Is your country awake or gone?", "FAO coffee production 2024 (via Our World in Data); International Coffee Organization; own calculation with Natural Earth map data.", ["what if", "coffee", "world map", "italy", "vietnam", "brazil", "country characters"], ["COFFEE", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si el CAFÉ decidiera el tamaño de tu país?", "¿Tu país está despierto o desapareció?"), pt=("E se o CAFÉ decidisse o tamanho do seu país?", "O seu país está acordado ou sumiu?"), hi=("अगर कॉफ़ी से तय हो कि देश कितना बड़ा है?", "आपका देश जागा है या गायब?"), id=("Bagaimana Jika KOPI Menentukan Luas Negaramu?", "Negaramu melek atau hilang?"), fr=("Et si le CAFÉ décidait de la taille de ton pays ?", "Ton pays est réveillé ou disparu ?"), de=("Was, wenn KAFFEE bestimmt, wie groß dein Land ist?", "Ist dein Land hellwach oder weg?"))
go(globals(), "169-coffee-is-land", emphasis=("coffee", "nothing", "gone", "Hawaii", "Russia", "Africa", "thirty", "awake"))

"""All land without Antarctica (135.3 million km2 on this map) shared out by cattle (FAO 2024 via Our World in Data, 192 countries; buffalo not counted). Brazil 238 million (IBGE 238.2 million, population 212.6 million) = 20.4 million km2, x2.4 (Russia today 16.9). India 195 million = 2nd. USA 21% less. Russia 91% less. Ireland 6.3 million (CSO 2023: 7.3 million; about 5.4 million people), x7. Bangladesh x15 = 2.14 million km2 (Mexico today 1.98). Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["cattle"])
S = [
 line("What if cows decided how big your country is?", rule(K, 0.1, 2.4), one("CHE", "MOOO!", "happy", w=900, h=640, y=1090, say_at=-0.35), cam(60, 20, 430, 460)),
 line("India has almost two hundred million. Nobody can beat that, right? Well, somebody does. India comes second.", one("IND", "TOO EASY!", "smug", w=800, h=800, y=1070, say_at="@nobody", mood2=("shock", "@well"), say2=("SECOND?!", "@second")), cam(80, 22, 900), big("2nd", "@second", col=R)),
 line("America runs on burgers. It still loses a fifth of its land.", one("USA", "MY BURGER!", "shock", w=940, h=640, to=(0.79, "@loses", 1.0), say_at="@still"), cam(-98, 38, 700), big("-21%", "@fifth", col=R)),
 line("Russia has plenty of room. But not plenty of cows. It loses ninety-one percent.", one("RUS", "TOO COLD TO MOO.", "sad", w=960, h=600, to=(0.3, "@loses", 1.1), say_at="@but"), cam(95, 34, 560), big("-91%", "@ninety", col=R)),
 line("Ireland has more cows than people. It grows seven times bigger.", one("IRL", "THEY RUN THE PLACE.", "happy", h=800, y=1060, scale=0.4, to=(2.5, "@grows", 1.1), say_at="@more"), cam(-8, 50, 1300), big("x7", "@seven")),
 line("Bangladesh grows fifteen times. Now it's bigger than Mexico.", duo(ch("BGD", "MOOVE OVER!", "happy", at=0.1, say_at="@bigger"), ch("MEX", "AY, CARAMBA!", "shock", w=400, h=400, at="@now", say_at="@mexico")), cam(20, 22, 480), big("x15", "@fifteen")),
 line("Number one has more cows than people, too. And it's famous for barbecue.", rule(K), cam(60, 20, 430, 460), pill("GUESS WHO", "@famous")),
 line("Brazil! Two hundred and thirty-eight million cows. Now it's bigger than Russia was.", rule(K, 0.0, 2.0, ["BRA"], G), cam(-55, -4, 520, 470), who("BRA", "BARBECUE TIME!", "happy", x=800, y=1250, w=480, h=420, at=0.1, hat="crown", hat_at=0.5, say_at="@now"), big("238M", "@two", "cows")),
 line("So does your country have more cows, or more people?", rule(K), cam(30, 16, 470, 430), title("COWS OR PEOPLE?")),
]
HOOK = ["MORE COWS", "= MORE LAND"]
META = meta("What If COWS Decided How Big Your Country Is?", "All the land on Earth shared out by who has the most cows. India only comes second, Ireland has more cows than people, Bangladesh beats Mexico, and number one is famous for its barbecue. Are there more cows or people in your country?", "FAO cattle numbers 2024 (via Our World in Data); IBGE; own calculation with Natural Earth map data.", ['what if', 'cows', 'world map', 'india', 'brazil', 'ireland', 'country characters'], ['COWS', '= LAND'], (0, 2.0))
I18N = names(es=("¿Y si las VACAS decidieran el tamaño de tu país?", "¿En tu país hay más vacas o más personas?"), pt=("E se as VACAS decidissem o tamanho do seu país?", "No seu país há mais vacas ou mais pessoas?"), hi=("अगर गायों से तय हो कि देश कितना बड़ा है?", "आपके देश में गायें ज़्यादा हैं या लोग?"), id=("Bagaimana Jika SAPI Menentukan Luas Negaramu?", "Di negaramu lebih banyak sapi atau orang?"), fr=("Et si les VACHES décidaient de la taille de ton pays ?", "Plus de vaches ou plus d'habitants dans ton pays ?"), de=("Was, wenn KÜHE bestimmen, wie groß dein Land ist?", "Mehr Kühe oder mehr Menschen in deinem Land?"))
go(globals(), "175-cows-are-land", emphasis=("cows", "second", "fifth", "people", "seven", "Mexico", "Brazil", "million"))

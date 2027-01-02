"""All land without Antarctica (135.3 million km2 on this map) shared out by number of time zones, overseas territories counted for their country (IANA time zone database, January 2027, calculated 2027-01-02; 273 in total). France 12 (Guinness World Records, timeanddate.com; without its Antarctic claim) = 6.0 million km2, x9. Russia and USA 11 = 5.5 million km2 (Russia 68% less). United Kingdom 9 = x18 (Pitcairn, Cayman, Bermuda, Falklands, South Georgia, UK, Gibraltar, Cyprus bases, Indian Ocean Territory). China officially 1 = 0.5 million km2, 95% less, the same as Vatican City, India and Nepal. Nepal UTC+5:45, India UTC+5:30.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["zones"])
S = [
 line("What if time zones decided how big your country is?", rule(K, 0.1, 2.4), one("CHN", "WHAT TIME IS IT?", "shock", w=860, h=740, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Russia has eleven time zones. Nobody can beat that. Except, somebody has twelve. Russia loses two thirds.", rule(K, "@loses", 1.3, ["RUS"], R), cam(95, 32, 470, 490), big("12", "@twelve", "time zones"), who("RUS", "EASY WIN!", "smug", mood2=("shock", "@except"), say2=("TWELVE?!", "@twelve"), x=540, y=1290, w=680, h=360, at=0.1, say_at="@nobody")),
 line("China is huge. But it only uses one. So it shrinks ninety-five percent.", one("CHN", "I LIKE IT SIMPLE.", "sad", w=880, h=740, to=(0.23, "@shrinks", 1.1), say_at="@only"), cam(104, 30, 720), big("-95%", "@ninety", col=R)),
 line("Vatican City has one, too. Now they're exactly the same size.", duo(ch("VAT", "TWINS!", "happy", w=390, h=390, at=0.1, say_at="@exactly"), ch("CHN", "NO.", "angry", at=0.25, say_at="@same")), cam(60, 30, 480)),
 line("Nepal's clocks are fifteen minutes ahead of India's. And now it's just as big.", duo(ch("NPL", "YOU'RE LATE.", "smug", at=0.1, say_at="@fifteen"), ch("IND", "ONLY A BIT!", "shock", w=390, h=400, at=0.25, say_at="@and now")), cam(82, 24, 900), big("15 MIN", "@fifteen")),
 line("Britain has nine, mostly thanks to tiny islands. It grows eighteen times.", one("GBR", "TEA TIME. NINE TIMES.", "happy", h=860, y=1070, scale=0.3, to=(3.2, "@grows", 1.2), say_at="@eighteen"), cam(-10, 46, 900), big("x18", "@eighteen")),
 line("So who has twelve? A country you can drive across in one day.", rule(K), cam(20, 20, 430, 460), pill("GUESS WHO", "@drive")),
 line("France! It has islands in almost every ocean. Good morning, and good night.", rule(K, 0.0, 2.0, ["FRA"], B), cam(4, 30, 620, 560), who("FRA", "BONJOUR! BONSOIR!", "smug", x=540, y=1290, w=440, h=360, at=0.1, hat="crown", hat_at=0.5, say_at="@good"), big("x9", "@islands", "bigger")),
 line("So how many time zones does your country have?", rule(K), cam(30, 16, 470, 430), title("HOW MANY ZONES?")),
]
HOOK = ["MORE TIME ZONES", "= MORE LAND"]
META = meta("What If TIME ZONES Decided How Big Your Country Is?", "All the land on Earth shared out by number of time zones. Russia has eleven and still loses, China is suddenly as small as Vatican City, and the winner is a country you can drive across in a day. How many time zones does your country have?", "IANA time zone database; Guinness World Records; timeanddate.com; own calculation with Natural Earth map data.", ["what if", "time zones", "world map", "france", "russia", "china", "country characters"], ["TIME ZONES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los HUSOS HORARIOS decidieran el tamaño de tu país?", "¿Cuántos husos horarios tiene tu país?"), pt=("E se os FUSOS HORÁRIOS decidissem o tamanho do seu país?", "Quantos fusos horários tem o seu país?"), hi=("अगर टाइम ज़ोन से तय हो कि देश कितना बड़ा है?", "आपके देश में कितने टाइम ज़ोन हैं?"), id=("Bagaimana Jika ZONA WAKTU Menentukan Luas Negaramu?", "Negaramu punya berapa zona waktu?"), fr=("Et si les FUSEAUX HORAIRES décidaient de la taille de ton pays ?", "Combien de fuseaux horaires a ton pays ?"), de=("Was, wenn ZEITZONEN bestimmen, wie groß dein Land ist?", "Wie viele Zeitzonen hat dein Land?"))
go(globals(), "170-time-zones-are-land", emphasis=("time", "twelve", "one", "same", "fifteen", "eighteen", "France", "zones"))

"""All land without Antarctica (135.3 million km2 on this map) shared out by average rain in mm a year (FAO via World Bank, 181 countries). Colombia 3,240 mm = wettest, x1.8. United Kingdom 1,220 mm = 74th. Egypt 18 mm = last, 98.9% less. USA 95% less, China 96% less, Russia 98% less. Singapore 2,497 mm = 1.59 million km2, x2,857 (Mongolia today 1.56), about 167 rain days a year (PUB Singapore). Bangladesh x12. Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["rain"])
S = [
 line("What if rain decided how big your country is?", rule(K, 0.1, 2.4), one("IRL", "STILL RAINING.", "sad", h=800, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Britain complains about rain every single day. Finally, it pays off! Except, it only comes seventy-fourth.", one("GBR", "WORTH IT!", "smug", h=800, y=1060, say_at="@finally", mood2=("shock", "@except"), say2=("74TH?!", "@seventy")), cam(-2, 53, 1500), big("74th", "@seventy", col=R)),
 line("America, China, and Russia all lose at least ninety-five percent.", trio(ch("USA", mood="shock", at=0.05), ch("CHN", "WHERE'S MY LAND?", "angry", at="@china", say_at="@lose"), ch("RUS", mood="sad", at="@russia")), cam(100, 22, 430), big("-95%", "@ninety", col=R)),
 line("Egypt comes dead last. All its rain in a whole year is less than two centimeters.", one("EGY", "WHAT'S AN UMBRELLA?", "shock", w=840, h=760, y=1070, to=(0.16, "@less", 1.1), say_at="@all"), cam(30, 27, 1000), big("1.8 CM", "@less", "of rain a year", R)),
 line("In Singapore, it rains almost every second day. Now it's as big as Mongolia.", one("SGP", "I NEED A BOAT!", "happy", w=940, h=640, scale=0.24, to=(4.1, "@now", 1.2), say_at="@mongolia"), cam(104, 2, 1400), big("x2,857", "@now")),
 line("Bangladesh grows almost twelve times. Everybody finally gets some space.", one("BGD", "PERSONAL SPACE!", "happy", h=820, y=1050, scale=0.28, to=(3.5, "@grows", 1.2), say_at="@finally"), cam(90, 24, 1300), big("x12", "@twelve")),
 line("But number one gets more than twice as much rain as Britain. And it's famous for coffee.", rule(K), cam(60, 20, 430, 460), pill("GUESS WHO", "@famous")),
 line("Colombia! The wettest country on Earth. Bring an umbrella. Or a boat.", rule(K, 0.0, 1.6, ["COL"], O), cam(-72, 4, 800, 700), who("COL", "SPLASH!", "happy", x=800, y=1230, w=480, h=480, at=0.1, hat="crown", hat_at=0.5, say_at="@bring"), big("3,240 MM", "@wettest", "of rain a year")),
 line("So is your country soaking wet, or bone dry?", rule(K), cam(30, 16, 470, 430), title("WET OR DRY?")),
]
HOOK = ["MORE RAIN", "= MORE LAND"]
META = meta("What If RAIN Decided How Big Your Country Is?", "All the land on Earth shared out by who gets the most rain. Britain only comes seventy-fourth, Egypt dries out, Singapore is as big as Mongolia, and number one is famous for its coffee. Is your country wet or dry?", "FAO average precipitation (via World Bank); PUB Singapore; own calculation with Natural Earth map data.", ['what if', 'rain', 'world map', 'britain', 'colombia', 'singapore', 'country characters'], ['RAIN', '= LAND'], (0, 2.0))
I18N = names(es=("¿Y si la LLUVIA decidiera el tamaño de tu país?", "¿Tu país está empapado o seco?"), pt=("E se a CHUVA decidisse o tamanho do seu país?", "O seu país está encharcado ou seco?"), hi=("अगर बारिश से तय हो कि देश कितना बड़ा है?", "आपका देश भीगा है या सूखा?"), id=("Bagaimana Jika HUJAN Menentukan Luas Negaramu?", "Negaramu basah kuyup atau kering?"), fr=("Et si la PLUIE décidait de la taille de ton pays ?", "Ton pays est trempé ou tout sec ?"), de=("Was, wenn REGEN bestimmt, wie groß dein Land ist?", "Ist dein Land klatschnass oder staubtrocken?"))
go(globals(), "176-rain-is-land", emphasis=("rain", "seventy-fourth", "ninety-five", "last", "Mongolia", "twelve", "Colombia", "wet"))

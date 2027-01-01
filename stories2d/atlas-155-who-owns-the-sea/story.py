"""Every piece of sea (361 million km2) given to the nearest country, overseas islands counted for their state (Natural Earth 1:10m, great-circle distance, calculated 2027-01-01 with build_sea.py): USA 36.8 million km2 (10.2%), France 35.2, United Kingdom 32.9, Antarctica 28.9, Australia 25.5, Chile 18.8 (25 times its land, 0.756), New Zealand 16.1, Brazil 13.1, Russia 11.1, Portugal 6.1, Kiribati 6.05, India 3.7, China 1.2. French Polynesia alone stretches over an area as large as Europe. This is not the legal 200-mile zone.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
US, FR, UK = "United States of America", "France", "United Kingdom"
S = [
 line("What if every country owned the ocean closest to it?", sea(-0.9, 2.8), one("FRA", "THE SEA?", "smug", w=700, h=700, y=1080, say_at=-0.35), cam(-20, 10, 430, 460)),
 line("You'd think Russia or China wins. Not even close.", duo(ch("RUS", mood="sad", say="COLD."), ch("CHN", "ONLY THIS?", "angry", at=0.2, say_at="@not")), sea(only=["China", "Russia"]), cam(150, 35, 560)),
 line("China gets so little, Portugal has five times more.", duo(ch("PRT", "OLÁ!", "smug", say_at="@portugal"), ch("CHN", "HOW?!", "shock", say_at="@five")), sea(only=["Portugal"]), cam(-20, 36, 640), big("x5", "@five")),
 line("Chile is thin. But it gets twenty-five times more water than land.", sea(only=["Chile"]), cam(-98, -32, 560, 620), who("CHL", "SPLASH!", "happy", x=860, y=1120, w=300, h=760, at=0.1, say_at="@twenty"), big("x25", "@twenty")),
 line("Most people have never heard of Kiribati. It owns more ocean than India.", sea(only=["Kiribati"]), cam(-165, 2, 640, 700), who("KIR", "ALL MINE!", "happy", x=540, y=1250, w=620, h=380, at=0.1, say_at="@owns")),
 line("Third place, Britain. Because it still owns tiny islands all over the world.", sea(only=[UK]), cam(-15, -8, 430, 460), who("GBR", "WHAT ISLANDS?", "smug", x=850, y=1180, w=340, h=560, at=0.1, say_at="@because"), big("3rd", "@third")),
 line("Second place, France. And a lot of its ocean is on the other side of the planet.", sea(only=[FR]), cam(-145, -12, 430, 470), who("FRA", "OUI.", "smug", x=800, y=1200, w=400, h=440, at=0.1, say_at="@other"), big("2nd", "@second")),
 line("And first place? America. Thanks to Hawaii, Alaska, and a lot of tiny dots.", sea(only=[US]), cam(-150, 25, 430, 480), who("USA", "OF COURSE!", "happy", x=760, y=1290, w=520, h=360, at=0.1, hat="crown", hat_at=0.5, say_at="@america"), big("1st", "@first")),
 line("So how much ocean does your country get?", sea(), cam(20, 10, 430, 460), title("YOUR OCEAN?")),
]
HOOK = ["WHO OWNS", "THE OCEAN?"]
META = meta("What If Every Country Owned the OCEAN Next to It?", "Every piece of sea goes to the nearest country, and the winner is not who you think. Portugal beats China, Kiribati beats India, and tiny islands decide everything. This is a what-if, not the legal sea borders. How much ocean would you get?", "Own calculation: great-circle distance to the nearest coast, Natural Earth 1:10m map data.", ["what if", "ocean", "world map", "france", "kiribati", "islands", "country characters"], ["WHO OWNS", "THE OCEAN?"], (0, 2.4))
I18N = names(es=("¿Y si cada país fuera dueño del MAR más cercano?", "¿Cuánto mar tendría tu país?"), pt=("E se cada país fosse dono do MAR mais próximo?", "Quanto mar o seu país teria?"), hi=("अगर हर देश को पास का समुद्र मिल जाए?", "आपके देश को कितना समुद्र मिलेगा?"), id=("Bagaimana Jika Setiap Negara Memiliki LAUT Terdekat?", "Berapa luas laut negaramu?"), fr=("Et si chaque pays possédait l'OCÉAN le plus proche ?", "Combien de mer aurait ton pays ?"), de=("Was, wenn jedem Land das nächste MEER gehört?", "Wie viel Meer bekommt dein Land?"))
go(globals(), "155-who-owns-the-sea", emphasis=("ocean", "Portugal", "water", "India", "Britain", "France", "America"))

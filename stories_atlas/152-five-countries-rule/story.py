"""Every place on land (without Antarctica) given to the nearest capital of the five countries with the most people (World Bank 2024: India 1.451 billion, China 1.409, USA 340 million, Indonesia 283, Pakistan 251), great-circle distance, 0.2 degree cells, calculated 2027-01-01. USA 35.0% of land: CAN 100%, GRL 100%, South America 100%, GBR 97%. PAK 32.6%: 65% of Africa, 80% of Europe without Russia, RUS 38%. CHN 14.5%: RUS 62%. IND 9.0%. IDN 8.9%: AUS 100%. London-Washington 5,898 km, London-Islamabad 6,034; Paris-Islamabad 5,919, Paris-Washington 6,165; Rome-Islamabad 5,288; Moscow-Islamabad 3,654, Moscow-Beijing 5,794.
Free Kokoro voice (queue mode short-free)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

Z = "pop5"
S = [
 line("What if the five countries with the most people ruled the whole world?", rulers(Z, -0.75, 2.8), one("IND", "FINALLY!", "smug", w=760, h=760, y=1070, hat="crown", say_at=-0.35), cam(40, 20, 430, 460)),
 line("Every place goes to the nearest capital. India has the most people. So India wins, right?", rulers(Z), cam(60, 20, 430, 500), pill("INDIA WINS?", "@so india")),
 line("America takes Canada, Greenland, and all of South America.", rulers(Z, only=["USA"]), cam(-75, 15, 440, 470), who("USA", "THANKS!", "smug", x=740, y=1240, w=540, h=400, at=0.1, say_at="@south")),
 line("And Britain. London is now ruled from Washington. Awkward.", duo(ch("USA", "MISS ME?", "smug", say_at="@awkward"), ch("GBR", "NOT AGAIN...", "shock", at="@britain", say_at="@washington")), rulers(Z, only=["USA"]), cam(-35, 46, 700)),
 line("Indonesia takes Australia. Nobody asked the kangaroos.", rulers(Z, only=["IDN"]), cam(128, -14, 720, 780), who("AUS", "MATE?!", "shock", x=560, y=1260, w=560, h=440, at=0.1, say_at="@nobody")),
 line("China takes most of Russia. But Moscow goes to somebody else.", rulers(Z, only=["CHN"]), go_to((110, 48, 620), (62, 54, 640), 3.0), tags((37.6, 55.7, "Moscow", "@moscow")), big("62%", "@most", "of Russia")),
 line("Pakistan! It also gets Paris, Rome, and most of Africa. Almost a third of the planet.", rulers(Z, only=["PAK"]), go_to((68, 32, 760), (35, 28, 480), 3.0), who("PAK", "HELLO, PARIS!", "happy", x=790, y=1210, w=460, h=460, at=0.0, hat="crown", hat_at=0.5, say_at="@paris"), big("33%", "@almost", "of all land")),
 line("And India? Just nine percent. The neighbors got there first.", rulers(Z, only=["IND"]), cam(80, 15, 700, 760), who("IND", "SERIOUSLY?", "angry", x=330, y=1230, w=460, h=480, at=0.1, say_at="@just"), big("9%", "@nine", "of all land")),
 line("So who rules your city now?", rulers(Z), cam(40, 20, 470, 430), trio(ch("USA", at=0.1), ch("PAK", "ME?", at=0.25, say_at=0.8), ch("CHN", at=0.4, mood="smug")), title("WHO RULES YOU?")),
]
HOOK = ["5 COUNTRIES", "RULE THE WORLD"]
META = meta("What If Only 5 Countries RULED the World?", "The five countries with the most people split the planet: every place goes to the nearest of their capitals. America gets Britain back, Pakistan gets Paris, and India gets a surprise. Who rules your city?", "World Bank population 2024; own calculation: great-circle distance to five capitals, Natural Earth map data.", ["what if", "world map", "india", "pakistan", "china", "population", "country characters"], ["ONLY 5", "RULERS"], (0, 2.4))
I18N = names(es=("¿Y si solo 5 países GOBERNARAN el mundo?", "¿Quién manda en tu ciudad?"), pt=("E se só 5 países GOVERNASSEM o mundo?", "Quem manda na sua cidade?"), hi=("अगर सिर्फ़ 5 देश दुनिया पर राज करें?", "आपके शहर पर किसका राज होगा?"), id=("Bagaimana Jika Hanya 5 Negara MENGUASAI Dunia?", "Siapa penguasa kotamu?"), fr=("Et si seulement 5 pays DIRIGEAIENT le monde ?", "Qui dirige ta ville ?"), de=("Was, wenn nur 5 Länder die Welt REGIEREN?", "Wer regiert deine Stadt?"))
go(globals(), "152-five-countries-rule", emphasis=("five", "India", "Britain", "Australia", "Moscow", "Pakistan", "nine", "city"))

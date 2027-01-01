"""Every place on land (without Antarctica) given to the nearest capital of the ten smallest countries: VAT, MCO, NRU, TUV, SMR, LIE, MHL, KNA, MDV, MLT (great-circle distance, 0.2 degree cells, calculated 2027-01-01). KNA 26.6% of all land: USA 84%, CAN 74%, all of South America. MDV 22.9%: IND 100%, CHN 89%, PAK 100%. MLT 18.9%: 72% of Africa. LIE 14.6%: RUS 66%, GBR 100%, DEU 100%. NRU: AUS 89%. VAT last with 0.2%, only 38% of Italy. Saint Kitts and Nevis 46,843 people (World Bank 2024). Liechtenstein has no army since 1868. Nauru: ring road about 19 km.
Free Kokoro voice (queue mode short-free)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

Z = "tiny10"
S = [
 line("What if the ten smallest countries took over the whole world?", rulers(Z, -0.75, 2.8), one("LIE", "MINE!", "smug", w=620, h=800, y=1080, hat="crown", say_at=-0.35), cam(15, 25, 430, 470)),
 line("Every place goes to the closest one. And the winner is a country most people can't find on a map.", rulers(Z), cam(-10, 20, 430, 520), pill("WHO WINS?", "@winner")),
 line("Liechtenstein doesn't even have an army. Now it owns most of Russia.", rulers(Z, only=["LIE"]), go_to((20, 50, 1100), (85, 52, 640), 3.2), who("LIE", "PRIVET!", "smug", x=300, y=1180, w=420, h=480, at=0.1, say_at="@owns"), big("66%", "@owns", "of Russia")),
 line("You can drive around all of Nauru in half an hour. Now it rules Australia.", rulers(Z, only=["NRU"]), go_to((166, -4, 1000), (150, -20, 760), 2.6), who("NRU", "G'DAY!", "happy", x=760, y=1210, w=430, h=430, at=0.1, say_at="@rules")),
 line("The Maldives gets India, Pakistan, and most of China. That's about three billion new neighbors.", rulers(Z, only=["MDV"]), cam(88, 24, 640, 700), big("3 BILLION", "@three", "new people"), tags((73.5, 4.2, "Maldives", 0.2))),
 line("Malta takes most of Africa.", rulers(Z, only=["MLT"]), cam(18, 8, 620, 680), who("MLT", "PIZZA?", "shock", x=330, y=1230, w=460, h=380, at=0.1, say_at=0.7)),
 line("And Vatican City comes last. It can't even keep Italy.", rulers(Z, only=["VAT"], rest=70), cam(13, 42.3, 3000, 3300), who("VAT", "OH, COME ON!", "angry", x=770, y=1230, w=420, h=420, at=0.1, say_at="@can't"), big("0.2%", "@last", "of the world")),
 line("The winner is Saint Kitts and Nevis! Forty-seven thousand people. And they own Brazil, Canada, and most of America.", rulers(Z, only=["KNA"]), go_to((-62.7, 17.3, 2600), (-80, 20, 500), 3.4), who("KNA", "WHO, US?!", "shock", x=760, y=1150, w=480, h=560, at=0.1, hat="crown", hat_at=0.9, say_at="@forty"), big("27%", "@own", "of all land")),
 line("So who's your new boss?", rulers(Z), cam(40, 20, 470, 430), trio(ch("LIE", at=0.1), ch("KNA", "WELCOME!", at=0.25, hat="crown", say_at=0.9), ch("NRU", at=0.4, mood="smug")), title("YOUR NEW BOSS?")),
]
HOOK = ["10 TINY COUNTRIES", "RULE THE WORLD"]
META = meta("What If the 10 SMALLEST Countries Ruled the World?", "Every place on Earth goes to the nearest of the ten smallest countries. Liechtenstein gets most of Russia, Nauru gets Australia, and the winner is a country most people can't find. Who would be your new boss?", "Own calculation: great-circle distance to ten capitals, Natural Earth map data; World Bank population 2024.", ["what if", "smallest countries", "world map", "saint kitts and nevis", "liechtenstein", "country characters"], ["10 TINY", "BOSSES"], (0, 2.4))
I18N = names(es=("¿Y si los 10 países MÁS PEQUEÑOS gobernaran el mundo?", "¿Quién sería tu nuevo jefe?"), pt=("E se os 10 MENORES países governassem o mundo?", "Quem seria o seu novo chefe?"), hi=("अगर 10 सबसे छोटे देश दुनिया पर राज करें?", "आपका नया बॉस कौन होगा?"), id=("Bagaimana Jika 10 Negara TERKECIL Menguasai Dunia?", "Siapa bos barumu?"), fr=("Et si les 10 PLUS PETITS pays dirigeaient le monde ?", "Qui serait ton nouveau chef ?"), de=("Was, wenn die 10 KLEINSTEN Länder die Welt regieren?", "Wer wäre dein neuer Chef?"))
go(globals(), "150-ten-smallest-rule", emphasis=("smallest", "winner", "Russia", "Australia", "billion", "last", "boss"))

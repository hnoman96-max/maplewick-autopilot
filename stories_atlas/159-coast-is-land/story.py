"""All land without Antarctica (135.3 million km2 on this map) shared out by length of coast (CIA World Factbook, 182 coasts, 733,000 km in all; coast lengths depend on how finely you measure). Canada 202,080 km = 37.3 million km2, Africa today 30.3. Indonesia 54,716. Russia 37,653 = 6.9 million, 59% less. Philippines 36,289 = 6.7 million, x21. Japan 29,751 = 5.5 million, x14. Norway 25,148 = 4.6 million, x11.6; India today 3.29. USA 19,924 = 3.7 million, 61% less. DR Congo 37 km = 6,800 km2, 99.7% less. Mongolia, Kazakhstan, Switzerland and the other landlocked countries: nothing. New opening 2027-01-02: Australia 25,760 km = 6th, 39% less.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["coast"])
S = [
 line("What if your country was only as big as its beach?", rule(K, 0.1, 2.6), one("NOR", "SUNBURN!", "happy", w=700, h=800, y=1080, say_at=-0.35), cam(40, 20, 430, 460)),
 line("Australia is basically one giant beach. Easy win, right? Nope. It comes sixth. And it shrinks!", one("AUS", "SURF'S UP!", "smug", w=880, h=760, y=1080, to=(0.62, "@shrinks", 0.9), say_at="@easy", mood2=("shock", "@nope"), say2=("NO WAY, MATE!", "@sixth")), cam(134, -26, 620), big("6th", "@sixth", col=R)),
 line("No coast? No country. Goodbye Mongolia, Switzerland, and Kazakhstan.", trio(ch("MNG", "HEY!", "shock", say_at="@mongolia"), ch("CHE", "WE HAVE LAKES!", "sad", at=0.15, say_at="@switzerland"), ch("KAZ", mood="angry", at=0.3)), cam(60, 40, 620)),
 line("D.R. Congo is huge. But its coast is so short, it loses ninety-nine percent.", rule(K, "@loses", 1.2, ["COD"], O), cam(22, -3, 1250, 1350), big("-99%", "@ninety", col=R), tags((12.4, -6.0, "37 km of coast", "@coast"))),
 line("America loses more than half. Even Norway is bigger now.", duo(ch("NOR", "HA!", "smug", say_at="@even"), ch("USA", "NORWAY?!", "shock", at=0.1, say_at="@bigger")), cam(-35, 48, 700), big("-61%", "@half", "USA", R)),
 line("The Philippines grows twenty times. Seven thousand islands finally pay off.", one("PHL", "ISLAND LIFE!", "happy", h=860, y=1060, scale=0.22, to=(4.5, "@grows", 1.3), say_at="@finally"), cam(122, 12, 1500), big("x20", "@twenty")),
 line("But one country has more coast than the next four put together.", rule(K), cam(60, 25, 470, 500), pill("WHO IS IT?", "@next")),
 line("Canada! Now it's bigger than all of Africa. And it's very, very sorry.", rule(K, 0.0, 2.0, ["CAN"], R), cam(-95, 30, 540, 460), who("CAN", "SORRY!", "sad", x=540, y=1270, w=640, h=420, at=0.1, hat="crown", hat_at=0.5, say_at="@sorry"), big("28%", "@bigger", "of all land")),
 line("So how big is your country now? Or did it just vanish?", rule(K), cam(20, 20, 470, 430), title("BIG OR GONE?")),
]
HOOK = ["MORE BEACH", "= MORE LAND"]
META = meta("What If Your BEACH Decided How Big Your Country Is?", "All the land on Earth shared out by length of coast. Mongolia vanishes, Norway beats America, and one country has more coast than the next four put together. How big is yours now?", "CIA World Factbook (coastline); own calculation with Natural Earth map data.", ["what if", "coastline", "world map", "canada", "norway", "philippines", "country characters"], ["BEACH", "= LAND"], (0, 2.2))
I18N = names(es=("¿Y si tu COSTA decidiera el tamaño de tu país?", "¿Tu país crece o desaparece?"), pt=("E se o LITORAL decidisse o tamanho do seu país?", "O seu país cresce ou some?"), hi=("अगर समुद्र तट से तय हो कि देश कितना बड़ा है?", "आपका देश बढ़ेगा या गायब होगा?"), id=("Bagaimana Jika PANTAI Menentukan Luas Negaramu?", "Negaramu membesar atau hilang?"), fr=("Et si la CÔTE décidait de la taille de ton pays ?", "Ton pays grandit ou disparaît ?"), de=("Was, wenn die KÜSTE bestimmt, wie groß dein Land ist?", "Wächst dein Land oder verschwindet es?"))
go(globals(), "159-coast-is-land", emphasis=('beach', 'sixth', 'no', 'ninety-nine', 'Norway', 'twenty', 'Canada', 'vanish'))

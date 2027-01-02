"""All land without Antarctica (135.3 million km2 on this map) shared out by UNESCO World Heritage Sites (UNESCO list, whc.unesco.org, January 2027; shared sites count for every country). Italy 62 = 6.1 million km2, x20; China 61; France 56; Germany 55 (also Guinness World Records, September 2026). Egypt 7 = 32% less. USA 27 = 72% less. Greece 21 = x14. Vatican City 2 = x4,269; the whole state is a World Heritage Site. The art of the Neapolitan pizza maker is on UNESCO's intangible heritage list since 2017. Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["unesco"])
S = [
 line("What if famous places decided how big your country is?", rule(K, 0.1, 2.4), one("PER", "MACHU PICCHU!", "happy", h=800, w=800, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Egypt has the pyramids. Nobody can beat that. Except, it only has seven World Heritage Sites. So it shrinks.", one("EGY", "I'M A LEGEND.", "smug", w=820, h=700, y=1080, to=(0.55, "@shrinks", 1.0), say_at="@nobody", mood2=("shock", "@except"), say2=("COUNT AGAIN!", "@seven")), cam(30, 24, 1200), big("7", "@seven", "sites", R)),
 line("America has the Grand Canyon. It still loses more than seventy percent.", one("USA", "BUT IT'S GRAND!", "sad", w=920, h=620, to=(0.5, "@loses", 1.1), say_at="@loses"), cam(-97, 36, 640), big("-72%", "@seventy", col=R)),
 line("All of Vatican City is a World Heritage Site. It gets four thousand times bigger.", one("VAT", "BLESS YOU ALL.", "happy", w=820, h=740, scale=0.14, to=(7, "@it gets", 1.3), say_at="@four"), cam(12.5, 41.9, 2400), big("x4,000", "@four")),
 line("Greece grows fourteen times. Careful, that rock is two thousand years old.", one("GRC", "DON'T SIT THERE!", "angry", w=860, h=760, scale=0.28, to=(3.5, "@grows", 1.2), say_at="@careful"), cam(23, 38, 1600), big("x14", "@fourteen")),
 line("China has sixty-one. And it loses first place by just one.", one("CHN", "ONE MORE WALL!", "angry", w=880, h=740, say_at="@loses"), cam(104, 30, 720), big("61", "@sixty", "sites")),
 line("So who has sixty-two? Here's a hint. It looks like a boot.", rule(K), cam(20, 20, 430, 460), pill("GUESS WHO", "@hint")),
 line("Italy! Almost twenty times bigger. Even making pizza is on a UNESCO list.", rule(K, 0.0, 2.0, ["ITA"], G), cam(27, 26, 620, 560), who("ITA", "NO PINEAPPLE!", "smug", x=820, y=1270, w=390, h=400, at=0.1, hat="crown", hat_at=0.5, say_at="@pizza"), big("x20", "@twenty")),
 line("So what's the most famous place in your country?", rule(K), cam(30, 16, 470, 430), title("YOUR FAMOUS PLACE?")),
]
HOOK = ["FAMOUS PLACES", "= MORE LAND"]
META = meta("What If FAMOUS PLACES Decided How Big Your Country Is?", "All the land on Earth shared out by UNESCO World Heritage Sites. Egypt shrinks, Vatican City gets four thousand times bigger, China misses first place by one, and the winner looks like a boot. What is the most famous place in your country?", "UNESCO World Heritage List (January 2027); Guinness World Records; own calculation with Natural Earth map data.", ["what if", "world heritage", "world map", "italy", "egypt", "china", "country characters"], ["FAMOUS PLACES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los LUGARES FAMOSOS decidieran el tamaño de tu país?", "¿Cuál es el lugar más famoso de tu país?"), pt=("E se os LUGARES FAMOSOS decidissem o tamanho do seu país?", "Qual é o lugar mais famoso do seu país?"), hi=("अगर मशहूर जगहों से तय हो कि देश कितना बड़ा है?", "आपके देश की सबसे मशहूर जगह कौन सी है?"), id=("Bagaimana Jika TEMPAT TERKENAL Menentukan Luas Negaramu?", "Apa tempat paling terkenal di negaramu?"), fr=("Et si les LIEUX CÉLÈBRES décidaient de la taille de ton pays ?", "Quel est le lieu le plus célèbre de ton pays ?"), de=("Was, wenn BERÜHMTE ORTE bestimmen, wie groß dein Land ist?", "Was ist der berühmteste Ort in deinem Land?"))
go(globals(), "174-famous-places-land", emphasis=("famous", "seven", "seventy", "thousand", "fourteen", "sixty-two", "pizza", "place"))

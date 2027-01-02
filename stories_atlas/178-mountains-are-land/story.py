"""All land without Antarctica (135.3 million km2 on this map) shared out by the height of each country's highest point (Wikipedia, List of elevation extremes by country, 191 countries). China and Nepal 8,849 m (Everest, height agreed by both in December 2020) = 2.29 million km2 each: Nepal x16, China 76% less. Switzerland 4,634 m = 33rd. Denmark 170.86 m (Eiffel Tower 330 m), 4% less than today. Russia 5,642 m, 91% less. Liechtenstein 2,599 m = 0.67 million km2 (France in Europe 0.64). Bhutan 7,570 m = x47; Bhutan has banned climbing its highest mountains since 1994, all mountaineering since 2003. Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["peak"])
S = [
 line("What if your highest mountain decided how big your country is?", rule(K, 0.1, 2.4), one("NLD", "I HAVE A HILL!", "shock", h=780, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Switzerland is basically one big mountain. Easy win, right? Not even close. It comes thirty-third.", one("CHE", "TOP OF THE WORLD!", "smug", w=900, h=660, y=1080, say_at="@easy", mood2=("shock", "@not even"), say2=("33RD?!", "@thirty")), cam(8, 47, 1900), big("33rd", "@thirty", col=R)),
 line("Denmark's highest hill is only half as tall as the Eiffel Tower. But it stays almost the same size.", one("DNK", "STILL COUNTS!", "happy", w=760, h=800, y=1070, say_at="@but"), cam(10, 56, 1500), big("171 METERS", "@half", "highest point")),
 line("Russia's mountains are huge. But so is Russia. It loses ninety-one percent.", one("RUS", "NOT FAIR!", "angry", w=960, h=600, to=(0.3, "@loses", 1.1), say_at="@ninety"), cam(70, 46, 560), big("-91%", "@ninety", col=R)),
 line("Liechtenstein is smaller than most cities. Now it's as big as France.", duo(ch("LIE", "BONJOUR!", "smug", w=400, h=620, at=0.1, say_at="@now"), ch("FRA", "PARDON?!", "shock", at="@as big", say_at="@france")), cam(8, 47, 1400), big("x4,500", "@now")),
 line("Bhutan doesn't let anybody climb its mountains. It grows forty-seven times.", one("BTN", "NO CLIMBING!", "smug", w=940, h=560, scale=0.3, to=(3.3, "@grows", 1.2), say_at="@climb"), cam(90, 27, 1500), big("x47", "@forty")),
 line("And first place is a tie. Two countries share the very same mountain.", rule(K), cam(20, 20, 430, 460), pill("GUESS WHO", "@share")),
 line("Nepal and China! Mount Everest is right on the border. So now, they're exactly the same size.", sized({"NPL": (290, 1120), "CHN": (790, 1090)}, {"NPL": 2.29, "CHN": 2.29}, 255, NPL=dict(say="SHARE?", say_at="@so now", mood="happy", hat="crown", hat_at=0.4), CHN=dict(say="EXCUSE ME?", say_at="@exactly", mood="shock", at=0.15, hat="crown", hat_at=0.6)), cam(86, 29, 900), big("8,849 M", "@mount")),
 line("So what's the highest mountain in your country?", rule(K), cam(30, 16, 470, 430), title("HOW HIGH?")),
]
HOOK = ["HIGH MOUNTAIN", "= MORE LAND"]
META = meta("What If Your HIGHEST MOUNTAIN Decided How Big Your Country Is?", "All the land on Earth shared out by the highest point of every country. Switzerland only comes thirty-third, Liechtenstein is as big as France, and first place is a tie between two countries that share one mountain. How high is the highest mountain in your country?", "Wikipedia, List of elevation extremes by country; own calculation with Natural Earth map data.", ['what if', 'mountains', 'world map', 'everest', 'switzerland', 'nepal', 'country characters'], ['MOUNTAINS', '= LAND'], (0, 2.0))
I18N = names(es=("¿Y si tu MONTAÑA más alta decidiera el tamaño de tu país?", "¿Cuál es la montaña más alta de tu país?"), pt=("E se a MONTANHA mais alta decidisse o tamanho do seu país?", "Qual é a montanha mais alta do seu país?"), hi=("अगर सबसे ऊँचे पहाड़ से तय हो कि देश कितना बड़ा है?", "आपके देश का सबसे ऊँचा पहाड़ कौन सा है?"), id=("Bagaimana Jika GUNUNG Tertinggi Menentukan Luas Negaramu?", "Apa gunung tertinggi di negaramu?"), fr=("Et si ta plus haute MONTAGNE décidait de la taille de ton pays ?", "Quelle est la plus haute montagne de ton pays ?"), de=("Was, wenn der höchste BERG bestimmt, wie groß dein Land ist?", "Wie heißt der höchste Berg in deinem Land?"))
go(globals(), "178-mountains-are-land", emphasis=("mountain", "thirty-third", "Eiffel", "ninety-one", "France", "tie", "Everest", "highest"))

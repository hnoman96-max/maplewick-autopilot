"""All land without Antarctica (135.3 million km2 on this map) shared out by cocoa beans grown (FAO 2024 via Our World in Data, 58 countries). Ivory Coast 1.89 million t = 36% = 48.9 million km2, x150 (Asia today 44.6). Switzerland, Belgium, Germany and the United Kingdom: none. Mexico 28,450 t, 63% less; people on its Pacific coast drank cacao as early as 1900 BC (Powis et al., Antiquity). Ecuador x40 = 10.4 million km2 (Canada today 9.99). Ghana x57 = 13.7 million km2 (Europe about 10.2). Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["cocoa"])
S = [
 line("What if chocolate decided how big your country is?", rule(K, 0.1, 2.4), one("BEL", "MMM... TRUFFLES!", "happy", w=860, h=720, y=1090, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Switzerland is the king of chocolate. So this is over already. Nope! It doesn't grow a single cocoa bean.", one("CHE", "SWEET VICTORY!", "smug", w=900, h=660, y=1080, to=(0.15, "@single", 1.0), say_at="@so this", mood2=("shock", "@nope"), say2=("I ONLY MELT IT!", "@nope")), cam(8, 47, 1900), big("0", "@single", "cocoa beans", R)),
 line("Belgium? Gone. Germany? Gone. Britain? You guessed it.", trio(ch("BEL", "MY PRALINES!", "sad", say_at="@belgium"), ch("DEU", mood="shock", at="@germany"), ch("GBR", "NOT MY BISCUITS!", "angry", at="@britain", say_at="@guessed")), cam(6, 51, 1300)),
 line("In Mexico, people drank chocolate almost four thousand years ago. It still loses more than half.", one("MEX", "WE STARTED THIS!", "angry", w=940, h=640, to=(0.5, "@loses", 1.1), say_at="@still"), cam(-102, 24, 900), big("-63%", "@half", col=R)),
 line("Ecuador grows forty times. Now it's bigger than Canada.", duo(ch("ECU", "HELLO UP THERE!", "happy", at=0.1, say_at="@bigger"), ch("CAN", "SORRY, WHAT?", "shock", w=400, h=400, at="@now", say_at="@canada")), cam(-85, 20, 480), big("x40", "@forty")),
 line("Ghana grows fifty-seven times. Now it could fit all of Europe inside.", one("GHA", "COME ON IN!", "happy", h=820, y=1050, scale=0.18, to=(5.5, "@grows", 1.3), say_at="@fit"), cam(-1, 8, 1300), big("x57", "@fifty")),
 line("But number one grows more than a third of all the cocoa on Earth.", rule(K), cam(90, 20, 430, 460), pill("GUESS WHO", "@third")),
 line("Ivory Coast! Now it's bigger than Asia. Please don't leave it in the sun.", rule(K, 0.0, 2.0, ["CIV"], O), cam(-4, 10, 470, 430), who("CIV", "I'M MELTING!", "happy", x=800, y=1260, w=440, h=430, at=0.1, hat="crown", hat_at=0.5, say_at="@please"), big("36%", "@bigger", "of all land")),
 line("So does your country grow chocolate, or just eat it?", rule(K), cam(30, 16, 470, 430), title("GROW IT OR EAT IT?")),
]
HOOK = ["CHOCOLATE", "= LAND"]
META = meta("What If CHOCOLATE Decided How Big Your Country Is?", "All the land on Earth shared out by who grows the cocoa. Switzerland gets nothing, Belgium is gone, Ecuador beats Canada, and number one is bigger than Asia. Does your country grow chocolate or just eat it?", "FAO cocoa bean production 2024 (via Our World in Data); Antiquity; own calculation with Natural Earth map data.", ['what if', 'chocolate', 'world map', 'switzerland', 'ivory coast', 'ghana', 'country characters'], ['CHOCOLATE', '= LAND'], (0, 2.0))
I18N = names(es=("¿Y si el CHOCOLATE decidiera el tamaño de tu país?", "¿Tu país cultiva chocolate o solo se lo come?"), pt=("E se o CHOCOLATE decidisse o tamanho do seu país?", "O seu país planta cacau ou só come chocolate?"), hi=("अगर चॉकलेट से तय हो कि देश कितना बड़ा है?", "आपका देश कोको उगाता है या बस चॉकलेट खाता है?"), id=("Bagaimana Jika COKELAT Menentukan Luas Negaramu?", "Negaramu menanam kakao atau cuma makan cokelat?"), fr=("Et si le CHOCOLAT décidait de la taille de ton pays ?", "Ton pays cultive le cacao ou il mange juste le chocolat ?"), de=("Was, wenn SCHOKOLADE bestimmt, wie groß dein Land ist?", "Baut dein Land Kakao an oder isst es nur Schokolade?"))
go(globals(), "179-chocolate-is-land", emphasis=("chocolate", "single", "gone", "four", "Canada", "Europe", "Asia", "eat"))

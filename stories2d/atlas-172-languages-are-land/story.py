"""All land without Antarctica (135.3 million km2 on this map) shared out by established living languages (Ethnologue 22nd edition, 2019, via Wikipedia; immigrant languages not counted). Papua New Guinea 845 = 12.5 million km2, x25 (Canada today 10.0), about 10 million people (World Bank). Indonesia 719, Nigeria 531, India 453 (4th). Russia 115 = 1.7 million km2, 90% less. USA 219 = 3.2 million km2, 66% less. Nepal 142 = x14. Vanuatu 110 = x107, about 330,000 people, the most languages per person in the world (Wikipedia, Languages of Vanuatu). Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["lang"])
S = [
 line("What if languages decided how big your country is?", rule(K, 0.1, 2.4), one("CHE", "I HAVE FOUR!", "happy", w=900, h=700, y=1090, say_at=-0.35), cam(60, 20, 430, 460)),
 line("India has more than four hundred languages. So it wins, right? Nope. It only comes fourth.", one("IND", "NAMASTE, WINNERS!", "smug", w=860, h=780, y=1070, say_at="@so it", mood2=("shock", "@nope"), say2=("FOURTH?!", "@fourth")), cam(80, 20, 900), big("4th", "@fourth", col=R)),
 line("Russia has more than a hundred. And it still loses ninety percent.", rule(K, "@loses", 1.3, ["RUS"], R), cam(95, 32, 470, 490), big("-90%", "@ninety", col=R), who("RUS", "NO WORDS.", "sad", x=540, y=1290, w=680, h=360, at=0.1, say_at="@ninety")),
 line("America has about two hundred. But it loses two thirds.", one("USA", "WHAT'S UP, Y'ALL?", "shock", w=920, h=620, to=(0.58, "@loses", 1.1), say_at="@loses"), cam(-97, 36, 640), big("-66%", "@two thirds", col=R)),
 line("Nepal grows fourteen times. Even the mountains have an accent.", one("NPL", "HELLO... ECHO...", "happy", w=940, h=620, scale=0.28, to=(3.6, "@grows", 1.2), say_at="@even"), cam(84, 26, 1300), big("x14", "@fourteen")),
 line("Vanuatu has only three hundred thousand people. And more than a hundred languages! It gets a hundred times bigger.", one("VUT", "SAY THAT AGAIN?", "shock", h=800, w=800, y=1050, scale=0.36, to=(2.7, "@it gets", 1.0), say_at="@more"), cam(168, -10, 1100), big("x100", "@hundred times")),
 line("Number one has eight hundred languages. And most people can't find it on a map.", rule(K), cam(110, 12, 430, 460), pill("GUESS WHO", "@most")),
 line("Papua New Guinea! Now it's bigger than Canada. Good luck with the homework.", rule(K, 0.0, 2.0, ["PNG"], G), cam(140, -17, 620, 560), who("PNG", "GOOD MORNING x 800!", "happy", x=540, y=1290, w=560, h=340, at=0.1, hat="crown", hat_at=0.5, say_at="@good"), big("x25", "@bigger")),
 line("So how many languages do you speak?", rule(K), cam(30, 16, 470, 430), title("HOW MANY DO YOU SPEAK?")),
]
HOOK = ["MORE LANGUAGES", "= MORE LAND"]
META = meta("What If LANGUAGES Decided How Big Your Country Is?", "All the land on Earth shared out by number of languages. India only comes fourth, Russia loses ninety percent, little Vanuatu gets a hundred times bigger, and number one speaks more than eight hundred languages. How many do you speak?", "Ethnologue 22nd edition (established languages); World Bank (population); own calculation with Natural Earth map data.", ["what if", "languages", "world map", "papua new guinea", "india", "vanuatu", "country characters"], ["LANGUAGES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si los IDIOMAS decidieran el tamaño de tu país?", "¿Cuántos idiomas hablas?"), pt=("E se os IDIOMAS decidissem o tamanho do seu país?", "Quantos idiomas você fala?"), hi=("अगर भाषाओं से तय हो कि देश कितना बड़ा है?", "आप कितनी भाषाएँ बोलते हैं?"), id=("Bagaimana Jika BAHASA Menentukan Luas Negaramu?", "Kamu bisa berapa bahasa?"), fr=("Et si les LANGUES décidaient de la taille de ton pays ?", "Combien de langues parles-tu ?"), de=("Was, wenn SPRACHEN bestimmen, wie groß dein Land ist?", "Wie viele Sprachen sprichst du?"))
go(globals(), "172-languages-are-land", emphasis=("languages", "fourth", "ninety", "fourteen", "hundred", "Canada", "homework", "speak"))

"""Slovakia and Slovenia: an unnamed Slovene ambassador told the New York Times in 2004 that staff met at least monthly to exchange misdirected mail. UN 2025: Nigeria about 237 million, Niger about 28 million. Dominica about 66,000-72,000 people. Kinshasa and Brazzaville face each other across the Congo River. "No kangaroos in Austria" is a common souvenir shirt.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("You have definitely mixed up these two.", duo(ch("SVK", "WRONG ONE!", "angry", say_at=-0.35), ch("SVN", "AGAIN?!", "shock", say_at=1.0))),
 line("Slovakia and Slovenia. An ambassador once said their embassies meet every month, just to swap lost mail.", duo(ch("SVK", "THIS IS YOURS.", "smug", say_at="@every month"), ch("SVN", mood="happy")), pill("MONTHLY MAIL SWAP", "@every")),
 line("Niger and Nigeria are neighbors. But Nigeria has about eight times more people.", duo(ch("NER", mood="sad"), ch("NGA", "IT'S CROWDED!", "happy", say_at="@about")), big("8x", "@eight", "more people"), cam(8, 14, 1000)),
 line("Greenland is mostly ice. And Iceland is mostly not. Thanks a lot, Vikings.", duo(ch("GRL", "BRRR.", "sad", say_at="@ice"), ch("ISL", "OOPS.", "smug", say_at="@thanks"))),
 line("Dominica is not the Dominican Republic. It has only about seventy thousand people.", duo(ch("DOM", mood="shock"), ch("DMA", "NOT MY\nBROTHER", "angry", w=380, say_at="@only")), cam(-66, 17, 1700)),
 line("There are two countries called Congo. Their capitals stare at each other across a river.", duo(ch("COD", "I'M CONGO.", say_at="@called"), ch("COG", "NO, I AM.", "angry", say_at="@stare"))),
 line("And Austria sells souvenir shirts that say: no kangaroos in Austria.", one("AUT", "ZERO\nKANGAROOS!", "angry", w=940, say_at="@no kangaroos")),
 line("Which two do you always mix up? We won't judge. Much.", trio(ch("SVK", at=0.1), ch("NER", at=0.3), ch("COG", at=0.5, mood="smug")), title("BE HONEST"), cam(15, 25, 500)),
]
HOOK = ["COUNTRIES YOU", "ALWAYS MIX UP"]
META = meta("Countries You ALWAYS Mix Up", "Slovakia or Slovenia? Niger or Nigeria? Two Congos? Which two do you always mix up?", "The New York Times (2004), quoted by Now I Know; UN World Population Prospects 2024; CIA World Factbook.", ["countries you mix up", "slovakia slovenia", "niger nigeria", "austria australia", "two congos", "country characters"], ["WRONG", "COUNTRY!"], (0, 1.7))
I18N = names(es=("Países que SIEMPRE confundes", "¿Eslovaquia o Eslovenia? ¿Níger o Nigeria?"), pt=("Países que você SEMPRE confunde", "Eslováquia ou Eslovênia? Níger ou Nigéria?"), hi=("देश जिनमें आप हमेशा गड़बड़ करते हैं", "स्लोवाकिया या स्लोवेनिया?"), id=("Negara yang SELALU Tertukar", "Slovakia atau Slovenia?"), fr=("Ces pays que tu confonds TOUJOURS", "Slovaquie ou Slovénie ? Niger ou Nigeria ?"), de=("Länder, die du IMMER verwechselst", "Slowakei oder Slowenien? Niger oder Nigeria?"))
go(globals(), "143-countries-you-mix-up")

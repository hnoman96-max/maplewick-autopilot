"""All land without Antarctica (135.3 million km2 on this map) shared out by men's FIFA World Cup titles, 23 tournaments 1930-2026: Brazil 5, Germany 4, Italy 4, Argentina 3, Uruguay 2, France 2, Spain 2 (2010, and 2026: beat Argentina 1-0 on July 19, 2026, NPR), England 1. One title = 5.88 million km2. England 130,000 km2 x45; Uruguay 3.39 million people (World Bank 2024), 11.8 million km2 > USA 9.8; Argentina 17.6 > Russia 17.1; Italy 23.5 = about 78 times; Brazil 29.4, Africa 30.3. Netherlands lost the finals of 1974, 1978 and 2010. England stands on the map as the United Kingdom.
Free Kokoro voice (queue mode short-free)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

K = shares({"BRA": 5, "DEU": 4, "ITA": 4, "ARG": 3, "URY": 2, "FRA": 2, "ESP": 2, "GBR": 1})
T = {"BRA": 29.4, "DEU": 23.5, "ITA": 23.5, "ARG": 17.6, "URY": 11.8, "FRA": 11.8, "ESP": 11.8, "ENG": 5.9}
LEFT = {k: (1.0 if k in ("BRA", "DEU", "ITA", "ARG", "URY", "FRA", "ESP", "GBR") else 1e-6) for k in K}
EIGHT = {"ENG": (130, 660), "ESP": (390, 640), "FRA": (690, 650), "URY": (950, 680), "BRA": (230, 1030), "DEU": (610, 1000), "ITA": (900, 1060), "ARG": (400, 1335)}
OCEAN = cam(-28, 10, 1100)
S = [
 line("What if you could only own land by winning the World Cup?", rule(LEFT, 0.1, 2.0), one("BRA", "FIVE TIMES!", "smug", w=860, h=760, y=1080, hat="crown", say_at=-0.35), cam(0, 20, 430, 450)),
 line("Only eight countries have ever won it. So everyone else disappears.", sized(EIGHT, T, 50), OCEAN, big("8", "@eight", "countries left")),
 line("The Netherlands lost three finals. Three! It gets nothing.", one("NLD", "DON'T.", "sad", h=760, y=1100, say_at="@three!"), big("0", "@nothing", "km²")),
 line("England has one trophy. That's still enough to grow forty-five times bigger.", one("ENG", "IT'S COMING\nHOME!", "happy", h=860, y=1060, scale=0.2, to=(4.6, "@still", 1.4), say_at="@forty"), cam(-2, 53, 2100), big("x45", "@forty")),
 line("Uruguay has fewer people than Los Angeles. But two trophies, so it's bigger than the United States.", duo(ch("URY", "BOO!", "smug", say_at="@bigger", hat="party", hat_at="@two"), ch("USA", "HOW?!", "shock", at=0.2, say_at="@united")), cam(-75, 5, 560)),
 line("Argentina has three. Now it's bigger than Russia.", sized({"ARG": (250, 1050), "RUS": (725, 1090)}, {"ARG": 17.6, "RUS": 17.1}, 88, ARG=dict(say="VAMOS!", say_at="@now"), RUS=dict(mood="shock")), OCEAN),
 line("Germany and Italy both have four. Italy grows more than seventy times.", duo(ch("DEU", "FOUR.", "smug", say_at=0.3), ch("ITA", "MAMMA MIA!", "shock", say_at="@seventy")), cam(11, 46, 1900), big("x78", "@seventy")),
 line("And Brazil has five. So it's almost as big as all of Africa.", rule(K, 0.1, 2.0, ["BRA"], G), go_to((-54, -12, 700), (-25, -4, 470), 2.6), pill("BRAZIL = AFRICA", "@almost")),
 line("China, India, and the United States? Zero.", trio(ch("CHN", at=0), ch("IND", at=0.15, mood="sad"), ch("USA", "WE CALL IT\nSOCCER.", "angry", at=0.3, say_at="@zero"), row=True), big("0", "@zero")),
 line("Does your country still exist? If not, who wins the next one?", sized(EIGHT, T, 50), OCEAN, title("DO YOU EXIST?")),
]
HOOK = ["WORLD CUP TITLES", "= LAND"]
META = meta("What If World Cup Wins Were LAND?", "All the land on Earth shared out by men's World Cup titles, after 23 tournaments. Only eight countries survive: Uruguay ends up bigger than the United States and Brazil is almost as big as Africa. Does your country still exist?", "FIFA World Cup winners 1930-2026; own calculation with Natural Earth map data; World Bank population 2024.", ["world cup", "football", "what if", "world map", "brazil", "argentina", "country characters"], ["WORLD CUP", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si ganar el Mundial diera TIERRA?", "¿Tu país todavía existe?"), pt=("E se ganhar a Copa desse TERRA?", "O seu país ainda existe?"), hi=("अगर वर्ल्ड कप जीतने पर ज़मीन मिलती?", "क्या आपका देश बचेगा?"), id=("Bagaimana Jika Juara Piala Dunia Dapat TANAH?", "Apakah negaramu masih ada?"), fr=("Et si gagner la Coupe du monde donnait des TERRES ?", "Ton pays existe-t-il encore ?"), de=("Was, wenn WM-Titel LAND wären?", "Gibt es dein Land noch?"))
go(globals(), "151-world-cup-land", emphasis=("World Cup", "disappears", "nothing", "bigger", "Africa", "Zero", "exist"))

"""Part 2 of 133 (viewers asked for the official names). Land (135.3 million km2 on this map) shared out by letters in the official English long name (CIA World Factbook conventional long form, 194 countries, 3,514 letters; one letter = 38,500 km2). United Kingdom of Great Britain and Northern Ireland 45 letters = 1.74 million km2, x7. Democratic Republic of Sao Tome and Principe 38, x966. Democratic People's Republic of Korea 32 = 1.24 million, x10. United States of America 21 = 812,000, 91% less. Russian Federation 17, 96% less. Canada 6, 98% less. Japan and Nepal 5, the shortest. China 22 > USA 21.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["official"])
S = [
 line("You asked for it. What if we count the full official names?", rule(K, 0.1, 2.4), one("PRK", "FULL NAME? OH YES.", "smug", w=760, h=760, y=1080, say_at=-0.35), cam(60, 20, 430, 460)),
 line("One letter is one piece of land. And most countries have been hiding a lot of letters.", rule(K), cam(20, 20, 430, 480), pill("1 LETTER = 1 PIECE", "@letter")),
 line("North Korea is really the Democratic People's Republic of Korea. Thirty-two letters. It grows ten times.", one("PRK", "VERY DEMOCRATIC.", "smug", w=860, h=780, scale=0.32, to=(3.1, "@thirty", 1.3), say_at="@grows"), cam(127, 40, 1700), big("x10", "@ten")),
 line("China has twenty-two letters. The United States of America has twenty-one. One letter less!", duo(ch("CHN", "COUNT AGAIN.", "smug", say_at="@one letter"), ch("USA", "ADD A 'THE'!", "angry", at="@the united", say_at="@less")), cam(150, 35, 480), big("22 vs 21", "@twenty-one", "letters")),
 line("Canada's official name is just Canada. Six letters. It loses ninety-eight percent.", one("CAN", "SORRY, THAT'S IT.", "sad", w=940, h=720, to=(0.16, "@loses", 1.3), say_at="@ninety"), cam(-96, 46, 620), big("-98%", "@ninety", col=R)),
 line("Nepal and Japan are last. Five letters each.", duo(ch("NPL", "STILL TALLER.", "smug", say_at=1.4), ch("JPN", "TOO SHORT!", "shock", at=0.15, say_at="@five")), cam(110, 30, 620), big("5", "@five", "letters")),
 line("And the winner? The United Kingdom of Great Britain and Northern Ireland. Forty-five letters!", one("GBR", "OUT OF BREATH!", "happy", h=880, y=1060, scale=0.4, to=(2.5, "@great", 1.6), say_at="@forty", hat="crown", hat_at="@forty"), cam(-3, 54, 1700), big("45", "@forty", "letters")),
 line("So what's your country's full name? Count it, and write the number.", rule(K), cam(20, 20, 470, 430), title("HOW MANY LETTERS?")),
]
HOOK = ["FULL NAME", "= YOUR LAND"]
META = meta("Longest OFFICIAL Name Gets the Most Land (Part 2)", "You asked for it: all the land on Earth shared out by the letters in every country's full official name. North Korea grows ten times, Canada almost vanishes, and the winner has 45 letters. How many letters does your country have?", "CIA World Factbook (conventional long form in English); own count of 194 countries; Natural Earth map data.", ["what if", "country names", "official names", "world map", "united kingdom", "north korea", "country characters"], ["FULL NAME", "= LAND"], (0, 2.0))
I18N = names(es=("El nombre OFICIAL más largo gana más tierra (parte 2)", "¿Cuántas letras tiene tu país?"), pt=("O nome OFICIAL mais longo ganha mais terra (parte 2)", "Quantas letras tem o seu país?"), hi=("सबसे लंबा आधिकारिक नाम, सबसे ज़्यादा ज़मीन (भाग 2)", "आपके देश के नाम में कितने अक्षर हैं?"), id=("Nama RESMI Terpanjang Dapat Tanah Terluas (Bagian 2)", "Berapa huruf nama negaramu?"), fr=("Le nom OFFICIEL le plus long gagne le plus de terres (partie 2)", "Combien de lettres a ton pays ?"), de=("Der längste OFFIZIELLE Name bekommt das meiste Land (Teil 2)", "Wie viele Buchstaben hat dein Land?"))
go(globals(), "162-official-names-land", emphasis=("official", "letter", "Democratic", "China", "Canada", "Japan", "winner", "full"))

"""194 countries in alphabetical order of their short English names; first in the alphabet gets the biggest area (calculated 2027-01-01, assets/geo/swaps.json "alpha"). Afghanistan gets Russia, Albania (2nd) gets Canada (about 332 times bigger on this map), Algeria gets the USA, Andorra (4th, about 82,000 people) gets China, Australia (9th) gets Kazakhstan (no ocean coast). United Kingdom gets Seychelles, United States gets Malta, Zimbabwe (last) gets Vatican City. Rwanda is the only one that gets its own size back.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

G_TO = json.load(open(os.path.join(GEO_DIR, "swaps.json")))
K = {k: AREA.get(G_TO["alpha"][k], 2) / v if k in G_TO["alpha"] else 1e-6 for k, v in AREA.items() if k != "ATA"}
S = [
 line("What if the alphabet decided who gets the most land?", rule(K, 0.1, 2.2), one("ALB", "A! A! A!", "happy", h=820, y=1080, say_at=-0.35), cam(55, 22, 430, 460)),
 line("The letter A gets the most. Easy win for America! Except, it's the United States. With a U. So it gets Malta.", one("USA", "A! THAT'S ME!", "happy", w=960, h=640, to=(0.16, "@malta", 1.0), say_at="@easy", mood2=("shock", "@except"), say2=("CALL ME 'AMERICA'!", "@with a")), big("U", "@with a", col=R), cam(14, 36, 2400)),
 line("Afghanistan goes first. So it gets Russia. And Algeria gets America's land.", duo(ch("AFG", "FIRST!", "happy", say_at=0.8), ch("DZA", "HOWDY!", "smug", at="@algeria", say_at="@america")), cam(50, 30, 480)),
 line("Little Albania is second. It gets Canada. That's over three hundred times bigger!", one("ALB", "THANKS, MOM!", "happy", h=900, y=1060, scale=0.14, to=(7, "@canada", 1.5), say_at="@three"), cam(-80, 40, 620), big("x300+", "@three")),
 line("Andorra gets China. It only has eighty thousand people. Everyone gets a mountain.", one("AND", "ECHO... ECHO...", "shock", w=820, h=760, say_at="@everyone"), cam(104, 36, 760)),
 line("Australia gets Kazakhstan. So now it has no ocean. None.", one("AUS", "MY SURFBOARD!", "sad", w=860, h=760, say_at="@none"), cam(67, 46, 1100)),
 line("The United Kingdom has the same problem. It gets the Seychelles. At least it's sunny.", one("GBR", "WORTH IT.", "smug", h=880, y=1060, to=(0.3, "@gets", 1.2), say_at="@least", hat="party", hat_at="@sunny"), cam(55, -5, 1400)),
 line("Dead last is Zimbabwe. It gets Vatican City.", one("ZWE", "I HATE SCHOOL.", "sad", w=860, h=780, to=(0.12, "@vatican", 1.0), say_at="@city"), cam(12.5, 41.9, 3000)),
 line("So what letter does your country start with? Did it win?", trio(ch("PAK", at=0.1, mood="shock"), ch("BRA", "B IS GOOD!", at=0.25, say_at=0.9), ch("VNM", mood="sad", at=0.4)), title("WHAT'S YOUR LETTER?"), cam(20, 20, 440)),
]
HOOK = ["A = HUGE", "Z = TINY"]
META = meta("What If Land Was Handed Out in ALPHABETICAL Order?", "A gets the most, Z gets almost nothing. Afghanistan gets Russia, little Albania gets Canada, and the United States finds out that U is a terrible letter. What letter does your country start with?", "CIA World Factbook and Natural Earth (area); own ranking of 194 countries by short English name.", ["what if", "alphabet", "countries in alphabetical order", "world map", "albania", "united states", "country characters"], ["A = HUGE", "Z = TINY"], (0, 2.0))
I18N = names(es=("¿Y si la tierra se repartiera por orden ALFABÉTICO?", "¿Con qué letra empieza tu país en inglés?"), pt=("E se a terra fosse dada em ordem ALFABÉTICA?", "Com que letra começa o seu país em inglês?"), hi=("अगर ज़मीन वर्णमाला के क्रम से बँटे?", "अंग्रेज़ी में आपके देश का पहला अक्षर क्या है?"), id=("Bagaimana Jika Tanah Dibagi Menurut ABJAD?", "Huruf pertama negaramu apa?"), fr=("Et si les terres étaient données par ordre ALPHABÉTIQUE ?", "Par quelle lettre commence ton pays en anglais ?"), de=("Was, wenn Land nach dem ALPHABET verteilt würde?", "Mit welchem Buchstaben beginnt dein Land auf Englisch?"))
go(globals(), "166-alphabet-land", emphasis=("alphabetical", "Russia", "Canada", "China", "ocean", "terrible", "Malta", "last", "letter"))

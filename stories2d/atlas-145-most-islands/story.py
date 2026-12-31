"""Island counts as compiled by WorldAtlas: Sweden 267,570 (about 984 inhabited), Norway 239,057, Finland 178,947, Canada 52,455, Indonesia about 17,500. Counts depend on what is called an island.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("Which country has the most islands? You're about to get it wrong.", one("IDN", "ME,\nOBVIOUSLY.", "smug", w=1040, say_at=-0.35)),
 line("Indonesia has about seventeen thousand. That sounds like a lot. It's not even close.", one("IDN", "EXCUSE ME?!", "smug", w=980, mood2=("shock", "@it's not"), say_at="@it's not"), big("17,000", "@seventeen", "islands")),
 line("Canada has more than fifty-two thousand. Still not enough.", one("CAN", "SORRY!", "sad", w=860, y=1110, say_at="@still"), big("52,000", "@fifty", "islands")),
 line("Finland has about a hundred and eighty thousand. Where does it even keep them?", one("FIN", "IN THE LAKES!", "happy", h=760, y=1120, say_at="@where"), big("180,000", "@hundred", "islands")),
 line("Norway has around two hundred and forty thousand. So close.", one("NOR", "SO CLOSE!", "angry", h=760, y=1120, say_at="@so close"), big("240,000", "@two hundred", "islands")),
 line("But the winner is Sweden. More than two hundred and sixty-seven thousand islands.", one("SWE", "SURPRISE!", "happy", h=720, y=1140, hat="crown", hat_at="@sweden", say_at="@more"), big("267,000", "@two hundred", "islands")),
 line("And people live on fewer than one in two hundred of them. The rest are just showing off.", one("SWE", "ANYONE\nWANT ONE?", "smug", h=740, y=1120, say_at="@the rest"), big("1 in 200", "@one in", "has people")),
 line("Who did you guess? And how many islands does your country have?", trio(ch("PHL", at=0.1), ch("GRC", "WHAT ABOUT\nME?", "sad", at=0.3, say_at=1.5), ch("JPN", at=0.5)), title("YOUR GUESS?"), cam(80, 25, 480)),
]
HOOK = ["WHO HAS THE", "MOST ISLANDS?"]
META = meta("The Country With the MOST Islands (Not Indonesia)", "Indonesia has about 17,000 islands and it isn't even close. The winner has more than 267,000. Counts depend on what you call an island.", "WorldAtlas island counts; Statistics Sweden.", ["most islands", "sweden islands", "indonesia islands", "country ranking", "geography quiz", "country characters"], ["MOST", "ISLANDS?"], (0, 1.8))
I18N = names(es=("El país con MÁS islas (no es Indonesia)", "El ganador tiene más de 267.000 islas."), pt=("O país com MAIS ilhas (não é a Indonésia)", "O vencedor tem mais de 267 mil ilhas."), hi=("सबसे ज़्यादा द्वीप किस देश में हैं?", "इंडोनेशिया नहीं! विजेता के पास 2,67,000 से ज़्यादा हैं।"), id=("Negara dengan Pulau TERBANYAK (Bukan Indonesia)", "Pemenangnya punya lebih dari 267.000 pulau."), fr=("Le pays avec le PLUS d'îles (pas l'Indonésie)", "Le gagnant a plus de 267 000 îles."), de=("Das Land mit den MEISTEN Inseln (nicht Indonesien)", "Der Gewinner hat über 267.000 Inseln."))
go(globals(), "145-most-islands")

"""8.2-8.3 billion people at 4 per square metre (a dense concert crowd) need about 2,070 km2. Luxembourg 2,586 km2. Delaware land area 5,047 km2, so 41%. Luxembourg about 0.7 million residents: 8.3 billion / 0.7 million = about 12,000.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("What if all eight billion people stood in one country?", one("LUX", "WAIT, NO!", "shock", h=860, y=1090, say_at=-0.35)),
 line("Let's pack everyone in like a concert crowd. Four people on every square meter.", big("4 people", "@four", "per square meter"), one("CHN", "SQUEEZE!", "happy", w=820, y=1120, say_at="@every"), cam(100, 30, 520)),
 line("The USA is way too big for that. All of humanity would fit in less than half of Delaware.", one("USA", "DELAWARE?!", "shock", w=940, say_at="@delaware")),
 line("So we pick tiny Luxembourg. Everybody fits, with room to spare.", one("LUX", "PLEASE DON'T", "sad", h=700, say_at="@everybody", to=(0.75, 0.2, 0.6)), pill("EVERYBODY FITS", "@everybody")),
 line("Luxembourg has about seven hundred thousand people. It just got twelve thousand times more guests.", one("LUX", "WHO'S\nCOOKING?!", "shock", h=640, y=1120, say_at="@guests"), big("x12,000", "@twelve", "more guests")),
 line("And the rest of the planet is completely empty. Russia has never been this quiet.", one("RUS", "HELLO?", "sad", w=960, say_at="@never")),
 line("Send this to the person you'd stand next to. And tell us, who gets stuck at the bathroom?", one("LUX", "ONLY ONE\nTOILET!", "angry", h=680, y=1110, say_at="@who gets"), title("8 BILLION GUESTS")),
]
HOOK = ["8 BILLION PEOPLE", "IN 1 COUNTRY"]
META = meta("What If All 8 Billion People Stood in ONE Country?", "Packed like a concert crowd, all of humanity fits into Luxembourg. Four people per square meter, about 2,070 square kilometers for everyone.", "UN World Population Prospects 2024; STATEC Luxembourg; US Census Bureau.", ["what if", "8 billion people", "luxembourg", "world population", "every person", "country characters"], ["8 BILLION", "IN HERE?"], (3, 3.0))
I18N = names(es=("¿Y si 8 MIL MILLONES estuvieran en UN país?", "Toda la humanidad cabe en Luxemburgo."), pt=("E se 8 BILHÕES ficassem em UM país?", "Toda a humanidade cabe em Luxemburgo."), hi=("अगर 8 अरब लोग एक ही देश में खड़े हों?", "पूरी मानवता लक्ज़मबर्ग में समा जाती है।"), id=("Bagaimana Jika 8 MILIAR Orang di SATU Negara?", "Seluruh manusia muat di Luksemburg."), fr=("Et si 8 MILLIARDS de gens étaient dans UN pays ?", "Toute l'humanité tient au Luxembourg."), de=("Was, wenn 8 MILLIARDEN in EINEM Land stünden?", "Die ganze Menschheit passt nach Luxemburg."))
go(globals(), "138-everyone-in-luxembourg")

"""Capitals: Canberra (compromise between Sydney and Melbourne, founded 1913), Ankara, Brasilia (built 1956-1960), Ottawa, South Africa three (Pretoria, Cape Town, Bloemfontein), Nauru no official capital.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("Australia's capital is not Sydney. You knew that. Right?", one("AUS", "SURE YOU DID.", "smug", w=1040, say_at=-0.35)),
 line("It's Canberra. Sydney and Melbourne both wanted the job, so Australia built a new city between them.", one("AUS", "NOW STOP\nFIGHTING!", "angry", w=960, y=1080, say_at="@so australia"), title("CANBERRA", "@canberra")),
 line("Turkey's capital isn't Istanbul. It's Ankara.", one("TUR", "EVERY. TIME.", "sad", w=980, say_at="@it's"), title("ANKARA", "@ankara")),
 line("Brazil's isn't Rio. It's Bras\u00edlia, built from almost nothing in about four years.", one("BRA", "FOUR YEARS!", "happy", h=760, y=1120, say_at="@built"), title("BRAS\u00cdLIA", "@bras")),
 line("Canada's isn't Toronto. It's Ottawa.", one("CAN", "IT'S OKAY.\nSORRY.", "sad", w=860, y=1100, say_at="@it's"), title("OTTAWA", "@ottawa")),
 line("South Africa couldn't choose, so it has three.", one("ZAF", "WHY NOT\nALL OF THEM?", "smug", w=940, y=1120, say_at="@so it"), big("3 capitals", "@three")),
 line("And Nauru has no official capital at all.", one("NRU", "A WHAT?", "shock", h=620, y=1100, say_at="@capital"), big("0", "@no official"), cam(166.9, -0.5, 900)),
 line("Which one did you get wrong? And what's your capital?", trio(ch("NGA", at=0.1), ch("CHE", at=0.3), ch("KAZ", at=0.5, mood="smug")), title("NO LYING"), cam(30, 25, 500)),
]
HOOK = ["THAT'S NOT", "THE CAPITAL!"]
META = meta("That's NOT the Capital!", "Not Sydney, not Istanbul, not Rio, not Toronto. One country has three capitals and one has none. Which one did you get wrong?", "CIA World Factbook; Encyclopaedia Britannica.", ["capital cities", "capital quiz", "canberra", "brasilia", "ankara", "country characters"], ["NOT THE", "CAPITAL!"], (0, 1.8))
I18N = names(es=("¡Esa NO es la capital!", "Ni Sídney, ni Estambul, ni Río, ni Toronto."), pt=("Essa NÃO é a capital!", "Nem Sydney, nem Istambul, nem Rio, nem Toronto."), hi=("यह राजधानी नहीं है!", "सिडनी नहीं, इस्तांबुल नहीं, रियो नहीं।"), id=("Itu BUKAN Ibu Kotanya!", "Bukan Sydney, bukan Istanbul, bukan Rio."), fr=("Ce n'est PAS la capitale !", "Ni Sydney, ni Istanbul, ni Rio, ni Toronto."), de=("Das ist NICHT die Hauptstadt!", "Nicht Sydney, nicht Istanbul, nicht Rio."))
go(globals(), "147-wrong-capital")

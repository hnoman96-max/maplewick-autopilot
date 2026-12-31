"""Dagen H: Sweden moved from left to right on 3 September 1967 at 5:00; 1,077 road deaths in 1967 against 1,313 the year before. Japan drives on the left and was never a British colony. Samoa moved from right to left on 7 September 2009, partly for cheaper used cars from Australia and New Zealand.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("One morning, a whole country switched to the other side of the road.", one("SWE", "EVERYBODY\nMOVE!", "shock", h=860, y=1090, say_at=-0.35)),
 line("It was Sweden, in nineteen sixty-seven. At exactly five in the morning, everyone moved from left to right.", one("SWE", "3, 2, 1...", "shock", h=760, y=1120, say_at="@five in", slide=(-220, 0, "@everyone", 0.7)), big("1967", "@nineteen")),
 line("It should have been chaos. But fewer people died on Swedish roads that year than the year before.", one("SWE", "NAILED IT.", "smug", h=760, y=1120, say_at="@but"), pill("FEWER DEATHS", "@fewer")),
 line("Britain never switched. It drives on the left, and thinks everyone else is wrong.", one("GBR", "IT'S CALLED\nMANNERS.", "smug", h=840, y=1090, say_at="@everyone")),
 line("Japan drives on the left too. And it was never a British colony.", one("JPN", "MY OWN IDEA.", "smug", h=780, y=1090, say_at="@and it")),
 line("Samoa switched the other way in two thousand nine. One reason? Cheaper used cars from its neighbors.", one("WSM", "GOOD DEAL!", "happy", w=880, y=1090, say_at="@cheaper"), big("2009", "@two")),
 line("Which side does your country use? And which side is correct?", duo(ch("GBR", "LEFT!", "angry", at=0.1, say_at="@correct"), ch("USA", "RIGHT!", "angry", at=0.3, say_at=2.0)), title("LEFT OR RIGHT?"), cam(-40, 35, 520)),
]
HOOK = ["A COUNTRY THAT", "SWITCHED SIDES"]
META = meta("The Day a Whole Country SWITCHED Sides", "In 1967, all of Sweden moved from the left to the right side of the road at 5 in the morning. Which side does your country drive on, and which side is correct?", "Swedish Transport Administration (Dagen H); BBC News (Samoa, 2009).", ["dagen h", "drive on the left", "left or right", "sweden 1967", "samoa", "country characters"], ["EVERYBODY", "MOVE!"], (0, 1.8))
I18N = names(es=("El día en que un país entero CAMBIÓ de lado", "Suecia, 1967, a las cinco de la mañana."), pt=("O dia em que um país inteiro TROCOU de lado", "Suécia, 1967, às cinco da manhã."), hi=("जिस दिन पूरे देश ने सड़क की साइड बदली", "स्वीडन, 1967, सुबह पाँच बजे।"), id=("Hari Ketika Satu Negara PINDAH Jalur", "Swedia, 1967, jam lima pagi."), fr=("Le jour où tout un pays a CHANGÉ de côté", "La Suède, en 1967, à cinq heures du matin."), de=("Der Tag, an dem ein ganzes Land die Seite WECHSELTE", "Schweden, 1967, um fünf Uhr morgens."))
go(globals(), "149-wrong-side-of-the-road")

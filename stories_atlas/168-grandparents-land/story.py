"""All land without Antarctica (135.3 million km2 on this map) shared out by people aged 65 or older (World Bank, latest year, 850 million). China 210 million = 33.4 million km2, x3.6, Africa today 30.3. India 108 million = 17.2 million, Russia today 17.1. Japan 37.0 million (nearly 3 of 10 people) = 5.89 million, x15, India today 3.29. Italy 14.8 million = 2.36 million, x7.6, Saudi Arabia today 2.15. Nigeria has about 4 times Italy's people but 7.3 million older people = 1.16 million km2, half of Italy. Mongolia 98% less. Canada 87% less.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores2.json")))
K = shares(D["old"])
S = [
 line("What if grandmas and grandpas owned all the land?", rule(K, 0.1, 2.2), one("ITA", "NONNA WINS!", "happy", h=880, y=1080, say_at=-0.35), cam(50, 22, 430, 460)),
 line("In Japan, almost three in ten people are over sixty-five. So Japan must win! Not even close. It comes fourth.", one("JPN", "WE WIN!", "happy", mood2=("shock", "@not even"), say2=("FOURTH?!", "@fourth"), h=800, y=1030, scale=0.26, to=(3.85, 0.3, 1.6), say_at="@so japan"), cam(138, 36, 1500), big("4th", "@fourth", col=R)),
 line("Canada loses eighty-seven percent.", one("CAN", "MY KNEES!", "sad", w=940, h=720, to=(0.36, "@loses", 1.3), say_at="@eighty"), cam(-96, 46, 620), big("-87%", "@eighty", col=R)),
 line("Mongolia is too young. It loses ninety-eight.", one("MNG", "I FEEL GREAT!", "shock", w=940, h=620, to=(0.14, "@loses", 1.0), say_at="@ninety"), cam(103, 42, 760), big("-98%", "@ninety", col=R)),
 line("Italy is full of nonnas. Now it's bigger than Saudi Arabia.", duo(ch("ITA", "EAT SOMETHING!", "happy", say_at="@nonnas"), ch("SAU", "YES, NONNA.", "shock", at="@bigger", say_at="@arabia")), cam(25, 30, 900), big("x7", "@bigger")),
 line("Nigeria has four times as many people as Italy. But it gets only half the land.", duo(ch("NGA", "WE'RE KIDS!", "angry", say_at="@only"), ch("ITA", "TOO SKINNY.", "smug", at=0.15, say_at="@land")), cam(10, 25, 900)),
 line("India becomes as big as Russia. And it's still not first.", rule(K, 0.1, 1.6, ["IND"], O), cam(79, 26, 620, 520), who("IND", "WHO THEN?", "angry", x=800, y=1290, w=420, h=380, at=0.1, say_at="@still"), big("2nd", "@still")),
 line("First is China. Two hundred ten million grandmas and grandpas. Bigger than all of Africa.", rule(K, 0.1, 2.0, ["CHN"], R), cam(104, 28, 520, 430), who("CHN", "RESPECT.", "smug", x=540, y=1330, w=440, h=340, at=0.1, hat="crown", hat_at=0.6, say_at="@bigger"), big("210 MILLION", "@two hundred", "people over 65")),
 line("So did your grandma win you some land? Go ask her.", rule(K), cam(30, 20, 470, 430), title("DID GRANDMA WIN?")),
]
HOOK = ["MORE GRANDMAS", "= MORE LAND"]
META = meta("What If GRANDMAS Owned All the Land?", "All the land on Earth shared out by people over 65. Canada almost vanishes, Italy's nonnas beat Saudi Arabia, Japan grows fifteen times, and the winner gets more than all of Africa. Did your grandma win you some land?", "World Bank (population aged 65 and above, latest year); own calculation with Natural Earth map data.", ["what if", "population", "grandparents", "world map", "japan", "italy", "country characters"], ["GRANDMAS", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si las ABUELAS fueran dueñas de toda la tierra?", "¿Tu abuela ganó tierra para ti?"), pt=("E se as VOVÓS fossem donas de toda a terra?", "A sua avó ganhou terra para você?"), hi=("अगर सारी ज़मीन दादी-नानी की हो?", "क्या आपकी दादी ने ज़मीन जीती?"), id=("Bagaimana Jika NENEK Memiliki Semua Tanah?", "Apakah nenekmu menang?"), fr=("Et si les MAMIES possédaient toutes les terres ?", "Ta mamie t'a gagné des terres ?"), de=("Was, wenn OMAS das ganze Land gehören würde?", "Hat deine Oma Land gewonnen?"))
go(globals(), "168-grandparents-land", emphasis=("grandmas", "sixty-five", "young", "nonnas", "half", "Japan", "Russia", "China", "grandma"))

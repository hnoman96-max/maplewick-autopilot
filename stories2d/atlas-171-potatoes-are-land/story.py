"""All land without Antarctica (135.3 million km2 on this map) shared out by potatoes grown (FAO 2024 via Our World in Data, 154 countries). China 94.8 million t = 24.3% = 32.9 million km2 (Africa today 30.3). Ireland 77th. Peru 12th; the potato was domesticated in the Andes of southern Peru and Bolivia (Wikipedia, Crop Trust). Belgium x42. Netherlands 2.2 million km2 = x59 (Mexico today 1.97). Canada 2.3 million km2, 77% less. Checked 2027-01-02.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["potato"])
S = [
 line("What if potatoes decided how big your country is?", rule(K, 0.1, 2.4), one("BEL", "FRIES!", "happy", w=860, h=720, y=1090, say_at=-0.35), cam(60, 20, 430, 460)),
 line("Ireland and potatoes? Easy win, right? Not even close. It comes seventy-seventh.", one("IRL", "OUR TIME!", "smug", w=820, h=780, y=1070, say_at="@easy", mood2=("shock", "@not even"), say2=("77TH?!", "@seventy")), cam(-8, 48, 1700), big("77th", "@seventy", col=R)),
 line("Potatoes come from the Andes, around Peru. And Peru only comes twelfth.", one("PER", "AFTER ALL I DID!", "angry", w=760, h=800, y=1070, say_at="@only"), cam(-74, -6, 1000), big("12th", "@twelfth", col=R)),
 line("Belgium loves fries. It grows more than forty times bigger.", one("BEL", "MORE MAYO!", "happy", w=880, h=700, scale=0.2, to=(4.6, "@grows", 1.3), say_at="@forty"), cam(5, 46, 1500), big("x42", "@forty")),
 line("The Netherlands does even better. Now it's bigger than Mexico.", duo(ch("NLD", "SO MUCH ROOM!", "happy", at=0.1, say_at="@better"), ch("MEX", "POTATO TACOS?", "shock", at="@bigger", say_at="@mexico")), cam(-30, 32, 480), big("x59", "@better")),
 line("Canada covers its fries in cheese and gravy. It still loses three quarters.", one("CAN", "SORRY... SO GOOD.", "sad", w=880, h=740, to=(0.47, "@loses", 1.1), say_at="@cheese"), cam(-96, 46, 640), big("-77%", "@three", col=R)),
 line("Number one grows almost a quarter of them. And it's famous for rice.", rule(K), cam(-25, 20, 430, 460), pill("GUESS WHO", "@famous")),
 line("China! Now it's bigger than Africa. And the rice is jealous.", rule(K, 0.0, 2.0, ["CHN"], R), cam(104, 22, 470, 440), who("CHN", "BOTH, PLEASE.", "smug", x=540, y=1290, w=460, h=360, at=0.1, hat="crown", hat_at=0.5, say_at="@rice"), big("24%", "@bigger", "of all land")),
 line("So did your country grow, or get mashed?", rule(K), cam(30, 16, 470, 430), title("GROW OR MASHED?")),
]
HOOK = ["MORE POTATOES", "= MORE LAND"]
META = meta("What If POTATOES Decided How Big Your Country Is?", "All the land on Earth shared out by who grows the potatoes. Ireland is not even close, the Netherlands beats Mexico, Canada loses three quarters, and number one is famous for rice. Did your country grow or get mashed?", "FAO potato production 2024 (via Our World in Data); own calculation with Natural Earth map data.", ["what if", "potatoes", "world map", "ireland", "belgium", "china", "country characters"], ["POTATOES", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si las PATATAS decidieran el tamaño de tu país?", "¿Tu país creció o quedó hecho puré?"), pt=("E se as BATATAS decidissem o tamanho do seu país?", "O seu país cresceu ou virou purê?"), hi=("अगर आलू से तय हो कि देश कितना बड़ा है?", "आपका देश बढ़ा या भर्ता बन गया?"), id=("Bagaimana Jika KENTANG Menentukan Luas Negaramu?", "Negaramu membesar atau jadi kentang tumbuk?"), fr=("Et si les PATATES décidaient de la taille de ton pays ?", "Ton pays a grandi ou fini en purée ?"), de=("Was, wenn KARTOFFELN bestimmen, wie groß dein Land ist?", "Ist dein Land gewachsen oder Püree?"))
go(globals(), "171-potatoes-are-land", emphasis=("potatoes", "seventy-seventh", "twelfth", "forty", "Mexico", "rice", "Africa", "mashed"))

"""193 countries sorted by people (World Bank 2024) and by land area; number 1 in people moves to number 1 in land, and so on (calculated 2027-01-01, assets/geo/swap_pop_area.json). India to Russia, China to Canada, USA stays (3rd and 3rd, with total area incl. water), Indonesia to China, Pakistan to Brazil, Nigeria to Australia, Brazil to India, Bangladesh to Argentina, Russia (9th) to Kazakhstan, Japan to Mexico, UK to Angola, Canada (37th) to Chile, Australia to Turkmenistan, Mongolia to Slovakia, Tuvalu to Monaco (last). Cameroon (52nd), Costa Rica, Saint Lucia, Saint Vincent, San Marino and Nauru also stay (193 UN members; Vatican City has no World Bank population).
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
G_TO = json.load(open(os.path.join(GEO_DIR, "swap_pop_area.json")))
K = {k: AREA.get(G_TO[k], 2) / v if k in G_TO else 1e-6 for k, v in AREA.items() if k != "ATA"}   # everyone gets the area of the country they move to
S = [
 line("What if the country with the most people got the most land?", one("IND", "MOVING DAY!", "happy", w=760, h=760, y=1080, say_at=-0.35), rule(K, 0.1, 2.4), cam(85, 30, 430, 460)),
 line("India is number one. So everybody in India moves to Russia. Bring a jacket.", duo(ch("IND", "IT'S MINUS 40?!", "shock", say_at="@jacket"), ch("RUS", "WELCOME.", "smug", at=0.15, say_at="@russia")), cam(95, 30, 480)),
 line("China moves to Canada. Pakistan moves to Brazil.", trio(ch("CHN", "SORRY, EH!", "happy", say_at="@canada"), ch("PAK", "SAMBA!", "happy", at="@pakistan", say_at="@brazil"), ch("BRA", "HEY...", "shock", at="@brazil", say_at="@brazil")), cam(-60, 15, 460)),
 line("And where does Brazil go? To India. It's a little crowded.", one("BRA", "WHERE'S THE BEACH?", "shock", w=820, h=760, y=1080, say_at="@crowded"), cam(79, 20, 1200)),
 line("Japan gets Mexico. Britain gets Angola. Finally, some sun.", duo(ch("JPN", "TACOS!", "happy", say_at="@mexico"), ch("GBR", "SUNSCREEN!", "shock", at="@britain", say_at="@finally")), cam(-40, 5, 470)),
 line("Russia has to squeeze into Kazakhstan. And Canada gets Chile. At least it's long.", duo(ch("RUS", "TOO TIGHT!", "angry", say_at="@kazakhstan"), ch("CAN", "SORRY!", "sad", at="@canada", say_at="@chile")), cam(40, 40, 520)),
 line("Last place is tiny Tuvalu. It gets Monaco. Not bad at all.", one("TUV", "NICE YACHT.", "smug", w=760, h=620, y=1080, say_at="@not", hat="crown", hat_at="@monaco"), cam(7.4, 43.7, 3200)),
 line("Only a few lucky ones stay home. Like Cameroon, and America. Third in people, third in land.", duo(ch("CMR", "HOME!", "happy", say_at="@cameroon"), ch("USA", "I LIKE IT HERE.", "smug", at="@america", say_at="@third")), cam(-35, 20, 480), big("3rd = 3rd", "@third")),
 line("So where does your country move? Ask me in the comments.", trio(ch("DEU", at=0.1, mood="shock"), ch("NGA", "AUSTRALIA!", at=0.25, say_at=0.9), ch("PHL", at=0.4)), title("WHERE DO YOU MOVE?"), cam(20, 20, 440)),
]
HOOK = ["MORE PEOPLE", "= BIGGER COUNTRY"]
META = meta("What If the Most People Got the Most Land?", "Every country moves: number one in people gets the biggest country, number two gets the second biggest, and so on. India moves to Russia, Brazil to India, Russia to Kazakhstan, and only seven countries stay home. Where does your country move?", "World Bank population 2024; CIA World Factbook and Natural Earth (area); own ranking of 193 countries.", ["what if", "population", "biggest countries", "world map", "india", "russia", "country characters"], ["EVERY COUNTRY", "HAS TO MOVE"], (1, 1.5))
I18N = names(es=("¿Y si el país con más gente tuviera más tierra?", "¿A dónde se muda tu país?"), pt=("E se o país com mais gente tivesse mais terra?", "Para onde o seu país se muda?"), hi=("अगर सबसे ज़्यादा लोगों वाले देश को सबसे ज़्यादा ज़मीन मिले?", "आपका देश कहाँ जाएगा?"), id=("Bagaimana Jika Negara Terpadat Mendapat Tanah Terluas?", "Negaramu pindah ke mana?"), fr=("Et si le pays le plus peuplé avait le plus de terres ?", "Où déménage ton pays ?"), de=("Was, wenn die meisten Menschen das meiste Land bekämen?", "Wohin zieht dein Land?"))
go(globals(), "161-most-people-most-land", emphasis=("most", "Russia", "Canada", "India", "Mexico", "Kazakhstan", "Monaco", "America"))

"""12 METERS of Rain a Year Fall on This Village. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Mawsynram, Meghalaya, India: average ~11,872 mm a year, widely reported as the wettest place on Earth, disputed by Lloro, Colombia; Guinness: 26,000 mm in 1985 (Wikipedia; phys.org). London Heathrow averages 615 mm (Met Office 1991-2020), so about 19 times; script says more than 15. Bay of Bengal air rises over the Khasi Hills.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R, W = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b", "#ffffff"


def lat(y, a, b, at=0.3, dur=1.4, col=Y):
    """latitude line from longitude a to b"""
    return ([(a + (b - a) * i / 40, y) for i in range(41)], col, 7, at, dur)


def lon(x, a, b, at=0.3, dur=1.4, col=Y):
    """longitude line from latitude a to b"""
    return ([(x, a + (b - a) * i / 40) for i in range(41)], col, 7, at, dur)


MW = (91.58, 25.3)
S = [
 ("This village gets almost twelve meters of rain a year.", {"flat": {"cam": [(86, 22, 1200), (91.3, 24.6, 4200)], "move": 1.8}, "hl": {"IND": (O, 235), "BGD": (G, 200)}, "dots": [(*MW, B, 0.0)]}),
 ("It's Mawsynram, in northeast India, and it's known as the wettest place on Earth.", {"flat": {"cam": (91.3, 24.8, 5200)}, "hl": {"IND": (O, 235), "BGD": (G, 200)}, "dots": [(*MW, B, 0.0)], "labels": [(91.58, 25.6, "Mawsynram", 0.3)], "text": [("big", "11.9 m", 2.0, B), ("sub", "of rain a year", 2.2, W)]}),
 ("London is famous for rain. But this village gets more than fifteen times as much.", {"cam": [(0, 51, 4.0), (60, 35, 1.15)], "move": 3.6, "hl": {"GBR": (R, 240), "IND": (O, 235)}, "dots": [(-0.1, 51.5, W, 0.0), (*MW, B, 0.0)], "text": [("big", "15x LONDON", 2.4, Y)]}),
 ("In the monsoon, wet air blows in from the Bay of Bengal, hits these hills, rises, and drops its rain.", {"flat": {"cam": (90.8, 22.6, 3000)}, "hl": {"IND": (O, 235), "BGD": (G, 200)}, "arrow": True, "lines": [([(89.6 + 0.19 * i, 17.6 + 0.72 * i) for i in range(11)], B, 20, 0.6, 2.4)], "dots": [(*MW, B, 0.0)], "text": [("pill", "MONSOON WIND", 0.8, B)]}),
 ("What's the rainiest place you've ever been?", {"cam": [(91, 24, 3.4), (85, 18, 1.05)], "move": 2.2, "hl": {"IND": (O, 235)}, "dots": [(*MW, B, 0.0)], "text": [("title", "RAINIEST PLACE?", 0.1, Y)]}),
]
META = {'title': '12 METERS of Rain a Year Fall on This Village', 'desc': 'Mawsynram in northeast India averages almost 12 meters of rain a year and is widely known as the wettest place on Earth, although Lloró in Colombia also claims the title. Monsoon air from the Bay of Bengal hits the hills and drops its rain.', 'sources': "Wikipedia ('Mawsynram'); Phys.org; Universe Today.", 'tags': ['mawsynram', 'india', 'meghalaya', 'wettest place', 'monsoon'], 'cover': {'line': 1, 'off': 1.6, 'text': ['12 METERS OF RAIN', 'EVERY YEAR'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': '12 METROS de lluvia al año en esta aldea', 'desc': 'Mawsynram, en India, es conocida como el lugar más lluvioso.', 'lines': ['En esta aldea caen casi doce metros de lluvia al año.', 'Es Mawsynram, en el noreste de India, conocida como el lugar más lluvioso de la Tierra.', 'Londres es famosa por la lluvia. Pero en esta aldea llueve más de quince veces más.', 'En el monzón, el aire húmedo llega del golfo de Bengala, choca con estas colinas, sube y suelta su lluvia.', '¿Cuál es el lugar más lluvioso donde has estado?']}, 'pt': {'title': '12 METROS de chuva por ano nesta aldeia', 'desc': 'Mawsynram, na Índia, é conhecida como o lugar mais chuvoso.', 'lines': ['Esta aldeia recebe quase doze metros de chuva por ano.', 'É Mawsynram, no nordeste da Índia, conhecida como o lugar mais chuvoso da Terra.', 'Londres é famosa pela chuva. Mas nesta aldeia chove mais de quinze vezes mais.', 'Na monção, o ar úmido vem do golfo de Bengala, bate nestas colinas, sobe e solta a chuva.', 'Qual é o lugar mais chuvoso onde você já esteve?']}, 'hi': {'title': 'इस गाँव में साल में 12 मीटर बारिश होती है', 'desc': 'मौसिनराम को पृथ्वी की सबसे ज़्यादा बारिश वाली जगह कहा जाता है।', 'lines': ['इस गाँव में साल में लगभग बारह मीटर बारिश होती है।', 'यह पूर्वोत्तर भारत का मौसिनराम है, जिसे पृथ्वी की सबसे ज़्यादा बारिश वाली जगह कहा जाता है।', 'लंदन बारिश के लिए मशहूर है। लेकिन इस गाँव में पंद्रह गुना से भी ज़्यादा बारिश होती है।', 'मानसून में बंगाल की खाड़ी से नम हवा आती है, इन पहाड़ियों से टकराती है, ऊपर उठती है और बरस जाती है।', 'आप अब तक की सबसे ज़्यादा बारिश वाली किस जगह गए हैं?']}, 'id': {'title': '12 METER hujan setahun di desa ini', 'desc': 'Mawsynram di India dikenal sebagai tempat terbasah di Bumi.', 'lines': ['Desa ini mendapat hampir dua belas meter hujan setahun.', 'Ini Mawsynram, di timur laut India, yang dikenal sebagai tempat terbasah di Bumi.', 'London terkenal dengan hujannya. Tapi desa ini mendapat lebih dari lima belas kali lipatnya.', 'Saat musim hujan, udara lembap datang dari Teluk Benggala, menabrak perbukitan ini, naik, lalu menurunkan hujan.', 'Di mana tempat paling sering hujan yang pernah kamu datangi?']}, 'fr': {'title': '12 MÈTRES de pluie par an dans ce village', 'desc': '12 MÈTRES de pluie par an dans ce village.'}, 'de': {'title': '12 METER Regen im Jahr in diesem Dorf', 'desc': '12 METER Regen im Jahr in diesem Dorf.'}, 'ar': {'title': '12 مترًا من المطر سنويًا في هذه القرية', 'desc': '12 مترًا من المطر سنويًا في هذه القرية.'}, 'ja': {'title': '年間12メートルの雨が降る村', 'desc': '年間12メートルの雨が降る村.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-119-mawsynram-rain", title=META["title"], seed=319, music=[(0, "wonder"), (3, "drive")], emphasis={"twelve", "wettest", "London", "fifteen"})

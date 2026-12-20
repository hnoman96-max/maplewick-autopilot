"""ONE LAKE HOLDS A FIFTH OF EARTH'S FRESH SURFACE WATER. Atlas of Why (Short).

Facts: Lake Baikal holds ~20-23% of the world's fresh surface water (USGS ~20%; Wikipedia 22-23%); max depth
1,642 m, the deepest lake (Wikipedia; USGS 1,637 m); ~636 km long; ~25 million years old, in the Baikal Rift Zone;
volume ~23,600 km3, more than the five North American Great Lakes combined (~22,700 km3). Ice roads cross it in
winter. Sources: USGS 'Lake Baikal from space'; Wikipedia 'Lake Baikal'; Live Science.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
RU = {"RUS": ("#e9dcc0", 255), "MNG": ("#d8c8a6", 255)}
BK = (108.0, 53.6)
S = [
    ("This one lake holds about a fifth of all the fresh water sitting on Earth's surface.",
     {"cam": [(90, 50, 1.0), (107.5, 53.3, 7.0)], "move": 2.4, "hl": RU, "dots": [(*BK, B, 2.2)],
      "text": [("big", "~20%", 2.2, B), ("sub", "of Earth's fresh surface water", 2.5, None)]}),
    ("It's Lake Baikal, in Siberia, Russia.",
     {"cam": (107.9, 53.6, 12.0), "hl": RU, "labels": [(108.5, 55.8, "Lake Baikal", 0.3)]}),
    ("From above, it doesn't look that big. It's long and narrow, about six hundred kilometers end to end.",
     {"cam": (107.9, 53.6, 14.0), "hl": RU, "lines": [([(103.8, 51.6), (109.9, 55.8)], Y, 6, 1.4, 1.6)], "text": [("big", "~636 km", 2.2, Y), ("sub", "long", 2.5, None)]}),
    ("The secret is depth. At its deepest, Baikal goes down more than one thousand six hundred meters.",
     {"cam": (107.9, 53.6, 14.0), "hl": RU, "text": [("big", "1,642 m", 1.2, B), ("sub", "deep", 1.5, None)]}),
    ("That makes it the deepest lake in the world.",
     {"cam": (107.9, 53.6, 14.0), "hl": RU, "text": [("title", "DEEPEST LAKE ON EARTH", 0.3, B)]}),
    ("It's also one of the oldest. It formed around twenty-five million years ago, in a rift where the Earth's crust is slowly pulling apart.",
     {"cam": (107.9, 53.6, 12.0), "hl": RU, "text": [("big", "25M", 0.4, Y), ("sub", "years old", 0.7, None)]}),
    ("All that depth means it holds more water than all five of North America's Great Lakes combined.",
     {"cam": [(107.5, 53.3, 6.0), (-84, 45, 5.0)], "move": 3.0, "hl": {"USA": ("#e9dcc0", 255), "CAN": ("#e9dcc0", 255)},
      "labels": [(-84.5, 47.5, "5 Great Lakes", 3.2)], "text": [("big", "> 5 LAKES", 3.6, B)]}),
    ("And in winter, the surface freezes so thick that people drive cars right across the ice.",
     {"cam": (107.9, 53.6, 12.0), "hl": {"RUS": ("#e6eef8", 255), "MNG": ("#e6eef8", 255)}, "snow": True}),
    ("Would you swim in the deepest lake on Earth?",
     {"cam": [(107.5, 53.3, 7.0), (90, 50, 1.0)], "move": 2.2, "hl": RU, "dots": [(*BK, B, 0.0)], "text": [("title", "WOULD YOU SWIM?", 0.2, B)]}),
]
META = {"title": "One Lake Holds a FIFTH of Earth's Fresh Surface Water",
        "desc": "Lake Baikal in Siberia holds about a fifth of the world's fresh surface water. It's only ~636 km long, but 1,642 m deep, the deepest lake on Earth, and around 25 million years old, holding more water than all five Great Lakes combined.",
        "sources": "USGS, 'Lake Baikal from space'; Wikipedia, 'Lake Baikal'; Live Science.",
        "tags": ["lake baikal", "siberia", "russia", "deepest lake", "fresh water", "great lakes"],
        "cover": {"line": 3, "off": 1.6, "text": ["1,642 M DEEP", "1/5 OF SURFACE FRESH WATER"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Un solo lago guarda una QUINTA parte del agua dulce superficial", "desc": "El lago Baikal, en Siberia, guarda cerca de una quinta parte del agua dulce superficial del mundo: tiene 1.642 m de profundidad.",
        "lines": ["Este único lago guarda cerca de una quinta parte de toda el agua dulce de la superficie de la Tierra.", "Es el lago Baikal, en Siberia, Rusia.", "Visto desde arriba, no parece tan grande. Es largo y estrecho, de unos seiscientos kilómetros de punta a punta.", "El secreto es la profundidad. En su punto más hondo, el Baikal baja más de mil seiscientos metros.", "Eso lo convierte en el lago más profundo del mundo.", "También es uno de los más antiguos. Se formó hace unos veinticinco millones de años, en una grieta donde la corteza terrestre se separa poco a poco.", "Toda esa profundidad hace que tenga más agua que los cinco Grandes Lagos de Norteamérica juntos.", "Y en invierno, la superficie se congela tanto que la gente cruza el hielo en coche.", "¿Nadarías en el lago más profundo de la Tierra?"]},
 "pt": {"title": "Um único lago guarda UM QUINTO da água doce de superfície", "desc": "O Lago Baikal, na Sibéria, guarda cerca de um quinto da água doce de superfície do mundo: tem 1.642 m de profundidade.",
        "lines": ["Este único lago guarda cerca de um quinto de toda a água doce na superfície da Terra.", "É o Lago Baikal, na Sibéria, Rússia.", "Visto de cima, ele não parece tão grande. É longo e estreito, com uns seiscentos quilômetros de ponta a ponta.", "O segredo é a profundidade. No ponto mais fundo, o Baikal desce mais de mil e seiscentos metros.", "Isso faz dele o lago mais profundo do mundo.", "Ele também é um dos mais antigos. Formou-se há cerca de vinte e cinco milhões de anos, numa fenda onde a crosta da Terra está se separando aos poucos.", "Toda essa profundidade faz com que ele tenha mais água do que os cinco Grandes Lagos da América do Norte juntos.", "E no inverno, a superfície congela tanto que as pessoas atravessam o gelo de carro.", "Você nadaria no lago mais profundo da Terra?"]},
 "hi": {"title": "एक झील में धरती की सतह के मीठे पानी का पाँचवाँ हिस्सा", "desc": "साइबेरिया की बैकाल झील में दुनिया की सतह के मीठे पानी का लगभग पाँचवाँ हिस्सा है: यह 1,642 मीटर गहरी है।",
        "lines": ["इस एक झील में धरती की सतह पर मौजूद सारे मीठे पानी का लगभग पाँचवाँ हिस्सा है।", "यह है बैकाल झील, रूस के साइबेरिया में।", "ऊपर से यह इतनी बड़ी नहीं दिखती। यह लंबी और पतली है, एक छोर से दूसरे छोर तक लगभग छह सौ किलोमीटर।", "राज़ है इसकी गहराई। सबसे गहरी जगह पर बैकाल सोलह सौ मीटर से भी ज़्यादा गहरी है।", "इसीलिए यह दुनिया की सबसे गहरी झील है।", "यह सबसे पुरानी झीलों में से भी एक है। यह लगभग ढाई करोड़ साल पहले एक दरार में बनी, जहाँ धरती की परत धीरे-धीरे खिसक रही है।", "इतनी गहराई की वजह से इसमें उत्तरी अमेरिका की पाँचों ग्रेट लेक्स के कुल पानी से भी ज़्यादा पानी है।", "और सर्दियों में इसकी सतह इतनी मोटी जम जाती है कि लोग बर्फ़ पर गाड़ी चलाकर पार करते हैं।", "क्या आप धरती की सबसे गहरी झील में तैरेंगे?"]},
 "id": {"title": "Satu Danau Menyimpan SEPERLIMA Air Tawar Permukaan Bumi", "desc": "Danau Baikal di Siberia menyimpan sekitar seperlima air tawar permukaan dunia: kedalamannya 1.642 m.",
        "lines": ["Satu danau ini menyimpan sekitar seperlima dari seluruh air tawar di permukaan Bumi.", "Inilah Danau Baikal, di Siberia, Rusia.", "Dari atas, danau ini tidak tampak terlalu besar. Bentuknya panjang dan sempit, sekitar enam ratus kilometer dari ujung ke ujung.", "Rahasianya adalah kedalaman. Di titik terdalamnya, Baikal mencapai lebih dari seribu enam ratus meter.", "Itu menjadikannya danau terdalam di dunia.", "Danau ini juga salah satu yang tertua. Terbentuk sekitar dua puluh lima juta tahun lalu, di sebuah celah tempat kerak Bumi perlahan terpisah.", "Kedalaman itu membuatnya menampung lebih banyak air daripada kelima Danau Besar Amerika Utara digabungkan.", "Dan saat musim dingin, permukaannya membeku begitu tebal sampai orang mengendarai mobil di atas esnya.", "Beranikah kamu berenang di danau terdalam di Bumi?"]},
 "fr": {"title": "Un seul lac contient un CINQUIÈME de l'eau douce de surface", "desc": "Le lac Baïkal, en Sibérie, contient environ un cinquième de l'eau douce de surface du monde : il est profond de 1 642 m."},
 "de": {"title": "Ein See enthält ein FÜNFTEL des Oberflächen-Süßwassers der Erde", "desc": "Der Baikalsee in Sibirien enthält etwa ein Fünftel des Oberflächen-Süßwassers der Welt und ist 1.642 m tief."},
 "ar": {"title": "بحيرة واحدة تحوي خُمس المياه العذبة السطحية على الأرض", "desc": "تحوي بحيرة بايكال في سيبيريا نحو خُمس المياه العذبة السطحية في العالم، ويبلغ عمقها 1642 مترًا."},
 "ja": {"title": "地表の淡水の5分の1を蓄える湖", "desc": "シベリアのバイカル湖は世界の地表淡水の約5分の1を蓄え、深さは1642mに達する。"}}
CUT = [2, 5, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-017-lake-baikal", title=META["title"], seed=217,
      music=[(0, "curious"), (5, "wonder")], emphasis={"Baikal", "fifth", "deepest", "million", "ice"})

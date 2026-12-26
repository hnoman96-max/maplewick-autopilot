"""ICELAND IS SPLITTING IN TWO. Atlas of Why (Short).

Facts: the Mid-Atlantic Ridge, the boundary between the North American and Eurasian plates, crosses Iceland; the
plates move apart about 2 cm per year; the rift is visible at Thingvellir National Park, and divers swim in the Silfra
fissure between the two plates (Britannica 'Mid-Atlantic Ridge'; Thingvellir National Park; Wikipedia 'Silfra').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
THING = (-21.12, 64.26)
RIDGE = [(-35.0, 53.0), (-29.0, 58.0), (-24.5, 62.0), (-22.7, 63.8), (-21.1, 64.3), (-19.0, 64.6), (-17.0, 65.6), (-16.6, 66.6), (-13.5, 71.0)]
S = [
    ("Iceland is slowly being pulled in two.",
     {"cam": [(-30, 60, 1.2), (-19, 64.8, 4.0)], "move": 2.2, "hl": {"ISL": (B, 255)}}),
    ("Right through the middle runs the boundary between two of Earth's great plates: North America and Eurasia.",
     {"cam": (-19, 64.8, 3.4), "hl": {"ISL": (B, 255)}, "lines": [(RIDGE, R, 8, 0.6, 2.6)], "labels": [(-24.5, 66.3, "North America", 2.4), (-14.0, 64.0, "Eurasia", 3.4)]}),
    ("They're moving apart by about two centimeters every year. That's slower than your fingernails grow.",
     {"cam": (-19, 64.8, 4.0), "hl": {"ISL": (B, 255)}, "lines": [(RIDGE, R, 8, 0.0, 0.01)], "text": [("big", "~2 cm", 0.8, R), ("sub", "every year", 1.1, None)]}),
    ("You can see the crack. At Thingvellir National Park, there are long cliffs where the land has pulled apart.",
     {"cam": (-21.1, 64.3, 12.0), "hl": {"ISL": (B, 255)}, "lines": [(RIDGE, R, 8, 0.0, 0.01)], "dots": [(*THING, Y, 0.6)], "labels": [(-21.12, 64.5, "Thingvellir", 0.8)]}),
    ("And in a flooded crack called Silfra, divers can swim in the gap between the two plates.",
     {"cam": (-21.1, 64.3, 14.0), "hl": {"ISL": (B, 255)}, "lines": [(RIDGE, R, 8, 0.0, 0.01)], "dots": [(*THING, Y, 0.0)], "text": [("pill", "SWIM BETWEEN PLATES", 1.6, B)]}),
    ("Would you swim between two continents?",
     {"cam": [(-21, 64.5, 6.0), (-30, 60, 1.2)], "move": 2.0, "hl": {"ISL": (B, 255)}, "lines": [(RIDGE, R, 8, 0.0, 0.01)], "text": [("title", "ISLAND ON A CRACK", 0.2, Y)]}),
]
META = {"title": "Iceland Is Being Pulled Apart",
        "desc": "The boundary between the North American and Eurasian plates runs straight through Iceland, and the plates move apart about 2 cm a year. You can see the rift at Thingvellir and dive between the plates in the Silfra fissure.",
        "sources": "Britannica ('Mid-Atlantic Ridge'); Thingvellir National Park; Wikipedia ('Silfra').",
        "tags": ["iceland", "mid atlantic ridge", "tectonic plates", "silfra", "thingvellir", "geology", "geography"],
        "cover": {"line": 1, "off": 3.4, "text": ["ICELAND IS", "SPLITTING"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Islandia se está partiendo en dos", "desc": "La frontera entre las placas norteamericana y euroasiática cruza Islandia.",
        "lines": ["Islandia se está separando lentamente en dos.", "Justo por el medio pasa el límite entre dos grandes placas de la Tierra: Norteamérica y Eurasia.", "Se separan unos dos centímetros cada año. Más despacio de lo que crecen tus uñas.", "Puedes ver la grieta. En el Parque Nacional de Thingvellir hay largos acantilados donde la tierra se ha abierto.", "Y en una grieta inundada llamada Silfra, los buzos pueden nadar en el hueco entre las dos placas.", "¿Nadarías entre dos continentes?"]},
 "pt": {"title": "A Islândia está se partindo ao meio", "desc": "O limite entre as placas norte-americana e euro-asiática atravessa a Islândia.",
        "lines": ["A Islândia está sendo partida em duas, bem devagar.", "Bem no meio passa o limite entre duas grandes placas da Terra: a América do Norte e a Eurásia.", "Elas se afastam cerca de dois centímetros por ano. Mais devagar do que suas unhas crescem.", "Dá para ver a rachadura. No Parque Nacional de Thingvellir há longos penhascos onde a terra se abriu.", "E numa fenda inundada chamada Silfra, mergulhadores podem nadar no vão entre as duas placas.", "Você nadaria entre dois continentes?"]},
 "hi": {"title": "आइसलैंड दो हिस्सों में बँट रहा है", "desc": "उत्तरी अमेरिकी और यूरेशियाई प्लेटों की सीमा आइसलैंड के बीच से गुज़रती है।",
        "lines": ["आइसलैंड धीरे-धीरे दो हिस्सों में खिंच रहा है।", "इसके ठीक बीच से धरती की दो बड़ी प्लेटों की सीमा गुज़रती है: उत्तरी अमेरिका और यूरेशिया।", "ये हर साल लगभग दो सेंटीमीटर दूर हो रही हैं। आपके नाखूनों के बढ़ने से भी धीमे।", "आप यह दरार देख सकते हैं। थिंगवेलिर नेशनल पार्क में लंबी चट्टानें हैं जहाँ ज़मीन फट गई है।", "और सिल्फ़्रा नाम की पानी से भरी दरार में गोताखोर दोनों प्लेटों के बीच की जगह में तैर सकते हैं।", "क्या आप दो महाद्वीपों के बीच तैरना चाहेंगे?"]},
 "id": {"title": "Islandia Sedang Terbelah Dua", "desc": "Batas antara lempeng Amerika Utara dan Eurasia melintasi Islandia.",
        "lines": ["Islandia perlahan-lahan sedang ditarik menjadi dua.", "Tepat di tengahnya ada batas antara dua lempeng besar Bumi: Amerika Utara dan Eurasia.", "Keduanya menjauh sekitar dua sentimeter setiap tahun. Lebih lambat dari pertumbuhan kuku jarimu.", "Retakannya bisa kamu lihat. Di Taman Nasional Thingvellir ada tebing panjang tempat daratan terbelah.", "Dan di celah berisi air bernama Silfra, penyelam bisa berenang di antara dua lempeng itu.", "Maukah kamu berenang di antara dua benua?"]},
 "fr": {"title": "L'Islande se déchire en deux", "desc": "La limite entre les plaques nord-américaine et eurasienne traverse l'Islande."},
 "de": {"title": "Island wird auseinandergezogen", "desc": "Die Grenze zwischen Nordamerikanischer und Eurasischer Platte verläuft mitten durch Island."},
 "ar": {"title": "آيسلندا تنقسم إلى نصفين", "desc": "تمر الحدود بين الصفيحتين الأمريكية الشمالية والأوراسية عبر آيسلندا."},
 "ja": {"title": "アイスランドは二つに裂けつつある", "desc": "北米プレートとユーラシアプレートの境界がアイスランドを貫いている。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-041-iceland-rift", title=META["title"], seed=241, music=[(0, "curious"), (3, "wonder")], emphasis={"Iceland", "plates", "Silfra", "apart"})

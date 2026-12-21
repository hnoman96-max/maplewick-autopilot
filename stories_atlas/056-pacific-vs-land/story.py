"""THE PACIFIC IS BIGGER THAN ALL THE LAND. Atlas of Why (Short).

Facts: the Pacific Ocean covers about 165 million km2 (NOAA; Britannica ~168M km2 incl. marginal seas), about a third
of Earth's surface; all land on Earth covers about 149 million km2 (Britannica); so every continent together would fit
inside it with room to spare; it is also the deepest ocean (Challenger Deep). Seen from the right angle above the
Pacific, the globe looks almost entirely blue.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("You could fit every continent on Earth into one ocean, and still have room left over.",
     {"cam": [(20, 20, 0.9), (-160, -5, 0.9)], "move": 3.0}),
    ("The Pacific covers about a hundred and sixty-five million square kilometers.",
     {"cam": (-160, -5, 0.9), "text": [("big", "~165M km\u00b2", 0.8, B), ("sub", "the Pacific", 1.1, None)]}),
    ("All the land on the planet, every continent and island put together, is about a hundred and forty-nine million.",
     {"cam": (20, 20, 0.9), "hl": {"RUS": (Y, 230), "CHN": (Y, 230), "USA": (Y, 230), "BRA": (Y, 230), "AUS": (Y, 230), "IND": (Y, 230)}, "text": [("big", "~149M km\u00b2", 1.0, Y), ("sub", "all the land", 1.3, None)]}),
    ("It's about a third of Earth's entire surface. Look at the planet from above the Pacific, and it's almost all water.",
     {"cam": [(-160, -5, 0.9), (-155, -10, 0.85)], "move": 4.0, "text": [("pill", "~1/3 OF EARTH", 1.0, B)]}),
    ("It's also the deepest ocean, home to the deepest point on the planet, in the Mariana Trench.",
     {"cam": (150, 10, 1.4), "dots": [(142.2, 11.35, B, 0.6)], "text": [("pill", "DEEPEST TOO", 1.2, B)]}),
    ("Did you know the Pacific was this big?",
     {"cam": [(-160, -5, 0.85), (20, 20, 0.9)], "move": 2.0, "text": [("title", "BIGGER THAN ALL LAND", 0.2, Y)]}),
]
META = {"title": "The Pacific Is Bigger Than All the Land on Earth",
        "desc": "The Pacific Ocean covers about 165 million square kilometers, about a third of Earth's surface. All land on Earth, every continent and island together, is about 149 million. Seen from above the Pacific, the planet is almost all water.",
        "sources": "NOAA (Pacific Ocean); Britannica ('Pacific Ocean', 'continent').",
        "tags": ["pacific ocean", "largest ocean", "earth", "oceans", "continents", "geography"],
        "cover": {"line": 3, "off": 3.4, "text": ["BIGGER THAN", "ALL THE LAND"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El Pacífico es más grande que toda la tierra firme", "desc": "El Pacífico cubre unos 165 millones de km²; toda la tierra, unos 149 millones.",
        "lines": ["Podrías meter todos los continentes de la Tierra en un solo océano, y todavía sobraría espacio.", "El Pacífico cubre unos ciento sesenta y cinco millones de kilómetros cuadrados.", "Toda la tierra del planeta, cada continente e isla juntos, suma unos ciento cuarenta y nueve millones.", "Es cerca de un tercio de toda la superficie de la Tierra. Mira el planeta desde encima del Pacífico, y casi todo es agua.", "También es el océano más profundo, donde está el punto más hondo del planeta, en la fosa de las Marianas.", "¿Sabías que el Pacífico era tan grande?"]},
 "pt": {"title": "O Pacífico é maior que todas as terras do planeta", "desc": "O Pacífico cobre cerca de 165 milhões de km²; todas as terras, cerca de 149 milhões.",
        "lines": ["Daria para colocar todos os continentes da Terra dentro de um só oceano, e ainda sobraria espaço.", "O Pacífico cobre cerca de cento e sessenta e cinco milhões de quilômetros quadrados.", "Toda a terra do planeta, todos os continentes e ilhas juntos, soma cerca de cento e quarenta e nove milhões.", "É cerca de um terço de toda a superfície da Terra. Olhe o planeta de cima do Pacífico, e é quase tudo água.", "Ele também é o oceano mais profundo, onde fica o ponto mais fundo do planeta, na Fossa das Marianas.", "Você sabia que o Pacífico era tão grande?"]},
 "hi": {"title": "प्रशांत महासागर धरती की सारी ज़मीन से बड़ा है", "desc": "प्रशांत महासागर लगभग 16.5 करोड़ वर्ग किमी में फैला है; सारी ज़मीन लगभग 14.9 करोड़।",
        "lines": ["आप धरती के सारे महाद्वीप एक ही महासागर में रख सकते हैं, और फिर भी जगह बच जाएगी।", "प्रशांत महासागर लगभग सोलह करोड़ पचास लाख वर्ग किलोमीटर में फैला है।", "पूरी धरती की सारी ज़मीन, हर महाद्वीप और द्वीप मिलाकर, लगभग चौदह करोड़ नब्बे लाख वर्ग किलोमीटर है।", "यह धरती की पूरी सतह का लगभग एक तिहाई है। प्रशांत के ऊपर से धरती को देखें, तो लगभग सब पानी ही दिखता है।", "यह सबसे गहरा महासागर भी है, जहाँ मारियाना ट्रेंच में धरती का सबसे गहरा बिंदु है।", "क्या आप जानते थे कि प्रशांत महासागर इतना बड़ा है?"]},
 "id": {"title": "Samudra Pasifik Lebih Luas dari Seluruh Daratan", "desc": "Samudra Pasifik luasnya sekitar 165 juta km²; seluruh daratan sekitar 149 juta.",
        "lines": ["Kamu bisa memasukkan semua benua di Bumi ke dalam satu samudra, dan masih ada sisa tempat.", "Samudra Pasifik luasnya sekitar seratus enam puluh lima juta kilometer persegi.", "Seluruh daratan di planet ini, semua benua dan pulau digabung, luasnya sekitar seratus empat puluh sembilan juta.", "Itu sekitar sepertiga seluruh permukaan Bumi. Lihat planet ini dari atas Pasifik, dan hampir semuanya air.", "Pasifik juga samudra terdalam, tempat titik terdalam di planet ini, di Palung Mariana.", "Tahukah kamu Pasifik sebesar ini?"]},
 "fr": {"title": "Le Pacifique est plus grand que toutes les terres émergées", "desc": "Le Pacifique couvre environ 165 millions de km², toutes les terres environ 149 millions."},
 "de": {"title": "Der Pazifik ist größer als alle Landflächen zusammen", "desc": "Der Pazifik bedeckt rund 165 Mio. km², alle Landflächen etwa 149 Mio. km²."},
 "ar": {"title": "المحيط الهادئ أكبر من كل اليابسة على الأرض", "desc": "تبلغ مساحة المحيط الهادئ نحو 165 مليون كم²، وكل اليابسة نحو 149 مليونًا."},
 "ja": {"title": "太平洋は地球上の陸地すべてより広い", "desc": "太平洋の面積は約1億6500万平方キロメートル。全陸地は約1億4900万平方キロメートル。"}}
setup(globals(), slug="atlas-056-pacific-vs-land", title=META["title"], seed=256, music=[(0, "wonder"), (3, "curious")], emphasis={"Pacific", "continent", "land", "third"})

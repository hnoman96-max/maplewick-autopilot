"""EVEREST WOULD DISAPPEAR IN THE MARIANA TRENCH. Atlas of Why (Short).

Facts: Challenger Deep in the Mariana Trench is the deepest known point of the ocean, about 10,935 m (estimates
10,920-10,994 m); Everest is 8,848.86 m, so it would sit about 2 km underwater; Jacques Piccard and Don Walsh reached
the bottom in the Trieste in 1960; James Cameron made the first solo dive in 2012 (NOAA; Wikipedia 'Challenger Deep').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
CD = (142.2, 11.35)
TRENCH = [(140.5, 11.0), (142.2, 11.35), (144.0, 11.8), (146.3, 13.3), (147.4, 16.0), (147.3, 19.5), (145.8, 22.8), (143.6, 25.8), (142.6, 28.5)]
S = [
    ("If you dropped Mount Everest into the deepest part of the ocean, it would vanish.",
     {"cam": [(140, 20, 1.0), (143.5, 17, 4.0)], "move": 2.2, "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, B, 2.0)], "labels": [(142.2, 13.2, "Mariana Trench", 2.2)]}),
    ("The Challenger Deep, in the Mariana Trench, is nearly eleven kilometers down.",
     {"cam": (143, 15, 5.0), "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, B, 0.0)], "text": [("big", "~10.9 km", 0.8, B), ("sub", "deep", 1.1, None)]}),
    ("Everest is less than nine. So its summit would still be about two kilometers under water.",
     {"cam": (143, 15, 5.0), "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, B, 0.0)], "text": [("big", "8.85 km", 0.4, W), ("sub", "Everest", 0.7, None), ("pill", "~2 km OF WATER ON TOP", 3.0, B)]}),
    ("The pressure down there is more than a thousand times what you feel at the surface.",
     {"cam": (142.5, 12.5, 9.0), "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, R, 0.0)], "text": [("big", "1,000\u00d7+", 0.8, R), ("sub", "the pressure", 1.1, None)]}),
    ("Only a handful of people have ever been there. The first two went down in 1960. The first solo dive came in 2012.",
     {"cam": (142.5, 12.5, 9.0), "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, Y, 0.0)], "text": [("big", "1960", 1.6, None), ("big", "2012", 4.4, Y)]}),
    ("Would you dive to the deepest place on Earth?",
     {"cam": [(142.2, 11.4, 3.0), (140, 20, 1.0)], "move": 2.0, "lines": [(TRENCH, "#0b1a33", 14, 0.0, 0.01), (TRENCH, B, 4, 0.0, 1.6)], "dots": [(*CD, B, 0.0)], "text": [("title", "DEEPER THAN EVEREST IS TALL", 0.2, Y)]}),
]
META = {"title": "Everest Would Disappear in the Mariana Trench",
        "desc": "The Challenger Deep in the Mariana Trench is nearly 11 km deep, so Mount Everest (8,849 m) would sit about 2 km under water. The pressure is over a thousand times that at the surface. People first reached it in 1960; the first solo dive came in 2012.",
        "sources": "NOAA Ocean Exploration; Wikipedia ('Challenger Deep', 'Mariana Trench').",
        "tags": ["mariana trench", "challenger deep", "deepest ocean", "mount everest", "ocean", "geography"],
        "cover": {"line": 2, "off": 3.2, "text": ["EVEREST", "WOULD VANISH"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El Everest desaparecería en la fosa de las Marianas", "desc": "El abismo Challenger tiene casi 11 km de profundidad.",
        "lines": ["Si dejaras caer el monte Everest en la parte más profunda del océano, desaparecería.", "El abismo Challenger, en la fosa de las Marianas, está a casi once kilómetros de profundidad.", "El Everest mide menos de nueve. Así que su cima seguiría unos dos kilómetros bajo el agua.", "La presión allí abajo es más de mil veces la que sientes en la superficie.", "Solo un puñado de personas ha estado allí. Los dos primeros bajaron en 1960. La primera inmersión en solitario llegó en 2012.", "¿Bajarías al lugar más profundo de la Tierra?"]},
 "pt": {"title": "O Everest sumiria na Fossa das Marianas", "desc": "O Challenger Deep tem quase 11 km de profundidade.",
        "lines": ["Se você jogasse o Monte Everest na parte mais funda do oceano, ele sumiria.", "O Challenger Deep, na Fossa das Marianas, fica a quase onze quilômetros de profundidade.", "O Everest tem menos de nove. Então o seu cume ainda ficaria uns dois quilômetros debaixo d'água.", "A pressão lá embaixo é mais de mil vezes a que você sente na superfície.", "Só um punhado de pessoas já esteve lá. Os dois primeiros desceram em 1960. O primeiro mergulho solo veio em 2012.", "Você mergulharia até o lugar mais fundo da Terra?"]},
 "hi": {"title": "मारियाना ट्रेंच में एवरेस्ट गायब हो जाएगा", "desc": "मारियाना ट्रेंच का चैलेंजर डीप लगभग 11 किमी गहरा है।",
        "lines": ["अगर आप माउंट एवरेस्ट को समुद्र के सबसे गहरे हिस्से में डाल दें, तो यह गायब हो जाएगा।", "मारियाना ट्रेंच में चैलेंजर डीप लगभग ग्यारह किलोमीटर गहरा है।", "एवरेस्ट नौ किलोमीटर से भी कम ऊँचा है। तो इसकी चोटी फिर भी लगभग दो किलोमीटर पानी के नीचे होगी।", "वहाँ नीचे का दबाव सतह से एक हज़ार गुना से भी ज़्यादा है।", "वहाँ गिने-चुने लोग ही पहुँचे हैं। पहले दो लोग उन्नीस सौ साठ में गए। पहला अकेला गोता दो हज़ार बारह में लगा।", "क्या आप धरती की सबसे गहरी जगह तक गोता लगाएँगे?"]},
 "id": {"title": "Everest Akan Lenyap di Palung Mariana", "desc": "Challenger Deep di Palung Mariana dalamnya hampir 11 km.",
        "lines": ["Kalau kamu menjatuhkan Gunung Everest ke bagian terdalam samudra, ia akan lenyap.", "Challenger Deep, di Palung Mariana, dalamnya hampir sebelas kilometer.", "Everest tingginya kurang dari sembilan. Jadi puncaknya masih sekitar dua kilometer di bawah air.", "Tekanan di bawah sana lebih dari seribu kali tekanan di permukaan.", "Hanya segelintir orang yang pernah ke sana. Dua orang pertama turun pada 1960. Penyelaman solo pertama terjadi pada 2012.", "Beranikah kamu menyelam ke tempat terdalam di Bumi?"]},
 "fr": {"title": "L'Everest disparaîtrait dans la fosse des Mariannes", "desc": "Le Challenger Deep atteint près de 11 km de profondeur."},
 "de": {"title": "Der Everest würde im Marianengraben verschwinden", "desc": "Das Challengertief im Marianengraben ist fast 11 km tief."},
 "ar": {"title": "إفرست سيختفي في خندق ماريانا", "desc": "يبلغ عمق تشالنجر ديب في خندق ماريانا نحو 11 كم."},
 "ja": {"title": "マリアナ海溝ならエベレストも沈む", "desc": "マリアナ海溝のチャレンジャー海淵は深さ約11キロメートル。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-040-mariana-trench", title=META["title"], seed=240, music=[(0, "somber"), (3, "wonder")], emphasis={"Everest", "eleven", "deepest", "pressure"})

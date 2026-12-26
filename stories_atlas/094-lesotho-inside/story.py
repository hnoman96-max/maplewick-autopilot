"""This Country Is INSIDE Another Country. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Lesotho is entirely surrounded by South Africa; the only other enclaved states are San Marino and Vatican City, both in Italy (WorldAtlas; Guinness World Records). Only state entirely above 1,000 m; lowest point 1,400 m, Orange-Makhaleng junction (Wikipedia 'Geography of Lesotho', CIA World Factbook).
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


S = [
 ("This country is completely surrounded by another country.", {"flat": {"cam": [(25, -29, 1500), (28, -29.5, 3000)], "move": 3.0}, "hl": {"ZAF": (G, 235), "LSO": (R, 255)}}),
 ("It's called Lesotho, and its only neighbor is South Africa.", {"flat": {"cam": (28.2, -29.5, 5200)}, "hl": {"ZAF": (G, 235), "LSO": (R, 255)}, "labels": [(28.3, -27.9, "Lesotho", 0.3), (25.2, -31.6, "South Africa", 1.6)]}),
 ("Only two others are like this: San Marino and Vatican City, both inside Italy.", {"flat": {"cam": (12.4, 42.9, 5200)}, "hl": {"ITA": (B, 235)}, "dots": [(12.46, 43.94, R, 0.8), (12.45, 41.9, R, 1.8)], "labels": [(12.46, 44.15, "San Marino", 0.9), (12.45, 42.1, "Vatican City", 1.9)]}),
 ("And Lesotho is high. It's the only country that's entirely above a thousand meters. Even its lowest point is at fourteen hundred.", {"cam": [(26, -28, 2.6), (28.2, -29.5, 7.0)], "move": 4.0, "hl": {"ZAF": (G, 235), "LSO": (R, 255)}, "text": [("big", "1,400 m", 4.4, Y), ("sub", "its LOWEST point", 4.7, W)]}),
 ("Would you live in a country inside a country?", {"cam": [(28, -29, 4.0), (24, -5, 1.0)], "move": 2.2, "hl": {"ZAF": (G, 235), "LSO": (R, 255)}, "text": [("title", "SURROUNDED", 0.1, Y)]}),
]
META = {'title': 'This Country Is INSIDE Another Country', 'desc': 'Lesotho is completely surrounded by South Africa. Only San Marino and Vatican City are like it. It is also the only country that lies entirely above 1,000 meters.', 'sources': "WorldAtlas and Guinness World Records (enclaved countries); Wikipedia ('Geography of Lesotho'); CIA World Factbook.", 'tags': ['lesotho', 'south africa', 'enclave', 'borders', 'san marino'], 'cover': {'line': 1, 'off': 1.0, 'text': ['A COUNTRY INSIDE', 'A COUNTRY'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Este país está DENTRO de otro país', 'desc': 'Lesoto está completamente rodeado por Sudáfrica.', 'lines': ['Este país está completamente rodeado por otro país.', 'Se llama Lesoto, y su único vecino es Sudáfrica.', 'Solo hay otros dos así: San Marino y Ciudad del Vaticano, ambos dentro de Italia.', 'Y Lesoto está muy alto. Es el único país que está por completo por encima de los mil metros. Hasta su punto más bajo está a mil cuatrocientos.', '¿Vivirías en un país dentro de otro país?']}, 'pt': {'title': 'Este país fica DENTRO de outro país', 'desc': 'O Lesoto é completamente cercado pela África do Sul.', 'lines': ['Este país é completamente cercado por outro país.', 'Ele se chama Lesoto, e seu único vizinho é a África do Sul.', 'Só existem outros dois assim: San Marino e a Cidade do Vaticano, ambos dentro da Itália.', 'E o Lesoto é alto. É o único país que fica inteiro acima dos mil metros. Até seu ponto mais baixo fica a mil e quatrocentos.', 'Você moraria em um país dentro de outro país?']}, 'hi': {'title': 'यह देश दूसरे देश के अंदर है', 'desc': 'लेसोथो पूरी तरह दक्षिण अफ़्रीका से घिरा है।', 'lines': ['यह देश पूरी तरह एक दूसरे देश से घिरा हुआ है।', 'इसका नाम लेसोथो है, और इसका एकमात्र पड़ोसी दक्षिण अफ़्रीका है।', 'ऐसे सिर्फ़ दो और देश हैं: सैन मरीनो और वेटिकन सिटी, दोनों इटली के अंदर।', 'और लेसोथो बहुत ऊँचा है। यह अकेला देश है जो पूरा का पूरा एक हज़ार मीटर से ऊपर है। इसका सबसे निचला बिंदु भी चौदह सौ मीटर पर है।', 'क्या आप किसी देश के अंदर बसे देश में रहेंगे?']}, 'id': {'title': 'Negara Ini Ada di DALAM Negara Lain', 'desc': 'Lesotho sepenuhnya dikelilingi Afrika Selatan.', 'lines': ['Negara ini sepenuhnya dikelilingi oleh negara lain.', 'Namanya Lesotho, dan satu-satunya tetangganya adalah Afrika Selatan.', 'Hanya ada dua lagi yang seperti ini: San Marino dan Kota Vatikan, keduanya di dalam Italia.', 'Dan Lesotho itu tinggi. Ini satu-satunya negara yang seluruhnya di atas seribu meter. Titik terendahnya saja ada di seribu empat ratus.', 'Maukah kamu tinggal di negara di dalam negara?']}, 'fr': {'title': "Ce pays est À L'INTÉRIEUR d'un autre pays", 'desc': "Ce pays est À L'INTÉRIEUR d'un autre pays."}, 'de': {'title': 'Dieses Land liegt IN einem anderen Land', 'desc': 'Dieses Land liegt IN einem anderen Land.'}, 'ar': {'title': 'هذا البلد يقع داخل بلد آخر', 'desc': 'هذا البلد يقع داخل بلد آخر.'}, 'ja': {'title': '国の中にある国', 'desc': '国の中にある国.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-094-lesotho-inside", title=META["title"], seed=294, music=[(0, "curious"), (3, "wonder")], emphasis={"surrounded", "Lesotho", "lowest", "inside"})

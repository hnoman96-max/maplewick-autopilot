"""THE TOP OF EVEREST IS A BORDER. Atlas of Why (Short).

Facts: the summit of Mount Everest lies on the border between Nepal and China (Tibet Autonomous Region); in 2020
Nepal and China jointly announced its height as 8,848.86 m. Climbers use the south route from Nepal or the north
route from Tibet (Britannica; Wikipedia 'Mount Everest').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
EV = (86.925, 27.988)
S = [
    ("The highest point on Earth is also a border.",
     {"cam": [(85, 28, 1.2), (86.9, 28.0, 10.0)], "move": 2.2, "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 2.0)]}),
    ("The summit of Mount Everest sits exactly on the line between Nepal and China.",
     {"cam": (86.9, 28.0, 12.0), "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 0.0)], "labels": [(84.5, 27.3, "Nepal", 0.8), (88.5, 29.4, "China", 1.6)]}),
    ("In 2020, the two countries announced its height together: eight thousand eight hundred and forty-nine meters.",
     {"cam": (86.9, 28.0, 24.0), "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 0.0)], "text": [("big", "8,849 m", 1.0, Y), ("sub", "announced together, 2020", 1.3, None)]}),
    ("So you can climb it from either country. The southern route starts in Nepal. The northern route starts in Tibet, in China.",
     {"cam": (86.9, 28.0, 30.0), "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 0.0)], "lines": [([(86.85, 27.6), (86.925, 27.988)], B, 7, 0.8, 1.6), ([(87.0, 28.5), (86.925, 27.988)], R, 7, 3.6, 1.6)]}),
    ("And standing on top, one step can take you from one country to the other.",
     {"cam": (86.9, 28.0, 60.0), "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 0.0)], "text": [("title", "1 STEP, 2 COUNTRIES", 1.0, Y)]}),
    ("Which side would you climb from?",
     {"cam": [(86.9, 28.0, 14.0), (85, 28, 1.2)], "move": 2.0, "hl": {"NPL": (B, 255), "CHN": (R, 220)}, "dots": [(*EV, Y, 0.0)], "text": [("title", "NEPAL OR CHINA?", 0.2, Y)]}),
]
META = {"title": "The Top of Everest Is a Border",
        "desc": "The summit of Mount Everest lies on the border between Nepal and China. In 2020 the two countries, after separate surveys, jointly announced its height as 8,848.86 meters. Climbers reach it from the south in Nepal or the north in Tibet.",
        "sources": "Britannica ('Mount Everest'); Wikipedia ('Mount Everest'); Nepal-China joint announcement (2020).",
        "tags": ["mount everest", "nepal", "china", "tibet", "border", "highest mountain", "geography"],
        "cover": {"line": 1, "off": 2.5, "text": ["THE TOP OF EVEREST", "IS A BORDER"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La cima del Everest es una frontera", "desc": "La cumbre del Everest está en la frontera entre Nepal y China.",
        "lines": ["El punto más alto de la Tierra también es una frontera.", "La cima del monte Everest está justo sobre la línea entre Nepal y China.", "En 2020, los dos países anunciaron juntos su altura: ocho mil ochocientos cuarenta y nueve metros.", "Así que puedes escalarlo desde cualquiera de los dos. La ruta sur empieza en Nepal. La ruta norte empieza en el Tíbet, en China.", "Y arriba, un solo paso puede llevarte de un país al otro.", "¿Desde qué lado lo escalarías?"]},
 "pt": {"title": "O topo do Everest é uma fronteira", "desc": "O cume do Everest fica na fronteira entre o Nepal e a China.",
        "lines": ["O ponto mais alto da Terra também é uma fronteira.", "O cume do Monte Everest fica bem em cima da linha entre o Nepal e a China.", "Em 2020, os dois países anunciaram juntos sua altura: oito mil oitocentos e quarenta e nove metros.", "Então dá para escalar a partir de qualquer um dos dois. A rota sul começa no Nepal. A rota norte começa no Tibete, na China.", "E lá em cima, um passo pode levar você de um país ao outro.", "De que lado você escalaria?"]},
 "hi": {"title": "एवरेस्ट की चोटी एक सीमा है", "desc": "माउंट एवरेस्ट की चोटी नेपाल और चीन की सीमा पर है।",
        "lines": ["धरती का सबसे ऊँचा बिंदु एक सीमा भी है।", "माउंट एवरेस्ट की चोटी ठीक नेपाल और चीन के बीच की रेखा पर है।", "2020 में दोनों देशों ने मिलकर इसकी ऊँचाई की घोषणा की: आठ हज़ार आठ सौ उनचास मीटर।", "इसलिए आप किसी भी देश से चढ़ सकते हैं। दक्षिणी रास्ता नेपाल से शुरू होता है। उत्तरी रास्ता चीन के तिब्बत से।", "और चोटी पर, एक कदम आपको एक देश से दूसरे देश में ले जा सकता है।", "आप किस तरफ़ से चढ़ना चाहेंगे?"]},
 "id": {"title": "Puncak Everest Adalah Perbatasan", "desc": "Puncak Gunung Everest berada di perbatasan Nepal dan Tiongkok.",
        "lines": ["Titik tertinggi di Bumi juga merupakan perbatasan.", "Puncak Gunung Everest tepat berada di garis antara Nepal dan Tiongkok.", "Pada 2020, kedua negara mengumumkan tingginya bersama-sama: delapan ribu delapan ratus empat puluh sembilan meter.", "Jadi kamu bisa mendakinya dari negara mana pun. Jalur selatan dimulai di Nepal. Jalur utara dimulai di Tibet, Tiongkok.", "Dan di puncaknya, satu langkah bisa membawamu dari satu negara ke negara lain.", "Dari sisi mana kamu akan mendaki?"]},
 "fr": {"title": "Le sommet de l'Everest est une frontière", "desc": "Le sommet de l'Everest se trouve sur la frontière entre le Népal et la Chine."},
 "de": {"title": "Der Gipfel des Everest ist eine Grenze", "desc": "Der Gipfel des Mount Everest liegt auf der Grenze zwischen Nepal und China."},
 "ar": {"title": "قمة إفرست حدود بين دولتين", "desc": "تقع قمة جبل إفرست على الحدود بين نيبال والصين."},
 "ja": {"title": "エベレストの山頂は国境", "desc": "エベレストの山頂はネパールと中国の国境線上にある。"}}
NARRATOR = "eric"  # original channel voice, as first published audio
setup(globals(), slug="atlas-038-everest-border", title=META["title"], seed=238, music=[(0, "wonder"), (3, "drive")], emphasis={"Everest", "Nepal", "China", "border"})

"""Most of EGYPT'S Nile Water Comes From Ethiopia. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
About 80-86% of the Nile's water comes from the Ethiopian Highlands (Wikipedia 'Nile', 'Blue Nile'; IEEE Spectrum); White Nile is the longer branch, ~3,700 km; they meet at Khartoum. River lines simplified.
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


WN = [(33.2, 0.4), (32.3, 1.7), (31.4, 2.4), (32.0, 3.6), (31.7, 5.0), (30.6, 7.4), (30.7, 9.4), (32.4, 9.6), (32.7, 11.5), (32.7, 13.5), (32.5, 15.62)]
BN = [(37.3, 11.6), (37.9, 10.8), (37.6, 10.2), (36.5, 9.9), (35.4, 10.2), (35.1, 11.0), (34.4, 11.8), (34.0, 13.0), (33.5, 14.2), (32.5, 15.62)]
NL = [(32.5, 15.62), (33.0, 16.6), (34.0, 17.7), (33.4, 19.4), (32.2, 18.6), (31.0, 18.1), (30.4, 19.4), (30.5, 20.7), (31.4, 22.0), (32.9, 24.0), (32.7, 25.8), (31.6, 26.9), (30.8, 28.5), (31.2, 30.0), (31.1, 31.3)]
KH = (32.5, 15.62)
H = {"EGY": (Y, 235), "ETH": (G, 235)}
S = [
 ("Most of Egypt's Nile water comes from Ethiopia.", {"flat": {"cam": [(34, 19, 1150), (34, 18, 1300)]}, "hl": H, "lines": [(BN[:-1] + NL, B, 20, 0.0, 1.8)]}),
 ("The Nile has two main branches. The longer one is the White Nile, from around Lake Victoria.", {"flat": {"cam": (33.5, 13.5, 1350)}, "hl": H, "lines": [(NL, B, 18, -9, 1), (WN, "#5b3f8c", 18, 1.6, 2.2)], "labels": [(28.4, 5.2, "White Nile", 2.6)]}),
 ("But the Blue Nile starts in the highlands of Ethiopia. With its neighbors, it brings more than eighty percent of the water.", {"flat": {"cam": [(34, 13.5, 1500), (36, 12.5, 2100)], "move": 4.0}, "hl": H, "lines": [(WN, "#5b3f8c", 10, -9, 1), (NL, B, 20, -9, 1), (BN, B, 26, 0.4, 2.0)], "labels": [(38.2, 9.0, "Blue Nile", 1.4)], "text": [("big", "80%+", 4.6, Y), ("sub", "of the water", 4.8, W)]}),
 ("The two rivers meet in Khartoum, the capital of Sudan.", {"flat": {"cam": (32.6, 15.6, 4200)}, "hl": H, "lines": [(WN, "#5b3f8c", 18, -9, 1), (BN, B, 26, -9, 1), (NL, B, 26, 0.6, 1.8)], "dots": [(*KH, R, 0.4)], "labels": [(30.6, 15.9, "Khartoum", 0.6)]}),
 ("So where does the Nile really begin?", {"cam": [(33, 14, 2.6), (30, 12, 1.1)], "move": 2.2, "hl": H, "lines": [(WN, "#5b3f8c", 7, -9, 1), (BN + NL[1:], B, 9, -9, 1)], "text": [("title", "WHICH ONE?", 0.1, Y)]}),
]
META = {'title': "Most of EGYPT'S Nile Water Comes From Ethiopia", 'desc': "The White Nile is the longer branch, but more than 80% of the Nile's water comes from the highlands of Ethiopia, mostly through the Blue Nile. The two meet in Khartoum, Sudan. River lines are simplified.", 'sources': "Wikipedia ('Nile', 'Blue Nile'); IEEE Spectrum.", 'tags': ['nile', 'egypt', 'ethiopia', 'blue nile', 'africa rivers'], 'cover': {'line': 2, 'off': 3.6, 'text': ["EGYPT'S NILE IS", 'FROM ETHIOPIA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El agua del NILO de Egipto viene sobre todo de Etiopía', 'desc': 'Más del 80% del agua del Nilo viene de las tierras altas de Etiopía.', 'lines': ['La mayor parte del agua del Nilo de Egipto viene de Etiopía.', 'El Nilo tiene dos ramas principales. La más larga es el Nilo Blanco, que viene de la zona del lago Victoria.', 'Pero el Nilo Azul nace en las tierras altas de Etiopía. Junto con sus vecinos, aporta más del ochenta por ciento del agua.', 'Los dos ríos se unen en Jartum, la capital de Sudán.', 'Entonces, ¿dónde nace de verdad el Nilo?']}, 'pt': {'title': 'A água do NILO do Egito vem quase toda da Etiópia', 'desc': 'Mais de 80% da água do Nilo vem das terras altas da Etiópia.', 'lines': ['A maior parte da água do Nilo do Egito vem da Etiópia.', 'O Nilo tem dois braços principais. O mais longo é o Nilo Branco, que vem da região do lago Vitória.', 'Mas o Nilo Azul nasce nas terras altas da Etiópia. Com seus vizinhos, ele traz mais de oitenta por cento da água.', 'Os dois rios se encontram em Cartum, a capital do Sudão.', 'Então, onde o Nilo começa de verdade?']}, 'hi': {'title': 'मिस्र की नील का ज़्यादातर पानी इथियोपिया से आता है', 'desc': 'नील का 80% से ज़्यादा पानी इथियोपिया के ऊँचे इलाकों से आता है।', 'lines': ['मिस्र की नील नदी का ज़्यादातर पानी इथियोपिया से आता है।', 'नील की दो मुख्य शाखाएँ हैं। लंबी वाली श्वेत नील है, जो विक्टोरिया झील के आसपास से आती है।', 'लेकिन नीली नील इथियोपिया के ऊँचे इलाकों से निकलती है। पड़ोसी नदियों के साथ, यह अस्सी प्रतिशत से ज़्यादा पानी लाती है।', 'दोनों नदियाँ सूडान की राजधानी खार्तूम में मिलती हैं।', 'तो नील असल में कहाँ से शुरू होती है?']}, 'id': {'title': 'Air NIL di Mesir kebanyakan dari Etiopia', 'desc': 'Lebih dari 80% air Nil berasal dari dataran tinggi Etiopia.', 'lines': ['Sebagian besar air Sungai Nil di Mesir berasal dari Etiopia.', 'Nil punya dua cabang utama. Yang lebih panjang adalah Nil Putih, dari sekitar Danau Victoria.', 'Tapi Nil Biru berawal di dataran tinggi Etiopia. Bersama sungai di sekitarnya, ia membawa lebih dari delapan puluh persen airnya.', 'Kedua sungai bertemu di Khartoum, ibu kota Sudan.', 'Jadi, di mana sebenarnya Sungai Nil berawal?']}, 'fr': {'title': "L'eau du NIL en Égypte vient surtout d'Éthiopie", 'desc': "L'eau du NIL en Égypte vient surtout d'Éthiopie."}, 'de': {'title': 'Ägyptens NILWASSER kommt größtenteils aus Äthiopien', 'desc': 'Ägyptens NILWASSER kommt größtenteils aus Äthiopien.'}, 'ar': {'title': 'معظم مياه النيل في مصر تأتي من إثيوبيا', 'desc': 'معظم مياه النيل في مصر تأتي من إثيوبيا.'}, 'ja': {'title': 'エジプトのナイル川の水はほとんどエチオピアから', 'desc': 'エジプトのナイル川の水はほとんどエチオピアから.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-114-nile-ethiopia", title=META["title"], seed=314, music=[(0, "wonder"), (3, "curious")], emphasis={"Ethiopia", "Nile", "eighty", "Khartoum"})

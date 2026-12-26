"""Edinburgh Is Further WEST Than Bristol. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Edinburgh 3.19 W, Liverpool 2.98 W, Bristol 2.59 W (city coordinates; Joe.co.uk; inkl).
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


EDI, LIV, BRI = (-3.19, 55.95), (-2.98, 53.41), (-2.59, 51.45)
S = [
 ("Edinburgh is on Scotland's east coast. Bristol is in the west of England. So which one is further west?", {"flat": {"cam": (-3.4, 53.9, 4200)}, "hl": {"GBR": (B, 235)}, "dots": [(*EDI, Y, 0.0), (*BRI, O, 0.0)], "labels": [(*EDI, "Edinburgh", 0.1), (-2.59, 51.0, "Bristol", 0.1)]}),
 ("It's Edinburgh.", {"flat": {"cam": (-3.4, 53.9, 4200)}, "hl": {"GBR": (B, 235)}, "dots": [(*EDI, Y, 0.0), (*BRI, O, 0.0)], "labels": [(*EDI, "Edinburgh", 0.0), (-2.59, 51.0, "Bristol", 0.0)], "lines": [lon(-3.19, 55.95, 50.4, 0.0, 0.9)]}),
 ("It's even further west than Liverpool, which faces the Irish Sea.", {"flat": {"cam": (-3.2, 54.4, 7000)}, "hl": {"GBR": (B, 235)}, "dots": [(*EDI, Y, 0.0), (*LIV, R, 0.6)], "labels": [(*EDI, "Edinburgh", 0.0), (-2.3, 53.0, "Liverpool", 0.7)], "lines": [lon(-3.19, 55.95, 52.5, 0.0, 1.0)]}),
 ("We picture Britain standing straight up. In reality, it leans to the west as you go north.", {"flat": {"cam": (-3.4, 54.4, 3600)}, "hl": {"GBR": (B, 235)}, "lines": [([(0.6, 51.2), (-4.4, 58.2)], Y, 12, 0.8, 2.0)], "text": [("pill", "BRITAIN LEANS", 1.8, Y)]}),
 ("Did you get it right?", {"cam": [(-3, 54, 10.0), (-3, 50, 1.0)], "move": 2.2, "hl": {"GBR": (B, 235)}, "text": [("title", "EDINBURGH IS WEST", 0.1, Y)]}),
]
META = {'title': 'Edinburgh Is Further WEST Than Bristol', 'desc': "Edinburgh sits on Scotland's east coast, but at 3.2 degrees west it is further west than Bristol and Liverpool, because Great Britain leans to the west as you go north.", 'sources': 'City coordinates.', 'tags': ['edinburgh', 'bristol', 'liverpool', 'britain', 'longitude', 'map facts'], 'cover': {'line': 1, 'off': 1.2, 'text': ['EDINBURGH IS WEST', 'OF BRISTOL?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Edimburgo está más al OESTE que Bristol', 'desc': 'Gran Bretaña se inclina hacia el oeste al subir al norte.', 'lines': ['Edimburgo está en la costa este de Escocia. Bristol está en el oeste de Inglaterra. ¿Cuál está más al oeste?', 'Es Edimburgo.', 'Está incluso más al oeste que Liverpool, que mira al mar de Irlanda.', 'Imaginamos Gran Bretaña en posición vertical. En realidad, se inclina hacia el oeste a medida que subes.', '¿Acertaste?']}, 'pt': {'title': 'Edimburgo fica mais a OESTE que Bristol', 'desc': 'A Grã-Bretanha se inclina para oeste conforme sobe ao norte.', 'lines': ['Edimburgo fica na costa leste da Escócia. Bristol fica no oeste da Inglaterra. Qual delas fica mais a oeste?', 'É Edimburgo.', 'Ela fica mais a oeste até que Liverpool, que dá para o mar da Irlanda.', 'Imaginamos a Grã-Bretanha em pé, bem reta. Na verdade, ela se inclina para oeste conforme você sobe.', 'Você acertou?']}, 'hi': {'title': 'एडिनबर्ग ब्रिस्टल से ज़्यादा पश्चिम में है', 'desc': 'उत्तर की ओर जाते हुए ब्रिटेन पश्चिम की तरफ़ झुकता है।', 'lines': ['एडिनबर्ग स्कॉटलैंड के पूर्वी तट पर है। ब्रिस्टल इंग्लैंड के पश्चिम में है। तो कौन ज़्यादा पश्चिम में है?', 'एडिनबर्ग।', 'यह लिवरपूल से भी पश्चिम में है, जो आयरिश सागर के सामने है।', 'हम ब्रिटेन को सीधा खड़ा सोचते हैं। असल में, उत्तर की ओर जाते हुए यह पश्चिम की तरफ़ झुकता है।', 'क्या आपका जवाब सही था?']}, 'id': {'title': 'Edinburgh Lebih ke BARAT daripada Bristol', 'desc': 'Pulau Britania miring ke barat makin ke utara.', 'lines': ['Edinburgh ada di pesisir timur Skotlandia. Bristol ada di barat Inggris. Jadi, mana yang lebih ke barat?', 'Edinburgh.', 'Kota ini bahkan lebih barat daripada Liverpool, yang menghadap Laut Irlandia.', 'Kita membayangkan Britania berdiri tegak. Kenyataannya, pulau ini miring ke barat makin ke utara.', 'Apakah tebakanmu benar?']}, 'fr': {'title': "Édimbourg est plus à l'OUEST que Bristol", 'desc': "Édimbourg est plus à l'OUEST que Bristol."}, 'de': {'title': 'Edinburgh liegt WESTLICHER als Bristol', 'desc': 'Edinburgh liegt WESTLICHER als Bristol.'}, 'ar': {'title': 'إدنبرة أبعد غربًا من بريستول', 'desc': 'إدنبرة أبعد غربًا من بريستول.'}, 'ja': {'title': 'エディンバラはブリストルより西にある', 'desc': 'エディンバラはブリストルより西にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-086-edinburgh-bristol", title=META["title"], seed=286, music=[(0, "curious"), (3, "drive")], emphasis={"Edinburgh", "west", "Liverpool", "leans"})

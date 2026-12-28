"""A Fifth of World Trade Squeezes Through This GAP. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Strait of Malacca: ~2.8 km at its narrowest (Phillips Channel near Singapore); nearly 22% of global maritime trade (CSIS estimate); more than 102,500 ships in 2025 (Malaysia Marine Department) - Reuters explainer, April 2026.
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


NAR = (103.75, 1.13)
RT = [(94.5, 6.6), (97.5, 5.8), (99.6, 4.0), (101.0, 2.8), (102.4, 1.85), (103.4, 1.15), (103.75, 1.13), (104.3, 1.28), (105.2, 2.6), (107.0, 5.0)]
HM = {"IDN": (G, 225), "MYS": (O, 235), "SGP": (R, 255)}
S = [
 ("A fifth of the world's sea trade squeezes through this gap.", {"arrow": (Y,), "flat": {"cam": [(102, 3.6, 2100), (103.0, 2.0, 4200)], "move": 2.6}, "hl": HM, "lines": [(RT, Y, 16, 0.0, 2.2)]}),
 ("It's the Strait of Malacca, between Malaysia, Indonesia and Singapore.", {"flat": {"cam": (102.4, 2.6, 4000)}, "hl": HM, "lines": [(RT, Y, 12, -9, 1)], "labels": [(102.7, 3.9, "Malaysia", 1.2), (101.0, 0.4, "Indonesia", 1.9), (104.6, 1.75, "Singapore", 2.7)]}),
 ("At its narrowest point, it's less than three kilometers wide.", {"flat": {"cam": [(103.2, 1.5, 9000), (103.75, 1.15, 42000)], "move": 3.0}, "hl": HM, "dots": [(*NAR, R, 1.0)], "text": [("big", "2.8 km", 1.8, Y)]}),
 ("Yet more than a hundred thousand ships went through in 2025. That's about one every five minutes.", {"arrow": (Y,), "flat": {"cam": (102.6, 2.4, 3200)}, "hl": HM, "lines": [(RT, Y, 14, 0.2, 4.0)], "text": [("big", "102,500", 1.2, Y), ("sub", "ships in one year", 1.4, W)]}),
 ("If it ever closed, what would you miss first?", {"cam": [(103, 2, 3.2), (100, 8, 1.05)], "move": 2.2, "hl": HM, "text": [("title", "WHAT IF IT CLOSED?", 0.1, Y)]}),
]
META = {'title': 'A Fifth of World Trade Squeezes Through This GAP', 'desc': "The Strait of Malacca runs between Malaysia, Indonesia and Singapore. It is about 2.8 km wide at its narrowest point, but it carries roughly a fifth of the world's sea trade. More than 102,500 ships used it in 2025.", 'sources': "Reuters explainer (April 2026) citing CSIS and Malaysia's Marine Department.", 'tags': ['malacca strait', 'singapore', 'malaysia', 'indonesia', 'shipping'], 'cover': {'line': 1, 'off': 3.4, 'text': ['WORLD TRADE', 'FITS IN HERE'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Una quinta parte del comercio pasa por este HUECO', 'desc': 'El estrecho de Malaca mide 2,8 km en su punto más angosto.', 'lines': ['Una quinta parte del comercio marítimo mundial se aprieta por este hueco.', 'Es el estrecho de Malaca, entre Malasia, Indonesia y Singapur.', 'En su punto más angosto, mide menos de tres kilómetros de ancho.', 'Aun así, más de cien mil barcos pasaron en 2025. Es más o menos uno cada cinco minutos.', 'Si algún día se cerrara, ¿qué extrañarías primero?']}, 'pt': {'title': 'Um quinto do comércio mundial passa por este VÃO', 'desc': 'O estreito de Malaca tem 2,8 km no ponto mais estreito.', 'lines': ['Um quinto do comércio marítimo mundial se espreme por este vão.', 'É o estreito de Malaca, entre a Malásia, a Indonésia e Singapura.', 'No ponto mais estreito, ele tem menos de três quilômetros de largura.', 'Mesmo assim, mais de cem mil navios passaram em 2025. É mais ou menos um a cada cinco minutos.', 'Se um dia ele fechasse, do que você sentiria falta primeiro?']}, 'hi': {'title': 'दुनिया के व्यापार का पाँचवाँ हिस्सा इस रास्ते से', 'desc': 'मलक्का जलडमरूमध्य सबसे संकरी जगह पर 2.8 किमी चौड़ा है।', 'lines': ['दुनिया के समुद्री व्यापार का पाँचवाँ हिस्सा इस संकरे रास्ते से गुज़रता है।', 'यह मलक्का जलडमरूमध्य है, मलेशिया, इंडोनेशिया और सिंगापुर के बीच।', 'सबसे संकरी जगह पर यह तीन किलोमीटर से भी कम चौड़ा है।', 'फिर भी 2025 में एक लाख से ज़्यादा जहाज़ यहाँ से गुज़रे। यानी लगभग हर पाँच मिनट में एक।', 'अगर यह कभी बंद हो जाए, तो आपको सबसे पहले किस चीज़ की कमी लगेगी?']}, 'id': {'title': 'Seperlima perdagangan dunia lewat CELAH ini', 'desc': 'Selat Malaka hanya 2,8 km di titik tersempitnya.', 'lines': ['Seperlima perdagangan laut dunia berdesakan lewat celah ini.', 'Ini Selat Malaka, di antara Malaysia, Indonesia, dan Singapura.', 'Di titik tersempitnya, lebarnya kurang dari tiga kilometer.', 'Tapi lebih dari seratus ribu kapal lewat pada 2025. Itu kira-kira satu kapal setiap lima menit.', 'Kalau selat ini ditutup, apa yang pertama kali kamu rindukan?']}, 'fr': {'title': 'Un cinquième du commerce mondial passe par ce PASSAGE', 'desc': 'Un cinquième du commerce mondial passe par ce PASSAGE.'}, 'de': {'title': 'Ein Fünftel des Welthandels passt durch diese LÜCKE', 'desc': 'Ein Fünftel des Welthandels passt durch diese LÜCKE.'}, 'ar': {'title': 'خُمس تجارة العالم يمر عبر هذا المضيق', 'desc': 'خُمس تجارة العالم يمر عبر هذا المضيق.'}, 'ja': {'title': '世界貿易の5分の1が通るすき間', 'desc': '世界貿易の5分の1が通るすき間.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-120-malacca-strait", title=META["title"], seed=320, music=[(0, "drive"), (3, "curious")], emphasis={"fifth", "Malacca", "three", "hundred"})

"""Prague Is Further WEST Than Vienna. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Prague 14.42 E; Vienna 16.37 E; Athens 23.73 E; Warsaw 21.01 E; Budapest 19.04 E. During the Cold War Prague was in the Eastern Bloc, while Vienna (neutral Austria) and Athens (NATO member from 1952) were counted as the West.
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


PR, VI, AT, WA = (14.42, 50.08), (16.37, 48.21), (23.73, 37.98), (21.01, 52.23)
S = [
 ("Prague is further west than Vienna.", {"flat": {"cam": (15.4, 49, 5200)}, "hl": {"CZE": (R, 230), "AUT": (B, 230)}, "dots": [(*PR, Y, 0.0), (*VI, Y, 0.0)], "labels": [(*PR, "Prague", 0.1), (*VI, "Vienna", 0.1)], "lines": [lon(14.42, 53, 45.5, 0.5, 1.4, Y)]}),
 ("That feels wrong, because for forty years, Prague was part of the Eastern Bloc, and Vienna belonged to the West.", {"flat": {"cam": (16, 50, 2100)}, "hl": {"CZE": (R, 230), "SVK": (R, 230), "POL": (R, 230), "HUN": (R, 230), "ROU": (R, 230), "BGR": (R, 230), "AUT": (B, 230), "ITA": (B, 230), "FRA": (B, 230), "GRC": (B, 230), "CHE": (B, 230), "NLD": (B, 230), "BEL": (B, 230)}, "dots": [(*PR, Y, 0.0), (*VI, Y, 0.0)], "text": [("pill", "EASTERN BLOC", 1.8, R), ("pill", "THE WEST", 3.6, B)]}),
 ("The border between them was called the Iron Curtain. It followed politics, not the compass.", {"flat": {"cam": (15, 50, 2700)}, "hl": {"CZE": (R, 230), "AUT": (B, 230), "HUN": (R, 230), "POL": (R, 230)}, "lines": [([(10.9, 53.9), (11.0, 52.0), (10.2, 50.6), (12.1, 50.3), (13.0, 49.3), (13.8, 48.75), (15.0, 49.0), (16.9, 48.7), (17.1, 48.0), (16.4, 47.2), (16.2, 46.8), (13.7, 45.6)], Y, 11, 0.5, 2.4)]}),
 ("It gets stranger. Athens, in the West, is further east than Warsaw.", {"flat": {"cam": (21, 45.5, 1900)}, "hl": {"GRC": (B, 230), "POL": (R, 230)}, "dots": [(*AT, Y, 0.0), (*WA, Y, 0.0)], "labels": [(*AT, "Athens", 0.1), (*WA, "Warsaw", 0.1)], "lines": [lon(23.73, 37.9, 56, 0.6, 1.4, B), lon(21.01, 52.2, 34, 1.0, 1.4, R)]}),
 ("What do you call Prague: east, west, or central?", {"cam": [(15, 49, 5.0), (15, 45, 1.2)], "move": 2.2, "hl": {"CZE": (R, 230), "AUT": (B, 230)}, "text": [("title", "EAST OR WEST?", 0.1, Y)]}),
]
META = {'title': 'Prague Is Further WEST Than Vienna', 'desc': 'Prague lies at 14.4 degrees east and Vienna at 16.4, so Prague is further west, even though it was in the Eastern Bloc during the Cold War. Athens, counted as part of the West, is further east than Warsaw.', 'sources': "City coordinates; Britannica ('Iron Curtain', 'Eastern bloc').", 'tags': ['prague', 'vienna', 'cold war', 'iron curtain', 'europe', 'map facts'], 'cover': {'line': 0, 'off': 2.0, 'text': ['PRAGUE IS WEST', 'OF VIENNA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Praga está más al OESTE que Viena', 'desc': 'Praga está a 14,4° este; Viena, a 16,4°.', 'lines': ['Praga está más al oeste que Viena.', 'Suena mal, porque durante cuarenta años Praga fue parte del bloque del Este, y Viena pertenecía a Occidente.', 'La frontera entre ellas se llamaba el Telón de Acero. Seguía la política, no la brújula.', 'Y hay algo más raro. Atenas, en Occidente, está más al este que Varsovia.', '¿Cómo llamas a Praga: este, oeste o centro?']}, 'pt': {'title': 'Praga fica mais a OESTE que Viena', 'desc': 'Praga fica a 14,4° leste; Viena, a 16,4°.', 'lines': ['Praga fica mais a oeste que Viena.', 'Parece errado, porque por quarenta anos Praga fez parte do Bloco Oriental, e Viena pertencia ao Ocidente.', 'A fronteira entre elas se chamava Cortina de Ferro. Ela seguia a política, não a bússola.', 'E fica mais estranho. Atenas, no Ocidente, fica mais a leste que Varsóvia.', 'Como você chama Praga: leste, oeste ou centro?']}, 'hi': {'title': 'प्राग वियना से ज़्यादा पश्चिम में है', 'desc': 'प्राग 14.4° पूर्व पर है और वियना 16.4° पर।', 'lines': ['प्राग वियना से ज़्यादा पश्चिम में है।', 'यह ग़लत लगता है, क्योंकि चालीस साल तक प्राग पूर्वी गुट का हिस्सा था, और वियना पश्चिम का।', 'इनके बीच की सीमा को लौह परदा कहा जाता था। यह राजनीति के हिसाब से थी, दिशा के हिसाब से नहीं।', 'इससे भी अजीब बात। पश्चिम का माना जाने वाला एथेंस वारसॉ से ज़्यादा पूर्व में है।', 'आप प्राग को क्या कहेंगे: पूर्व, पश्चिम या मध्य?']}, 'id': {'title': 'Praha Lebih ke BARAT daripada Wina', 'desc': 'Praha berada di 14,4° timur; Wina di 16,4°.', 'lines': ['Praha terletak lebih ke barat daripada Wina.', 'Rasanya salah, karena selama empat puluh tahun Praha termasuk Blok Timur, dan Wina termasuk Barat.', 'Perbatasan di antara keduanya disebut Tirai Besi. Garisnya mengikuti politik, bukan kompas.', 'Ada yang lebih aneh. Athena, yang termasuk Barat, lebih ke timur daripada Warsawa.', 'Kamu menyebut Praha apa: timur, barat, atau tengah?']}, 'fr': {'title': "Prague est plus à l'OUEST que Vienne", 'desc': "Prague est plus à l'OUEST que Vienne."}, 'de': {'title': 'Prag liegt WESTLICHER als Wien', 'desc': 'Prag liegt WESTLICHER als Wien.'}, 'ar': {'title': 'براغ أبعد غربًا من فيينا', 'desc': 'براغ أبعد غربًا من فيينا.'}, 'ja': {'title': 'プラハはウィーンより西にある', 'desc': 'プラハはウィーンより西にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-077-prague-vienna", title=META["title"], seed=277, music=[(0, "curious"), (2, "somber")], emphasis={"Prague", "Vienna", "west", "Athens"})

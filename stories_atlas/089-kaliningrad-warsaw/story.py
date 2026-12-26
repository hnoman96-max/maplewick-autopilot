"""Part of RUSSIA Is Further West Than Warsaw. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Kaliningrad 54.71 N 20.51 E; Warsaw 21.01 E; Helsinki 24.94 E; Athens 23.73 E (city coordinates). Kaliningrad is a Russian exclave between Poland and Lithuania; formerly German Koenigsberg, taken by the Soviet Union in 1945 (Britannica).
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


KAL, WAR, HEL, ATH = (20.51, 54.71), (21.01, 52.23), (24.94, 60.17), (23.73, 37.98)
KBOX = [(19.6, 54.4), (22.9, 54.4), (22.9, 55.3), (19.6, 55.3), (19.6, 54.4)]
S = [
 ("Part of Russia is further west than Warsaw, Helsinki and Athens.", {"flat": {"cam": (25, 52.4, 1250)}, "hl": {"RUS": (R, 225)}, "dots": [(*KAL, Y, 0.0), (*WAR, W, 0.6), (*HEL, W, 1.0), (*ATH, W, 1.4)], "labels": [(24.5, 51.2, "Warsaw", 0.7), (26, 60.17, "Helsinki", 1.1), (*ATH, "Athens", 1.5)], "lines": [lon(20.51, 62, 37, 0.4, 1.6)]}),
 ("This is Kaliningrad. It's not connected to the rest of Russia by land.", {"flat": {"cam": [(26, 54, 1800), (21, 54.5, 7000)], "move": 3.0}, "hl": {"RUS": (R, 225)}, "dots": [(*KAL, Y, 0.0)], "labels": [(20.2, 55.35, "Kaliningrad", 1.4)]}),
 ("It sits between Poland and Lithuania, on the Baltic Sea.", {"flat": {"cam": (21.4, 54.5, 4200)}, "hl": {"RUS": (R, 225), "POL": (B, 220), "LTU": (G, 220)}, "labels": [(20.5, 53.0, "Poland", 0.5), (23.8, 55.6, "Lithuania", 1.0)]}),
 ("For centuries it was a German city called Königsberg. The Soviet Union took it at the end of World War Two.", {"flat": {"cam": (21.2, 54.7, 6500)}, "hl": {"RUS": (R, 225)}, "dots": [(*KAL, Y, 0.0)], "text": [("title", "KÖNIGSBERG", 1.2, W), ("big", "1945", 4.0, Y)]}),
 ("Did you know Russia was split like this?", {"cam": [(24, 54, 5.0), (45, 50, 1.0)], "move": 2.2, "hl": {"RUS": (R, 225)}, "dots": [(*KAL, Y, 0.0)], "text": [("title", "RUSSIA, CUT OFF", 0.1, Y)]}),
]
META = {'title': 'Part of RUSSIA Is Further West Than Warsaw', 'desc': 'Kaliningrad is a piece of Russia between Poland and Lithuania, separated from the rest of the country. The city sits further west than Warsaw, Helsinki and Athens.', 'sources': "City coordinates; Britannica ('Kaliningrad').", 'tags': ['russia', 'kaliningrad', 'warsaw', 'poland', 'exclave', 'map facts'], 'cover': {'line': 2, 'off': 2.0, 'text': ['RUSSIA IS WEST', 'OF WARSAW?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Una parte de RUSIA está más al oeste que Varsovia', 'desc': 'Kaliningrado está entre Polonia y Lituania.', 'lines': ['Una parte de Rusia está más al oeste que Varsovia, Helsinki y Atenas.', 'Es Kaliningrado. No está conectada por tierra con el resto de Rusia.', 'Está entre Polonia y Lituania, junto al mar Báltico.', 'Durante siglos fue una ciudad alemana llamada Königsberg. La Unión Soviética la tomó al final de la Segunda Guerra Mundial.', '¿Sabías que Rusia estaba dividida así?']}, 'pt': {'title': 'Uma parte da RÚSSIA fica mais a oeste que Varsóvia', 'desc': 'Kaliningrado fica entre a Polônia e a Lituânia.', 'lines': ['Uma parte da Rússia fica mais a oeste que Varsóvia, Helsinque e Atenas.', 'É Kaliningrado. Não tem ligação por terra com o resto da Rússia.', 'Fica entre a Polônia e a Lituânia, no mar Báltico.', 'Por séculos foi uma cidade alemã chamada Königsberg. A União Soviética a tomou no fim da Segunda Guerra Mundial.', 'Você sabia que a Rússia era dividida assim?']}, 'hi': {'title': 'रूस का एक हिस्सा वारसॉ से भी पश्चिम में है', 'desc': 'कालिनिनग्राद पोलैंड और लिथुआनिया के बीच है।', 'lines': ['रूस का एक हिस्सा वारसॉ, हेलसिंकी और एथेंस से भी पश्चिम में है।', 'यह कालिनिनग्राद है। यह ज़मीन से बाकी रूस से जुड़ा नहीं है।', 'यह बाल्टिक सागर पर पोलैंड और लिथुआनिया के बीच बसा है।', 'सदियों तक यह कोनिग्सबर्ग नाम का जर्मन शहर था। दूसरे विश्व युद्ध के अंत में सोवियत संघ ने इसे ले लिया।', 'क्या आप जानते थे कि रूस इस तरह बँटा है?']}, 'id': {'title': 'Sebagian RUSIA Lebih ke Barat daripada Warsawa', 'desc': 'Kaliningrad berada di antara Polandia dan Lituania.', 'lines': ['Sebagian Rusia terletak lebih ke barat daripada Warsawa, Helsinki, dan Athena.', 'Inilah Kaliningrad. Wilayah ini tidak terhubung lewat darat dengan Rusia lainnya.', 'Letaknya di antara Polandia dan Lituania, di tepi Laut Baltik.', 'Selama berabad-abad ini kota Jerman bernama Königsberg. Uni Soviet mengambilnya di akhir Perang Dunia Kedua.', 'Tahukah kamu Rusia terpisah seperti ini?']}, 'fr': {'title': "Une partie de la RUSSIE est plus à l'ouest que Varsovie", 'desc': "Une partie de la RUSSIE est plus à l'ouest que Varsovie."}, 'de': {'title': 'Ein Teil RUSSLANDS liegt westlicher als Warschau', 'desc': 'Ein Teil RUSSLANDS liegt westlicher als Warschau.'}, 'ar': {'title': 'جزء من روسيا أبعد غربًا من وارسو', 'desc': 'جزء من روسيا أبعد غربًا من وارسو.'}, 'ja': {'title': 'ロシアの一部はワルシャワより西にある', 'desc': 'ロシアの一部はワルシャワより西にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-089-kaliningrad-warsaw", title=META["title"], seed=289, music=[(0, "curious"), (3, "somber")], emphasis={"Russia", "west", "Kaliningrad", "Königsberg"})

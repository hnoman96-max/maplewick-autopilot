"""The Giant CANAL That Doesn't Have a Single Lock. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Suez Canal 193.3 km, no locks because both ends are at about the same sea level (Wikipedia 'Suez Canal'; History.com). Panama Canal lifts ships 26 m to Gatun Lake and lowers them again (Wikipedia 'Panama Canal'). Suez shortens Rotterdam-Mumbai by 41% (Transport Geography, Hofstra).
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


SUEZ = [(32.31, 31.26), (32.31, 30.85), (32.28, 30.58), (32.38, 30.33), (32.55, 30.12), (32.56, 29.93)]
PAN = [(-79.92, 9.36), (-79.92, 9.26), (-79.85, 9.18), (-79.68, 9.1), (-79.58, 8.99), (-79.53, 8.88)]
AFR = [(4.0, 52.0), (1.5, 51.0), (-5.5, 49), (-10, 43), (-12, 36), (-18, 27), (-19, 14), (-14, 6), (-4, -5), (8, -22), (16.5, -35), (20, -36.5), (28, -35), (36, -27), (44, -10), (52, 2), (62, 11), (72.5, 18.8)]
S = [
 ("The Suez Canal doesn't have a single lock.", {"flat": {"cam": [(32, 29.5, 5000), (32.4, 30.5, 13000)], "move": 2.4}, "hl": {"EGY": (Y, 235)}, "lines": [(SUEZ, B, 16, 0.4, 1.6)]}),
 ("It's more than a hundred and ninety kilometers long, and ships just sail straight through.", {"flat": {"cam": (32.4, 30.55, 15000)}, "hl": {"EGY": (Y, 235)}, "lines": [(SUEZ, B, 18, 0.2, 3.4)], "labels": [(32.4, 31.5, "Mediterranean", 0.8), (33.0, 29.25, "Red Sea", 2.6)], "text": [("big", "193 km", 1.0, W)]}),
 ("That works because the Mediterranean and the Red Sea are at almost the same level.", {"cam": (33.5, 27.5, 4.6), "hl": {"EGY": (Y, 235)}, "lines": [(SUEZ, B, 10, 0.0, 0.1)], "labels": [(29, 33.6, "Mediterranean", 0.9), (38.6, 21.3, "Red Sea", 1.9)], "text": [("pill", "SAME LEVEL, NO LOCKS", 2.6, B)]}),
 ("In Panama, ships have to be lifted twenty-six meters, up to a lake, and then lowered back down.", {"flat": {"cam": (-79.75, 9.12, 24000)}, "hl": {"PAN": (G, 240)}, "lines": [(PAN, B, 18, 0.3, 3.6)], "text": [("big", "26 m", 1.6, Y), ("sub", "UP, THEN DOWN", 1.9, W)]}),
 ("And without Suez, a ship from Europe to India would have to go all the way around Africa.", {"cam": (28, 6, 0.95), "hl": {"EGY": (Y, 235), "IND": (O, 235)}, "lines": [(AFR, R, 10, 0.8, 3.2)], "text": [("pill", "THE LONG WAY", 1.4, R)]}),
 ("Which canal impresses you more?", {"cam": [(20, 15, 1.4), (-20, 15, 0.95)], "move": 2.0, "hl": {"EGY": (Y, 235), "PAN": (G, 240)}, "text": [("title", "SUEZ OR PANAMA?", 0.1, Y)]}),
]
META = {'title': "The Giant CANAL That Doesn't Have a Single Lock", 'desc': 'The Suez Canal is 193 km long and has no locks, because the Mediterranean and the Red Sea are at almost the same level. The Panama Canal has to lift ships 26 m up to Gatun Lake and lower them again.', 'sources': "Wikipedia ('Suez Canal', 'Panama Canal'); History.com; Transport Geography (Hofstra University).", 'tags': ['suez canal', 'panama canal', 'egypt', 'ships', 'trade'], 'cover': {'line': 1, 'off': 3.2, 'text': ['THE CANAL WITH', 'NO LOCKS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El CANAL gigante que no tiene ni una esclusa', 'desc': 'El canal de Suez mide 193 km y no tiene esclusas.', 'lines': ['El canal de Suez no tiene ni una sola esclusa.', 'Mide más de ciento noventa kilómetros, y los barcos pasan directamente.', 'Funciona porque el Mediterráneo y el mar Rojo están casi al mismo nivel.', 'En Panamá, hay que subir los barcos veintiséis metros hasta un lago, y luego volver a bajarlos.', 'Y sin Suez, un barco de Europa a la India tendría que rodear toda África.', '¿Qué canal te impresiona más?']}, 'pt': {'title': 'O CANAL gigante que não tem nenhuma eclusa', 'desc': 'O canal de Suez tem 193 km e nenhuma eclusa.', 'lines': ['O canal de Suez não tem nenhuma eclusa.', 'Ele tem mais de cento e noventa quilômetros, e os navios passam direto.', 'Isso funciona porque o Mediterrâneo e o mar Vermelho estão quase no mesmo nível.', 'No Panamá, os navios precisam ser erguidos vinte e seis metros até um lago, e depois descer de novo.', 'E sem Suez, um navio da Europa para a Índia teria que dar a volta em toda a África.', 'Qual canal impressiona mais você?']}, 'hi': {'title': 'विशाल नहर जिसमें एक भी लॉक नहीं है', 'desc': 'स्वेज़ नहर 193 किमी लंबी है और इसमें कोई लॉक नहीं है।', 'lines': ['स्वेज़ नहर में एक भी लॉक नहीं है।', 'यह एक सौ नब्बे किलोमीटर से ज़्यादा लंबी है, और जहाज़ सीधे निकल जाते हैं।', 'ऐसा इसलिए है क्योंकि भूमध्य सागर और लाल सागर लगभग एक ही स्तर पर हैं।', 'पनामा में जहाज़ों को छब्बीस मीटर ऊपर एक झील तक उठाना पड़ता है, और फिर वापस नीचे उतारना पड़ता है।', 'और स्वेज़ के बिना, यूरोप से भारत जाने वाले जहाज़ को पूरे अफ़्रीका का चक्कर लगाना पड़ता।', 'कौन सी नहर आपको ज़्यादा प्रभावित करती है?']}, 'id': {'title': 'KANAL Raksasa yang Tidak Punya Satu pun Pintu Air', 'desc': 'Terusan Suez panjangnya 193 km tanpa pintu air.', 'lines': ['Terusan Suez tidak punya satu pun pintu air.', 'Panjangnya lebih dari seratus sembilan puluh kilometer, dan kapal tinggal berlayar lurus.', 'Itu bisa terjadi karena Laut Tengah dan Laut Merah hampir sama tingginya.', 'Di Panama, kapal harus diangkat dua puluh enam meter ke sebuah danau, lalu diturunkan lagi.', 'Dan tanpa Suez, kapal dari Eropa ke India harus memutari seluruh Afrika.', 'Terusan mana yang lebih membuatmu kagum?']}, 'fr': {'title': "Le CANAL géant qui n'a pas une seule écluse", 'desc': "Le CANAL géant qui n'a pas une seule écluse."}, 'de': {'title': 'Der riesige KANAL ohne eine einzige Schleuse', 'desc': 'Der riesige KANAL ohne eine einzige Schleuse.'}, 'ar': {'title': 'القناة العملاقة بلا أي هويس', 'desc': 'القناة العملاقة بلا أي هويس.'}, 'ja': {'title': '水門が一つもない巨大な運河', 'desc': '水門が一つもない巨大な運河.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-105-suez-no-locks", title=META["title"], seed=305, music=[(0, "drive"), (3, "curious")], emphasis={"Suez", "lock", "Panama", "Africa"})

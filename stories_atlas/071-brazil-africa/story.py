"""Brazil's East Coast Is Closer to AFRICA Than to West Brazil. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Own great-circle calculations from Natural Earth: Brazil's easternmost point (34.8 W, 7.15 S, Joao Pessoa) to the West African coast ~2,890 km; to Brazil's own western tip in Acre (74.0 W) ~4,320 km.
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


def gc(a, b, n=50):
    import math
    (o1, p1), (o2, p2) = [tuple(map(math.radians, q)) for q in (a, b)]
    v = [(math.cos(p) * math.cos(o), math.cos(p) * math.sin(o), math.sin(p)) for o, p in ((o1, p1), (o2, p2))]
    d = math.acos(sum(x * y for x, y in zip(*v)))
    r = []
    for k in range(n + 1):
        s, t = math.sin((1 - k / n) * d) / math.sin(d), math.sin(k / n * d) / math.sin(d)
        x, y, z = [s * i + t * j for i, j in zip(*v)]
        r.append((math.degrees(math.atan2(y, x)), math.degrees(math.asin(z))))
    return r


E, WE, AFR = (-34.79, -7.15), (-73.99, -7.53), (-16.19, 11.04)
S = [
 ("The eastern tip of Brazil is closer to Africa than it is to western Brazil.", {"cam": (-42, 0, 1.6), "hl": {"BRA": (G, 240)}, "dots": [(*E, Y, 0.0)]}),
 ("From this point, near the city of João Pessoa, the coast of West Africa is about two thousand nine hundred kilometers away.", {"cam": (-26, 2, 2.3), "hl": {"BRA": (G, 240), "GNB": (O, 230), "GIN": (O, 230), "SEN": (O, 230), "SLE": (O, 230)}, "dots": [(*E, Y, 0.0), (*AFR, O, 2.4)], "lines": [(gc(E, AFR), O, 9, 0.6, 2.2)], "text": [("big", "~2,900 km", 2.6, O)]}),
 ("But Brazil's western edge, deep in the Amazon, is more than four thousand three hundred.", {"cam": (-54, -8, 2.2), "hl": {"BRA": (G, 240)}, "dots": [(*E, Y, 0.0), (*WE, B, 2.2)], "lines": [(gc(E, WE), B, 9, 0.6, 2.2)], "text": [("big", "~4,300 km", 2.4, B)]}),
 ("Look at the two coastlines, and you can see why. More than a hundred million years ago, they were joined together.", {"cam": (-20, -5, 1.6), "hl": {"BRA": (G, 240), "NGA": (O, 230), "CMR": (O, 230), "GAB": (O, 230), "COG": (O, 230), "AGO": (O, 230), "GNQ": (O, 230)}, "text": [("pill", "ONCE ONE LANDMASS", 2.0, Y)]}),
 ("Did you know Brazil was this wide?", {"cam": [(-40, -5, 1.8), (-40, 0, 1.0)], "move": 2.0, "hl": {"BRA": (G, 240)}, "text": [("title", "BRAZIL IS HUGE", 0.1, Y)]}),
]
META = {'title': "Brazil's East Coast Is Closer to AFRICA Than to West Brazil", 'desc': "From Brazil's eastern tip near Joao Pessoa, West Africa is about 2,900 km away, while Brazil's own western edge is more than 4,300 km away. The two continents were joined more than 100 million years ago.", 'sources': 'Great-circle distances calculated from Natural Earth coastlines; USGS and Britannica on the opening of the South Atlantic.', 'tags': ['brazil', 'africa', 'distance', 'atlantic', 'amazon', 'map facts'], 'cover': {'line': 1, 'off': 3.6, 'text': ['CLOSER TO AFRICA', 'THAN TO BRAZIL?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'La punta de Brasil está más cerca de ÁFRICA que del oeste de Brasil', 'desc': 'África queda a unos 2.900 km; el oeste de Brasil, a más de 4.300.', 'lines': ['La punta oriental de Brasil está más cerca de África que del oeste de Brasil.', 'Desde este punto, cerca de la ciudad de João Pessoa, la costa de África occidental está a unos dos mil novecientos kilómetros.', 'Pero el extremo oeste de Brasil, en plena Amazonia, está a más de cuatro mil trescientos.', 'Mira las dos costas y verás por qué. Hace más de cien millones de años estaban unidas.', '¿Sabías que Brasil era tan ancho?']}, 'pt': {'title': 'A ponta do Brasil fica mais perto da ÁFRICA que do oeste do Brasil', 'desc': 'A África fica a uns 2.900 km; o oeste do Brasil, a mais de 4.300.', 'lines': ['A ponta leste do Brasil fica mais perto da África do que do oeste do Brasil.', 'Deste ponto, perto de João Pessoa, o litoral da África Ocidental fica a cerca de dois mil e novecentos quilômetros.', 'Mas o extremo oeste do Brasil, no meio da Amazônia, fica a mais de quatro mil e trezentos.', 'Olhe os dois litorais e dá para ver por quê. Há mais de cem milhões de anos, eles eram unidos.', 'Você sabia que o Brasil era tão largo?']}, 'hi': {'title': 'ब्राज़ील का पूर्वी सिरा पश्चिमी ब्राज़ील से ज़्यादा अफ़्रीका के पास है', 'desc': 'अफ़्रीका लगभग 2,900 किमी दूर है; पश्चिमी ब्राज़ील 4,300 किमी से ज़्यादा।', 'lines': ['ब्राज़ील का पूर्वी सिरा पश्चिमी ब्राज़ील से ज़्यादा अफ़्रीका के पास है।', 'जोआओ पेसोआ शहर के पास इस बिंदु से पश्चिमी अफ़्रीका का तट लगभग दो हज़ार नौ सौ किलोमीटर दूर है।', 'लेकिन अमेज़न के भीतर ब्राज़ील का पश्चिमी छोर चार हज़ार तीन सौ किलोमीटर से भी ज़्यादा दूर है।', 'दोनों तटों को देखें तो वजह समझ आती है। दस करोड़ साल से भी पहले ये आपस में जुड़े थे।', 'क्या आप जानते थे कि ब्राज़ील इतना चौड़ा है?']}, 'id': {'title': 'Ujung Timur Brasil Lebih Dekat ke AFRIKA daripada ke Brasil Barat', 'desc': 'Afrika sekitar 2.900 km; Brasil barat lebih dari 4.300 km.', 'lines': ['Ujung timur Brasil lebih dekat ke Afrika daripada ke Brasil bagian barat.', 'Dari titik ini, dekat kota João Pessoa, pesisir Afrika Barat berjarak sekitar dua ribu sembilan ratus kilometer.', 'Tapi tepi barat Brasil, jauh di dalam Amazon, berjarak lebih dari empat ribu tiga ratus.', 'Lihat kedua garis pantainya dan kamu tahu alasannya. Lebih dari seratus juta tahun lalu, keduanya menyatu.', 'Tahukah kamu Brasil selebar ini?']}, 'fr': {'title': "La pointe du Brésil est plus proche de l'AFRIQUE que de l'ouest du Brésil", 'desc': "La pointe du Brésil est plus proche de l'AFRIQUE que de l'ouest du Brésil."}, 'de': {'title': 'Brasiliens Ostspitze liegt näher an AFRIKA als an Westbrasilien', 'desc': 'Brasiliens Ostspitze liegt näher an AFRIKA als an Westbrasilien.'}, 'ar': {'title': 'شرق البرازيل أقرب إلى أفريقيا من غرب البرازيل', 'desc': 'شرق البرازيل أقرب إلى أفريقيا من غرب البرازيل.'}, 'ja': {'title': 'ブラジル東端は西ブラジルよりアフリカに近い', 'desc': 'ブラジル東端は西ブラジルよりアフリカに近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-071-brazil-africa", title=META["title"], seed=271, music=[(0, "wonder"), (3, "somber")], emphasis={"Brazil", "Africa", "closer", "joined"})

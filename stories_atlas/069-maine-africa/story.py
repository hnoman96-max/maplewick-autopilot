"""The US State Closest to Africa Isn't Florida. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Quoddy Head, Maine to El Beddouza, Morocco: ~5,076 km (ScienceAlert/Business Insider; own great-circle check 5,078 km). Florida's nearest point is ~6,350 km from Africa. Cape Cod ~5,300 km.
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


ME, FL, MO, WS = (-66.95, 44.82), (-80.03, 26.79), (-9.25, 32.57), (-16.93, 21.9)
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


S = [
 ("Which US state is closest to Africa? It's not Florida.", {"cam": (-52, 34, 1.5), "hl": {"USA": (B, 230), "MAR": (G, 230), "ESH": (G, 230), "MRT": (G, 230)}, "dots": [(*FL, R, 0.6)], "labels": [(*FL, "Florida?", 0.7)]}),
 ("It's Maine, all the way up in the northeast.", {"cam": [(-42, 36, 1.7), (-68, 44, 5.0)], "move": 2.2, "hl": {"USA": (B, 230)}, "dots": [(*ME, Y, 0.8)], "labels": [(*ME, "Maine", 1.0)]}),
 ("From its eastern tip to Morocco is about five thousand one hundred kilometers.", {"cam": (-38, 40, 1.9), "hl": {"USA": (B, 230), "MAR": (G, 230)}, "dots": [(*ME, Y, 0.0), (*MO, O, 2.0)], "lines": [(gc(ME, MO), Y, 8, 0.4, 2.0)], "text": [("big", "~5,100 km", 1.8, Y)]}),
 ("From Florida, it's more than a thousand kilometers further.", {"cam": (-50, 34, 1.5), "hl": {"USA": (B, 230), "MAR": (G, 230), "ESH": (G, 230), "MRT": (G, 230)}, "dots": [(*FL, R, 0.0), (*ME, Y, 0.0)], "lines": [(gc(ME, MO), Y, 8, 0.0, 0.01), (gc(FL, WS), R, 8, 0.4, 1.8)], "text": [("big", "~6,350 km", 1.6, R)]}),
 ("Flat maps hide it, because North America leans east as you go up the coast. Which state did you guess?", {"cam": [(-45, 36, 1.7), (-45, 30, 1.0)], "move": 4.0, "hl": {"USA": (B, 230)}, "lines": [([FL, (-75.53, 35.25), (-69.94, 41.7), ME], O, 9, 0.4, 2.0)], "text": [("title", "MAINE, NOT FLORIDA", 2.6, Y)]}),
]
META = {'title': "The US State Closest to Africa Isn't Florida", 'desc': "Maine's eastern tip is about 5,100 km from Morocco. Florida's nearest point is about 6,350 km from Africa, because the US East Coast leans far to the east as you go north.", 'sources': 'ScienceAlert (2016) on Quoddy Head to El Beddouza; great-circle distances calculated from Natural Earth coastlines.', 'tags': ['maine', 'florida', 'africa', 'morocco', 'distance', 'map facts'], 'cover': {'line': 3, 'off': 2.4, 'text': ['CLOSEST TO AFRICA:', 'NOT FLORIDA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El estado de EE. UU. más cercano a África no es Florida', 'desc': 'Maine está a unos 5.100 km de Marruecos; Florida, a unos 6.350 km de África.', 'lines': ['¿Qué estado de Estados Unidos está más cerca de África? No es Florida.', 'Es Maine, allá arriba en el noreste.', 'Desde su punta oriental hasta Marruecos hay unos cinco mil cien kilómetros.', 'Desde Florida, son más de mil kilómetros más.', 'Los mapas planos lo ocultan, porque Norteamérica se inclina hacia el este al subir por la costa. ¿Qué estado pensaste?']}, 'pt': {'title': 'O estado dos EUA mais perto da África não é a Flórida', 'desc': 'O Maine fica a uns 5.100 km do Marrocos; a Flórida, a uns 6.350 km da África.', 'lines': ['Qual estado dos Estados Unidos fica mais perto da África? Não é a Flórida.', 'É o Maine, lá em cima, no nordeste.', 'Da ponta leste dele até o Marrocos são cerca de cinco mil e cem quilômetros.', 'Da Flórida, são mais de mil quilômetros a mais.', 'Mapas planos escondem isso, porque a América do Norte se inclina para leste conforme você sobe a costa. Em qual estado você pensou?']}, 'hi': {'title': 'अफ़्रीका के सबसे पास का अमेरिकी राज्य फ़्लोरिडा नहीं है', 'desc': 'मेन मोरक्को से लगभग 5,100 किमी दूर है; फ़्लोरिडा अफ़्रीका से लगभग 6,350 किमी।', 'lines': ['अमेरिका का कौन-सा राज्य अफ़्रीका के सबसे पास है? फ़्लोरिडा नहीं।', 'वह है मेन, सबसे ऊपर उत्तर-पूर्व में।', 'इसके पूर्वी सिरे से मोरक्को लगभग पाँच हज़ार एक सौ किलोमीटर दूर है।', 'फ़्लोरिडा से यह दूरी एक हज़ार किलोमीटर से भी ज़्यादा बढ़ जाती है।', 'सपाट नक्शे इसे छिपा देते हैं, क्योंकि तट के साथ ऊपर जाने पर उत्तरी अमेरिका पूर्व की ओर झुकता जाता है। आपने कौन-सा राज्य सोचा था?']}, 'id': {'title': 'Negara Bagian AS Terdekat ke Afrika Bukan Florida', 'desc': 'Maine sekitar 5.100 km dari Maroko; Florida sekitar 6.350 km dari Afrika.', 'lines': ['Negara bagian AS mana yang paling dekat ke Afrika? Bukan Florida.', 'Jawabannya Maine, jauh di timur laut.', 'Dari ujung timurnya ke Maroko jaraknya sekitar lima ribu seratus kilometer.', 'Dari Florida, lebih jauh lagi seribu kilometer lebih.', 'Peta datar menyembunyikannya, karena Amerika Utara condong ke timur makin ke utara. Negara bagian mana tebakanmu?']}, 'fr': {'title': "L'État américain le plus proche de l'Afrique n'est pas la Floride", 'desc': "L'État américain le plus proche de l'Afrique n'est pas la Floride."}, 'de': {'title': 'Der US-Staat, der Afrika am nächsten liegt, ist nicht Florida', 'desc': 'Der US-Staat, der Afrika am nächsten liegt, ist nicht Florida.'}, 'ar': {'title': 'أقرب ولاية أمريكية إلى أفريقيا ليست فلوريدا', 'desc': 'أقرب ولاية أمريكية إلى أفريقيا ليست فلوريدا.'}, 'ja': {'title': 'アフリカに最も近い米国の州はフロリダではない', 'desc': 'アフリカに最も近い米国の州はフロリダではない.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-069-maine-africa", title=META["title"], seed=269, music=[(0, "curious"), (3, "drive")], emphasis={"Maine", "Africa", "Florida", "Morocco"})

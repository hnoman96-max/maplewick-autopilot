"""CAPE TOWN Is Closer to Antarctica Than to Egypt. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Distances from Cape Town (18.42E, 33.93S) calculated from Natural Earth 50m: nearest Antarctic coast 3,974 km, nearest point of Nigeria 4,410 km, nearest point of Egypt 6,257 km. Africa is about 8,000 km north to south (37.3 N to 34.8 S = 72 degrees x 111 km).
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


def gc(a, b, n=80, long=False):
    import math
    (o1, p1), (o2, p2) = [tuple(map(math.radians, q)) for q in (a, b)]
    u, w = [(math.cos(p) * math.cos(o), math.cos(p) * math.sin(o), math.sin(p)) for o, p in ((o1, p1), (o2, p2))]
    d = math.acos(sum(x * y for x, y in zip(u, w)))
    e = [(y - x * math.cos(d)) / math.sin(d) for x, y in zip(u, w)]
    end = d - 2 * math.pi if long else d
    r = []
    for k in range(n + 1):
        t = end * k / n
        x, y, z = [i * math.cos(t) + j * math.sin(t) for i, j in zip(u, e)]
        r.append((math.degrees(math.atan2(y, x)), math.degrees(math.asin(z))))
    return r


CT, ANT, EGY, NGA = (18.42, -33.93), (33.12, -68.69), (24.98, 22.0), (8.29, 4.56)
S = [
 ("Cape Town is closer to Antarctica than it is to Egypt.", {"cy": 0.52, "cam": [(22, -22, 1.15), (22, -24, 1.28)], "hl": {"ZAF": (G, 240), "EGY": (Y, 240), "ATA": (B, 200)}, "lines": [(gc(CT, ANT), B, 11, 0.0, 1.0), (gc(CT, EGY), Y, 11, 1.1, 1.2)], "dots": [(*CT, R, 0.0)]}),
 ("From here, the coast of Antarctica is about four thousand kilometers away.", {"cy": 0.52, "cam": [(20, -36, 1.9), (24, -52, 1.6)], "move": 2.8, "hl": {"ZAF": (G, 240), "ATA": (B, 200)}, "lines": [(gc(CT, ANT), B, 11, 0.2, 2.2)], "dots": [(*CT, R, 0.0), (*ANT, B, 2.3)], "text": [("big", "4,000 km", 2.0, B), ("sub", "to Antarctica", 2.2, W)]}),
 ("Egypt is more than six thousand kilometers away. Even Nigeria is further than Antarctica.", {"cy": 0.52, "cam": (20, -6, 1.4), "hl": {"ZAF": (G, 240), "EGY": (Y, 240), "NGA": (O, 240)}, "lines": [(gc(CT, EGY), Y, 11, 0.2, 1.6), (gc(CT, NGA), O, 11, 3.0, 1.0)], "dots": [(*CT, R, 0.0)], "text": [("big", "6,250 km", 1.6, Y), ("sub", "to Egypt", 1.8, W)]}),
 ("That's how big Africa is. It stretches about eight thousand kilometers from north to south.", {"cy": 0.52, "cam": [(18, 10, 1.3), (20, -30, 1.3)], "move": 5.0, "hl": {"ZAF": (G, 240), "EGY": (Y, 240), "ATA": (B, 200)}, "text": [("big", "8,000 km", 1.6, Y), ("sub", "north to south", 1.8, W)]}),
 ("So where would you go first: the pyramids, or the penguins?", {"cy": 0.52, "cam": [(20, -30, 1.7), (22, -25, 1.1)], "move": 2.0, "hl": {"ZAF": (G, 240), "EGY": (Y, 240), "ATA": (B, 200)}, "text": [("title", "EGYPT OR ICE?", 0.1, Y)]}),
]
META = {'title': 'CAPE TOWN Is Closer to Antarctica Than to Egypt', 'desc': 'Cape Town is about 4,000 km from the coast of Antarctica, but more than 6,000 km from the nearest part of Egypt. Even Nigeria is further away.', 'sources': 'Distances calculated from Natural Earth map data.', 'tags': ['cape town', 'south africa', 'antarctica', 'egypt', 'africa'], 'cover': {'line': 0, 'off': 1.9, 'text': ['CLOSER TO ICE', 'THAN EGYPT'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'CIUDAD DEL CABO está más cerca de la Antártida que de Egipto', 'desc': 'La Antártida está a unos 4.000 km y Egipto a más de 6.000.', 'lines': ['Ciudad del Cabo está más cerca de la Antártida que de Egipto.', 'Desde aquí, la costa de la Antártida está a unos cuatro mil kilómetros.', 'Egipto está a más de seis mil kilómetros. Hasta Nigeria está más lejos que la Antártida.', 'Así de grande es África. Mide unos ocho mil kilómetros de norte a sur.', 'Entonces, ¿adónde irías primero: a las pirámides o a ver pingüinos?']}, 'pt': {'title': 'A CIDADE DO CABO fica mais perto da Antártida que do Egito', 'desc': 'A Antártida fica a cerca de 4.000 km e o Egito a mais de 6.000.', 'lines': ['A Cidade do Cabo fica mais perto da Antártida do que do Egito.', 'Daqui, a costa da Antártida fica a cerca de quatro mil quilômetros.', 'O Egito fica a mais de seis mil quilômetros. Até a Nigéria fica mais longe que a Antártida.', 'A África é grande assim. Ela se estende por cerca de oito mil quilômetros de norte a sul.', 'Então, aonde você iria primeiro: às pirâmides ou aos pinguins?']}, 'hi': {'title': 'केप टाउन मिस्र से ज़्यादा अंटार्कटिका के करीब है', 'desc': 'अंटार्कटिका लगभग 4,000 किमी और मिस्र 6,000 किमी से ज़्यादा दूर है।', 'lines': ['केप टाउन मिस्र से ज़्यादा अंटार्कटिका के करीब है।', 'यहाँ से अंटार्कटिका का तट लगभग चार हज़ार किलोमीटर दूर है।', 'मिस्र छह हज़ार किलोमीटर से ज़्यादा दूर है। नाइजीरिया भी अंटार्कटिका से ज़्यादा दूर है।', 'अफ़्रीका इतना बड़ा है। यह उत्तर से दक्षिण तक लगभग आठ हज़ार किलोमीटर फैला है।', 'तो आप पहले कहाँ जाएँगे: पिरामिड देखने या पेंगुइन?']}, 'id': {'title': 'CAPE TOWN lebih dekat ke Antarktika daripada ke Mesir', 'desc': 'Antarktika sekitar 4.000 km, Mesir lebih dari 6.000 km.', 'lines': ['Cape Town lebih dekat ke Antarktika daripada ke Mesir.', 'Dari sini, pantai Antarktika berjarak sekitar empat ribu kilometer.', 'Mesir lebih dari enam ribu kilometer. Nigeria pun lebih jauh daripada Antarktika.', 'Sebesar itulah Afrika. Panjangnya sekitar delapan ribu kilometer dari utara ke selatan.', 'Jadi, kamu mau ke mana dulu: piramida atau penguin?']}, 'fr': {'title': "LE CAP est plus proche de l'Antarctique que de l'Égypte", 'desc': "LE CAP est plus proche de l'Antarctique que de l'Égypte."}, 'de': {'title': 'KAPSTADT liegt näher an der Antarktis als an Ägypten', 'desc': 'KAPSTADT liegt näher an der Antarktis als an Ägypten.'}, 'ar': {'title': 'كيب تاون أقرب إلى أنتاركتيكا من مصر', 'desc': 'كيب تاون أقرب إلى أنتاركتيكا من مصر.'}, 'ja': {'title': 'ケープタウンはエジプトより南極に近い', 'desc': 'ケープタウンはエジプトより南極に近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-109-cape-town-antarctica", title=META["title"], seed=309, music=[(0, "curious"), (3, "drive")], emphasis={"Antarctica", "Egypt", "Nigeria", "penguins"})

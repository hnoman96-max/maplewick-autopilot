"""Fly 9,000 km From Paris and You're STILL in France. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Paris CDG 49.01 N 2.55 E; Reunion Roland Garros 20.89 S 55.51 E: 9,369 km great-circle (calculated; Wikipedia lists 9,349). Longest currently active domestic flight (Wikipedia 'World's longest domestic flight'). Reunion is a French overseas department and an EU outermost region; it uses the euro.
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


PAR, REU = (2.55, 49.01), (55.51, -20.89)
S = [
 ("Fly nine thousand kilometers from Paris, and you're still in France.", {"cy": 0.52, "cam": [(30, 12, 1.2), (30, 12, 1.32)], "hl": {"FRA": (B, 245)}, "lines": [(gc(PAR, REU), Y, 10, 0.0, 1.8)], "dots": [(*PAR, B, 0.0), (*REU, R, 1.8)]}),
 ("This is Réunion, a small island east of Madagascar.", {"cy": 0.52, "cam": [(45, -12, 1.4), (51, -20, 3.4)], "move": 1.8, "hl": {"FRA": (B, 245), "MDG": (G, 215)}, "dots": [(*REU, R, 0.0)], "labels": [(56.5, -18.6, "Réunion", 0.8), (46.2, -27.6, "Madagascar", 1.5)]}),
 ("But it's a full part of France, and of the European Union. People there pay in euros.", {"flat": {"cy": 0.52, "cam": (55.51, -21.1, 34000)}, "hl": {"FRA": (B, 245)}, "text": [("pill", "PART OF FRANCE", 0.4, B), ("pill", "PART OF THE EU", 1.6, Y)]}),
 ("That makes this the longest domestic flight you can regularly take today.", {"cy": 0.52, "cam": (30, 14, 1.0), "hl": {"FRA": (B, 245)}, "lines": [(gc(PAR, REU), Y, 10, 0.0, 2.6)], "dots": [(*PAR, B, 0.0), (*REU, R, 0.0)], "text": [("big", "~9,350 km", 1.0, Y), ("sub", "one country", 1.3, W)]}),
 ("So, window or aisle?", {"cy": 0.52, "cam": [(50, -10, 2.0), (30, 10, 0.95)], "move": 2.0, "hl": {"FRA": (B, 245)}, "lines": [(gc(PAR, REU), Y, 10, 0.0, 0.1)], "text": [("title", "STILL FRANCE", 0.1, Y)]}),
]
META = {'title': "Fly 9,000 km From Paris and You're STILL in France", 'desc': 'Réunion is an island in the Indian Ocean, but it is a full part of France and of the EU. The flight from Paris covers about 9,350 km, which makes it the longest domestic flight in regular service.', 'sources': "Wikipedia ('World's longest domestic flight'); distance calculated from airport coordinates.", 'tags': ['reunion', 'france', 'longest flight', 'indian ocean', 'paris'], 'cover': {'line': 3, 'off': 3.0, 'text': ['9,000 KM FLIGHT,', 'SAME COUNTRY'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Vuelas 9.000 km desde París y SIGUES en Francia', 'desc': 'Reunión es una isla del océano Índico y es parte plena de Francia.', 'lines': ['Vuela nueve mil kilómetros desde París, y sigues en Francia.', 'Esta es Reunión, una pequeña isla al este de Madagascar.', 'Pero es parte plena de Francia y de la Unión Europea. Allí se paga en euros.', 'Eso lo convierte en el vuelo nacional regular más largo que puedes tomar hoy.', 'Entonces, ¿ventana o pasillo?']}, 'pt': {'title': 'Voe 9.000 km de Paris e você AINDA está na França', 'desc': 'Reunião é uma ilha no oceano Índico e faz parte da França.', 'lines': ['Voe nove mil quilômetros de Paris, e você ainda está na França.', 'Esta é Reunião, uma pequena ilha a leste de Madagascar.', 'Mas ela é parte plena da França e da União Europeia. Lá se paga em euros.', 'Isso faz deste o voo doméstico regular mais longo que você pode pegar hoje.', 'Então, janela ou corredor?']}, 'hi': {'title': 'पेरिस से 9,000 किमी उड़ें और फिर भी फ़्रांस में ही रहें', 'desc': 'रियूनियन हिंद महासागर का एक द्वीप है और फ़्रांस का पूरा हिस्सा है।', 'lines': ['पेरिस से नौ हज़ार किलोमीटर उड़िए, और आप अब भी फ़्रांस में हैं।', 'यह रीयूनियन है, मेडागास्कर के पूर्व में एक छोटा द्वीप।', 'लेकिन यह पूरी तरह फ़्रांस और यूरोपीय संघ का हिस्सा है। यहाँ लोग यूरो में भुगतान करते हैं।', 'इसलिए यह आज की सबसे लंबी नियमित घरेलू उड़ान है।', 'तो, खिड़की वाली सीट या गलियारे वाली?']}, 'id': {'title': 'Terbang 9.000 km dari Paris dan MASIH di Prancis', 'desc': 'Réunion adalah pulau di Samudra Hindia dan bagian penuh dari Prancis.', 'lines': ['Terbang sembilan ribu kilometer dari Paris, dan kamu masih di Prancis.', 'Ini Réunion, pulau kecil di sebelah timur Madagaskar.', 'Tapi ini bagian penuh dari Prancis dan Uni Eropa. Orang di sana membayar dengan euro.', 'Itu menjadikannya penerbangan domestik reguler terpanjang saat ini.', 'Jadi, dekat jendela atau lorong?']}, 'fr': {'title': '9 000 km de vol depuis Paris et TOUJOURS en France', 'desc': '9 000 km de vol depuis Paris et TOUJOURS en France.'}, 'de': {'title': '9.000 km Flug ab Paris und IMMER NOCH in Frankreich', 'desc': '9.000 km Flug ab Paris und IMMER NOCH in Frankreich.'}, 'ar': {'title': 'تطير 9000 كم من باريس وتبقى في فرنسا', 'desc': 'تطير 9000 كم من باريس وتبقى في فرنسا.'}, 'ja': {'title': 'パリから9000km飛んでもまだフランス', 'desc': 'パリから9000km飛んでもまだフランス.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-097-paris-reunion", title=META["title"], seed=297, music=[(0, "drive"), (2, "curious")], emphasis={"France", "Réunion", "longest", "domestic"})

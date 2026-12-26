"""A Town in NORWAY Is Further East Than Istanbul. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Vardo 70.37 N 31.11 E; St Petersburg 30.3 E; Kyiv 30.5 E; Istanbul 29.0 E (Wikipedia 'Vardo (town)'; Seabourn port guide). Oslo 10.75 E.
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


VAR, OSL, SPB, IST, KYI = (31.11, 70.37), (10.75, 59.91), (30.31, 59.94), (28.98, 41.01), (30.52, 50.45)
S = [
 ("Norway has a town that's further east than Istanbul.", {"flat": {"cam": (22, 61, 830)}, "hl": {"NOR": (B, 235), "TUR": (R, 220)}, "dots": [(*VAR, Y, 0.0), (*IST, O, 0.0)], "labels": [(*IST, "Istanbul", 0.1), (25, 68.6, "Vardø", 0.1)], "lines": [lon(31.11, 70.3, 36, 0.6)]}),
 ("It's called Vardø, and it sits on an island at the edge of the Arctic Ocean.", {"flat": {"cam": [(20, 66, 1100), (29, 69.8, 3600)], "move": 3.0}, "hl": {"NOR": (B, 235)}, "dots": [(*VAR, Y, 0.0)], "labels": [(*VAR, "Vardø", 1.4)], "text": [("big", "31° E", 2.2, Y)]}),
 ("It's also further east than Saint Petersburg, in Russia, and Kyiv, in Ukraine.", {"flat": {"cam": (25, 60, 1150)}, "hl": {"NOR": (B, 235), "RUS": (R, 190), "UKR": (G, 220)}, "dots": [(*VAR, Y, 0.0), (*SPB, W, 0.6), (*KYI, W, 2.4)], "labels": [(24, 59.0, "St. Petersburg", 0.7), (25.5, 49.4, "Kyiv", 2.5)], "lines": [lon(31.11, 70.3, 42, 0.0, 1.0)]}),
 ("Norway curls over the top of Sweden and Finland, all the way to the Russian border.", {"flat": {"cam": (20, 65, 1150)}, "hl": {"NOR": (B, 235), "SWE": (G, 210), "FIN": (O, 210), "RUS": (R, 190)}, "lines": [([(7, 60.5), (11, 64), (15, 67.6), (20, 69.4), (25, 70.3), (30, 70.2)], Y, 11, 0.4, 2.6)], "text": [("pill", "OVER THE TOP", 2.0, B)]}),
 ("Did you picture Norway this far east?", {"cam": [(28, 62, 2.4), (25, 50, 1.0)], "move": 2.0, "hl": {"NOR": (B, 235), "TUR": (R, 220)}, "dots": [(*VAR, Y, 0.0)], "text": [("title", "NORWAY GOES EAST", 0.1, Y)]}),
]
META = {'title': 'A Town in NORWAY Is Further East Than Istanbul', 'desc': "Vardø, on Norway's Arctic coast, sits at 31 degrees east. That is further east than Istanbul, Saint Petersburg and Kyiv, because Norway wraps over the top of Sweden and Finland.", 'sources': "City coordinates; Wikipedia ('Vardø (town)').", 'tags': ['norway', 'istanbul', 'vardo', 'longitude', 'arctic', 'map facts'], 'cover': {'line': 0, 'off': 2.2, 'text': ['NORWAY IS EAST', 'OF ISTANBUL?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Un pueblo de NORUEGA está más al este que Estambul', 'desc': 'Vardø está a 31° este, más al este que Estambul y Kiev.', 'lines': ['Noruega tiene un pueblo que está más al este que Estambul.', 'Se llama Vardø y está en una isla al borde del océano Ártico.', 'También está más al este que San Petersburgo, en Rusia, y Kiev, en Ucrania.', 'Noruega se curva por encima de Suecia y Finlandia, hasta la frontera rusa.', '¿Imaginabas que Noruega llegaba tan al este?']}, 'pt': {'title': 'Uma cidade da NORUEGA fica mais a leste que Istambul', 'desc': 'Vardø fica a 31° leste, mais a leste que Istambul e Kiev.', 'lines': ['A Noruega tem uma cidade que fica mais a leste que Istambul.', 'Ela se chama Vardø e fica numa ilha à beira do oceano Ártico.', 'Também fica mais a leste que São Petersburgo, na Rússia, e Kiev, na Ucrânia.', 'A Noruega se curva por cima da Suécia e da Finlândia, até a fronteira russa.', 'Você imaginava a Noruega tão a leste?']}, 'hi': {'title': 'नॉर्वे का एक शहर इस्तांबुल से भी पूर्व में है', 'desc': 'वार्डो 31° पूर्व पर है, इस्तांबुल और कीव से भी पूर्व में।', 'lines': ['नॉर्वे में एक ऐसा शहर है जो इस्तांबुल से भी ज़्यादा पूर्व में है।', 'इसका नाम वार्डो है, और यह आर्कटिक महासागर के किनारे एक द्वीप पर बसा है।', 'यह रूस के सेंट पीटर्सबर्ग और यूक्रेन के कीव से भी पूर्व में है।', 'नॉर्वे स्वीडन और फ़िनलैंड के ऊपर से मुड़कर रूस की सीमा तक जाता है।', 'क्या आपने सोचा था कि नॉर्वे इतना पूर्व तक जाता है?']}, 'id': {'title': 'Kota di NORWEGIA Ini Lebih ke Timur daripada Istanbul', 'desc': 'Vardø berada di 31° timur, lebih timur daripada Istanbul dan Kyiv.', 'lines': ['Norwegia punya kota yang letaknya lebih ke timur daripada Istanbul.', 'Namanya Vardø, di sebuah pulau di tepi Samudra Arktik.', 'Kota ini juga lebih timur daripada Saint Petersburg di Rusia dan Kyiv di Ukraina.', 'Norwegia melengkung di atas Swedia dan Finlandia, sampai ke perbatasan Rusia.', 'Pernah membayangkan Norwegia sejauh ini ke timur?']}, 'fr': {'title': "Une ville de NORVÈGE est plus à l'est qu'Istanbul", 'desc': "Une ville de NORVÈGE est plus à l'est qu'Istanbul."}, 'de': {'title': 'Eine Stadt in NORWEGEN liegt östlicher als Istanbul', 'desc': 'Eine Stadt in NORWEGEN liegt östlicher als Istanbul.'}, 'ar': {'title': 'بلدة في النرويج أبعد شرقًا من إسطنبول', 'desc': 'بلدة في النرويج أبعد شرقًا من إسطنبول.'}, 'ja': {'title': 'ノルウェーのある町はイスタンブールより東にある', 'desc': 'ノルウェーのある町はイスタンブールより東にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-079-norway-istanbul", title=META["title"], seed=279, music=[(0, "curious"), (3, "drive")], emphasis={"Norway", "east", "Istanbul", "Vardø"})

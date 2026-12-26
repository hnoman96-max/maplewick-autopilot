"""London Is Further NORTH Than Most Big Canadian Cities. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
London 51.5 N; Calgary 51.05, Vancouver 49.28, Toronto 43.70, Montreal 45.50 N. Edmonton (53.55) is north of London. Winnipeg 49.88 N.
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


LON = (-0.12, 51.5)
CA = [(-123.12, 49.28, "Vancouver"), (-114.08, 51.05, "Calgary"), (-97.17, 49.88, "Winnipeg"), (-79.42, 43.7, "Toronto"), (-73.59, 45.5, "Montreal")]
S = [
 ("London is further north than almost every big city in Canada.", {"flat": {"cam": (-56, 50, 370)}, "hl": {"CAN": (R, 220), "GBR": (B, 220)}, "dots": [(*LON, Y, 0.0)], "labels": [(*LON, "London", 0.1)], "lines": [lat(51.5, -0.1, -128, 0.5, 1.8)]}),
 ("Vancouver, Calgary, Toronto and Montreal are all further south.", {"flat": {"cam": (-98, 48, 850)}, "hl": {"CAN": (R, 220)}, "dots": [(a, b, W, 0.3 + 0.5 * i) for i, (a, b, n) in enumerate(CA) if n != "Winnipeg"], "labels": [(-116.5, 45.6, "Vancouver", 0.35), (-112, 52.6, "Calgary", 0.85), (-83, 40.2, "Toronto", 1.85), (-77.5, 46.4, "Montreal", 2.35)], "lines": [lat(51.5, -130, -60, 0.0, 0.6)]}),
 ("The big exception is Edmonton.", {"flat": {"cam": (-113, 52, 2000)}, "hl": {"CAN": (R, 220)}, "dots": [(-113.5, 53.55, G, 0.3), (-114.08, 51.05, W, 0.0)], "labels": [(-113.5, 53.55, "Edmonton", 0.4), (-114.08, 50.2, "Calgary", 0.0)], "lines": [lat(51.5, -130, -96, 0.0, 0.01)]}),
 ("But winters in Winnipeg can drop below minus thirty, while snow in London is a news story. The difference is mild air from the Atlantic.", {"flat": {"cam": [(-97, 50, 1500), (-4, 52, 1500)], "move": 5.5}, "hl": {"CAN": (R, 220), "GBR": (B, 220)}, "dots": [(-97.17, 49.88, W, 0.0), (*LON, Y, 0.0)], "labels": [(-97.17, 49.88, "Winnipeg", 0.1), (*LON, "London", 3.0)], "text": [("title", "WINNIPEG: \u221230\u00b0C", 0.8, B)]}),
 ("Which city surprised you?", {"cam": [(-60, 52, 1.4), (-60, 45, 1.0)], "move": 2.0, "hl": {"CAN": (R, 220), "GBR": (B, 220)}, "text": [("title", "LONDON IS UP THERE", 0.1, Y)]}),
]
META = {'title': 'London Is Further NORTH Than Most Big Canadian Cities', 'desc': "London sits at 51.5 degrees north, further north than Vancouver, Calgary, Toronto and Montreal. Edmonton is the big exception. London's winters are far milder because of air warmed by the Atlantic.", 'sources': "City coordinates; Seager et al. (2002) on Europe's mild winters; Environment Canada (Winnipeg climate).", 'tags': ['london', 'canada', 'latitude', 'toronto', 'vancouver', 'map facts'], 'cover': {'line': 1, 'off': 2.6, 'text': ['LONDON IS NORTH', 'OF TORONTO'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Londres está más al NORTE que casi todo Canadá urbano', 'desc': 'Londres está más al norte que Vancouver, Calgary, Toronto y Montreal.', 'lines': ['Londres está más al norte que casi todas las grandes ciudades de Canadá.', 'Vancouver, Calgary, Toronto y Montreal están más al sur.', 'La gran excepción es Edmonton.', 'Pero en Winnipeg el invierno puede bajar de treinta bajo cero, mientras que la nieve en Londres es noticia. La diferencia es el aire suave del Atlántico.', '¿Qué ciudad te sorprendió?']}, 'pt': {'title': 'Londres fica mais ao NORTE que as grandes cidades do Canadá', 'desc': 'Londres fica mais ao norte que Vancouver, Calgary, Toronto e Montreal.', 'lines': ['Londres fica mais ao norte que quase todas as grandes cidades do Canadá.', 'Vancouver, Calgary, Toronto e Montreal ficam mais ao sul.', 'A grande exceção é Edmonton.', 'Mas o inverno em Winnipeg pode passar de trinta graus negativos, enquanto neve em Londres vira notícia. A diferença é o ar ameno do Atlântico.', 'Qual cidade surpreendeu você?']}, 'hi': {'title': 'लंदन कनाडा के ज़्यादातर बड़े शहरों से उत्तर में है', 'desc': 'लंदन वैंकूवर, कैलगरी, टोरंटो और मॉन्ट्रियल से ज़्यादा उत्तर में है।', 'lines': ['लंदन कनाडा के लगभग हर बड़े शहर से ज़्यादा उत्तर में है।', 'वैंकूवर, कैलगरी, टोरंटो और मॉन्ट्रियल सभी इससे दक्षिण में हैं।', 'बड़ा अपवाद है एडमंटन।', 'लेकिन विनिपेग में सर्दियों में तापमान शून्य से तीस डिग्री नीचे जा सकता है, जबकि लंदन में बर्फ़ गिरना ख़बर बन जाती है। फ़र्क है अटलांटिक से आने वाली हल्की हवा का।', 'किस शहर ने आपको चौंकाया?']}, 'id': {'title': 'London Lebih ke UTARA daripada Kota Besar Kanada', 'desc': 'London lebih utara daripada Vancouver, Calgary, Toronto, dan Montreal.', 'lines': ['London terletak lebih ke utara daripada hampir semua kota besar di Kanada.', 'Vancouver, Calgary, Toronto, dan Montreal semuanya lebih ke selatan.', 'Pengecualian besarnya adalah Edmonton.', 'Tapi musim dingin di Winnipeg bisa turun di bawah minus tiga puluh, sementara salju di London jadi berita. Bedanya adalah udara lembut dari Atlantik.', 'Kota mana yang mengejutkanmu?']}, 'fr': {'title': 'Londres est plus au NORD que Toronto et Vancouver', 'desc': 'Londres est plus au NORD que Toronto et Vancouver.'}, 'de': {'title': 'London liegt NÖRDLICHER als Toronto und Vancouver', 'desc': 'London liegt NÖRDLICHER als Toronto und Vancouver.'}, 'ar': {'title': 'لندن أبعد شمالًا من تورونتو وفانكوفر', 'desc': 'لندن أبعد شمالًا من تورونتو وفانكوفر.'}, 'ja': {'title': 'ロンドンはトロントやバンクーバーより北にある', 'desc': 'ロンドンはトロントやバンクーバーより北にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-066-london-canada", title=META["title"], seed=266, music=[(0, "drive"), (3, "curious")], emphasis={"London", "north", "Edmonton", "Winnipeg"})

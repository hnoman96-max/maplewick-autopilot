"""Almost ALL of South America Is East of Miami. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Miami 80.2 W. Mainland South America's westernmost point is Punta Parinas, Peru, 81.3 W; only slivers of Peru and Ecuador lie west of Miami. Santiago 70.7 W and New York 74.0 W; Lima 77.0 W.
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


from flat import continent  # noqa: E402
SA = {k: (G, 230) for k in continent("South America")}
MIA = (-80.23, 25.79)
S = [
 ("Almost all of South America is further east than Miami.", {"flat": {"cam": (-62, -8, 720)}, "hl": SA, "dots": [(*MIA, O, 0.0)], "labels": [(*MIA, "Miami", 0.1)], "lines": [lon(-80.23, 25.8, -56, 0.5, 1.8)]}),
 ("Draw a line straight south from Miami, and you barely clip the coast of Ecuador and Peru.", {"flat": {"cam": [(-80, 18, 1300), (-79, -3, 2200)], "move": 4.5}, "hl": dict(SA, ECU=(Y, 255), PER=(O, 255)), "lines": [lon(-80.23, 25.8, -20, 0.0, 3.6, W)]}),
 ("Even Santiago, in Chile, on the Pacific side, is further east than New York.", {"flat": {"cam": (-72, 4, 640)}, "hl": {"CHL": (R, 255)}, "dots": [(-70.67, -33.45, Y, 0.0), (-73.98, 40.75, B, 0.6)], "labels": [(-70.67, -33.45, "Santiago", 0.1), (-73.98, 40.75, "New York", 0.7)], "lines": [lon(-73.98, 40.7, -40, 1.0, 1.4, B)]}),
 ("We call it South America, but southeast America would be closer to the truth.", {"flat": {"cam": (-80, 5, 420)}, "hl": dict(SA, USA=(B, 200)), "text": [("pill", "MORE LIKE SOUTHEAST", 1.6, O)]}),
 ("Did your mental map get this right?", {"cam": [(-65, 0, 1.6), (-70, 5, 1.0)], "move": 2.0, "hl": SA, "text": [("title", "CHECK A MAP", 0.1, Y)]}),
]
META = {'title': 'Almost ALL of South America Is East of Miami', 'desc': 'Draw a line straight south from Miami and it only clips the edge of Ecuador and Peru. Nearly all of South America lies further east, and Santiago, on the Pacific side, is further east than New York.', 'sources': 'City coordinates; Natural Earth coastlines (westernmost mainland point near 81.3 W in Peru).', 'tags': ['south america', 'miami', 'longitude', 'chile', 'peru', 'map facts'], 'cover': {'line': 0, 'off': 2.4, 'text': ['SOUTH AMERICA?', 'EAST OF MIAMI'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Casi TODA Sudamérica está al este de Miami', 'desc': 'Una línea al sur desde Miami apenas toca Ecuador y Perú.', 'lines': ['Casi toda Sudamérica está más al este que Miami.', 'Traza una línea recta hacia el sur desde Miami, y apenas rozas la costa de Ecuador y Perú.', 'Incluso Santiago de Chile, del lado del Pacífico, está más al este que Nueva York.', 'La llamamos América del Sur, pero América del Sureste se acercaría más a la verdad.', '¿Tu mapa mental lo tenía bien?']}, 'pt': {'title': 'Quase TODA a América do Sul fica a leste de Miami', 'desc': 'Uma linha ao sul de Miami mal toca o Equador e o Peru.', 'lines': ['Quase toda a América do Sul fica mais a leste que Miami.', 'Trace uma linha reta para o sul a partir de Miami, e você mal encosta no litoral do Equador e do Peru.', 'Até Santiago, no Chile, do lado do Pacífico, fica mais a leste que Nova York.', 'Chamamos de América do Sul, mas América do Sudeste estaria mais perto da verdade.', 'Seu mapa mental acertou?']}, 'hi': {'title': 'लगभग पूरा दक्षिण अमेरिका मियामी के पूर्व में है', 'desc': 'मियामी से सीधी दक्षिण की रेखा इक्वाडोर और पेरू को मुश्किल से छूती है।', 'lines': ['लगभग पूरा दक्षिण अमेरिका मियामी से ज़्यादा पूर्व में है।', 'मियामी से सीधे दक्षिण की ओर रेखा खींचें, तो वह इक्वाडोर और पेरू के तट को मुश्किल से छूती है।', 'प्रशांत के किनारे वाले चिली का सैंटियागो भी न्यूयॉर्क से ज़्यादा पूर्व में है।', 'हम इसे दक्षिण अमेरिका कहते हैं, लेकिन दक्षिण-पूर्व अमेरिका कहना सच के ज़्यादा क़रीब होगा।', 'क्या आपके मन का नक्शा सही था?']}, 'id': {'title': 'Hampir SELURUH Amerika Selatan Ada di Timur Miami', 'desc': 'Garis lurus ke selatan dari Miami hanya menyentuh tepi Ekuador dan Peru.', 'lines': ['Hampir seluruh Amerika Selatan terletak lebih ke timur daripada Miami.', 'Tarik garis lurus ke selatan dari Miami, dan garis itu hanya menyentuh pesisir Ekuador dan Peru.', 'Bahkan Santiago di Chili, di sisi Pasifik, lebih ke timur daripada New York.', 'Kita menyebutnya Amerika Selatan, tapi Amerika Tenggara sebenarnya lebih tepat.', 'Apakah peta di kepalamu sudah benar?']}, 'fr': {'title': "Presque TOUTE l'Amérique du Sud est à l'est de Miami", 'desc': "Presque TOUTE l'Amérique du Sud est à l'est de Miami."}, 'de': {'title': 'Fast GANZ Südamerika liegt östlich von Miami', 'desc': 'Fast GANZ Südamerika liegt östlich von Miami.'}, 'ar': {'title': 'أمريكا الجنوبية كلها تقريبًا شرق ميامي', 'desc': 'أمريكا الجنوبية كلها تقريبًا شرق ميامي.'}, 'ja': {'title': '南米のほぼ全域はマイアミより東にある', 'desc': '南米のほぼ全域はマイアミより東にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-068-south-america-east", title=META["title"], seed=268, music=[(0, "curious"), (3, "wonder")], emphasis={"Miami", "east", "Santiago", "southeast"})

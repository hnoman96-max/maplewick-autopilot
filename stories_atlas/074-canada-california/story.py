"""Part of CANADA Is Further South Than California's Border. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Canada's southernmost point, Middle Island in Lake Erie, 41.68 N; California's northern border is the 42nd parallel. Point Pelee (mainland) ~41.9 N. Middle Island is also slightly south of downtown Chicago's 41.88 N.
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


MI, PEL, CAL = (-82.68, 41.68), (-82.51, 41.91), [(-124.2, 42.0), (-120.0, 42.0), (-120.0, 39.0), (-114.6, 35.0), (-114.7, 32.7), (-117.1, 32.5), (-118.5, 34.0), (-120.6, 34.6), (-121.9, 36.6), (-122.5, 37.8), (-123.8, 39.3), (-124.4, 40.4)]
S = [
 ("Part of Canada is further south than part of California.", {"flat": {"cam": (-101, 41, 880)}, "hl": {"CAN": (R, 220)}, "dots": [(*MI, Y, 0.0)], "lines": [(CAL + CAL[:1], O, 8, 0.0, 0.9), lat(42.0, -82.7, -125, 0.8, 1.6)], "labels": [(-120.0, 36.8, "California", 0.2), (-81.5, 40.0, "Canada", 0.2)]}),
 ("California's northern border is a straight line at forty-two degrees north.", {"flat": {"cam": (-119.5, 39.5, 2500)}, "lines": [(CAL + CAL[:1], O, 8, 0.0, 0.8), lat(42.0, -128, -112, 0.8, 1.4)], "text": [("big", "42\u00b0 N", 1.4, Y)]}),
 ("But in Lake Erie, a tiny Canadian island called Middle Island reaches below that line.", {"flat": {"cam": [(-86, 43, 2200), (-82.6, 41.85, 15000)], "move": 3.0}, "hl": {"CAN": (R, 220)}, "dots": [(*MI, Y, 1.6)], "labels": [(*MI, "Middle Island", 1.8)], "lines": [lat(42.0, -96, -76, 0.0, 0.8)]}),
 ("Nobody lives there. It's the southernmost piece of land in Canada, and it's further south than downtown Chicago.", {"flat": {"cam": (-85.2, 41.9, 4600)}, "hl": {"CAN": (R, 220)}, "dots": [(*MI, Y, 0.0), (-87.63, 41.88, B, 2.6)], "labels": [(-82.4, 41.05, "Middle Island", 0.1), (-87.63, 41.88, "Chicago", 2.8)], "lines": [lat(41.68, -82.7, -89, 1.0, 1.6)]}),
 ("Would you have believed it without a map?", {"cam": [(-83, 42, 6.0), (-95, 45, 1.0)], "move": 2.4, "hl": {"CAN": (R, 220)}, "text": [("title", "CANADA GOES SOUTH", 0.1, Y)]}),
]
META = {'title': "Part of CANADA Is Further South Than California's Border", 'desc': "California's northern border is at 42 degrees north. Middle Island, in Lake Erie, is Canada's southernmost land at about 41.7 degrees north, further south than downtown Chicago.", 'sources': "Wikipedia ('Middle Island (Lake Erie)', 'Extreme points of Canada'); Canadian Geographic.", 'tags': ['canada', 'california', 'middle island', 'lake erie', 'latitude', 'map facts'], 'cover': {'line': 0, 'off': 1.8, 'text': ['CANADA IS SOUTH', 'OF CALIFORNIA?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Parte de CANADÁ está más al sur que parte de California', 'desc': 'La isla Middle, en el lago Erie, está al sur de los 42° norte.', 'lines': ['Parte de Canadá está más al sur que parte de California.', 'La frontera norte de California es una línea recta a cuarenta y dos grados norte.', 'Pero en el lago Erie, una diminuta isla canadiense llamada Middle Island queda por debajo de esa línea.', 'Nadie vive allí. Es la tierra más al sur de Canadá, y está más al sur que el centro de Chicago.', '¿Lo habrías creído sin un mapa?']}, 'pt': {'title': 'Parte do CANADÁ fica mais ao sul que parte da Califórnia', 'desc': 'A Middle Island, no lago Erie, fica ao sul dos 42° norte.', 'lines': ['Parte do Canadá fica mais ao sul que parte da Califórnia.', 'A fronteira norte da Califórnia é uma linha reta em quarenta e dois graus norte.', 'Mas no lago Erie, uma minúscula ilha canadense chamada Middle Island fica abaixo dessa linha.', 'Ninguém mora lá. É a terra mais ao sul do Canadá, e fica mais ao sul que o centro de Chicago.', 'Você acreditaria sem um mapa?']}, 'hi': {'title': 'कनाडा का एक हिस्सा कैलिफ़ोर्निया के एक हिस्से से दक्षिण में है', 'desc': 'एरी झील का मिडिल आइलैंड 42° उत्तर से दक्षिण में है।', 'lines': ['कनाडा का एक हिस्सा कैलिफ़ोर्निया के एक हिस्से से ज़्यादा दक्षिण में है।', 'कैलिफ़ोर्निया की उत्तरी सीमा बयालीस डिग्री उत्तर पर एक सीधी रेखा है।', 'लेकिन एरी झील में मिडिल आइलैंड नाम का एक छोटा कनाडाई द्वीप इस रेखा से नीचे तक पहुँचता है।', 'वहाँ कोई नहीं रहता। यह कनाडा की सबसे दक्षिणी ज़मीन है, और शिकागो के मुख्य इलाक़े से भी दक्षिण में है।', 'क्या आप नक्शे के बिना यह मानते?']}, 'id': {'title': 'Sebagian KANADA Lebih ke Selatan daripada Sebagian California', 'desc': 'Middle Island di Danau Erie berada di selatan 42° utara.', 'lines': ['Sebagian Kanada terletak lebih ke selatan daripada sebagian California.', 'Perbatasan utara California adalah garis lurus di empat puluh dua derajat utara.', 'Tapi di Danau Erie, pulau kecil Kanada bernama Middle Island berada di bawah garis itu.', 'Tidak ada yang tinggal di sana. Itu daratan paling selatan di Kanada, dan lebih selatan daripada pusat kota Chicago.', 'Apakah kamu percaya tanpa melihat peta?']}, 'fr': {'title': 'Une partie du CANADA est plus au sud que la Californie du Nord', 'desc': 'Une partie du CANADA est plus au sud que la Californie du Nord.'}, 'de': {'title': 'Ein Teil KANADAS liegt südlicher als ein Teil Kaliforniens', 'desc': 'Ein Teil KANADAS liegt südlicher als ein Teil Kaliforniens.'}, 'ar': {'title': 'جزء من كندا أبعد جنوبًا من جزء من كاليفورنيا', 'desc': 'جزء من كندا أبعد جنوبًا من جزء من كاليفورنيا.'}, 'ja': {'title': 'カナダの一部はカリフォルニアの一部より南にある', 'desc': 'カナダの一部はカリフォルニアの一部より南にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-074-canada-california", title=META["title"], seed=274, music=[(0, "curious"), (2, "drive")], emphasis={"Canada", "California", "south", "Chicago"})

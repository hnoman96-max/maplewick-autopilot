"""This Texas City Is Closer to CALIFORNIA Than to Houston. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Own great-circle calculations: El Paso to San Diego ~1,010 km; El Paso to Houston ~1,085 km. Texas spans about 1,240 km east to west (~773 miles, Texas State Historical Association / Texas Almanac).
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


EP, SD, HO = (-106.49, 31.76), (-117.16, 32.72), (-95.37, 29.76)
TX = [(-106.6, 32.0), (-103.06, 32.0), (-103.04, 36.5), (-100.0, 36.5), (-100.0, 34.56), (-97.2, 33.85), (-94.5, 33.6), (-94.04, 33.0), (-94.04, 32.0), (-93.6, 31.0), (-93.8, 29.7), (-95.0, 29.1), (-97.2, 27.7), (-97.15, 25.95), (-99.1, 26.4), (-100.3, 28.3), (-101.4, 29.8), (-102.7, 29.7), (-103.2, 29.0), (-104.5, 29.6), (-106.0, 31.4), (-106.6, 32.0)]
S = [
 ("This city in Texas is closer to the coast of California than it is to Houston.", {"flat": {"cam": (-106, 32, 1850)}, "hl": {"MEX": (G, 120)}, "dots": [(*EP, Y, 0.0)], "lines": [(TX, O, 7, 0.0, 0.8)]}),
 ("It's El Paso, on the far western edge of the state.", {"flat": {"cam": [(-100, 31.5, 2400), (-106.4, 31.8, 6000)], "move": 2.6}, "hl": {"MEX": (G, 120)}, "dots": [(*EP, Y, 0.0)], "labels": [(*EP, "El Paso", 0.2)], "lines": [(TX, O, 7, 0.0, 0.01)]}),
 ("In a straight line, San Diego is about a thousand kilometers away, on the Pacific coast.", {"flat": {"cam": (-110, 32, 2300)}, "hl": {"MEX": (G, 120)}, "dots": [(*EP, Y, 0.0), (*SD, B, 1.6)], "labels": [(*EP, "El Paso", 0.0), (*SD, "San Diego", 1.7)], "lines": [(TX, O, 6, 0.0, 0.01), ([EP, SD], B, 9, 0.3, 1.4)], "text": [("big", "~1,010 km", 1.6, B)]}),
 ("But Houston, in the same state, is almost eleven hundred.", {"flat": {"cam": (-104, 31.3, 2100)}, "hl": {"MEX": (G, 120)}, "dots": [(*EP, Y, 0.0), (*HO, R, 1.4)], "labels": [(*EP, "El Paso", 0.0), (*HO, "Houston", 1.5)], "lines": [(TX, O, 6, 0.0, 0.01), ([EP, SD], B, 9, 0.0, 0.01), ([EP, HO], R, 9, 0.3, 1.2)], "text": [("big", "~1,085 km", 1.4, R)]}),
 ("Texas really is that big. Is your country bigger or smaller?", {"cam": [(-100, 31, 4.0), (-100, 38, 1.0)], "move": 2.4, "lines": [(TX, O, 7, 0.0, 0.01)], "text": [("title", "TEXAS IS HUGE", 0.1, Y)]}),
]
META = {'title': 'This Texas City Is Closer to CALIFORNIA Than to Houston', 'desc': 'El Paso sits at the far western edge of Texas. In a straight line it is about 1,010 km from San Diego, California, but about 1,085 km from Houston, in its own state.', 'sources': 'Great-circle distances calculated from city coordinates.', 'tags': ['texas', 'el paso', 'california', 'houston', 'san diego', 'map facts'], 'cover': {'line': 3, 'off': 2.6, 'text': ['TEXAS IS', 'THIS BIG'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Esta ciudad de Texas está más cerca de CALIFORNIA que de Houston', 'desc': 'El Paso está a unos 1.010 km de San Diego y a unos 1.085 de Houston.', 'lines': ['Esta ciudad de Texas está más cerca de la costa de California que de Houston.', 'Es El Paso, en el extremo oeste del estado.', 'En línea recta, San Diego está a unos mil kilómetros, en la costa del Pacífico.', 'Pero Houston, en el mismo estado, está a casi mil cien.', 'Texas es así de grande. ¿Tu país es más grande o más pequeño?']}, 'pt': {'title': 'Esta cidade do Texas fica mais perto da CALIFÓRNIA que de Houston', 'desc': 'El Paso fica a uns 1.010 km de San Diego e a uns 1.085 de Houston.', 'lines': ['Esta cidade do Texas fica mais perto do litoral da Califórnia do que de Houston.', 'É El Paso, no extremo oeste do estado.', 'Em linha reta, San Diego fica a cerca de mil quilômetros, no litoral do Pacífico.', 'Mas Houston, no mesmo estado, fica a quase mil e cem.', 'O Texas é mesmo enorme. O seu país é maior ou menor?']}, 'hi': {'title': 'टेक्सस का यह शहर ह्यूस्टन से ज़्यादा कैलिफ़ोर्निया के पास है', 'desc': 'एल पासो सैन डिएगो से लगभग 1,010 किमी और ह्यूस्टन से लगभग 1,085 किमी दूर है।', 'lines': ['टेक्सस का यह शहर ह्यूस्टन से ज़्यादा कैलिफ़ोर्निया के तट के पास है।', 'यह है एल पासो, राज्य के सबसे पश्चिमी छोर पर।', 'सीधी रेखा में प्रशांत तट पर बसा सैन डिएगो लगभग एक हज़ार किलोमीटर दूर है।', 'लेकिन उसी राज्य का ह्यूस्टन लगभग ग्यारह सौ किलोमीटर दूर है।', 'टेक्सस सच में इतना बड़ा है। आपका देश इससे बड़ा है या छोटा?']}, 'id': {'title': 'Kota Texas Ini Lebih Dekat ke CALIFORNIA daripada ke Houston', 'desc': 'El Paso sekitar 1.010 km dari San Diego dan 1.085 km dari Houston.', 'lines': ['Kota di Texas ini lebih dekat ke pesisir California daripada ke Houston.', 'Inilah El Paso, di tepi paling barat negara bagian itu.', 'Dalam garis lurus, San Diego di pesisir Pasifik berjarak sekitar seribu kilometer.', 'Tapi Houston, di negara bagian yang sama, hampir seribu seratus.', 'Texas memang sebesar itu. Negaramu lebih besar atau lebih kecil?']}, 'fr': {'title': 'Cette ville du Texas est plus proche de la CALIFORNIE que de Houston', 'desc': 'Cette ville du Texas est plus proche de la CALIFORNIE que de Houston.'}, 'de': {'title': 'Diese texanische Stadt liegt näher an KALIFORNIEN als an Houston', 'desc': 'Diese texanische Stadt liegt näher an KALIFORNIEN als an Houston.'}, 'ar': {'title': 'هذه المدينة في تكساس أقرب إلى كاليفورنيا من هيوستن', 'desc': 'هذه المدينة في تكساس أقرب إلى كاليفورنيا من هيوستن.'}, 'ja': {'title': 'このテキサスの街はヒューストンよりカリフォルニアに近い', 'desc': 'このテキサスの街はヒューストンよりカリフォルニアに近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-075-el-paso-california", title=META["title"], seed=275, music=[(0, "drive"), (2, "curious")], emphasis={"Texas", "California", "Houston", "Diego"})

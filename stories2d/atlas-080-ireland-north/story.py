"""The Northernmost Point of Ireland Isn't in NORTHERN Ireland. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Malin Head (Republic of Ireland) ~55.38 N; Northern Ireland's northernmost point, on Rathlin Island, ~55.30 N; its mainland Benbane Head ~55.25 N (Wikipedia 'Extreme points of Ireland', 'Malin Head').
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


MAL, RAT = (-7.37, 55.38), (-6.24, 55.30)
S = [
 ("The northernmost point of Ireland is not in Northern Ireland.", {"flat": {"cam": (-7.6, 53.6, 5000)}, "hl": {"IRL": (G, 235)}, "labels": [(-8.0, 52.9, "Ireland", 0.1), (-6.6, 54.45, "N. Ireland", 0.1)], "dots": [(*MAL, Y, 0.4)]}),
 ("It's here, at Malin Head, in the Republic of Ireland.", {"flat": {"cam": [(-7.6, 53.8, 5000), (-7.0, 55.0, 14000)], "move": 2.4}, "hl": {"IRL": (G, 235)}, "dots": [(*MAL, Y, 0.0)], "labels": [(*MAL, "Malin Head", 1.0)]}),
 ("Northern Ireland's highest point on the map, Rathlin Island, sits a few kilometers further south.", {"flat": {"cam": (-6.8, 55.15, 17000)}, "hl": {"IRL": (G, 235)}, "dots": [(*MAL, Y, 0.0), (*RAT, O, 0.8)], "labels": [(-7.75, 55.42, "Malin Head", 0.0), (-6.1, 54.95, "Rathlin Island", 1.0)], "lines": [lat(55.38, -8.4, -5.2, 0.6, 1.8)]}),
 ("The border was drawn along old county lines, and County Donegal, up in the northwest, stayed with the south.", {"flat": {"cam": (-7.4, 54.5, 8500)}, "hl": {"IRL": (G, 235)}, "labels": [(-8.0, 54.85, "Donegal", 1.6)], "text": [("pill", "THE NORTHERN SOUTH", 3.4, Y)]}),
 ("So which one is really the north?", {"cam": [(-7.5, 54, 16.0), (-7, 50, 1.0)], "move": 2.4, "hl": {"IRL": (G, 235)}, "text": [("title", "NORTH OF THE NORTH", 0.1, Y)]}),
]
META = {'title': "The Northernmost Point of Ireland Isn't in NORTHERN Ireland", 'desc': 'Malin Head, in County Donegal, is in the Republic of Ireland, yet it lies further north than any part of Northern Ireland. The border follows old county lines, and Donegal stayed with the south.', 'sources': "Wikipedia ('Extreme points of Ireland', 'Malin Head', 'Rathlin Island').", 'tags': ['ireland', 'northern ireland', 'malin head', 'donegal', 'borders', 'map facts'], 'cover': {'line': 1, 'off': 2.6, 'text': ['NORTH OF', 'NORTHERN IRELAND'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El punto más al norte de Irlanda NO está en Irlanda del Norte', 'desc': 'Malin Head está en la República de Irlanda.', 'lines': ['El punto más al norte de Irlanda no está en Irlanda del Norte.', 'Está aquí, en Malin Head, en la República de Irlanda.', 'El punto más alto en el mapa de Irlanda del Norte, la isla de Rathlin, queda unos kilómetros más al sur.', 'La frontera siguió antiguos límites de condados, y el condado de Donegal, en el noroeste, se quedó con el sur.', 'Entonces, ¿cuál es realmente el norte?']}, 'pt': {'title': 'O ponto mais ao norte da Irlanda NÃO fica na Irlanda do Norte', 'desc': 'Malin Head fica na República da Irlanda.', 'lines': ['O ponto mais ao norte da Irlanda não fica na Irlanda do Norte.', 'Fica aqui, em Malin Head, na República da Irlanda.', 'O ponto mais alto no mapa da Irlanda do Norte, a ilha de Rathlin, fica alguns quilômetros mais ao sul.', 'A fronteira seguiu antigas divisas de condados, e o condado de Donegal, no noroeste, ficou com o sul.', 'Então qual deles é o norte de verdade?']}, 'hi': {'title': 'आयरलैंड का सबसे उत्तरी बिंदु उत्तरी आयरलैंड में नहीं है', 'desc': 'मैलिन हेड आयरलैंड गणराज्य में है।', 'lines': ['आयरलैंड का सबसे उत्तरी बिंदु उत्तरी आयरलैंड में नहीं है।', 'वह यहाँ है, मैलिन हेड पर, आयरलैंड गणराज्य में।', 'नक्शे पर उत्तरी आयरलैंड का सबसे ऊपरी बिंदु, रैथलिन द्वीप, कुछ किलोमीटर दक्षिण में है।', 'सीमा पुरानी काउंटी रेखाओं पर खींची गई, और उत्तर-पश्चिम की काउंटी डोनेगल दक्षिण के साथ रही।', 'तो असली उत्तर कौन-सा है?']}, 'id': {'title': 'Titik Paling Utara Irlandia BUKAN di Irlandia Utara', 'desc': 'Malin Head berada di Republik Irlandia.', 'lines': ['Titik paling utara di Irlandia tidak berada di Irlandia Utara.', 'Titik itu di sini, di Malin Head, di Republik Irlandia.', 'Titik teratas Irlandia Utara di peta, Pulau Rathlin, letaknya beberapa kilometer lebih ke selatan.', 'Perbatasannya mengikuti batas county lama, dan County Donegal di barat laut tetap bersama selatan.', 'Jadi, mana yang sebenarnya utara?']}, 'fr': {'title': "Le point le plus au nord de l'Irlande n'est pas en Irlande du NORD", 'desc': "Le point le plus au nord de l'Irlande n'est pas en Irlande du NORD."}, 'de': {'title': 'Irlands nördlichster Punkt liegt nicht in NORDIRLAND', 'desc': 'Irlands nördlichster Punkt liegt nicht in NORDIRLAND.'}, 'ar': {'title': 'أقصى نقطة شمال أيرلندا ليست في أيرلندا الشمالية', 'desc': 'أقصى نقطة شمال أيرلندا ليست في أيرلندا الشمالية.'}, 'ja': {'title': 'アイルランド最北端は北アイルランドではない', 'desc': 'アイルランド最北端は北アイルランドではない.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-080-ireland-north", title=META["title"], seed=280, music=[(0, "curious"), (3, "wonder")], emphasis={"Northern", "Ireland", "Malin", "Donegal"})

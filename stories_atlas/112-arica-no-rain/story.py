"""It Didn't RAIN Here for 14 Years. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
WMO records table: longest dry period 172 months, Arica (Chile), October 1903 to January 1918; Guinness: 14.42 years. Causes: Andes rain shadow and cold Humboldt Current (NOAA Climate.gov).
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


AR = (-70.31, -18.48)
S = [
 ("In this city, it didn't rain for fourteen years.", {"flat": {"cam": [(-68, -22, 1100), (-70.0, -19, 2800)], "move": 1.8}, "hl": {"CHL": (O, 245)}, "dots": [(*AR, R, 0.0)]}),
 ("It's Arica, in northern Chile. From October 1903 to January 1918, no rain was recorded at all.", {"flat": {"cam": (-70.3, -19.2, 4600)}, "hl": {"CHL": (O, 245)}, "dots": [(*AR, R, 0.0)], "labels": [(-70.31, -18.1, "Arica", 0.3)], "text": [("big", "172 months", 3.0, Y), ("sub", "without rain", 3.2, W)]}),
 ("That's the longest dry spell ever measured. And the city is right next to the biggest ocean on Earth.", {"cam": [(-75, -19, 4.5), (-100, -15, 1.25)], "move": 5.0, "hl": {"CHL": (O, 245)}, "dots": [(*AR, R, 0.0)], "text": [("pill", "WORLD RECORD", 0.6, Y)]}),
 ("The Andes block wet air from the east, and cold ocean water stops rain clouds from building up.", {"flat": {"cam": (-69, -19, 2300)}, "hl": {"CHL": (O, 245)}, "arrow": (B,), "lines": [([(-69.3, -14.5), (-68.6, -17), (-68.3, -20), (-67.5, -23), (-68.3, -26)], R, 28, 0.2, 1.2), ([(-74.5, -26), (-73, -22), (-73, -18), (-76, -14.6)], B, 18, 2.6, 1.6)], "text": [("pill", "THE ANDES", 0.5, R), ("pill", "COLD WATER", 2.8, B)]}),
 ("Fourteen years of sun, or fourteen years of rain?", {"cam": [(-70, -20, 3.0), (-72, -15, 1.1)], "move": 2.2, "hl": {"CHL": (O, 245)}, "text": [("title", "SUN OR RAIN?", 0.1, Y)]}),
]
META = {'title': "It Didn't RAIN Here for 14 Years", 'desc': 'Arica in northern Chile holds the world record for the longest dry period: 172 months without recorded rain, from October 1903 to January 1918, even though it sits on the Pacific coast. The Andes and cold ocean water keep the rain away.', 'sources': 'World Meteorological Organization records table (2025); Guinness World Records; NOAA Climate.gov.', 'tags': ['arica', 'chile', 'atacama', 'driest place', 'weather records'], 'cover': {'line': 1, 'off': 1.4, 'text': ['NO RAIN', 'FOR 14 YEARS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Aquí no LLOVIÓ durante 14 años', 'desc': 'Arica tiene el récord mundial de sequía: 172 meses.', 'lines': ['En esta ciudad no llovió durante catorce años.', 'Es Arica, en el norte de Chile. De octubre de 1903 a enero de 1918 no se registró nada de lluvia.', 'Es el período seco más largo jamás medido. Y la ciudad está junto al océano más grande de la Tierra.', 'Los Andes frenan el aire húmedo del este, y el agua fría del mar impide que se formen nubes de lluvia.', '¿Catorce años de sol o catorce años de lluvia?']}, 'pt': {'title': 'Não CHOVEU aqui por 14 anos', 'desc': 'Arica tem o recorde mundial de seca: 172 meses.', 'lines': ['Nesta cidade, não choveu por catorze anos.', 'É Arica, no norte do Chile. De outubro de 1903 a janeiro de 1918, nenhuma chuva foi registrada.', 'É o maior período seco já medido. E a cidade fica ao lado do maior oceano da Terra.', 'Os Andes bloqueiam o ar úmido do leste, e a água fria do mar impede a formação de nuvens de chuva.', 'Catorze anos de sol ou catorze anos de chuva?']}, 'hi': {'title': 'यहाँ 14 साल तक बारिश नहीं हुई', 'desc': 'अरिका के नाम सबसे लंबे सूखे का विश्व रिकॉर्ड है: 172 महीने।', 'lines': ['इस शहर में चौदह साल तक बारिश नहीं हुई।', 'यह उत्तरी चिली का अरिका है। अक्टूबर 1903 से जनवरी 1918 तक कोई बारिश दर्ज नहीं हुई।', 'यह अब तक मापा गया सबसे लंबा सूखा दौर है। और यह शहर पृथ्वी के सबसे बड़े महासागर के ठीक बगल में है।', 'एंडीज़ पूर्व की नम हवा को रोकता है, और समुद्र का ठंडा पानी बारिश के बादल नहीं बनने देता।', 'चौदह साल धूप, या चौदह साल बारिश?']}, 'id': {'title': 'Tidak ada HUJAN di sini selama 14 tahun', 'desc': 'Arica memegang rekor dunia: 172 bulan tanpa hujan.', 'lines': ['Di kota ini, tidak turun hujan selama empat belas tahun.', 'Ini Arica, di Chili utara. Dari Oktober 1903 sampai Januari 1918, tidak ada hujan yang tercatat.', 'Itu masa kering terpanjang yang pernah diukur. Padahal kotanya tepat di tepi samudra terbesar di Bumi.', 'Andes menghalangi udara lembap dari timur, dan air laut yang dingin mencegah awan hujan terbentuk.', 'Empat belas tahun cerah, atau empat belas tahun hujan?']}, 'fr': {'title': "Il n'a pas PLU ici pendant 14 ans", 'desc': "Il n'a pas PLU ici pendant 14 ans."}, 'de': {'title': 'Hier hat es 14 Jahre lang nicht GEREGNET', 'desc': 'Hier hat es 14 Jahre lang nicht GEREGNET.'}, 'ar': {'title': 'لم تمطر هنا لمدة 14 عامًا', 'desc': 'لم تمطر هنا لمدة 14 عامًا.'}, 'ja': {'title': '14年間、雨が降らなかった街', 'desc': '14年間、雨が降らなかった街.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-112-arica-no-rain", title=META["title"], seed=312, music=[(0, "mystery"), (3, "curious")], emphasis={"fourteen", "Arica", "longest", "ocean"})

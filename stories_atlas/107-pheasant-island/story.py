"""This Island Changes COUNTRY Every Six Months. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Pheasant Island in the Bidasoa: Spain 1 February to 31 July, France the other six months; joint since the 1659 Treaty of the Pyrenees, signed there (Wikipedia; Euronews 2024; Connexion France).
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


FES = (-1.7654, 43.3426)
S = [
 ("This island changes country every six months.", {"flat": {"cam": [(-1.9, 43.2, 5200), (-1.77, 43.33, 16000)], "move": 1.6}, "hl": {"ESP": (R, 235), "FRA": (B, 235)}, "dots": [(*FES, Y, 0.0)]}),
 ("From February to July, it's part of Spain. For the other half of the year, it's part of France.", {"flat": {"cam": (-1.77, 43.33, 30000)}, "hl": {"ESP": (R, 235), "FRA": (B, 235)}, "dots": [(*FES, R, 0.2), (*FES, B, 3.0)], "text": [("pill", "FEB - JUL: SPAIN", 0.3, R), ("pill", "AUG - JAN: FRANCE", 3.0, B)]}),
 ("It's called Pheasant Island. It's tiny, and it sits in the river between the two countries.", {"flat": {"cam": (-1.77, 43.33, 24000)}, "hl": {"ESP": (R, 235), "FRA": (B, 235)}, "dots": [(*FES, Y, 0.0)], "labels": [(-1.7654, 43.352, "Pheasant Island", 0.3), (-2.2, 42.75, "Spain", 2.8), (-1.0, 43.9, "France", 3.2)]}),
 ("They signed a peace treaty here in 1659, and they've shared the island ever since.", {"flat": {"cam": [(-1.77, 43.33, 16000), (-1.0, 43.0, 3600)], "move": 4.0}, "hl": {"ESP": (R, 235), "FRA": (B, 235)}, "dots": [(*FES, Y, 0.0)], "text": [("big", "1659", 1.8, Y)]}),
 ("So who should keep it: Spain, or France?", {"cam": [(-1.7, 43, 4.0), (0, 35, 1.1)], "move": 2.2, "hl": {"ESP": (R, 235), "FRA": (B, 235)}, "text": [("title", "SPAIN OR FRANCE?", 0.1, Y)]}),
]
META = {'title': 'This Island Changes COUNTRY Every Six Months', 'desc': 'Pheasant Island sits in the Bidasoa river between Spain and France. Spain runs it from February to July, France from August to January. They have shared it since a peace treaty was signed there in 1659.', 'sources': "Wikipedia ('Pheasant Island'); Euronews (2024); Connexion France.", 'tags': ['pheasant island', 'spain', 'france', 'borders', 'strange borders'], 'cover': {'line': 2, 'off': 2.6, 'text': ['SPAIN OR FRANCE?', 'IT SWITCHES'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Esta isla cambia de PAÍS cada seis meses', 'desc': 'La isla de los Faisanes es de España medio año y de Francia el otro medio.', 'lines': ['Esta isla cambia de país cada seis meses.', 'De febrero a julio es parte de España. La otra mitad del año es parte de Francia.', 'Se llama isla de los Faisanes. Es diminuta y está en el río entre los dos países.', 'Aquí firmaron un tratado de paz en 1659, y desde entonces comparten la isla.', 'Entonces, ¿quién debería quedársela: España o Francia?']}, 'pt': {'title': 'Esta ilha muda de PAÍS a cada seis meses', 'desc': 'A ilha dos Faisões é da Espanha metade do ano e da França na outra metade.', 'lines': ['Esta ilha muda de país a cada seis meses.', 'De fevereiro a julho, ela é parte da Espanha. Na outra metade do ano, é parte da França.', 'Ela se chama ilha dos Faisões. É minúscula e fica no rio entre os dois países.', 'Eles assinaram um tratado de paz aqui em 1659, e dividem a ilha desde então.', 'Então, quem deveria ficar com ela: Espanha ou França?']}, 'hi': {'title': 'यह द्वीप हर छह महीने में देश बदलता है', 'desc': 'फ़ेज़ेंट द्वीप आधे साल स्पेन का और आधे साल फ़्रांस का रहता है।', 'lines': ['यह द्वीप हर छह महीने में देश बदलता है।', 'फ़रवरी से जुलाई तक यह स्पेन का हिस्सा है। बाकी आधे साल यह फ़्रांस का हिस्सा है।', 'इसे फ़ेज़ेंट द्वीप कहते हैं। यह बहुत छोटा है और दोनों देशों के बीच की नदी में है।', 'यहाँ 1659 में उन्होंने शांति संधि की थी, और तब से वे यह द्वीप साझा करते हैं।', 'तो इसे किसे रखना चाहिए: स्पेन या फ़्रांस?']}, 'id': {'title': 'Pulau ini berganti NEGARA setiap enam bulan', 'desc': 'Pulau Faisans milik Spanyol setengah tahun dan Prancis setengah tahun.', 'lines': ['Pulau ini berganti negara setiap enam bulan.', 'Dari Februari sampai Juli, pulau ini bagian dari Spanyol. Setengah tahun lainnya, bagian dari Prancis.', 'Namanya Pulau Faisans. Pulau ini mungil, dan letaknya di sungai di antara kedua negara.', 'Mereka menandatangani perjanjian damai di sini pada 1659, dan sejak itu berbagi pulau ini.', 'Jadi, siapa yang harus memilikinya: Spanyol atau Prancis?']}, 'fr': {'title': 'Cette île change de PAYS tous les six mois', 'desc': 'Cette île change de PAYS tous les six mois.'}, 'de': {'title': 'Diese Insel wechselt alle sechs Monate das LAND', 'desc': 'Diese Insel wechselt alle sechs Monate das LAND.'}, 'ar': {'title': 'هذه الجزيرة تغيّر دولتها كل ستة أشهر', 'desc': 'هذه الجزيرة تغيّر دولتها كل ستة أشهر.'}, 'ja': {'title': '半年ごとに国が変わる島', 'desc': '半年ごとに国が変わる島.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-107-pheasant-island", title=META["title"], seed=307, music=[(0, "curious"), (3, "wonder")], emphasis={"country", "Spain", "France", "shared"})

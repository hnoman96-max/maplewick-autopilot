"""Dig Through the Earth From Spain and You Reach NEW ZEALAND. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Antipodes: parts of Spain are antipodal to New Zealand (Wikipedia 'Antipodes'). Madrid's antipode is at 40.4 S, 176.3 E; the nearest NZ land is ~20 km away by our calculation at map resolution. Salamanca's antipode falls in the Cook Strait area. Most land is opposite ocean: only about 15% of land has land at its antipode (Wikipedia).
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


NZT = (176.3, -40.4)
MAD = (-3.7, 40.42)
S = [
 ("If you could dig straight through the Earth from Spain, you'd come out in New Zealand.", {"cam": [(-3.7, 40.4, 3.0), (-3.7, 40.4, 1.0)], "move": 3.0, "hl": {"ESP": (O, 240)}, "dots": [(*MAD, Y, 0.0)]}),
 ("They're on almost exactly opposite sides of the planet. The word for that is antipodes.", {"cam": [(-3.7, 40.4, 1.0), (86, 0, 1.0)], "move": 2.6, "hl": {"ESP": (O, 240), "NZL": (G, 240)}, "text": [("title", "ANTIPODES", 2.2, Y)]}),
 ("Dig down from Madrid, and you'd arrive near the bottom of New Zealand's North Island.", {"cam": [(86, 0, 1.0), (174, -40.5, 6.0)], "move": 2.6, "hl": {"NZL": (G, 240)}, "dots": [(*NZT, Y, 2.0)], "labels": [(*NZT, "Madrid's opposite", 2.3)]}),
 ("That's rare. For most places on land, the opposite side of the world is just open ocean.", {"cam": [(-100, 40, 1.0), (80, -40, 1.0)], "move": 4.0, "hl": {"USA": (B, 220)}, "text": [("pill", "MOSTLY OCEAN", 2.4, B)]}),
 ("Do you know what's opposite you?", {"cam": [(80, -30, 1.0), (170, -20, 1.0)], "move": 2.4, "text": [("title", "WHAT'S UNDER YOU?", 0.1, Y)]}),
]
META = {'title': 'Dig Through the Earth From Spain and You Reach NEW ZEALAND', 'desc': "Parts of Spain and New Zealand sit on exactly opposite sides of the Earth. Madrid's antipode is near the southern end of New Zealand's North Island. For most places on land, the opposite point is ocean.", 'sources': "Wikipedia ('Antipodes'); antipode positions calculated from city coordinates.", 'tags': ['antipodes', 'spain', 'new zealand', 'madrid', 'earth', 'map facts'], 'cover': {'line': 2, 'off': 3.6, 'text': ['DIG FROM SPAIN,', 'REACH NEW ZEALAND'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Si cavas desde España, llegas a NUEVA ZELANDA', 'desc': 'Partes de España y Nueva Zelanda están en lados opuestos de la Tierra.', 'lines': ['Si pudieras cavar en línea recta a través de la Tierra desde España, saldrías en Nueva Zelanda.', 'Están casi exactamente en lados opuestos del planeta. La palabra para eso es antípodas.', 'Cava desde Madrid, y llegarías cerca del extremo sur de la Isla Norte de Nueva Zelanda.', 'Eso es raro. Para la mayoría de los lugares en tierra, el lado opuesto del mundo es solo océano.', '¿Sabes qué hay justo al otro lado de ti?']}, 'pt': {'title': 'Cave a partir da Espanha e chegue à NOVA ZELÂNDIA', 'desc': 'Partes da Espanha e da Nova Zelândia ficam em lados opostos da Terra.', 'lines': ['Se você pudesse cavar em linha reta pela Terra a partir da Espanha, sairia na Nova Zelândia.', 'Elas ficam quase exatamente em lados opostos do planeta. A palavra para isso é antípodas.', 'Cave a partir de Madri, e você chegaria perto do extremo sul da Ilha Norte da Nova Zelândia.', 'Isso é raro. Para a maioria dos lugares em terra, o lado oposto do mundo é só oceano.', 'Você sabe o que fica do lado oposto a você?']}, 'hi': {'title': 'स्पेन से धरती के आर-पार खोदें तो न्यूज़ीलैंड पहुँचेंगे', 'desc': 'स्पेन और न्यूज़ीलैंड के कुछ हिस्से धरती के ठीक उलटे छोरों पर हैं।', 'lines': ['अगर आप स्पेन से धरती के आर-पार सीधा खोद सकें, तो आप न्यूज़ीलैंड में निकलेंगे।', 'ये दोनों धरती के लगभग ठीक उलटे छोरों पर हैं। इसे प्रतिध्रुव कहते हैं।', 'मैड्रिड से खोदें, तो आप न्यूज़ीलैंड के उत्तरी द्वीप के दक्षिणी छोर के पास पहुँचेंगे।', 'ऐसा कम ही होता है। ज़मीन की ज़्यादातर जगहों के ठीक उलटी तरफ़ सिर्फ़ समुद्र है।', 'क्या आप जानते हैं कि आपके ठीक उलटी तरफ़ क्या है?']}, 'id': {'title': 'Gali dari Spanyol, Tembus ke SELANDIA BARU', 'desc': 'Sebagian Spanyol dan Selandia Baru berada di sisi Bumi yang berlawanan.', 'lines': ['Kalau kamu bisa menggali lurus menembus Bumi dari Spanyol, kamu akan keluar di Selandia Baru.', 'Keduanya berada di sisi planet yang hampir tepat berlawanan. Istilahnya antipode.', 'Gali dari Madrid, dan kamu akan tiba di dekat ujung selatan Pulau Utara Selandia Baru.', 'Itu jarang terjadi. Bagi kebanyakan tempat di daratan, sisi seberang dunia hanyalah lautan.', 'Tahukah kamu apa yang ada di seberangmu?']}, 'fr': {'title': "Creusez depuis l'Espagne et vous arrivez en NOUVELLE-ZÉLANDE", 'desc': "Creusez depuis l'Espagne et vous arrivez en NOUVELLE-ZÉLANDE."}, 'de': {'title': 'Grab dich von Spanien durch die Erde und lande in NEUSEELAND', 'desc': 'Grab dich von Spanien durch die Erde und lande in NEUSEELAND.'}, 'ar': {'title': 'احفر من إسبانيا عبر الأرض لتصل إلى نيوزيلندا', 'desc': 'احفر من إسبانيا عبر الأرض لتصل إلى نيوزيلندا.'}, 'ja': {'title': 'スペインから地球を掘り抜くとニュージーランドに出る', 'desc': 'スペインから地球を掘り抜くとニュージーランドに出る.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-078-spain-new-zealand", title=META["title"], seed=278, music=[(0, "wonder"), (3, "curious")], emphasis={"Spain", "Zealand", "Madrid", "ocean"})

"""In ETHIOPIA, 2027 Is Still 2019. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Ethiopian calendar: 13 months (12 of 30 days, one of 5 or 6); 7-8 years behind the Gregorian year; new year usually September 11. Ethiopia entered 2019 on September 11, 2026 (K24 Digital; Wikipedia 'Ethiopian calendar'). So January-August 2027 is 2019 there.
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


S = [
 ("In Ethiopia, 2027 is still 2019.", {"cam": [(38, 12, 1.7), (40, 9, 3.2)], "move": 1.5, "hl": {"ETH": (G, 250)}}),
 ("Their calendar runs seven to eight years behind most of the world.", {"cam": (40, 9, 3.4), "hl": {"ETH": (G, 250)}, "text": [("big", "7-8 YEARS", 1.2, Y), ("sub", "BEHIND", 1.4, W)]}),
 ("And their year has thirteen months. Twelve have exactly thirty days, and the last one has just five or six.", {"flat": {"cam": (40, 9, 3000)}, "hl": {"ETH": (G, 250)}, "text": [("big", "13 months", 0.6, Y), ("pill", "12 x 30 DAYS", 2.0, B), ("pill", "1 x 5 OR 6 DAYS", 4.0, O)]}),
 ("Even New Year is different. It usually starts on September 11th.", {"cam": [(40, 9, 4.0), (38.75, 9.0, 6.5)], "move": 3.0, "hl": {"ETH": (G, 250)}, "dots": [(38.75, 9.02, R, 0.3)], "labels": [(38.75, 9.3, "Addis Ababa", 0.5)], "text": [("pill", "NEW YEAR: SEPTEMBER 11", 2.2, Y)]}),
 ("So how old are you in Ethiopia?", {"cam": [(40, 9, 3.0), (30, 8, 1.0)], "move": 2.0, "hl": {"ETH": (G, 250)}, "text": [("title", "WHAT YEAR IS IT?", 0.1, Y)]}),
]
META = {'title': 'In ETHIOPIA, 2027 Is Still 2019', 'desc': "Ethiopia uses its own calendar with 13 months. It runs seven to eight years behind the Gregorian calendar, and its new year usually starts on September 11. Ethiopia's year 2019 runs from September 2026 to September 2027.", 'sources': "Wikipedia ('Ethiopian calendar'); K24 Digital on Ethiopia's 2019 new year.", 'tags': ['ethiopia', 'calendar', 'new year', 'africa', 'time'], 'cover': {'line': 1, 'off': 1.0, 'text': ['IN ETHIOPIA, 2027', 'IS STILL 2019'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'En ETIOPÍA, 2027 todavía es 2019', 'desc': 'Etiopía tiene su propio calendario, con 13 meses.', 'lines': ['En Etiopía, 2027 todavía es 2019.', 'Su calendario va siete u ocho años por detrás de la mayor parte del mundo.', 'Y su año tiene trece meses. Doce tienen exactamente treinta días, y el último solo cinco o seis.', 'Hasta el año nuevo es distinto. Suele empezar el 11 de septiembre.', 'Entonces, ¿cuántos años tienes en Etiopía?']}, 'pt': {'title': 'Na ETIÓPIA, 2027 ainda é 2019', 'desc': 'A Etiópia tem seu próprio calendário, com 13 meses.', 'lines': ['Na Etiópia, 2027 ainda é 2019.', 'O calendário deles está sete a oito anos atrás da maior parte do mundo.', 'E o ano deles tem treze meses. Doze têm exatamente trinta dias, e o último só cinco ou seis.', 'Até o ano novo é diferente. Costuma começar em 11 de setembro.', 'Então, quantos anos você tem na Etiópia?']}, 'hi': {'title': 'इथियोपिया में 2027 अभी भी 2019 है', 'desc': 'इथियोपिया का अपना कैलेंडर है, जिसमें 13 महीने होते हैं।', 'lines': ['इथियोपिया में 2027 अब भी 2019 है।', 'उनका कैलेंडर ज़्यादातर दुनिया से सात से आठ साल पीछे चलता है।', 'और उनके साल में तेरह महीने होते हैं। बारह में ठीक तीस दिन, और आख़िरी में सिर्फ़ पाँच या छह।', 'नया साल भी अलग है। यह आमतौर पर 11 सितंबर को शुरू होता है।', 'तो इथियोपिया में आपकी उम्र कितनी है?']}, 'id': {'title': 'Di ETIOPIA, 2027 Masih 2019', 'desc': 'Etiopia punya kalender sendiri dengan 13 bulan.', 'lines': ['Di Etiopia, 2027 masih 2019.', 'Kalender mereka tertinggal tujuh sampai delapan tahun dari sebagian besar dunia.', 'Dan setahun di sana ada tiga belas bulan. Dua belas bulan tepat tiga puluh hari, dan yang terakhir hanya lima atau enam hari.', 'Tahun barunya juga beda. Biasanya mulai 11 September.', 'Jadi, berapa umurmu di Etiopia?']}, 'fr': {'title': "En ÉTHIOPIE, 2027 c'est encore 2019", 'desc': "En ÉTHIOPIE, 2027 c'est encore 2019."}, 'de': {'title': 'In ÄTHIOPIEN ist 2027 noch 2019', 'desc': 'In ÄTHIOPIEN ist 2027 noch 2019.'}, 'ar': {'title': 'في إثيوبيا، عام 2027 ما زال 2019', 'desc': 'في إثيوبيا، عام 2027 ما زال 2019.'}, 'ja': {'title': 'エチオピアでは2027年がまだ2019年', 'desc': 'エチオピアでは2027年がまだ2019年.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-099-ethiopia-calendar", title=META["title"], seed=299, music=[(0, "curious"), (3, "wonder")], emphasis={"Ethiopia", "2019", "thirteen", "September"})

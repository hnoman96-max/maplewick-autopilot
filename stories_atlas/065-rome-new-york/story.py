"""Rome Is Further NORTH Than New York. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Rome 41.90 N, New York 40.71 N, Chicago 41.88 N, Barcelona 41.39 N. Europe's mild winters: prevailing westerlies carry stored Atlantic heat (Seager et al. 2002; Columbia LDEO).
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


NYC, ROM, CHI = (-73.98, 40.75), (12.48, 41.90), (-87.75, 41.88)
S = [
 ("Rome is further north than New York City.", {"flat": {"cam": (-31, 40, 440)}, "dots": [(*NYC, B, 0.0), (*ROM, O, 0.0)], "labels": [(*NYC, "New York", 0.1), (*ROM, "Rome", 0.1)], "lines": [lat(40.75, -74, 14, 0.6)]}),
 ("Follow New York's latitude across the Atlantic, and you land south of Rome, near Naples.", {"flat": {"cam": [(-60, 40, 900), (13, 41, 2600)], "move": 4.2}, "hl": {"ITA": (G, 220)}, "dots": [(*ROM, O, 0.0), (14.27, 40.85, B, 3.2)], "labels": [(*ROM, "Rome", 3.0), (14.27, 40.2, "Naples", 3.6)], "lines": [lat(40.75, -74, 18, 0.0, 3.6)]}),
 ("Rome lines up almost exactly with Chicago.", {"flat": {"cam": (-38, 42, 390)}, "dots": [(*CHI, R, 0.0), (*ROM, O, 0.8)], "labels": [(*CHI, "Chicago", 0.1), (*ROM, "Rome", 0.9)], "lines": [lat(41.89, -87.75, 12.5, 0.3)]}),
 ("So why are Roman winters so mild? Winds from the west carry warmth off the Atlantic into Europe.", {"flat": {"cam": (-15, 45, 760)}, "hl": {"ITA": (G, 220)}, "dots": [(*ROM, O, 0.0)], "lines": [([(-48, 40), (-30, 43), (-12, 45), (6, 44)], O, 12, 0.6, 2.2), ([(-48, 46), (-30, 50), (-12, 52), (6, 52)], O, 12, 1.0, 2.2)], "text": [("pill", "MILD OCEAN AIR", 1.6, O)]}),
 ("Would you have guessed that?", {"cam": [(-30, 42, 1.6), (-30, 35, 1.0)], "move": 2.0, "dots": [(*NYC, B, 0.0), (*ROM, O, 0.0)], "text": [("title", "ROME IS NORTH", 0.1, Y)]}),
]
META = {'title': 'Rome Is Further NORTH Than New York', 'desc': "Rome sits at 41.9 degrees north, New York at 40.7. Follow New York's latitude across the Atlantic and you arrive near Naples. Rome lines up with Chicago; its winters are milder because westerly winds bring stored ocean warmth into Europe.", 'sources': 'City coordinates; Seager et al. (2002), Quarterly Journal of the Royal Meteorological Society.', 'tags': ['rome', 'new york', 'latitude', 'chicago', 'italy', 'map facts'], 'cover': {'line': 0, 'off': 1.4, 'text': ['ROME IS NORTH', 'OF NEW YORK'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Roma está más al NORTE que Nueva York', 'desc': 'Roma está a 41,9° norte; Nueva York, a 40,7°.', 'lines': ['Roma está más al norte que la ciudad de Nueva York.', 'Sigue la latitud de Nueva York a través del Atlántico y llegas al sur de Roma, cerca de Nápoles.', 'Roma coincide casi exactamente con Chicago.', '¿Y por qué los inviernos romanos son tan suaves? Los vientos del oeste llevan el calor del Atlántico hacia Europa.', '¿Lo habrías adivinado?']}, 'pt': {'title': 'Roma fica mais ao NORTE que Nova York', 'desc': 'Roma fica a 41,9° norte; Nova York, a 40,7°.', 'lines': ['Roma fica mais ao norte que a cidade de Nova York.', 'Siga a latitude de Nova York pelo Atlântico e você chega ao sul de Roma, perto de Nápoles.', 'Roma se alinha quase exatamente com Chicago.', 'Então por que o inverno romano é tão ameno? Ventos do oeste levam o calor do Atlântico para a Europa.', 'Você teria adivinhado?']}, 'hi': {'title': 'रोम न्यूयॉर्क से ज़्यादा उत्तर में है', 'desc': 'रोम 41.9° उत्तर पर है और न्यूयॉर्क 40.7° पर।', 'lines': ['रोम न्यूयॉर्क शहर से ज़्यादा उत्तर में है।', 'न्यूयॉर्क के अक्षांश पर अटलांटिक पार करें, तो आप रोम के दक्षिण में, नेपल्स के पास पहुँचेंगे।', 'रोम लगभग ठीक शिकागो की सीध में है।', 'तो रोम की सर्दियाँ इतनी हल्की क्यों हैं? पश्चिमी हवाएँ अटलांटिक की गर्मी यूरोप तक लाती हैं।', 'क्या आपने यह सोचा था?']}, 'id': {'title': 'Roma Lebih ke UTARA daripada New York', 'desc': 'Roma berada di 41,9° utara; New York di 40,7°.', 'lines': ['Roma terletak lebih ke utara daripada Kota New York.', 'Ikuti garis lintang New York menyeberangi Atlantik, dan kamu tiba di selatan Roma, dekat Napoli.', 'Roma hampir sejajar persis dengan Chicago.', 'Lalu kenapa musim dingin di Roma begitu lembut? Angin dari barat membawa kehangatan Atlantik ke Eropa.', 'Apakah kamu sudah menduganya?']}, 'fr': {'title': 'Rome est plus au NORD que New York', 'desc': 'Rome est plus au NORD que New York.'}, 'de': {'title': 'Rom liegt NÖRDLICHER als New York', 'desc': 'Rom liegt NÖRDLICHER als New York.'}, 'ar': {'title': 'روما أبعد شمالًا من نيويورك', 'desc': 'روما أبعد شمالًا من نيويورك.'}, 'ja': {'title': 'ローマはニューヨークより北にある', 'desc': 'ローマはニューヨークより北にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-065-rome-new-york", title=META["title"], seed=265, music=[(0, "curious"), (3, "wonder")], emphasis={"Rome", "north", "Chicago", "Naples"})

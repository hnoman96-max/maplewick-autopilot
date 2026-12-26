"""The European Union Has a Land Border in AFRICA. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Ceuta (~8 km border) and Melilla (~10-11 km) are Spanish cities on Morocco's coast and the EU's only land borders with Africa (Irish Times 2026-07-31; Al Jazeera 2026-08-05; Wikipedia 'Morocco-Spain border').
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


CEU, MEL = (-5.32, 35.89), (-2.94, 35.29)
S = [
 ("The European Union has a land border in Africa.", {"flat": {"cam": (-4, 38, 1700)}, "hl": {"ESP": (Y, 235), "MAR": (R, 255), "ESX": (Y, 255)}, "dots": [(*CEU, B, 0.0), (*MEL, B, 0.0)], "labels": [(-4, 40.2, "Spain", 0.1), (-6, 32.6, "Morocco", 0.1)]}),
 ("Two Spanish cities, Ceuta and Melilla, sit on the coast of Morocco.", {"flat": {"cam": (-4.1, 35.8, 7500)}, "hl": {"ESP": (Y, 235), "MAR": (R, 255), "ESX": (Y, 255)}, "dots": [(*CEU, B, 0.5), (*MEL, B, 1.0)], "labels": [(*CEU, "Ceuta", 0.6), (*MEL, "Melilla", 1.1)]}),
 ("They're part of Spain, so they're part of the European Union, and people there pay in euros.", {"flat": {"cam": [(-5.32, 35.88, 30000), (-5.33, 35.89, 95000)], "move": 4.5}, "hl": {"ESP": (Y, 235), "MAR": (R, 255), "ESX": (Y, 255)}, "labels": [(-5.30, 35.93, "Ceuta", 0.3)], "text": [("pill", "SPAIN, IN AFRICA", 1.4, B)]}),
 ("Together, their borders with Morocco are under twenty kilometers long. They're the only land borders between the European Union and Africa.", {"flat": {"cam": (-2.94, 35.295, 80000)}, "hl": {"ESP": (Y, 235), "MAR": (R, 255), "ESX": (Y, 255)}, "labels": [(-2.90, 35.33, "Melilla", 0.2)], "text": [("big", "< 20 km", 1.6, Y), ("sub", "both borders together", 2.0, None)]}),
 ("Did you know Europe reaches into Africa?", {"cam": [(-4, 36, 8.0), (-4, 25, 1.0)], "move": 2.2, "hl": {"ESP": (Y, 235), "MAR": (R, 255), "ESX": (Y, 255)}, "text": [("title", "THE EU IN AFRICA", 0.1, Y)]}),
]
META = {'title': 'The European Union Has a Land Border in AFRICA', 'desc': 'Ceuta and Melilla are Spanish cities on the coast of Morocco. They are part of the European Union and form its only land borders with Africa, under 20 km in total.', 'sources': "Irish Times (2026); Al Jazeera (2026); Wikipedia ('Morocco-Spain border').", 'tags': ['european union', 'spain', 'morocco', 'ceuta', 'melilla', 'borders'], 'cover': {'line': 1, 'off': 2.4, 'text': ['THE EU HAS A', 'BORDER IN AFRICA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'La Unión Europea tiene una frontera terrestre en ÁFRICA', 'desc': 'Ceuta y Melilla son ciudades españolas en la costa africana.', 'lines': ['La Unión Europea tiene una frontera terrestre en África.', 'Dos ciudades españolas, Ceuta y Melilla, están en la costa junto a Marruecos.', 'Son parte de España, así que son parte de la Unión Europea, y allí se paga en euros.', 'Juntas, sus fronteras con Marruecos miden menos de veinte kilómetros. Son las únicas fronteras terrestres entre la Unión Europea y África.', '¿Sabías que Europa llega hasta África?']}, 'pt': {'title': 'A União Europeia tem uma fronteira terrestre na ÁFRICA', 'desc': 'Ceuta e Melilla são cidades espanholas na costa africana.', 'lines': ['A União Europeia tem uma fronteira terrestre na África.', 'Duas cidades espanholas, Ceuta e Melilla, ficam na costa junto ao Marrocos.', 'Elas fazem parte da Espanha, então fazem parte da União Europeia, e lá se paga em euros.', 'Juntas, suas fronteiras com o Marrocos têm menos de vinte quilômetros. São as únicas fronteiras terrestres entre a União Europeia e a África.', 'Você sabia que a Europa chega até a África?']}, 'hi': {'title': 'यूरोपीय संघ की एक ज़मीनी सीमा अफ़्रीका में है', 'desc': 'सेउटा और मेलिला अफ़्रीकी तट पर स्पेन के शहर हैं।', 'lines': ['यूरोपीय संघ की एक ज़मीनी सीमा अफ़्रीका में है।', 'स्पेन के दो शहर, सेउटा और मेलिला, मोरक्को के तट पर बसे हैं।', 'वे स्पेन का हिस्सा हैं, इसलिए यूरोपीय संघ का भी, और वहाँ लोग यूरो में भुगतान करते हैं।', 'मोरक्को के साथ दोनों की सीमाएँ मिलाकर बीस किलोमीटर से कम हैं। यूरोपीय संघ और अफ़्रीका के बीच यही एकमात्र ज़मीनी सीमाएँ हैं।', 'क्या आप जानते थे कि यूरोप अफ़्रीका तक पहुँचता है?']}, 'id': {'title': 'Uni Eropa Punya Perbatasan Darat di AFRIKA', 'desc': 'Ceuta dan Melilla adalah kota Spanyol di pesisir Afrika.', 'lines': ['Uni Eropa punya perbatasan darat di Afrika.', 'Dua kota Spanyol, Ceuta dan Melilla, berada di pesisir Maroko.', 'Keduanya bagian dari Spanyol, jadi juga bagian dari Uni Eropa, dan orang di sana membayar dengan euro.', 'Jika digabung, perbatasannya dengan Maroko kurang dari dua puluh kilometer. Itulah satu-satunya perbatasan darat antara Uni Eropa dan Afrika.', 'Tahukah kamu Eropa sampai ke Afrika?']}, 'fr': {'title': "L'Union européenne a une frontière terrestre en AFRIQUE", 'desc': "L'Union européenne a une frontière terrestre en AFRIQUE."}, 'de': {'title': 'Die EU hat eine Landgrenze in AFRIKA', 'desc': 'Die EU hat eine Landgrenze in AFRIKA.'}, 'ar': {'title': 'للاتحاد الأوروبي حدود برية في أفريقيا', 'desc': 'للاتحاد الأوروبي حدود برية في أفريقيا.'}, 'ja': {'title': 'EUはアフリカに陸の国境を持っている', 'desc': 'EUはアフリカに陸の国境を持っている.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-081-eu-africa-border", title=META["title"], seed=281, music=[(0, "drive"), (3, "curious")], emphasis={"European", "Africa", "Ceuta", "Melilla"})

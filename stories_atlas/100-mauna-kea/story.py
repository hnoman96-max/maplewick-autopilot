"""The Mountain TALLER Than Everest Is in Hawaii. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Mauna Kea: 4,205 m above sea level, base about 6,000 m below; about 10,211 m in total (USGS FAQ 'How big are the Hawaiian volcanoes?'). Everest 8,849 m above sea level. The mountain shapes are drawn to height scale, not real outlines.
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


MK, EV = (-155.47, 19.82), (86.93, 27.99)
S = [
 ("Mount Everest might not be the tallest mountain on Earth.", {"cam": [(-140, 15, 1.0), (-156, 20, 3.0)], "move": 3.0, "hl": {"USA": (O, 240)}, "dots": [(*MK, R, 0.0)]}),
 ("This is Mauna Kea, in Hawaii. Above the sea, it's only about forty-two hundred meters high.", {"flat": {"cam": [(-157, 20.6, 7000), (-155.5, 19.7, 18000)], "move": 3.0}, "hl": {"USA": (O, 240)}, "dots": [(*MK, R, 0.0)], "labels": [(-155.3, 20.36, "Mauna Kea", 0.5)], "text": [("big", "4,205 m", 3.0, Y), ("sub", "above the sea", 3.2, W)]}),
 ("But it starts on the ocean floor. From its base to its top, it's about ten thousand two hundred meters.", {"peaks": {"items": [("Mauna Kea", 6.0, 4.2, O, "10,211 m"), ("Everest", 0.0, 8.85, G, "8,849 m")]}}),
 ("Everest reaches higher above the sea. But stand them side by side, and Mauna Kea wins.", {"peaks": {"items": [("Mauna Kea", 6.0, 4.2, O, "10,211 m"), ("Everest", 0.0, 8.85, G, "8,849 m")], "drop": 2.4}}),
 ("So which one would you call the tallest?", {"cam": [(-156, 20, 2.6), (-170, 22, 1.0)], "move": 2.0, "hl": {"USA": (O, 240), "NPL": (G, 240)}, "dots": [(*MK, R, 0.0)], "text": [("title", "EVEREST OR HAWAII?", 0.1, Y)]}),
]
META = {'title': 'The Mountain TALLER Than Everest Is in Hawaii', 'desc': 'Mauna Kea rises 4,205 m above the sea, but it starts about 6,000 m below it. From base to top it is about 10,211 m, taller than Everest. Everest is still the highest point above sea level.', 'sources': "USGS ('How big are the Hawaiian volcanoes?'); Guinness World Records.", 'tags': ['mauna kea', 'everest', 'hawaii', 'tallest mountain', 'ocean'], 'cover': {'line': 3, 'off': 3.2, 'text': ['TALLER THAN', 'EVEREST?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'La montaña MÁS ALTA que el Everest está en Hawái', 'desc': 'De la base a la cima, el Mauna Kea mide unos 10.211 m.', 'lines': ['Puede que el Everest no sea la montaña más alta de la Tierra.', 'Este es el Mauna Kea, en Hawái. Sobre el mar, solo mide unos cuatro mil doscientos metros.', 'Pero empieza en el fondo del océano. De la base a la cima, mide unos diez mil doscientos metros.', 'El Everest llega más alto sobre el nivel del mar. Pero ponlos lado a lado, y gana el Mauna Kea.', 'Entonces, ¿cuál dirías que es la más alta?']}, 'pt': {'title': 'A montanha MAIS ALTA que o Everest fica no Havaí', 'desc': 'Da base ao topo, o Mauna Kea tem cerca de 10.211 m.', 'lines': ['O Everest talvez não seja a montanha mais alta da Terra.', 'Este é o Mauna Kea, no Havaí. Acima do mar, ele tem só cerca de quatro mil e duzentos metros.', 'Mas ele começa no fundo do oceano. Da base ao topo, são cerca de dez mil e duzentos metros.', 'O Everest chega mais alto acima do mar. Mas coloque os dois lado a lado, e o Mauna Kea ganha.', 'Então, qual você chamaria de mais alta?']}, 'hi': {'title': 'एवरेस्ट से भी लंबा पहाड़ हवाई में है', 'desc': 'आधार से चोटी तक मौना केआ लगभग 10,211 मीटर है।', 'lines': ['शायद माउंट एवरेस्ट पृथ्वी का सबसे लंबा पहाड़ नहीं है।', 'यह हवाई का मौना केआ है। समुद्र के ऊपर यह सिर्फ़ लगभग बयालीस सौ मीटर ऊँचा है।', 'लेकिन यह समुद्र तल से शुरू होता है। आधार से चोटी तक यह लगभग दस हज़ार दो सौ मीटर है।', 'एवरेस्ट समुद्र तल से ज़्यादा ऊँचाई तक पहुँचता है। लेकिन दोनों को साथ खड़ा करें, तो मौना केआ जीत जाता है।', 'तो आप किसे सबसे लंबा कहेंगे?']}, 'id': {'title': 'Gunung yang LEBIH TINGGI dari Everest Ada di Hawaii', 'desc': 'Dari dasar ke puncak, Mauna Kea sekitar 10.211 m.', 'lines': ['Gunung Everest mungkin bukan gunung tertinggi di Bumi.', 'Ini Mauna Kea, di Hawaii. Di atas laut, tingginya hanya sekitar empat ribu dua ratus meter.', 'Tapi gunung ini berdiri dari dasar laut. Dari dasar ke puncaknya, sekitar sepuluh ribu dua ratus meter.', 'Everest menjulang lebih tinggi di atas permukaan laut. Tapi sejajarkan keduanya, dan Mauna Kea menang.', 'Jadi, mana yang menurutmu tertinggi?']}, 'fr': {'title': "La montagne PLUS HAUTE que l'Everest est à Hawaï", 'desc': "La montagne PLUS HAUTE que l'Everest est à Hawaï."}, 'de': {'title': 'Der Berg, der HÖHER ist als der Everest, steht auf Hawaii', 'desc': 'Der Berg, der HÖHER ist als der Everest, steht auf Hawaii.'}, 'ar': {'title': 'الجبل الأطول من إيفرست يقع في هاواي', 'desc': 'الجبل الأطول من إيفرست يقع في هاواي.'}, 'ja': {'title': 'エベレストより高い山はハワイにある', 'desc': 'エベレストより高い山はハワイにある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-100-mauna-kea", title=META["title"], seed=300, music=[(0, "curious"), (2, "wonder")], emphasis={"Everest", "Mauna", "Kea", "tallest"})

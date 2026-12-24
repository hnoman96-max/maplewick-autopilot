"""HAWAII IS MOVING TOWARD JAPAN. Atlas of Why (Short).

Facts: the Hawaiian Islands sit on the Pacific Plate, which moves northwest at about 7-10 cm per year (USGS); the
islands formed over a stationary hotspot, so they get older to the northwest (Kauai ~5 million years, Hawaii Island
under 1 million and still growing at Kilauea); the older Emperor Seamounts continue the chain toward the
Kuril-Kamchatka trench, where the plate sinks, so the islands will never reach Japan (USGS 'Hawaiian-Emperor chain').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
HI = (-157.5, 20.5)
CHAIN = [(-155.5, 19.5), (-157.0, 20.8), (-159.5, 22.0), (-166, 23.8), (-171.7, 25.8), (-178.3, 28.4), (171, 32), (169, 40), (168, 50), (164, 53)]
S = [
    ("Hawaii is moving toward Japan. A few centimeters every year.",
     {"cam": [(-160, 25, 1.2), (-157.5, 20.5, 6.0)], "move": 2.4, "hl": {"USA": (B, 230)}, "labels": [(-157.5, 22.8, "Hawaii", 2.0)]}),
    ("The islands sit on the Pacific Plate, which slides northwest about seven to ten centimeters a year.",
     {"cam": (-160, 25, 2.0), "hl": {"USA": (B, 230)}, "lines": [([(-155, 19), (-163, 26)], Y, 7, 0.8, 2.0)], "text": [("big", "7\u201310 cm", 2.6, Y), ("sub", "per year", 2.9, None)]}),
    ("The islands were made by a hotspot that stays put, while the plate moves over it. So the islands get older as you go northwest.",
     {"cam": (-158, 21, 6.0), "hl": {"USA": (B, 230)}, "dots": [(-155.3, 19.4, R, 0.6), (-159.5, 22.0, Y, 2.4)], "labels": [(-155.3, 18.6, "youngest", 0.8), (-159.5, 22.8, "older", 2.6)]}),
    ("The Big Island is still growing, from the Kīlauea volcano. Further northwest, older islands are slowly sinking.",
     {"cam": (-155.5, 19.6, 14.0), "hl": {"USA": (B, 230)}, "dots": [(-155.29, 19.41, R, 0.6)], "text": [("pill", "STILL GROWING", 1.0, R)]}),
    ("But Hawaii will never reach Japan. Long before then, the plate dives into a deep trench and sinks into the Earth.",
     {"cam": (-178, 35, 1.4), "hl": {"USA": (B, 230), "JPN": (R, 230)}, "lines": [(CHAIN, B, 5, 0.6, 3.0)], "text": [("pill", "SWALLOWED BY A TRENCH", 3.4, B)]}),
    ("Did you know Hawaii was on the move?",
     {"cam": [(-157.5, 20.5, 6.0), (-160, 25, 1.2)], "move": 2.0, "hl": {"USA": (B, 230)}, "text": [("title", "HAWAII ON THE MOVE", 0.2, Y)]}),
]
META = {"title": "Hawaii Is Moving Toward Japan",
        "desc": "The Hawaiian Islands ride on the Pacific Plate, which moves northwest about 7-10 cm a year over a fixed hotspot, so the islands get older to the northwest while the Big Island keeps growing. They will never reach Japan: the plate sinks into a trench long before.",
        "sources": "USGS ('Hawaiian-Emperor seamount chain', Hawaiian Volcano Observatory); Britannica ('Hawaii').",
        "tags": ["hawaii", "plate tectonics", "pacific plate", "hotspot", "volcano", "japan", "geography"],
        "cover": {"line": 1, "off": 3.0, "text": ["HAWAII IS MOVING", "TOWARD JAPAN"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Hawái se mueve hacia Japón", "desc": "La placa del Pacífico arrastra Hawái hacia el noroeste unos 7-10 cm al año.",
        "lines": ["Hawái se está moviendo hacia Japón. Unos centímetros cada año.", "Las islas están sobre la placa del Pacífico, que se desliza hacia el noroeste unos siete a diez centímetros al año.", "Las islas las formó un punto caliente que no se mueve, mientras la placa pasa por encima. Por eso las islas son más viejas hacia el noroeste.", "La Isla Grande sigue creciendo, por el volcán Kīlauea. Más al noroeste, las islas más viejas se hunden poco a poco.", "Pero Hawái nunca llegará a Japón. Mucho antes, la placa se mete en una fosa profunda y se hunde en la Tierra.", "¿Sabías que Hawái se estaba moviendo?"]},
 "pt": {"title": "O Havaí está se movendo em direção ao Japão", "desc": "A placa do Pacífico leva o Havaí para noroeste cerca de 7-10 cm por ano.",
        "lines": ["O Havaí está se movendo em direção ao Japão. Alguns centímetros por ano.", "As ilhas ficam sobre a placa do Pacífico, que desliza para noroeste cerca de sete a dez centímetros por ano.", "As ilhas foram feitas por um ponto quente que fica parado, enquanto a placa passa por cima. Por isso as ilhas ficam mais velhas para o noroeste.", "A Ilha Grande ainda está crescendo, com o vulcão Kīlauea. Mais para noroeste, as ilhas mais velhas afundam devagar.", "Mas o Havaí nunca vai chegar ao Japão. Muito antes, a placa mergulha numa fossa profunda e afunda na Terra.", "Você sabia que o Havaí estava se movendo?"]},
 "hi": {"title": "हवाई जापान की ओर खिसक रहा है", "desc": "प्रशांत प्लेट हवाई को हर साल लगभग 7-10 सेमी उत्तर-पश्चिम ले जाती है।",
        "lines": ["हवाई जापान की ओर खिसक रहा है। हर साल कुछ सेंटीमीटर।", "ये द्वीप प्रशांत प्लेट पर हैं, जो हर साल लगभग सात से दस सेंटीमीटर उत्तर-पश्चिम की ओर खिसकती है।", "ये द्वीप एक हॉटस्पॉट से बने हैं जो अपनी जगह पर रहता है, जबकि प्लेट उसके ऊपर से गुज़रती है। इसलिए उत्तर-पश्चिम की ओर द्वीप और पुराने होते जाते हैं।", "बिग आइलैंड अब भी किलाउआ ज्वालामुखी से बढ़ रहा है। और उत्तर-पश्चिम में पुराने द्वीप धीरे-धीरे डूब रहे हैं।", "लेकिन हवाई कभी जापान नहीं पहुँचेगा। उससे बहुत पहले प्लेट एक गहरी खाई में उतरकर धरती में समा जाती है।", "क्या आप जानते थे कि हवाई खिसक रहा है?"]},
 "id": {"title": "Hawaii Bergerak Menuju Jepang", "desc": "Lempeng Pasifik membawa Hawaii ke barat laut sekitar 7-10 cm per tahun.",
        "lines": ["Hawaii sedang bergerak menuju Jepang. Beberapa sentimeter setiap tahun.", "Pulau-pulaunya berada di Lempeng Pasifik, yang bergeser ke barat laut sekitar tujuh sampai sepuluh sentimeter per tahun.", "Pulau-pulau itu dibentuk oleh titik panas yang diam di tempat, sementara lempengnya bergerak di atasnya. Jadi pulaunya makin tua ke arah barat laut.", "Pulau Besar masih terus tumbuh, dari gunung Kīlauea. Lebih jauh ke barat laut, pulau-pulau tua perlahan tenggelam.", "Tapi Hawaii tidak akan pernah sampai ke Jepang. Jauh sebelum itu, lempengnya menukik ke palung dalam dan tenggelam ke perut Bumi.", "Tahukah kamu Hawaii sedang bergerak?"]},
 "fr": {"title": "Hawaï se déplace vers le Japon", "desc": "La plaque pacifique emporte Hawaï vers le nord-ouest d'environ 7 à 10 cm par an."},
 "de": {"title": "Hawaii wandert in Richtung Japan", "desc": "Die Pazifische Platte trägt Hawaii jährlich etwa 7-10 cm nach Nordwesten."},
 "ar": {"title": "هاواي تتحرك نحو اليابان", "desc": "تحمل صفيحة المحيط الهادئ هاواي نحو الشمال الغربي بنحو 7-10 سم سنويًا."},
 "ja": {"title": "ハワイは日本に近づいている", "desc": "太平洋プレートはハワイを年に約7〜10センチ北西へ運んでいる。"}}
setup(globals(), slug="atlas-063-hawaii-moving", title=META["title"], seed=263, music=[(0, "curious"), (3, "wonder")], emphasis={"Hawaii", "Japan", "plate", "moving"})

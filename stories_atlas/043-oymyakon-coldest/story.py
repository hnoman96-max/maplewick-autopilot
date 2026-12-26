"""THE COLDEST TOWN ON EARTH. Atlas of Why (Short).

Facts: Oymyakon in Yakutia (Sakha Republic), Russia, is often called the coldest permanently inhabited place; a
temperature of -67.7 C was recorded there in 1933 (Wikipedia 'Oymyakon'; Guinness); about 500 residents; winter
average lows around -50 C; it lies in a valley where cold air sinks and is trapped.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
OY = (143.15, 63.46)
S = [
    ("This is probably the coldest town on Earth where people actually live.",
     {"cam": [(110, 55, 1.2), (143, 63.5, 8.0)], "move": 2.2, "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 2.0)], "labels": [(143.15, 64.9, "Oymyakon", 2.2)], "snow": True}),
    ("It's Oymyakon, in Siberia. In 1933, the temperature here fell to minus sixty-seven point seven degrees Celsius.",
     {"cam": (143, 63.5, 12.0), "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 0.0)], "snow": True, "text": [("big", "\u221267.7\u00b0C", 3.0, B), ("sub", "recorded in 1933", 3.3, None)]}),
    ("In winter, it regularly drops below minus fifty. Cold enough to freeze a cup of boiling water thrown into the air.",
     {"cam": (143, 63.5, 14.0), "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 0.0)], "snow": True, "text": [("big", "< \u221250\u00b0C", 0.8, B), ("sub", "winter nights", 1.1, None)]}),
    ("Why so cold? It's far from any ocean, and it sits in a valley where freezing air sinks and gets trapped.",
     {"cam": (143, 63.5, 4.0), "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 0.0)], "snow": True, "text": [("pill", "FAR FROM THE OCEAN", 0.8, B), ("pill", "COLD AIR TRAPPED", 3.6, Y)]}),
    ("Still, around five hundred people live there all year round.",
     {"cam": (143, 63.5, 18.0), "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 0.0)], "snow": True, "text": [("big", "~500", 0.8, Y), ("sub", "residents", 1.1, None)]}),
    ("Could you survive a winter in Oymyakon?",
     {"cam": [(143, 63.5, 8.0), (110, 55, 1.2)], "move": 2.0, "hl": {"RUS": (B, 110)}, "dots": [(*OY, Y, 0.0)], "snow": True, "text": [("title", "THE COLDEST TOWN", 0.2, Y)]}),
]
META = {"title": "The Coldest Town Where People Live",
        "desc": "Oymyakon, in Siberia, recorded -67.7 C in 1933 and is often called the coldest permanently inhabited place on Earth. It is far from any ocean and sits in a valley that traps cold air, yet about 500 people live there year round.",
        "sources": "Wikipedia ('Oymyakon', 'Pole of Cold'); Guinness World Records.",
        "tags": ["oymyakon", "coldest place on earth", "siberia", "russia", "yakutia", "extreme cold", "geography"],
        "cover": {"line": 1, "off": 4.0, "text": ["\u221267.7\u00b0C", "PEOPLE LIVE HERE"], "red": 0, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El pueblo habitado más frío de la Tierra", "desc": "En Oymyakon, Siberia, se registraron -67,7 °C en 1933.",
        "lines": ["Este es probablemente el pueblo más frío de la Tierra donde vive gente de verdad.", "Es Oymyakon, en Siberia. En 1933, la temperatura aquí bajó a sesenta y siete coma siete grados bajo cero.", "En invierno suele bajar de cincuenta bajo cero. Tanto frío que un vaso de agua hirviendo lanzado al aire se congela.", "¿Por qué tanto frío? Está lejos de cualquier océano, en un valle donde el aire helado baja y queda atrapado.", "Aun así, unas quinientas personas viven allí todo el año.", "¿Sobrevivirías a un invierno en Oymyakon?"]},
 "pt": {"title": "A cidade habitada mais fria da Terra", "desc": "Em Oymyakon, na Sibéria, foram registrados -67,7 °C em 1933.",
        "lines": ["Esta é provavelmente a cidade mais fria da Terra onde pessoas realmente vivem.", "É Oymyakon, na Sibéria. Em 1933, a temperatura aqui caiu para sessenta e sete vírgula sete graus abaixo de zero.", "No inverno, costuma ficar abaixo de cinquenta negativos. Frio o bastante para congelar um copo de água fervente jogado no ar.", "Por que tanto frio? Fica longe de qualquer oceano, num vale onde o ar gelado desce e fica preso.", "Mesmo assim, cerca de quinhentas pessoas moram lá o ano todo.", "Você sobreviveria a um inverno em Oymyakon?"]},
 "hi": {"title": "धरती का सबसे ठंडा आबाद कस्बा", "desc": "साइबेरिया के ओइम्याकोन में 1933 में -67.7 डिग्री सेल्सियस दर्ज हुआ।",
        "lines": ["यह शायद धरती का सबसे ठंडा कस्बा है जहाँ सच में लोग रहते हैं।", "यह है साइबेरिया का ओइम्याकोन। उन्नीस सौ तैंतीस में यहाँ तापमान शून्य से सड़सठ दशमलव सात डिग्री नीचे चला गया था।", "सर्दियों में यह अक्सर शून्य से पचास डिग्री नीचे चला जाता है। इतना ठंडा कि हवा में फेंका गया उबलता पानी जम जाता है।", "इतना ठंडा क्यों? यह किसी भी समुद्र से बहुत दूर है, और एक घाटी में है जहाँ जमा देने वाली हवा नीचे बैठकर फँस जाती है।", "फिर भी, लगभग पाँच सौ लोग यहाँ साल भर रहते हैं।", "क्या आप ओइम्याकोन की एक सर्दी झेल पाएँगे?"]},
 "id": {"title": "Kota Berpenghuni Terdingin di Bumi", "desc": "Oymyakon di Siberia mencatat -67,7 °C pada 1933.",
        "lines": ["Ini mungkin kota terdingin di Bumi yang benar-benar dihuni orang.", "Inilah Oymyakon, di Siberia. Pada 1933, suhu di sini turun sampai minus enam puluh tujuh koma tujuh derajat Celsius.", "Saat musim dingin, suhunya sering di bawah minus lima puluh. Cukup dingin untuk membekukan air mendidih yang dilempar ke udara.", "Kenapa sedingin itu? Letaknya jauh dari samudra mana pun, di lembah tempat udara beku turun dan terperangkap.", "Meski begitu, sekitar lima ratus orang tinggal di sana sepanjang tahun.", "Sanggupkah kamu melewati musim dingin di Oymyakon?"]},
 "fr": {"title": "Le village habité le plus froid du monde", "desc": "À Oïmiakon, en Sibérie, on a relevé -67,7 °C en 1933."},
 "de": {"title": "Der kälteste bewohnte Ort der Erde", "desc": "In Oimjakon in Sibirien wurden 1933 minus 67,7 °C gemessen."},
 "ar": {"title": "أبرد بلدة مأهولة على الأرض", "desc": "سجلت أويمياكون في سيبيريا 67.7 درجة تحت الصفر عام 1933."},
 "ja": {"title": "人が住む世界一寒い村", "desc": "シベリアのオイミャコンでは1933年に氷点下67.7度を記録した。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-043-oymyakon-coldest", title=META["title"], seed=243, music=[(0, "somber"), (3, "curious")], emphasis={"Oymyakon", "coldest", "Siberia", "minus"})

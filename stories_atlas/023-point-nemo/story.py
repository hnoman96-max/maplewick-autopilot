"""POINT NEMO: THE MOST REMOTE PLACE ON EARTH. Atlas of Why (Short).

Facts: Point Nemo (~48.88 S, 123.39 W), the oceanic pole of inaccessibility, is ~2,688 km from the nearest land:
Ducie Island (Pitcairn), Motu Nui (near Easter Island) and Maher Island (Antarctica) (NOAA; Guinness). The ISS orbits
~400 km up, so when it passes overhead its crew are the closest humans. Spacecraft are deliberately deorbited into
the surrounding South Pacific (the 'spacecraft cemetery'). Sources: NOAA Ocean Service; Guinness World Records;
BBC Sky at Night.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
NEMO = (-123.39, -48.88)
NEAR = [(-124.79, -24.67, Y, 1.0), (-109.45, -27.20, Y, 1.4), (-126.0, -72.9, Y, 1.8)]
S = [
    ("This spot in the Pacific is the farthest you can get from land anywhere on Earth.",
     {"cam": [(-100, -20, 0.9), (-123, -45, 1.6)], "move": 2.4, "dots": [(*NEMO, O, 2.0)], "labels": [(-123.39, -44.5, "Point Nemo", 2.2)]}),
    ("It's called Point Nemo. The nearest land is about two thousand seven hundred kilometers away, in every direction.",
     {"cam": (-123, -45, 1.6), "dots": [(*NEMO, O, 0.0)] + NEAR, "circle": (*NEMO, 2688, Y), "text": [("big", "2,688 km", 1.6, Y), ("sub", "to the nearest land", 1.9, None)]}),
    ("And the nearest land isn't even a town. It's three tiny, uninhabited islands.",
     {"cam": (-120, -45, 1.5), "dots": [(*NEMO, O, 0.0)] + [(a, b, c, 0.2) for a, b, c, _ in NEAR], "circle": (*NEMO, 2688, Y)}),
    ("So the closest humans are often straight above you: astronauts on the International Space Station, about four hundred kilometers up.",
     {"cam": (-123, -48, 3.0), "dots": [(*NEMO, O, 0.0)], "text": [("big", "~400 km", 1.6, B), ("sub", "up to the Space Station", 1.9, None)]}),
    ("It's so empty that space agencies use it as a graveyard, steering old spacecraft to crash into the ocean here.",
     {"cam": (-123, -48, 2.4), "dots": [(*NEMO, O, 0.0)], "text": [("pill", "SPACECRAFT CEMETERY", 0.6, O)]}),
    ("Would you sail to the loneliest spot on Earth?",
     {"cam": [(-123, -48, 2.4), (-100, -20, 0.9)], "move": 2.0, "dots": [(*NEMO, O, 0.0)], "text": [("title", "TOO LONELY?", 0.2, Y)]}),
]
META = {"title": "The Most Remote Place on Earth",
        "desc": "Point Nemo, in the South Pacific, is about 2,688 km from the nearest land in every direction. The closest humans are often astronauts on the International Space Station passing about 400 km overhead, and old spacecraft are steered to crash into the ocean nearby.",
        "sources": "NOAA Ocean Service ('Where is Point Nemo?'); Guinness World Records (remotest spot from land); BBC Sky at Night.",
        "tags": ["point nemo", "most remote place", "pacific ocean", "spacecraft cemetery", "iss", "pole of inaccessibility"],
        "cover": {"line": 1, "off": 2.4, "text": ["2,688 KM", "FROM ANY LAND"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El lugar más remoto de la Tierra", "desc": "El Punto Nemo está a unos 2.688 km de la tierra más cercana. Los humanos más próximos suelen ser los astronautas de la Estación Espacial.",
        "lines": ["Este punto del Pacífico es el lugar más alejado de tierra firme de todo el planeta.", "Se llama Punto Nemo. La tierra más cercana está a unos dos mil setecientos kilómetros, en todas las direcciones.", "Y esa tierra ni siquiera es un pueblo. Son tres islas diminutas y deshabitadas.", "Así que los humanos más cercanos suelen estar justo encima: los astronautas de la Estación Espacial Internacional, a unos cuatrocientos kilómetros de altura.", "Está tan vacío que las agencias espaciales lo usan como cementerio, y dirigen allí las naves viejas para que caigan al océano.", "¿Navegarías hasta el lugar más solitario de la Tierra?"]},
 "pt": {"title": "O lugar mais remoto da Terra", "desc": "O Ponto Nemo fica a cerca de 2.688 km da terra mais próxima. Os humanos mais próximos costumam ser os astronautas da Estação Espacial.",
        "lines": ["Este ponto do Pacífico é o lugar mais distante de terra firme em todo o planeta.", "Chama-se Ponto Nemo. A terra mais próxima fica a cerca de dois mil e setecentos quilômetros, em qualquer direção.", "E essa terra nem é uma cidade. São três ilhas minúsculas e desabitadas.", "Então os humanos mais próximos muitas vezes estão bem acima: os astronautas da Estação Espacial Internacional, a uns quatrocentos quilômetros de altura.", "É tão vazio que as agências espaciais o usam como cemitério, mandando naves antigas cair no oceano ali.", "Você navegaria até o lugar mais solitário da Terra?"]},
 "hi": {"title": "धरती की सबसे दूर-दराज़ जगह", "desc": "पॉइंट नीमो सबसे नज़दीकी ज़मीन से लगभग 2,688 किमी दूर है। अक्सर सबसे पास के इंसान अंतरिक्ष स्टेशन के अंतरिक्ष यात्री होते हैं।",
        "lines": ["प्रशांत महासागर का यह बिंदु धरती पर ज़मीन से सबसे दूर की जगह है।", "इसे पॉइंट नीमो कहते हैं। सबसे नज़दीकी ज़मीन हर दिशा में लगभग सत्ताईस सौ किलोमीटर दूर है।", "और वह ज़मीन कोई शहर भी नहीं है। वे तीन छोटे, वीरान द्वीप हैं।", "इसलिए सबसे पास के इंसान अक्सर ठीक आपके ऊपर होते हैं: अंतरराष्ट्रीय अंतरिक्ष स्टेशन के अंतरिक्ष यात्री, लगभग चार सौ किलोमीटर ऊपर।", "यह इतना सुनसान है कि अंतरिक्ष एजेंसियाँ इसे कब्रिस्तान की तरह इस्तेमाल करती हैं और पुराने यान यहीं समुद्र में गिराती हैं।", "क्या आप धरती की सबसे अकेली जगह तक नाव से जाएँगे?"]},
 "id": {"title": "Tempat Paling Terpencil di Bumi", "desc": "Titik Nemo berjarak sekitar 2.688 km dari daratan terdekat. Manusia terdekat sering kali adalah astronaut di Stasiun Luar Angkasa.",
        "lines": ["Titik di Pasifik ini adalah tempat terjauh dari daratan di seluruh Bumi.", "Namanya Titik Nemo. Daratan terdekat sekitar dua ribu tujuh ratus kilometer jauhnya, ke segala arah.", "Dan daratan itu bahkan bukan kota. Hanya tiga pulau kecil tak berpenghuni.", "Jadi manusia terdekat sering kali tepat di atasmu: astronaut di Stasiun Luar Angkasa Internasional, sekitar empat ratus kilometer di atas.", "Tempat ini begitu sepi sampai badan antariksa memakainya sebagai kuburan, menjatuhkan wahana tua ke laut di sini.", "Beranikah kamu berlayar ke tempat paling sepi di Bumi?"]},
 "fr": {"title": "L'endroit le plus isolé de la Terre", "desc": "Le point Nemo est à environ 2 688 km de la terre la plus proche ; les humains les plus proches sont souvent les astronautes de l'ISS."},
 "de": {"title": "Der abgelegenste Ort der Erde", "desc": "Point Nemo liegt rund 2.688 km vom nächsten Land entfernt; die nächsten Menschen sind oft die Astronauten der ISS."},
 "ar": {"title": "أبعد مكان على وجه الأرض", "desc": "تبعد نقطة نيمو نحو 2688 كم عن أقرب يابسة، وغالبًا ما يكون أقرب البشر إليها روّاد محطة الفضاء الدولية."},
 "ja": {"title": "地球で最も人里離れた場所", "desc": "ポイント・ネモは最も近い陸地から約2688km。最も近い人間は国際宇宙ステーションの宇宙飛行士であることが多い。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-023-point-nemo", title=META["title"], seed=223, music=[(0, "curious"), (3, "wonder")], emphasis={"Nemo", "farthest", "astronauts", "graveyard"})

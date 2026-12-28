"""This Country Has THREE Capital Cities. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
South Africa: Pretoria (administrative), Cape Town (legislative), Bloemfontein (judicial), a compromise from 1910 (CFR; WorldAtlas; SA History Online). The highest court, the Constitutional Court, sits in Johannesburg (Wikipedia).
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


PTA, CPT, BFN, JNB = (28.19, -25.75), (18.42, -33.93), (26.22, -29.12), (28.04, -26.2)
S = [
 ("This country has three capital cities.", {"flat": {"cam": [(24, -28.5, 1700), (24.5, -29.3, 2500)], "move": 1.6}, "hl": {"ZAF": (G, 245)}, "dots": [(*PTA, R, 0.0), (*CPT, R, 0.4), (*BFN, R, 0.8)]}),
 ("In South Africa, the government sits in Pretoria, parliament is in Cape Town, and Bloemfontein is the judicial capital.", {"flat": {"cam": (24.4, -29.3, 2600)}, "hl": {"ZAF": (G, 245)}, "dots": [(*PTA, R, 0.8), (*CPT, B, 2.6), (*BFN, Y, 4.2)], "labels": [(27.2, -25.2, "Pretoria", 1.0), (20.6, -33.5, "Cape Town", 2.8), (24.4, -28.6, "Bloemfontein", 4.3)]}),
 ("When the country was formed in 1910, no region wanted another one to have all the power. So they split it.", {"flat": {"cam": (24.4, -29.0, 2100)}, "hl": {"ZAF": (G, 245)}, "lines": [([PTA, CPT, BFN, PTA], W, 9, 2.6, 2.2)], "dots": [(*PTA, R, 0.0), (*CPT, B, 0.0), (*BFN, Y, 0.0)], "text": [("big", "1910", 1.0, Y)]}),
 ("But here's the twist: today, the highest court isn't in any of them. It's in Johannesburg.", {"flat": {"cam": [(26, -28, 2800), (28, -26.6, 7500)], "move": 4.0}, "hl": {"ZAF": (G, 245)}, "dots": [(*PTA, R, 0.0), (*BFN, Y, 0.0), (*JNB, W, 3.4)], "labels": [(28.04, -27.35, "Johannesburg", 3.5)]}),
 ("If there could only be one, which should it be?", {"cam": [(25, -29, 3.4), (22, -12, 1.05)], "move": 2.4, "hl": {"ZAF": (G, 245)}, "text": [("title", "PICK ONE", 0.1, Y)]}),
]
META = {'title': 'This Country Has THREE Capital Cities', 'desc': 'South Africa has three capitals: Pretoria (government), Cape Town (parliament) and Bloemfontein (judicial). It was a compromise when the country was formed in 1910. Today the highest court sits in a fourth city, Johannesburg.', 'sources': "Council on Foreign Relations; WorldAtlas; Wikipedia ('Constitutional Court of South Africa').", 'tags': ['south africa', 'capital cities', 'pretoria', 'cape town', 'bloemfontein'], 'cover': {'line': 1, 'off': 5.4, 'text': ['1 COUNTRY,', '3 CAPITALS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Este país tiene TRES capitales', 'desc': 'Sudáfrica reparte el poder entre Pretoria, Ciudad del Cabo y Bloemfontein.', 'lines': ['Este país tiene tres capitales.', 'En Sudáfrica, el gobierno está en Pretoria, el parlamento en Ciudad del Cabo, y Bloemfontein es la capital judicial.', 'Cuando se formó el país en 1910, ninguna región quería que otra tuviera todo el poder. Así que lo repartieron.', 'Pero hay un giro: hoy el tribunal más alto no está en ninguna de ellas. Está en Johannesburgo.', 'Si solo pudiera haber una, ¿cuál debería ser?']}, 'pt': {'title': 'Este país tem TRÊS capitais', 'desc': 'A África do Sul divide o poder entre Pretória, Cidade do Cabo e Bloemfontein.', 'lines': ['Este país tem três capitais.', 'Na África do Sul, o governo fica em Pretória, o parlamento na Cidade do Cabo, e Bloemfontein é a capital judicial.', 'Quando o país foi formado em 1910, nenhuma região queria que outra tivesse todo o poder. Então elas dividiram.', 'Mas tem uma reviravolta: hoje o tribunal mais alto não fica em nenhuma delas. Fica em Joanesburgo.', 'Se só pudesse haver uma, qual deveria ser?']}, 'hi': {'title': 'इस देश की तीन राजधानियाँ हैं', 'desc': 'दक्षिण अफ़्रीका की सत्ता प्रिटोरिया, केप टाउन और ब्लूमफ़ोंटेन में बँटी है।', 'lines': ['इस देश की तीन राजधानियाँ हैं।', 'दक्षिण अफ़्रीका में सरकार प्रिटोरिया में, संसद केप टाउन में, और ब्लूमफ़ोंटेन न्यायिक राजधानी है।', '1910 में जब देश बना, तो कोई क्षेत्र नहीं चाहता था कि सारी ताकत दूसरे के पास हो। इसलिए उन्होंने इसे बाँट दिया।', 'लेकिन एक मोड़ है: आज सबसे ऊँची अदालत इनमें से किसी में नहीं है। वह जोहान्सबर्ग में है।', 'अगर सिर्फ़ एक ही हो सकती, तो कौन सी होनी चाहिए?']}, 'id': {'title': 'Negara ini punya TIGA ibu kota', 'desc': 'Afrika Selatan membagi kekuasaan di Pretoria, Cape Town, dan Bloemfontein.', 'lines': ['Negara ini punya tiga ibu kota.', 'Di Afrika Selatan, pemerintah ada di Pretoria, parlemen di Cape Town, dan Bloemfontein adalah ibu kota yudisial.', 'Saat negara ini dibentuk pada 1910, tidak ada wilayah yang mau kekuasaan dipegang wilayah lain. Jadi mereka membaginya.', 'Tapi ada kejutan: sekarang pengadilan tertingginya tidak ada di ketiganya. Letaknya di Johannesburg.', 'Kalau hanya boleh satu, mana yang seharusnya?']}, 'fr': {'title': 'Ce pays a TROIS capitales', 'desc': 'Ce pays a TROIS capitales.'}, 'de': {'title': 'Dieses Land hat DREI Hauptstädte', 'desc': 'Dieses Land hat DREI Hauptstädte.'}, 'ar': {'title': 'لهذا البلد ثلاث عواصم', 'desc': 'لهذا البلد ثلاث عواصم.'}, 'ja': {'title': '首都が三つある国', 'desc': '首都が三つある国.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-116-three-capitals", title=META["title"], seed=316, music=[(0, "curious"), (3, "drive")], emphasis={"three", "Pretoria", "split", "Johannesburg"})

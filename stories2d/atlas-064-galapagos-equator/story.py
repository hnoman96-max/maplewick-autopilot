"""THE GALAPAGOS SIT ON THE EQUATOR. Atlas of Why (Short).

Facts: the Galapagos Islands belong to Ecuador and lie about 900-1,000 km off its coast (Britannica ~1,000 km;
mainland-to-San Cristobal ~926 km); the equator crosses the largest island, Isabela; they are volcanic; Charles Darwin
visited in 1835 aboard HMS Beagle and his observations there helped shape his theory of natural selection; species
found nowhere else include the Galapagos giant tortoise and the marine iguana; Galapagos penguins live on the equator
(Galapagos Conservancy; UNESCO World Heritage 1978).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
GAL = (-90.9, -0.6)
S = [
    ("There are penguins that live right on the equator.",
     {"cam": [(-80, -5, 1.2), (-90.8, -0.5, 7.0)], "move": 2.4, "hl": {"ECU": (Y, 255)}, "lines": [([(-93, 0), (-79, 0)], R, 4, 1.4, 1.6)]}),
    ("They live on the Galápagos Islands, part of Ecuador, almost a thousand kilometers out in the Pacific.",
     {"cam": (-85, -1, 3.6), "hl": {"ECU": (Y, 255)}, "lines": [([(-89.6, -0.9), (-80.5, -1.5)], Y, 6, 1.6, 1.8)], "labels": [(-90.8, 0.9, "Gal\u00e1pagos", 0.6)], "text": [("pill", "~1,000 km OFFSHORE", 2.4, Y)]}),
    ("The islands are volcanic, and the equator crosses the northern tip of the biggest one, Isabela.",
     {"cam": (-91, -0.5, 22.0), "hl": {"ECU": (Y, 255)}, "lines": [([(-92.5, 0), (-89, 0)], R, 4, 0.0, 0.01)], "text": [("pill", "THE EQUATOR CROSSES IT", 1.6, R)]}),
    ("Cold ocean currents keep the water cool enough for penguins, and for animals found nowhere else, like giant tortoises and marine iguanas.",
     {"cam": (-90.8, -0.6, 8.0), "hl": {"ECU": (Y, 255)}, "lines": [([(-84, -12), (-89, -4), (-91, -1)], B, 7, 0.6, 2.0)], "text": [("pill", "COLD CURRENTS", 0.8, B), ("pill", "GIANT TORTOISES", 4.0, G)]}),
    ("In 1835, Charles Darwin visited. What he saw here helped shape his theory of evolution.",
     {"cam": (-90.6, -0.7, 20.0), "hl": {"ECU": (Y, 255)}, "text": [("big", "1835", 0.6, None), ("sub", "Darwin arrives", 1.0, Y)]}),
    ("Would you visit the penguins on the equator?",
     {"cam": [(-90.8, -0.5, 7.0), (-80, -5, 1.2)], "move": 2.0, "hl": {"ECU": (Y, 255)}, "text": [("title", "PENGUINS ON THE EQUATOR", 0.2, Y)]}),
]
META = {"title": "Penguins That Live on the Equator",
        "desc": "The Galapagos Islands belong to Ecuador and lie about 1,000 km out in the Pacific, with the equator crossing the largest island, Isabela. Cold currents let penguins live there alongside giant tortoises and marine iguanas. Darwin visited in 1835.",
        "sources": "Britannica ('Galapagos Islands'); Galapagos Conservancy; UNESCO World Heritage Centre.",
        "tags": ["galapagos", "ecuador", "equator", "penguins", "darwin", "islands", "geography"],
        "cover": {"line": 2, "off": 2.0, "text": ["PENGUINS ON", "THE EQUATOR"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Pingüinos que viven en el ecuador", "desc": "Las islas Galápagos están sobre el ecuador, a unos 1.000 km de Ecuador.",
        "lines": ["Hay pingüinos que viven justo en el ecuador.", "Viven en las islas Galápagos, parte de Ecuador, a casi mil kilómetros mar adentro en el Pacífico.", "Las islas son volcánicas, y el ecuador cruza la más grande, Isabela.", "Las corrientes frías mantienen el agua lo bastante fresca para los pingüinos, y para animales que no existen en ningún otro lugar, como las tortugas gigantes y las iguanas marinas.", "En 1835, Charles Darwin las visitó. Lo que vio aquí ayudó a dar forma a su teoría de la evolución.", "¿Visitarías a los pingüinos del ecuador?"]},
 "pt": {"title": "Pinguins que vivem na linha do Equador", "desc": "As Ilhas Galápagos ficam sobre a linha do Equador, a cerca de 1.000 km do Equador.",
        "lines": ["Existem pinguins que vivem bem na linha do Equador.", "Eles vivem nas Ilhas Galápagos, parte do Equador, a quase mil quilômetros mar adentro no Pacífico.", "As ilhas são vulcânicas, e a linha do Equador atravessa a maior delas, Isabela.", "Correntes frias mantêm a água fresca o bastante para pinguins, e para animais que não existem em nenhum outro lugar, como tartarugas gigantes e iguanas-marinhas.", "Em 1835, Charles Darwin visitou as ilhas. O que ele viu aqui ajudou a formar sua teoria da evolução.", "Você visitaria os pinguins da linha do Equador?"]},
 "hi": {"title": "भूमध्य रेखा पर रहने वाले पेंगुइन", "desc": "गैलापागोस द्वीप भूमध्य रेखा पर हैं, इक्वाडोर से लगभग 1,000 किमी दूर।",
        "lines": ["कुछ पेंगुइन ठीक भूमध्य रेखा पर रहते हैं।", "वे गैलापागोस द्वीपों पर रहते हैं, जो इक्वाडोर का हिस्सा हैं, प्रशांत महासागर में लगभग एक हज़ार किलोमीटर अंदर।", "ये द्वीप ज्वालामुखी से बने हैं, और भूमध्य रेखा सबसे बड़े द्वीप इसाबेला के बीच से गुज़रती है।", "ठंडी समुद्री धाराएँ पानी को इतना ठंडा रखती हैं कि यहाँ पेंगुइन रह सकें, और ऐसे जानवर भी जो कहीं और नहीं मिलते, जैसे विशाल कछुए और समुद्री इगुआना।", "अठारह सौ पैंतीस में चार्ल्स डार्विन यहाँ आए। यहाँ उन्होंने जो देखा, उसने उनके विकास के सिद्धांत को आकार देने में मदद की।", "क्या आप भूमध्य रेखा के पेंगुइन देखने जाएँगे?"]},
 "id": {"title": "Penguin yang Hidup di Garis Khatulistiwa", "desc": "Kepulauan Galápagos berada di khatulistiwa, sekitar 1.000 km dari Ekuador.",
        "lines": ["Ada penguin yang hidup tepat di garis khatulistiwa.", "Mereka tinggal di Kepulauan Galápagos, bagian dari Ekuador, hampir seribu kilometer ke tengah Pasifik.", "Pulau-pulaunya vulkanik, dan garis khatulistiwa melintasi pulau terbesarnya, Isabela.", "Arus laut dingin menjaga airnya cukup sejuk untuk penguin, dan untuk hewan yang tidak ada di tempat lain, seperti kura-kura raksasa dan iguana laut.", "Pada 1835, Charles Darwin berkunjung. Apa yang ia lihat di sini membantu membentuk teori evolusinya.", "Maukah kamu mengunjungi penguin di khatulistiwa?"]},
 "fr": {"title": "Des manchots qui vivent sur l'équateur", "desc": "Les îles Galápagos sont sur l'équateur, à environ 1 000 km de l'Équateur."},
 "de": {"title": "Pinguine, die am Äquator leben", "desc": "Die Galápagosinseln liegen am Äquator, rund 1.000 km vor Ecuador."},
 "ar": {"title": "بطاريق تعيش على خط الاستواء", "desc": "تقع جزر غالاباغوس على خط الاستواء، على بعد نحو 1000 كم من الإكوادور."},
 "ja": {"title": "赤道に住むペンギン", "desc": "ガラパゴス諸島は赤道上、エクアドルから約1000キロ沖にある。"}}
setup(globals(), slug="atlas-064-galapagos-equator", title=META["title"], seed=264, music=[(0, "wonder"), (3, "curious")], emphasis={"penguins", "equator", "Galapagos", "Darwin"})

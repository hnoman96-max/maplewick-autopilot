"""THE SAHARA IS ALMOST AS BIG AS THE USA. Atlas of Why (Short).

Facts: the Sahara covers ~9.2M km2 (Britannica) vs the United States ~9.8M km2 (CIA total area), so it is nearly as
large. It spans about 11 countries of North Africa. Only part of it is sand dunes (ergs); much is rocky plateau
(hamada) and gravel plains (Britannica; ~25% sand is a commonly cited estimate, so the script says 'only a part').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
SAHARA = [(-16.5, 19.5), (-15, 24), (-12.5, 27.5), (-8.5, 29), (-4, 31.2), (-1, 32.2), (3, 32.6), (8, 32.4), (10.5, 31.4), (13, 30.8), (16.5, 30.9), (19.5, 30.4), (22, 30.9), (25.5, 30.4), (29, 29.8), (31.5, 28.6), (33.5, 26.8), (35.2, 23.6), (37.2, 20.2), (36.4, 17.2), (33.2, 16.2), (29, 15.6), (24.5, 15.3), (20.5, 16.1), (16.5, 16.8), (13, 17.2), (9, 17.8), (5, 18.3), (1.5, 17.4), (-2, 16.3), (-6, 16.6), (-10.5, 16.2), (-14, 17.2)]
S = [
    ("The Sahara Desert is almost as big as the entire United States.",
     {"cam": [(-30, 30, 1.0), (10, 22, 1.8)], "move": 2.0, "poly": (SAHARA, "#e8b04a", None, False), "text": [("big", "9.2M km\u00b2", 2.0, Y)]}),
    ("It covers about nine million square kilometers. The United States covers just under ten million.",
     {"cam": [(10, 22, 1.8), (-98, 39, 1.8)], "move": 2.8, "hl": {"USA": (B, 230)}, "text": [("big", "9.8M km\u00b2", 2.8, B), ("sub", "United States", 3.1, None)]}),
    ("The Sahara stretches across about a dozen countries, from the Atlantic coast all the way to the Red Sea.",
     {"cam": (10, 22, 1.8), "poly": (SAHARA, "#e8b04a", None, False), "lines": [([(-17, 21), (37, 21)], Y, 6, 0.6, 2.0)]}),
    ("And most of it isn't sand dunes at all. Much of the Sahara is bare rock and gravel plains.",
     {"cam": (10, 24, 2.6), "poly": (SAHARA, "#c9a26a", None, False), "text": [("pill", "MOSTLY ROCK + GRAVEL", 0.8, O)]}),
    ("Yet on many world maps, it looks smaller than Greenland.",
     {"flat": {"cam": (-10, 35, 260)}, "hl": {"GRL": (B, 255)}, "labels": [(-41, 74, "Greenland", 0.4), (10, 23, "Sahara", 0.8)]}),
    ("Would you cross the Sahara?",
     {"cam": [(10, 22, 1.8), (-30, 30, 1.0)], "move": 2.0, "poly": (SAHARA, "#e8b04a", None, False), "text": [("title", "CROSS IT?", 0.2, Y)]}),
]
META = {"title": "The Sahara Is Almost as Big as the USA",
        "desc": "The Sahara covers about 9.2 million km², nearly as much as the entire United States (9.8 million km²), across about a dozen countries from the Atlantic to the Red Sea. And most of it is rock and gravel, not sand dunes.",
        "sources": "Britannica ('Sahara'); CIA World Factbook (United States total area).",
        "tags": ["sahara", "sahara desert", "africa", "usa", "size comparison", "desert"],
        "cover": {"line": 0, "off": 2.4, "text": ["THIS DESERT", "≈ THE WHOLE USA"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El Sahara es casi tan grande como EE. UU.", "desc": "El Sahara ocupa unos 9,2 millones de km², casi lo mismo que Estados Unidos (9,8 millones).",
        "lines": ["El desierto del Sahara es casi tan grande como todo Estados Unidos.", "Ocupa unos nueve millones de kilómetros cuadrados. Estados Unidos ocupa poco menos de diez millones.", "El Sahara se extiende por una docena de países, desde la costa atlántica hasta el mar Rojo.", "Y la mayor parte no son dunas de arena. Gran parte del Sahara es roca desnuda y llanuras de grava.", "Aun así, en muchos mapas del mundo parece más pequeño que Groenlandia.", "¿Cruzarías el Sahara?"]},
 "pt": {"title": "O Saara é quase do tamanho dos EUA", "desc": "O Saara ocupa cerca de 9,2 milhões de km², quase o mesmo que os Estados Unidos (9,8 milhões).",
        "lines": ["O Deserto do Saara é quase do tamanho dos Estados Unidos inteiros.", "Ele ocupa cerca de nove milhões de quilômetros quadrados. Os Estados Unidos ocupam pouco menos de dez milhões.", "O Saara se estende por cerca de uma dúzia de países, da costa do Atlântico até o Mar Vermelho.", "E a maior parte nem é duna de areia. Grande parte do Saara é rocha nua e planícies de cascalho.", "Mesmo assim, em muitos mapas-múndi ele parece menor que a Groenlândia.", "Você atravessaria o Saara?"]},
 "hi": {"title": "सहारा लगभग अमेरिका जितना बड़ा है", "desc": "सहारा लगभग 92 लाख वर्ग किमी में फैला है, लगभग पूरे अमेरिका (98 लाख वर्ग किमी) जितना।",
        "lines": ["सहारा रेगिस्तान लगभग पूरे अमेरिका जितना बड़ा है।", "यह लगभग नब्बे लाख वर्ग किलोमीटर में फैला है। अमेरिका एक करोड़ वर्ग किलोमीटर से थोड़ा कम है।", "सहारा लगभग एक दर्जन देशों में फैला है, अटलांटिक तट से लाल सागर तक।", "और इसका ज़्यादातर हिस्सा रेत के टीले है ही नहीं। सहारा का बड़ा हिस्सा नंगी चट्टानें और बजरी के मैदान हैं।", "फिर भी कई विश्व मानचित्रों पर यह ग्रीनलैंड से छोटा दिखता है।", "क्या आप सहारा पार करेंगे?"]},
 "id": {"title": "Gurun Sahara Hampir Seluas Amerika Serikat", "desc": "Sahara seluas sekitar 9,2 juta km², hampir sama dengan seluruh Amerika Serikat (9,8 juta km²).",
        "lines": ["Gurun Sahara hampir seluas seluruh Amerika Serikat.", "Luasnya sekitar sembilan juta kilometer persegi. Amerika Serikat sedikit di bawah sepuluh juta.", "Sahara membentang melintasi sekitar selusin negara, dari pantai Atlantik sampai Laut Merah.", "Dan sebagian besar bukan bukit pasir sama sekali. Banyak bagian Sahara adalah batuan gundul dan dataran kerikil.", "Namun di banyak peta dunia, ia tampak lebih kecil dari Greenland.", "Beranikah kamu menyeberangi Sahara?"]},
 "fr": {"title": "Le Sahara est presque aussi grand que les États-Unis", "desc": "Le Sahara couvre environ 9,2 millions de km², presque autant que les États-Unis (9,8 millions)."},
 "de": {"title": "Die Sahara ist fast so groß wie die USA", "desc": "Die Sahara umfasst rund 9,2 Mio. km², fast so viel wie die gesamten USA (9,8 Mio.)."},
 "ar": {"title": "الصحراء الكبرى بحجم الولايات المتحدة تقريبًا", "desc": "تغطي الصحراء الكبرى نحو 9.2 مليون كم²، أي ما يقارب مساحة الولايات المتحدة كلها (9.8 مليون)."},
 "ja": {"title": "サハラ砂漠はアメリカとほぼ同じ広さ", "desc": "サハラ砂漠の面積は約920万km²で、アメリカ全土（約980万km²）とほぼ同じだ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-033-sahara-usa", title=META["title"], seed=233, music=[(0, "curious"), (3, "somber")], emphasis={"Sahara", "United", "rock", "Greenland"})

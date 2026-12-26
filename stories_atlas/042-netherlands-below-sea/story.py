"""A QUARTER OF THE NETHERLANDS IS BELOW SEA LEVEL. Atlas of Why (Short).

Facts: about 26% of the Netherlands lies below sea level and about 59% is susceptible to flooding (PBL Netherlands
Environmental Assessment Agency, 2010); the lowest point, in the Zuidplaspolder near Rotterdam, is about 6.7 m below
sea level; after the North Sea flood of 1953, which killed 1,836 people in the Netherlands, the country built the
Delta Works (Rijkswaterstaat; Wikipedia 'Delta Works').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
LOW = (4.6, 52.0)
S = [
    ("About a quarter of the Netherlands is below sea level.",
     {"cam": [(5, 50, 2.0), (5.3, 52.2, 26.0)], "move": 2.2, "hl": {"NLD": (B, 255)}, "text": [("big", "~26%", 2.0, B), ("sub", "below sea level", 2.3, None)]}),
    ("Its lowest point, near Rotterdam, is almost seven meters below the sea.",
     {"cam": (4.8, 52.0, 34.0), "hl": {"NLD": (B, 255)}, "dots": [(*LOW, R, 0.6)], "text": [("big", "\u22126.7 m", 1.0, R)]}),
    ("For centuries, the Dutch built dikes, and used windmills and pumps to drain lakes and marshes into farmland.",
     {"cam": (5.3, 52.3, 28.0), "hl": {"NLD": (G, 255)}, "text": [("pill", "DIKES + PUMPS", 1.0, G)]}),
    ("Then, in 1953, a huge storm flood broke through. More than eighteen hundred people died.",
     {"cam": (4.6, 51.9, 30.0), "hl": {"NLD": (R, 230)}, "text": [("big", "1953", 0.8, None), ("sub", "the North Sea flood", 1.2, R)]}),
    ("So the country built the Delta Works: giant dams and storm barriers that can close the sea out.",
     {"cam": (4.0, 51.8, 40.0), "hl": {"NLD": (B, 255)}, "lines": [([(3.68, 51.67), (3.82, 51.62)], Y, 9, 1.0, 1.4), ([(4.03, 51.96), (4.07, 51.95)], Y, 9, 2.0, 1.0)], "text": [("pill", "THE DELTA WORKS", 1.0, Y)]}),
    ("Would you live below sea level?",
     {"cam": [(5.0, 52.0, 20.0), (5, 50, 2.0)], "move": 2.0, "hl": {"NLD": (B, 255)}, "text": [("title", "BELOW THE SEA", 0.2, Y)]}),
]
META = {"title": "A Quarter of the Netherlands Is Below Sea Level",
        "desc": "About 26% of the Netherlands lies below sea level; its lowest point, near Rotterdam, is 6.7 meters down. After the 1953 North Sea flood killed more than 1,800 people, the country built the Delta Works.",
        "sources": "PBL Netherlands Environmental Assessment Agency (2010); Rijkswaterstaat; Wikipedia ('Delta Works', 'North Sea flood of 1953').",
        "tags": ["netherlands", "below sea level", "dikes", "delta works", "holland", "flood", "geography"],
        "cover": {"line": 0, "off": 2.6, "text": ["BELOW", "THE SEA"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Una cuarta parte de los Países Bajos está bajo el nivel del mar", "desc": "Cerca del 26 % de los Países Bajos está bajo el nivel del mar.",
        "lines": ["Cerca de una cuarta parte de los Países Bajos está bajo el nivel del mar.", "Su punto más bajo, cerca de Róterdam, está casi siete metros por debajo del mar.", "Durante siglos, los neerlandeses construyeron diques y usaron molinos y bombas para secar lagos y pantanos y convertirlos en campos.", "Entonces, en 1953, una enorme inundación rompió las defensas. Murieron más de mil ochocientas personas.", "Así que el país construyó las Obras del Delta: presas gigantes y barreras que pueden cerrarle el paso al mar.", "¿Vivirías bajo el nivel del mar?"]},
 "pt": {"title": "Um quarto da Holanda fica abaixo do nível do mar", "desc": "Cerca de 26% dos Países Baixos ficam abaixo do nível do mar.",
        "lines": ["Cerca de um quarto dos Países Baixos fica abaixo do nível do mar.", "O ponto mais baixo, perto de Roterdã, fica quase sete metros abaixo do mar.", "Durante séculos, os holandeses construíram diques e usaram moinhos e bombas para secar lagos e pântanos e transformá-los em campos.", "Então, em 1953, uma enorme enchente rompeu as defesas. Mais de mil e oitocentas pessoas morreram.", "Por isso o país construiu as Obras do Delta: barragens gigantes e barreiras que podem fechar a passagem do mar.", "Você moraria abaixo do nível do mar?"]},
 "hi": {"title": "नीदरलैंड्स का एक चौथाई हिस्सा समुद्र तल से नीचे है", "desc": "नीदरलैंड्स का लगभग 26% हिस्सा समुद्र तल से नीचे है।",
        "lines": ["नीदरलैंड्स का लगभग एक चौथाई हिस्सा समुद्र तल से नीचे है।", "इसका सबसे निचला बिंदु, रॉटरडैम के पास, समुद्र से लगभग सात मीटर नीचे है।", "सदियों तक डच लोगों ने बाँध बनाए, और पवनचक्कियों और पंपों से झीलों और दलदलों को सुखाकर खेत बनाए।", "फिर उन्नीस सौ तिरपन में एक भयानक तूफ़ानी बाढ़ ने बचाव तोड़ दिए। अठारह सौ से ज़्यादा लोग मारे गए।", "इसलिए देश ने डेल्टा वर्क्स बनाए: विशाल बाँध और तूफ़ान अवरोधक जो समुद्र को बाहर रोक सकते हैं।", "क्या आप समुद्र तल से नीचे रहना चाहेंगे?"]},
 "id": {"title": "Seperempat Belanda Berada di Bawah Permukaan Laut", "desc": "Sekitar 26% wilayah Belanda berada di bawah permukaan laut.",
        "lines": ["Sekitar seperempat wilayah Belanda berada di bawah permukaan laut.", "Titik terendahnya, dekat Rotterdam, hampir tujuh meter di bawah laut.", "Selama berabad-abad, orang Belanda membangun tanggul, dan memakai kincir angin serta pompa untuk mengeringkan danau dan rawa menjadi lahan pertanian.", "Lalu, pada 1953, banjir badai besar menjebol pertahanan. Lebih dari seribu delapan ratus orang tewas.", "Maka negara itu membangun Delta Works: bendungan raksasa dan penghalang badai yang bisa menutup jalan laut.", "Maukah kamu tinggal di bawah permukaan laut?"]},
 "fr": {"title": "Un quart des Pays-Bas est sous le niveau de la mer", "desc": "Environ 26 % des Pays-Bas se trouvent sous le niveau de la mer."},
 "de": {"title": "Ein Viertel der Niederlande liegt unter dem Meeresspiegel", "desc": "Rund 26 % der Niederlande liegen unter dem Meeresspiegel."},
 "ar": {"title": "ربع هولندا تحت مستوى سطح البحر", "desc": "نحو 26% من مساحة هولندا تقع تحت مستوى سطح البحر."},
 "ja": {"title": "オランダの4分の1は海面より低い", "desc": "オランダの国土の約26%は海面より低い。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-042-netherlands-below-sea", title=META["title"], seed=242, music=[(0, "curious"), (3, "somber"), (4, "drive")], emphasis={"Netherlands", "below", "1953", "Delta"})

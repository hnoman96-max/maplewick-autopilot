"""GLACIERS NEXT TO THE EQUATOR. Atlas of Why (Short).

Facts: Mount Kilimanjaro, Tanzania, 5,895 m, Africa's highest mountain, lies about 3 degrees south of the equator; it
still has glaciers on its summit; its ice fields shrank by about 85% between 1912 and 2007 (Thompson et al., PNAS 2009)
and scientists expect them to disappear within decades; it is a dormant volcano and the world's highest free-standing
mountain (Britannica; NASA Earth Observatory).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
KILI = (37.355, -3.067)
S = [
    ("There's ice just three hundred and fifty kilometers from the equator.",
     {"cam": [(30, 0, 1.2), (37.4, -3.1, 8.0)], "move": 2.4, "hl": {"TZA": (G, 230), "KEN": (Y, 200)}, "dots": [(*KILI, W, 2.0)], "lines": [([(28, 0), (46, 0)], R, 4, 0.6, 1.4)]}),
    ("It's on top of Mount Kilimanjaro, the highest mountain in Africa, at almost five thousand nine hundred meters.",
     {"cam": (37.4, -3.1, 12.0), "hl": {"TZA": (G, 230), "KEN": (Y, 200)}, "dots": [(*KILI, W, 0.0)], "labels": [(37.355, -2.7, "Kilimanjaro", 0.6)], "text": [("big", "5,895 m", 2.4, W)]}),
    ("It's so high that even in the tropics, the air at the top is freezing.",
     {"cam": (37.4, -3.1, 14.0), "hl": {"TZA": (G, 230)}, "dots": [(*KILI, W, 0.0)], "snow": True, "text": [("pill", "FREEZING AT THE TOP", 1.0, B)]}),
    ("But the ice is disappearing. Between 1912 and 2007, about eighty-five percent of it melted away.",
     {"cam": (37.4, -3.1, 14.0), "hl": {"TZA": (G, 230)}, "dots": [(*KILI, R, 0.0)], "text": [("big", "\u221285%", 2.6, R), ("sub", "1912\u20132007", 2.9, None)]}),
    ("Scientists expect the last of Kilimanjaro's glaciers to vanish within decades.",
     {"cam": (37.4, -3.1, 12.0), "hl": {"TZA": (G, 230)}, "dots": [(*KILI, R, 0.0)], "text": [("pill", "GONE WITHIN DECADES", 1.0, R)]}),
    ("Would you climb it before the ice is gone?",
     {"cam": [(37.4, -3.1, 8.0), (30, 0, 1.2)], "move": 2.0, "hl": {"TZA": (G, 230)}, "dots": [(*KILI, W, 0.0)], "text": [("title", "ICE NEAR THE EQUATOR", 0.2, Y)]}),
]
META = {"title": "Glaciers Next to the Equator",
        "desc": "Mount Kilimanjaro, Africa's highest mountain at 5,895 m, sits only about 3 degrees south of the equator, yet still has glaciers on top. About 85% of its ice disappeared between 1912 and 2007, and scientists expect the rest to vanish within decades.",
        "sources": "Thompson et al., PNAS (2009); NASA Earth Observatory; Britannica ('Kilimanjaro').",
        "tags": ["kilimanjaro", "glaciers", "tanzania", "equator", "climate change", "africa", "geography"],
        "cover": {"line": 3, "off": 3.4, "text": ["ICE NEAR THE EQUATOR", "85% GONE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Glaciares junto al ecuador", "desc": "El Kilimanjaro aún tiene glaciares, pero ha perdido cerca del 85 % de su hielo.",
        "lines": ["Hay hielo a solo trescientos cincuenta kilómetros del ecuador.", "Está en la cima del Kilimanjaro, la montaña más alta de África, a casi cinco mil novecientos metros.", "Es tan alta que, incluso en el trópico, el aire de la cima está helado.", "Pero el hielo está desapareciendo. Entre 1912 y 2007, se derritió cerca del ochenta y cinco por ciento.", "Los científicos esperan que los últimos glaciares del Kilimanjaro desaparezcan en unas décadas.", "¿Lo escalarías antes de que se vaya el hielo?"]},
 "pt": {"title": "Geleiras ao lado da linha do Equador", "desc": "O Kilimanjaro ainda tem geleiras, mas perdeu cerca de 85% do gelo.",
        "lines": ["Existe gelo a apenas trezentos e cinquenta quilômetros da linha do Equador.", "Ele fica no topo do Kilimanjaro, a montanha mais alta da África, a quase cinco mil e novecentos metros.", "Ela é tão alta que, mesmo nos trópicos, o ar no topo é congelante.", "Mas o gelo está sumindo. Entre 1912 e 2007, cerca de oitenta e cinco por cento derreteu.", "Os cientistas esperam que as últimas geleiras do Kilimanjaro desapareçam em algumas décadas.", "Você escalaria antes de o gelo acabar?"]},
 "hi": {"title": "भूमध्य रेखा के पास ग्लेशियर", "desc": "किलिमंजारो पर अब भी ग्लेशियर हैं, पर इसकी लगभग 85% बर्फ़ पिघल चुकी है।",
        "lines": ["भूमध्य रेखा से सिर्फ़ तीन सौ पचास किलोमीटर दूर बर्फ़ है।", "यह किलिमंजारो की चोटी पर है, अफ़्रीका का सबसे ऊँचा पहाड़, लगभग पाँच हज़ार नौ सौ मीटर ऊँचा।", "यह इतना ऊँचा है कि उष्णकटिबंधीय इलाक़े में होने के बावजूद चोटी पर हवा जमा देने वाली ठंडी है।", "लेकिन बर्फ़ ग़ायब हो रही है। उन्नीस सौ बारह से दो हज़ार सात के बीच इसकी लगभग पचासी प्रतिशत बर्फ़ पिघल गई।", "वैज्ञानिकों का अनुमान है कि किलिमंजारो के आख़िरी ग्लेशियर कुछ दशकों में ख़त्म हो जाएँगे।", "क्या आप बर्फ़ ख़त्म होने से पहले इस पर चढ़ना चाहेंगे?"]},
 "id": {"title": "Gletser di Dekat Khatulistiwa", "desc": "Kilimanjaro masih punya gletser, tapi sekitar 85% esnya sudah hilang.",
        "lines": ["Ada es hanya tiga ratus lima puluh kilometer dari khatulistiwa.", "Es itu ada di puncak Gunung Kilimanjaro, gunung tertinggi di Afrika, hampir lima ribu sembilan ratus meter.", "Gunung ini begitu tinggi sehingga meski di daerah tropis, udara di puncaknya membekukan.", "Tapi esnya menghilang. Antara 1912 dan 2007, sekitar delapan puluh lima persennya mencair.", "Para ilmuwan memperkirakan gletser terakhir Kilimanjaro akan lenyap dalam beberapa dekade.", "Maukah kamu mendakinya sebelum esnya habis?"]},
 "fr": {"title": "Des glaciers à côté de l'équateur", "desc": "Le Kilimandjaro a encore des glaciers, mais a perdu environ 85 % de sa glace."},
 "de": {"title": "Gletscher direkt am Äquator", "desc": "Der Kilimandscharo hat noch Gletscher, aber rund 85 % seines Eises verloren."},
 "ar": {"title": "أنهار جليدية قرب خط الاستواء", "desc": "لا يزال على كليمنجارو جليد، لكنه فقد نحو 85% منه."},
 "ja": {"title": "赤道のすぐそばにある氷河", "desc": "キリマンジャロには今も氷河があるが、氷の約85%が失われた。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-062-kilimanjaro-ice", title=META["title"], seed=262, music=[(0, "wonder"), (3, "somber")], emphasis={"Kilimanjaro", "ice", "equator", "glaciers"})

"""A COUNTRY WITH TWO PRINCES, ONE OF THEM FRANCE'S PRESIDENT. Atlas of Why (Short).

Facts: Andorra (~468 km2), between France and Spain in the Pyrenees, is a co-principality; its heads of state are two
co-princes: the President of France and the Bishop of Urgell (in Catalonia, Spain); the arrangement goes back to the
paréages of 1278 and 1288 between the Count of Foix and the Bishop of Urgell; the Count's rights passed to the French
crown and then to France's president; Andorra's 1993 constitution kept the co-princes (Britannica; Wikipedia
'Co-princes of Andorra').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
AND = (1.52, 42.51)
S = [
    ("There's a country in Europe whose head of state is the president of another country.",
     {"cam": [(5, 45, 1.5), (1.5, 42.5, 40.0)], "move": 2.4, "hl": {"AND": (Y, 255), "FRA": (B, 220), "ESP": (R, 220)}, "dots": [(*AND, Y, 2.0)]}),
    ("It's Andorra, a tiny mountain country in the Pyrenees, squeezed between France and Spain.",
     {"cam": (1.5, 42.5, 70.0), "hl": {"AND": (Y, 255), "FRA": (B, 220), "ESP": (R, 220)}, "labels": [(1.52, 42.75, "Andorra", 0.6)]}),
    ("It has two heads of state, called co-princes. One is the President of France. The other is a Spanish bishop, the Bishop of Urgell.",
     {"cam": (1.5, 42.5, 30.0), "hl": {"AND": (Y, 255), "FRA": (B, 220), "ESP": (R, 220)}, "text": [("pill", "PRESIDENT OF FRANCE", 2.4, B), ("pill", "BISHOP OF URGELL", 5.2, R)]}),
    ("The deal dates back to 1278, between a French count and the bishop. Over the centuries, the count's role passed to France's kings, and then to its presidents.",
     {"cam": (1.5, 42.5, 30.0), "hl": {"AND": (Y, 255), "FRA": (B, 220), "ESP": (R, 220)}, "text": [("big", "1278", 0.6, None)]}),
    ("Today, Andorra runs itself with its own parliament. The two princes have mostly ceremonial roles.",
     {"cam": (1.5, 42.5, 40.0), "hl": {"AND": (Y, 255)}, "text": [("pill", "MOSTLY CEREMONIAL", 1.6, Y)]}),
    ("Would you want two princes?",
     {"cam": [(1.5, 42.5, 20.0), (5, 45, 1.5)], "move": 2.0, "hl": {"AND": (Y, 255), "FRA": (B, 220), "ESP": (R, 220)}, "text": [("title", "TWO PRINCES", 0.2, Y)]}),
]
META = {"title": "This Country's Prince Is France's President",
        "desc": "Andorra, between France and Spain, has two heads of state: the President of France and the Bishop of Urgell. The arrangement dates back to 1278. Today Andorra governs itself through its own parliament, and the co-princes' roles are mostly ceremonial.",
        "sources": "Britannica ('Andorra'); Wikipedia ('Co-princes of Andorra', 'Constitution of Andorra').",
        "tags": ["andorra", "co-princes", "france", "spain", "pyrenees", "microstates", "geography"],
        "cover": {"line": 2, "off": 3.0, "text": ["ITS PRINCE IS", "FRANCE'S PRESIDENT"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El príncipe de este país es el presidente de Francia", "desc": "Andorra tiene dos copríncipes: el presidente de Francia y el obispo de Urgel.",
        "lines": ["Hay un país en Europa cuyo jefe de Estado es el presidente de otro país.", "Es Andorra, un pequeño país de montaña en los Pirineos, entre Francia y España.", "Tiene dos jefes de Estado, llamados copríncipes. Uno es el presidente de Francia. El otro es un obispo español, el obispo de Urgel.", "El acuerdo viene de 1278, entre un conde francés y el obispo. Con los siglos, el papel del conde pasó a los reyes de Francia, y luego a sus presidentes.", "Hoy, Andorra se gobierna con su propio parlamento. Los dos príncipes tienen un papel sobre todo ceremonial.", "¿Te gustaría tener dos príncipes?"]},
 "pt": {"title": "O príncipe deste país é o presidente da França", "desc": "Andorra tem dois copríncipes: o presidente da França e o bispo de Urgell.",
        "lines": ["Existe um país na Europa cujo chefe de Estado é o presidente de outro país.", "É Andorra, um pequeno país nas montanhas dos Pireneus, espremido entre a França e a Espanha.", "Ele tem dois chefes de Estado, chamados copríncipes. Um é o presidente da França. O outro é um bispo espanhol, o bispo de Urgell.", "O acordo vem de 1278, entre um conde francês e o bispo. Com os séculos, o papel do conde passou aos reis da França, e depois aos seus presidentes.", "Hoje, Andorra se governa com seu próprio parlamento. Os dois príncipes têm um papel quase só cerimonial.", "Você gostaria de ter dois príncipes?"]},
 "hi": {"title": "इस देश का राजकुमार फ़्रांस का राष्ट्रपति है", "desc": "अंडोरा के दो सह-राजकुमार हैं: फ़्रांस के राष्ट्रपति और उर्जेल के बिशप।",
        "lines": ["यूरोप में एक देश ऐसा है जिसका राष्ट्राध्यक्ष किसी दूसरे देश का राष्ट्रपति है।", "यह है अंडोरा, पिरेनीज़ पहाड़ों में फ़्रांस और स्पेन के बीच दबा एक छोटा-सा देश।", "इसके दो राष्ट्राध्यक्ष हैं, जिन्हें सह-राजकुमार कहते हैं। एक फ़्रांस के राष्ट्रपति हैं। दूसरे एक स्पेनिश बिशप, उर्जेल के बिशप।", "यह समझौता बारह सौ अठहत्तर का है, एक फ़्रांसीसी काउंट और बिशप के बीच। सदियों में काउंट की भूमिका फ़्रांस के राजाओं को, और फिर उसके राष्ट्रपतियों को मिल गई।", "आज अंडोरा अपनी संसद से ख़ुद चलता है। दोनों राजकुमारों की भूमिका ज़्यादातर औपचारिक है।", "क्या आप दो राजकुमार चाहेंगे?"]},
 "id": {"title": "Pangeran Negara Ini adalah Presiden Prancis", "desc": "Andorra punya dua pangeran bersama: Presiden Prancis dan Uskup Urgell.",
        "lines": ["Ada sebuah negara di Eropa yang kepala negaranya adalah presiden negara lain.", "Itulah Andorra, negara pegunungan kecil di Pirenia, terjepit antara Prancis dan Spanyol.", "Negara ini punya dua kepala negara, disebut pangeran bersama. Satu adalah Presiden Prancis. Satunya lagi seorang uskup Spanyol, Uskup Urgell.", "Kesepakatannya berasal dari tahun 1278, antara seorang bangsawan Prancis dan sang uskup. Selama berabad-abad, peran sang bangsawan berpindah ke raja-raja Prancis, lalu ke presidennya.", "Kini, Andorra diatur oleh parlemennya sendiri. Kedua pangeran itu sebagian besar hanya berperan seremonial.", "Maukah kamu punya dua pangeran?"]},
 "fr": {"title": "Le prince de ce pays est le président français", "desc": "Andorre a deux coprinces : le président de la République française et l'évêque d'Urgell."},
 "de": {"title": "Der Fürst dieses Landes ist Frankreichs Präsident", "desc": "Andorra hat zwei Kofürsten: den französischen Präsidenten und den Bischof von Urgell."},
 "ar": {"title": "أمير هذه الدولة هو رئيس فرنسا", "desc": "لأندورا أميران مشاركان: رئيس فرنسا وأسقف أورخيل."},
 "ja": {"title": "この国の君主はフランス大統領", "desc": "アンドラの元首はフランス大統領とウルジェイ司教の2人の共同大公。"}}
setup(globals(), slug="atlas-059-andorra-princes", title=META["title"], seed=259, music=[(0, "curious"), (3, "wonder")], emphasis={"Andorra", "France", "princes", "bishop"})

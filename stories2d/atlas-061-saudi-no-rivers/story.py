"""THE BIGGEST COUNTRY WITH NO RIVERS. Atlas of Why (Short).

Facts: Saudi Arabia (~2.15M km2) has no permanent rivers or lakes; it is among the largest countries without a
permanent river; water comes from wadis that flow only after rain, ancient underground aquifers, and desalination;
Saudi Arabia is one of the world's largest producers of desalinated water (Britannica 'Saudi Arabia'; Saudi Water
Authority; Wikipedia 'Water supply in Saudi Arabia').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("This country is bigger than Mexico, but it doesn't have a single permanent river.",
     {"cam": [(30, 25, 1.2), (45, 24, 3.0)], "move": 2.4, "hl": {"SAU": (Y, 255)}}),
    ("Saudi Arabia covers more than two million square kilometers, and almost all of it is desert.",
     {"cam": (45, 24, 3.0), "hl": {"SAU": (Y, 255)}, "text": [("big", "2.15M km\u00b2", 0.8, Y), ("sub", "no permanent rivers", 1.1, None)]}),
    ("There are riverbeds, called wadis. But they only fill with water after rare rains, then dry up again.",
     {"cam": (44, 22, 4.0), "hl": {"SAU": (Y, 255)}, "lines": [([(40.5, 21.5), (42.0, 22.5), (43.5, 23.0)], B, 5, 0.8, 1.4)], "text": [("pill", "WADIS: USUALLY DRY", 1.6, B)]}),
    ("So where does the water come from? Ancient water pumped from deep underground, and seawater with the salt taken out.",
     {"cam": (45, 24, 3.0), "hl": {"SAU": (Y, 255)}, "text": [("pill", "UNDERGROUND WATER", 1.6, B), ("pill", "DESALINATION", 4.6, G)]}),
    ("Saudi Arabia is one of the biggest producers of desalinated water in the world.",
     {"cam": (45, 24, 3.4), "hl": {"SAU": (Y, 255)}, "dots": [(39.2, 21.5, B, 0.6), (50.1, 26.4, B, 1.0)], "text": [("pill", "SEA \u2192 TAP WATER", 1.0, G)]}),
    ("Could you live in a country without rivers?",
     {"cam": [(45, 24, 3.0), (30, 25, 1.2)], "move": 2.0, "hl": {"SAU": (Y, 255)}, "text": [("title", "NO RIVERS", 0.2, Y)]}),
]
META = {"title": "This Huge Country Has No Rivers",
        "desc": "Saudi Arabia covers about 2.15 million square kilometers but has no permanent rivers or lakes. Wadis fill only after rare rains, so water comes from ancient underground aquifers and from desalinating seawater; Saudi Arabia is one of the world's largest producers of desalinated water.",
        "sources": "Britannica ('Saudi Arabia'); Wikipedia ('Water supply in Saudi Arabia').",
        "tags": ["saudi arabia", "no rivers", "desert", "desalination", "water", "geography"],
        "cover": {"line": 0, "off": 2.4, "text": ["BIGGER THAN MEXICO.", "NO RIVERS."], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Este enorme país no tiene ríos", "desc": "Arabia Saudita no tiene ríos permanentes.",
        "lines": ["Este país es más grande que México, pero no tiene ni un solo río permanente.", "Arabia Saudita ocupa más de dos millones de kilómetros cuadrados, y casi todo es desierto.", "Hay cauces de río, llamados uadis. Pero solo se llenan de agua tras lluvias poco frecuentes, y luego se secan otra vez.", "Entonces, ¿de dónde sale el agua? De agua antigua bombeada desde muy hondo, y de agua de mar a la que se le quita la sal.", "Arabia Saudita es uno de los mayores productores de agua desalinizada del mundo.", "¿Podrías vivir en un país sin ríos?"]},
 "pt": {"title": "Este país enorme não tem rios", "desc": "A Arábia Saudita não tem rios permanentes.",
        "lines": ["Este país é maior que o México, mas não tem nenhum rio permanente.", "A Arábia Saudita ocupa mais de dois milhões de quilômetros quadrados, e quase tudo é deserto.", "Existem leitos de rio, chamados uádis. Mas eles só enchem depois de chuvas raras, e depois secam de novo.", "Então de onde vem a água? De água antiga bombeada das profundezas, e de água do mar sem o sal.", "A Arábia Saudita é um dos maiores produtores de água dessalinizada do mundo.", "Você conseguiria viver num país sem rios?"]},
 "hi": {"title": "इस विशाल देश में एक भी नदी नहीं है", "desc": "सऊदी अरब में कोई स्थायी नदी नहीं है।",
        "lines": ["यह देश मेक्सिको से बड़ा है, लेकिन इसमें एक भी स्थायी नदी नहीं है।", "सऊदी अरब बीस लाख वर्ग किलोमीटर से ज़्यादा में फैला है, और इसका लगभग सारा हिस्सा रेगिस्तान है।", "यहाँ नदी के सूखे रास्ते हैं, जिन्हें वादी कहते हैं। लेकिन ये सिर्फ़ कभी-कभार की बारिश के बाद भरते हैं, और फिर सूख जाते हैं।", "तो पानी आता कहाँ से है? ज़मीन के बहुत नीचे से निकाला गया पुराना पानी, और समुद्र का पानी जिससे नमक निकाल दिया जाता है।", "सऊदी अरब दुनिया में समुद्री पानी को मीठा बनाने वाले सबसे बड़े देशों में से एक है।", "क्या आप बिना नदियों वाले देश में रह पाएँगे?"]},
 "id": {"title": "Negara Besar Ini Tidak Punya Sungai", "desc": "Arab Saudi tidak punya sungai permanen.",
        "lines": ["Negara ini lebih besar dari Meksiko, tapi tidak punya satu pun sungai permanen.", "Arab Saudi luasnya lebih dari dua juta kilometer persegi, dan hampir semuanya gurun.", "Ada alur sungai yang disebut wadi. Tapi hanya terisi air setelah hujan yang jarang, lalu kering lagi.", "Jadi dari mana airnya? Dari air purba yang dipompa dari dalam tanah, dan air laut yang dibuang garamnya.", "Arab Saudi adalah salah satu produsen air hasil desalinasi terbesar di dunia.", "Sanggupkah kamu tinggal di negara tanpa sungai?"]},
 "fr": {"title": "Ce pays immense n'a aucun fleuve", "desc": "L'Arabie saoudite n'a aucun cours d'eau permanent."},
 "de": {"title": "Dieses riesige Land hat keinen einzigen Fluss", "desc": "Saudi-Arabien hat keine ständig fließenden Flüsse."},
 "ar": {"title": "هذه الدولة الكبيرة بلا أنهار", "desc": "لا توجد في السعودية أنهار دائمة."},
 "ja": {"title": "この大きな国には川が一本もない", "desc": "サウジアラビアには常に流れる川がない。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-061-saudi-no-rivers", title=META["title"], seed=261, music=[(0, "curious"), (3, "drive")], emphasis={"Saudi", "rivers", "desert", "water"})

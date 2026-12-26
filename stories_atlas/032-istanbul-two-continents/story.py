"""THE CITY IN TWO CONTINENTS. Atlas of Why (Short).

Facts: Istanbul straddles the Bosphorus strait, the boundary between Europe and Asia; the historic centre is on the
European side, with a large part of the population on the Asian side. The Bosphorus is ~31 km long and under 1 km wide
at its narrowest (~700 m) (Britannica 'Bosporus'; Wikipedia 'Istanbul'). Istanbul is Turkey's largest city (~15.7M,
TurkStat 2023). It was Constantinople, capital of the Byzantine and later Ottoman empires.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
TR = {"TUR": (O, 255)}
IST = (28.98, 41.01)
BOS = [([(29.12, 41.23), (29.06, 41.12), (29.04, 41.07), (29.0, 41.02), (28.99, 40.99)], B, 8, 0.6, 1.4)]
S = [
    ("This is one of the only big cities in the world that sits on two continents.",
     {"cam": [(30, 40, 1.4), (29.0, 41.05, 40.0)], "move": 2.4, "hl": TR, "dots": [(*IST, O, 2.0)], "labels": [(28.98, 41.25, "Istanbul", 2.2)]}),
    ("It's Istanbul, Turkey's largest city. Right through the middle runs a narrow strait called the Bosphorus.",
     {"cam": (29.0, 41.05, 60.0), "hl": TR, "lines": BOS, "labels": [(29.12, 41.1, "Bosphorus", 1.6)]}),
    ("On one side, Europe. On the other, Asia.",
     {"cam": (29.0, 41.05, 60.0), "hl": TR, "lines": [(BOS[0][0], B, 8, 0.0, 0.01)], "labels": [(28.72, 41.22, "EUROPE", 0.3), (29.32, 40.94, "ASIA", 1.0)]}),
    ("At its narrowest, the water between the two continents is less than a kilometer wide. Millions of people cross it every day.",
     {"cam": (29.05, 41.08, 90.0), "hl": TR, "lines": [(BOS[0][0], B, 8, 0.0, 0.01)], "text": [("big", "< 1 km", 0.8, Y), ("sub", "Europe to Asia", 1.1, None)]}),
    ("That position made it the capital of two great empires, the Byzantine and the Ottoman.",
     {"cam": [(29.0, 41.05, 20.0), (30, 40, 3.0)], "move": 2.4, "hl": TR, "dots": [(*IST, O, 0.0)], "text": [("pill", "BYZANTINE + OTTOMAN", 1.2, Y)]}),
    ("Would you live on the European side, or the Asian side?",
     {"cam": [(30, 40, 3.0), (30, 40, 1.4)], "move": 2.0, "hl": TR, "dots": [(*IST, O, 0.0)], "text": [("title", "EUROPE OR ASIA?", 0.2, Y)]}),
]
META = {"title": "The Giant City on Two Continents",
        "desc": "Istanbul, Turkey's largest city, straddles the Bosphorus: Europe on one side, Asia on the other, less than a kilometer apart at the narrowest point. That spot made it the capital of the Byzantine and Ottoman empires.",
        "sources": "Britannica ('Bosporus'); Wikipedia ('Istanbul'); TurkStat (population).",
        "tags": ["istanbul", "bosphorus", "two continents", "europe", "asia", "turkey"],
        "cover": {"line": 2, "off": 1.6, "text": ["ONE CITY", "TWO CONTINENTS"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La gran ciudad que está en dos continentes", "desc": "Estambul está a ambos lados del Bósforo: Europa en una orilla, Asia en la otra.",
        "lines": ["Esta es una de las pocas grandes ciudades del mundo que está en dos continentes.", "Es Estambul, la ciudad más grande de Turquía. Por el medio pasa un estrecho llamado Bósforo.", "A un lado, Europa. Al otro, Asia.", "En su punto más estrecho, el agua entre los dos continentes mide menos de un kilómetro. Millones de personas lo cruzan cada día.", "Esa posición la convirtió en capital de dos grandes imperios, el bizantino y el otomano.", "¿Vivirías en el lado europeo o en el asiático?"]},
 "pt": {"title": "A cidade gigante em dois continentes", "desc": "Istambul fica dos dois lados do Bósforo: Europa numa margem, Ásia na outra.",
        "lines": ["Esta é uma das poucas grandes cidades do mundo que ficam em dois continentes.", "É Istambul, a maior cidade da Turquia. Bem no meio passa um estreito chamado Bósforo.", "De um lado, a Europa. Do outro, a Ásia.", "No ponto mais estreito, a água entre os dois continentes tem menos de um quilômetro. Milhões de pessoas atravessam todos os dias.", "Essa posição fez dela a capital de dois grandes impérios, o Bizantino e o Otomano.", "Você moraria no lado europeu ou no asiático?"]},
 "hi": {"title": "दो महाद्वीपों पर बसा विशाल शहर", "desc": "इस्तांबुल बोस्पोरस के दोनों ओर बसा है: एक तरफ़ यूरोप, दूसरी तरफ़ एशिया।",
        "lines": ["यह दुनिया के उन गिने-चुने बड़े शहरों में से है जो दो महाद्वीपों पर बसे हैं।", "यह है इस्तांबुल, तुर्की का सबसे बड़ा शहर। इसके बीचों-बीच बोस्पोरस नाम का एक संकरा जलडमरूमध्य बहता है।", "एक तरफ़ यूरोप। दूसरी तरफ़ एशिया।", "सबसे संकरी जगह पर दोनों महाद्वीपों के बीच का पानी एक किलोमीटर से भी कम चौड़ा है। हर दिन लाखों लोग इसे पार करते हैं।", "इसी जगह ने इसे दो बड़े साम्राज्यों, बीज़ान्टिन और ऑटोमन, की राजधानी बनाया।", "आप यूरोप वाली तरफ़ रहेंगे या एशिया वाली?"]},
 "id": {"title": "Kota Raksasa di Dua Benua", "desc": "Istanbul membentang di kedua sisi Bosporus: Eropa di satu sisi, Asia di sisi lain.",
        "lines": ["Ini salah satu dari sedikit kota besar di dunia yang berada di dua benua.", "Inilah Istanbul, kota terbesar di Turki. Tepat di tengahnya mengalir selat sempit bernama Bosporus.", "Di satu sisi, Eropa. Di sisi lain, Asia.", "Di titik tersempit, air di antara dua benua itu kurang dari satu kilometer lebarnya. Jutaan orang menyeberanginya setiap hari.", "Posisi itu menjadikannya ibu kota dua kekaisaran besar, Bizantium dan Utsmaniyah.", "Kamu mau tinggal di sisi Eropa, atau sisi Asia?"]},
 "fr": {"title": "La ville géante sur deux continents", "desc": "Istanbul s'étend des deux côtés du Bosphore : l'Europe sur une rive, l'Asie sur l'autre."},
 "de": {"title": "Die Riesenstadt auf zwei Kontinenten", "desc": "Istanbul liegt an beiden Ufern des Bosporus: Europa auf der einen, Asien auf der anderen Seite."},
 "ar": {"title": "المدينة العملاقة على قارتين", "desc": "تمتد إسطنبول على ضفتي البوسفور: أوروبا على ضفة وآسيا على الأخرى."},
 "ja": {"title": "2つの大陸にまたがる巨大都市", "desc": "イスタンブールはボスポラス海峡の両岸にあり、片側はヨーロッパ、もう片側はアジアだ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-032-istanbul-two-continents", title=META["title"], seed=232, music=[(0, "curious"), (3, "wonder")], emphasis={"Istanbul", "Europe", "Asia", "Bosphorus"})

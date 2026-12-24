"""EUROPE AND AFRICA ARE 14 KM APART. Atlas of Why (Short).

Facts: the Strait of Gibraltar is about 14.3 km wide at its narrowest, between Point Marroqui (Spain) and Point Cires
(Morocco) (Britannica); it is the only natural link between the Mediterranean and the Atlantic; on clear days Africa
is visible from southern Spain; the Rock of Gibraltar is a British Overseas Territory; ferries cross between Tarifa
or Algeciras and Tangier in about an hour.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("Europe and Africa are only fourteen kilometers apart.",
     {"cam": [(0, 40, 1.5), (-5.6, 36.0, 20.0)], "move": 2.4, "hl": {"ESP": (Y, 230), "MAR": (G, 230)}}),
    ("This is the Strait of Gibraltar. On a clear day, you can stand in Spain and see the mountains of Morocco.",
     {"cam": (-5.5, 36.0, 26.0), "hl": {"ESP": (Y, 230), "MAR": (G, 230)}, "labels": [(-5.4, 36.25, "Spain", 0.6), (-5.6, 35.7, "Morocco", 1.4)], "lines": [([(-5.57, 36.02), (-5.55, 35.91)], R, 6, 2.4, 1.0)], "text": [("big", "~14 km", 3.0, R)]}),
    ("It's the only natural gateway between the Mediterranean Sea and the Atlantic Ocean.",
     {"cam": (-2, 37, 5.0), "hl": {"ESP": (Y, 230), "MAR": (G, 230)}, "lines": [([(-12, 36), (-5.6, 35.95), (4, 37.5)], B, 7, 0.6, 2.4)], "text": [("pill", "THE ONLY GATEWAY", 1.6, B)]}),
    ("Ferries cross from Spain to Morocco in about an hour. And at its tip sits the Rock of Gibraltar, which belongs to Britain.",
     {"cam": (-5.4, 36.0, 30.0), "hl": {"ESP": (Y, 230), "MAR": (G, 230)}, "dots": [(-5.35, 36.14, R, 3.6)], "labels": [(-5.2, 36.2, "Gibraltar", 3.8)], "text": [("pill", "~1 HOUR BY FERRY", 1.0, O)]}),
    ("Millions of years ago, this gap closed completely, and the Mediterranean almost dried out.",
     {"cam": (5, 37, 2.4), "hl": {"ESP": (Y, 230), "MAR": (G, 230)}, "text": [("pill", "THE SEA ONCE DRIED UP", 1.0, R)]}),
    ("Would you swim from Europe to Africa?",
     {"cam": [(-5.5, 36.0, 20.0), (0, 40, 1.5)], "move": 2.0, "hl": {"ESP": (Y, 230), "MAR": (G, 230)}, "text": [("title", "14 KM TO AFRICA", 0.2, Y)]}),
]
META = {"title": "Europe and Africa Are Only 14 km Apart",
        "desc": "At its narrowest, the Strait of Gibraltar is about 14 km wide, and on clear days you can see Morocco from Spain. It is the only natural gateway between the Mediterranean and the Atlantic. About 6 million years ago it closed and the Mediterranean nearly dried up.",
        "sources": "Britannica ('Strait of Gibraltar', 'Messinian salinity crisis'); Wikipedia ('Strait of Gibraltar').",
        "tags": ["strait of gibraltar", "spain", "morocco", "europe", "africa", "mediterranean", "geography"],
        "cover": {"line": 1, "off": 3.4, "text": ["EUROPE TO AFRICA:", "14 KM"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Europa y África están a solo 14 km", "desc": "El estrecho de Gibraltar mide unos 14 km en su punto más estrecho.",
        "lines": ["Europa y África están a solo catorce kilómetros de distancia.", "Este es el estrecho de Gibraltar. En un día despejado, puedes estar en España y ver las montañas de Marruecos.", "Es la única puerta natural entre el mar Mediterráneo y el océano Atlántico.", "Los ferris cruzan de España a Marruecos en cerca de una hora. Y en la punta está el Peñón de Gibraltar, que pertenece al Reino Unido.", "Hace millones de años, este paso se cerró por completo, y el Mediterráneo casi se secó.", "¿Nadarías de Europa a África?"]},
 "pt": {"title": "Europa e África estão a só 14 km", "desc": "O Estreito de Gibraltar tem cerca de 14 km no ponto mais estreito.",
        "lines": ["A Europa e a África estão a apenas catorze quilômetros de distância.", "Este é o Estreito de Gibraltar. Num dia claro, dá para ficar na Espanha e ver as montanhas do Marrocos.", "É a única passagem natural entre o Mar Mediterrâneo e o Oceano Atlântico.", "Balsas cruzam da Espanha ao Marrocos em cerca de uma hora. E na ponta fica o Rochedo de Gibraltar, que pertence ao Reino Unido.", "Há milhões de anos, essa passagem se fechou por completo, e o Mediterrâneo quase secou.", "Você nadaria da Europa até a África?"]},
 "hi": {"title": "यूरोप और अफ़्रीका सिर्फ़ 14 किमी दूर हैं", "desc": "जिब्राल्टर जलडमरूमध्य सबसे संकरी जगह पर लगभग 14 किमी चौड़ा है।",
        "lines": ["यूरोप और अफ़्रीका सिर्फ़ चौदह किलोमीटर दूर हैं।", "यह है जिब्राल्टर जलडमरूमध्य। साफ़ दिन में आप स्पेन में खड़े होकर मोरक्को के पहाड़ देख सकते हैं।", "यह भूमध्य सागर और अटलांटिक महासागर के बीच का इकलौता प्राकृतिक रास्ता है।", "फ़ेरी लगभग एक घंटे में स्पेन से मोरक्को पहुँचा देती है। और इसके सिरे पर जिब्राल्टर की चट्टान है, जो ब्रिटेन की है।", "लाखों साल पहले यह रास्ता पूरी तरह बंद हो गया था, और भूमध्य सागर लगभग सूख गया था।", "क्या आप तैरकर यूरोप से अफ़्रीका जाना चाहेंगे?"]},
 "id": {"title": "Eropa dan Afrika Hanya Berjarak 14 km", "desc": "Selat Gibraltar lebarnya sekitar 14 km di titik tersempitnya.",
        "lines": ["Eropa dan Afrika hanya berjarak empat belas kilometer.", "Inilah Selat Gibraltar. Saat cuaca cerah, kamu bisa berdiri di Spanyol dan melihat pegunungan Maroko.", "Ini satu-satunya gerbang alami antara Laut Tengah dan Samudra Atlantik.", "Kapal feri menyeberang dari Spanyol ke Maroko sekitar satu jam. Dan di ujungnya ada Batu Gibraltar, milik Inggris.", "Jutaan tahun lalu, celah ini tertutup sepenuhnya, dan Laut Tengah hampir kering.", "Beranikah kamu berenang dari Eropa ke Afrika?"]},
 "fr": {"title": "L'Europe et l'Afrique ne sont qu'à 14 km", "desc": "Le détroit de Gibraltar mesure environ 14 km à son point le plus étroit."},
 "de": {"title": "Europa und Afrika trennen nur 14 km", "desc": "Die Straße von Gibraltar ist an der engsten Stelle etwa 14 km breit."},
 "ar": {"title": "أوروبا وأفريقيا تفصلهما 14 كم فقط", "desc": "يبلغ عرض مضيق جبل طارق نحو 14 كم في أضيق نقطة."},
 "ja": {"title": "ヨーロッパとアフリカの距離はわずか14キロ", "desc": "ジブラルタル海峡は最も狭い所で幅約14キロ。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-057-gibraltar-strait", title=META["title"], seed=257, music=[(0, "curious"), (3, "wonder")], emphasis={"Europe", "Africa", "fourteen", "Gibraltar"})

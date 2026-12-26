"""THE SMALLEST COUNTRY ON EARTH. Atlas of Why (Short).

Facts: Vatican City, ~0.44 km2 (44 ha), is the smallest country in the world, entirely surrounded by Rome, Italy;
population roughly 800 (Holy See press office/Wikipedia, ~880 in recent counts). Independent since the Lateran
Treaty of 1929. Its walls are ~3.2 km around. Sources: Wikipedia 'Vatican City'; CIA World Factbook archives.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
VAT = (12.4534, 41.9029)
S = [
    ("This is the smallest country in the world. You can walk all the way around it in under an hour.",
     {"cam": [(15, 45, 1.6), (12.45, 41.9, 60.0)], "move": 2.6, "hl": {"ITA": ("#e9dcc0", 255), "VAT": (Y, 255)}, "dots": [(*VAT, O, 2.2)], "labels": [(12.4534, 42.0, "Vatican City", 2.4)]}),
    ("It's Vatican City. It covers less than half a square kilometer, about the size of a large park.",
     {"cam": (12.45, 41.9, 120.0), "hl": {"ITA": ("#e9dcc0", 255), "VAT": (Y, 255)}, "dots": [(*VAT, O, 0.0)], "labels": [(12.4534, 42.0, "Vatican City", 0.4)],
      "text": [("big", "0.44 km\u00b2", 1.4, Y)]}),
    ("And it's completely surrounded by a single city: Rome, the capital of Italy.",
     {"cam": (12.5, 41.9, 40.0), "hl": {"ITA": (B, 200)}, "dots": [(*VAT, O, 0.0), (12.4964, 41.9028, B, 0.6)], "labels": [(12.55, 41.75, "Rome", 0.8)]}),
    ("Only about eight hundred people live there. But it has its own government, stamps, and even a tiny train station.",
     {"cam": (12.45, 41.9, 120.0), "hl": {"ITA": ("#e9dcc0", 255), "VAT": (Y, 255)}, "dots": [(*VAT, O, 0.0)], "text": [("big", "~800", 0.6, Y), ("sub", "residents", 0.9, None)]}),
    ("It became an independent country in 1929, through a treaty with Italy.",
     {"cam": (12.45, 41.9, 60.0), "hl": {"ITA": ("#e9dcc0", 255), "VAT": (Y, 255)}, "dots": [(*VAT, O, 0.0)], "text": [("big", "1929", 0.6, None)]}),
    ("Have you ever been to the smallest country on Earth?",
     {"cam": [(12.45, 41.9, 30.0), (15, 45, 1.6)], "move": 2.0, "hl": {"VAT": (Y, 255)}, "dots": [(*VAT, O, 0.0)], "text": [("title", "SMALLEST COUNTRY", 0.2, Y)]}),
]
META = {"title": "The Smallest Country on Earth",
        "desc": "Vatican City covers less than half a square kilometer and is completely surrounded by Rome. About 800 people live there, yet it has its own government, stamps and a tiny railway station. It became independent in 1929.",
        "sources": "Wikipedia ('Vatican City'); CIA World Factbook archives (Holy See); Lateran Treaty (1929).",
        "tags": ["vatican city", "smallest country", "rome", "italy", "microstates"],
        "cover": {"line": 2, "off": 2.0, "text": ["A COUNTRY", "INSIDE A CITY"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El país más pequeño del mundo", "desc": "La Ciudad del Vaticano ocupa menos de medio kilómetro cuadrado y está rodeada por Roma.",
        "lines": ["Este es el país más pequeño del mundo. Puedes rodearlo caminando en menos de una hora.", "Es la Ciudad del Vaticano. Ocupa menos de medio kilómetro cuadrado, más o menos lo que un gran parque.", "Y está completamente rodeado por una sola ciudad: Roma, la capital de Italia.", "Solo viven allí unas ochocientas personas. Pero tiene su propio gobierno, sellos e incluso una pequeña estación de tren.", "Se convirtió en país independiente en 1929, gracias a un tratado con Italia.", "¿Has estado alguna vez en el país más pequeño de la Tierra?"]},
 "pt": {"title": "O menor país do mundo", "desc": "A Cidade do Vaticano tem menos de meio quilômetro quadrado e é cercada por Roma.",
        "lines": ["Este é o menor país do mundo. Dá para dar a volta nele a pé em menos de uma hora.", "É a Cidade do Vaticano. Ela tem menos de meio quilômetro quadrado, mais ou menos o tamanho de um grande parque.", "E fica totalmente cercada por uma única cidade: Roma, a capital da Itália.", "Só cerca de oitocentas pessoas moram lá. Mas ele tem governo próprio, selos e até uma pequena estação de trem.", "Tornou-se um país independente em 1929, por um tratado com a Itália.", "Você já foi ao menor país da Terra?"]},
 "hi": {"title": "दुनिया का सबसे छोटा देश", "desc": "वेटिकन सिटी आधे वर्ग किलोमीटर से भी छोटा है और पूरी तरह रोम शहर से घिरा है।",
        "lines": ["यह दुनिया का सबसे छोटा देश है। आप इसके चारों ओर एक घंटे से भी कम में पैदल घूम सकते हैं।", "यह है वेटिकन सिटी। यह आधे वर्ग किलोमीटर से भी छोटा है, लगभग एक बड़े पार्क जितना।", "और यह पूरी तरह एक ही शहर से घिरा है: इटली की राजधानी रोम।", "यहाँ सिर्फ़ लगभग आठ सौ लोग रहते हैं। लेकिन इसकी अपनी सरकार, डाक टिकट और एक छोटा-सा रेलवे स्टेशन भी है।", "यह 1929 में इटली के साथ एक संधि से स्वतंत्र देश बना।", "क्या आप कभी धरती के सबसे छोटे देश में गए हैं?"]},
 "id": {"title": "Negara Terkecil di Bumi", "desc": "Kota Vatikan luasnya kurang dari setengah kilometer persegi dan sepenuhnya dikelilingi kota Roma.",
        "lines": ["Ini negara terkecil di dunia. Kamu bisa berjalan mengelilinginya dalam waktu kurang dari satu jam.", "Inilah Kota Vatikan. Luasnya kurang dari setengah kilometer persegi, kira-kira seluas taman besar.", "Dan negara ini sepenuhnya dikelilingi satu kota: Roma, ibu kota Italia.", "Hanya sekitar delapan ratus orang tinggal di sana. Tapi ia punya pemerintahan sendiri, perangko, bahkan stasiun kereta kecil.", "Negara ini merdeka pada tahun 1929, lewat perjanjian dengan Italia.", "Pernahkah kamu ke negara terkecil di Bumi?"]},
 "fr": {"title": "Le plus petit pays du monde", "desc": "La Cité du Vatican fait moins d'un demi-kilomètre carré et est entièrement entourée par Rome."},
 "de": {"title": "Das kleinste Land der Welt", "desc": "Die Vatikanstadt ist kleiner als ein halber Quadratkilometer und vollständig von Rom umgeben."},
 "ar": {"title": "أصغر دولة في العالم", "desc": "مساحة مدينة الفاتيكان أقل من نصف كيلومتر مربع، وتحيط بها روما بالكامل."},
 "ja": {"title": "世界で一番小さな国", "desc": "バチカン市国の面積は0.5平方キロメートル未満で、ローマ市に完全に囲まれている。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-029-vatican-smallest", title=META["title"], seed=229, music=[(0, "curious"), (3, "wonder")], emphasis={"smallest", "Vatican", "Rome", "1929"})

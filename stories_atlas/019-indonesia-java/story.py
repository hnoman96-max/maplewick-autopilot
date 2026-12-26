"""17,000 ISLANDS, BUT MOST PEOPLE LIVE ON ONE. Atlas of Why (Short).

Facts: Indonesia counts ~17,000 islands (BPS 2024: 17,001; older counts 13,466-17,508 by method); spans ~5,120 km
east-west (wider than the contiguous US, ~4,500 km); fewer than a thousand islands permanently inhabited (922 per
BIG/CIA Factbook). Java: ~151.6M people in the 2020 census of 270.2M (>half); area ~128,300 km2 incl. Madura, about
England's 130,279 km2; the world's most populous island; fertile volcanic soils. Sources: BPS Statistics Indonesia;
CIA World Factbook; Wikipedia 'Java'.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
ID = {"IDN": (G, 255)}
JAVA = [(105.2, -6.8), (106.0, -5.9), (108.5, -6.4), (110.5, -6.4), (112.6, -6.9), (114.6, -7.7), (114.4, -8.7), (110.5, -8.2), (107.5, -7.8), (105.6, -7.0)]
S = [
    ("Indonesia is made up of around seventeen thousand islands.",
     {"cam": [(100, 0, 1.0), (118, -2, 2.6)], "move": 2.2, "hl": ID, "text": [("big", "~17,000", 2.0, G), ("sub", "islands", 2.3, None)]}),
    ("Spread out, they stretch more than five thousand kilometers from east to west. That's wider than the continental United States.",
     {"cam": (118, -2, 2.6), "hl": ID, "lines": [([(95.0, 5.5), (141.0, -2.5)], Y, 6, 0.4, 2.0)], "text": [("big", "5,100 km", 1.4, Y), ("sub", "east to west", 1.7, None)]}),
    ("But most of those islands are tiny, and fewer than a thousand have people living on them permanently.",
     {"cam": (125, -4, 5.0), "hl": ID, "text": [("big", "< 1,000", 0.6, O), ("sub", "permanently inhabited", 0.9, None)]}),
    ("And more than half of all Indonesians live on just one island: Java.",
     {"cam": (110, -7, 6.0), "hl": ID, "poly": (JAVA, O, "IDN", False), "labels": [(110.0, -5.2, "Java", 0.8)], "text": [("big", "> 50%", 1.6, O), ("sub", "live on Java", 1.9, None)]}),
    ("Java is about the size of England, yet it's home to more than a hundred and fifty million people.",
     {"cam": (110, -7, 7.0), "hl": ID, "poly": (JAVA, O, "IDN", False), "night": True, "cities": [("IDN", 300000, 3)], "text": [("big", "150M+", 1.4, Y), ("sub", "people on Java", 1.7, None)]}),
    ("That makes it the most populous island on Earth.",
     {"cam": (110, -7, 7.0), "hl": ID, "poly": (JAVA, O, "IDN", False), "night": True, "cities": [("IDN", 300000, 0)], "text": [("title", "#1 MOST POPULOUS ISLAND", 0.3, Y)]}),
    ("Its volcanic soil is incredibly fertile. That's a big reason so many people have lived there for so long.",
     {"cam": (110, -7, 8.0), "hl": {"IDN": ("#5fbf72", 255)}, "dots": [(110.44, -7.54, "#ff4d5e", 0.6), (112.95, -7.94, "#ff4d5e", 1.0), (107.6, -6.77, "#ff4d5e", 1.4)],
      "text": [("pill", "VOLCANIC SOIL", 0.4, "#ff4d5e")]}),
    ("Meanwhile, huge islands like Borneo and New Guinea have far fewer people.",
     {"cam": (125, -3, 3.4), "hl": ID, "labels": [(114.5, 1.0, "Borneo", 0.4), (138.5, -4.5, "New Guinea", 1.2)]}),
    ("Which Indonesian island would you visit first?",
     {"cam": [(118, -2, 2.6), (100, 0, 1.0)], "move": 2.2, "hl": ID, "text": [("title", "17,000 CHOICES", 0.2, G)]}),
]
META = {"title": "17,000 Islands, but Half the People Live on ONE",
        "desc": "Indonesia has around 17,000 islands spread over more than 5,000 km, yet fewer than a thousand are permanently inhabited, and more than half of all Indonesians live on Java, an island about the size of England with over 150 million people.",
        "sources": "BPS Statistics Indonesia (island count; 2020 census); CIA World Factbook (Indonesia); Wikipedia, 'Java'.",
        "tags": ["indonesia", "java", "islands", "most populous island", "borneo", "southeast asia"],
        "cover": {"line": 4, "off": 1.8, "text": ["17,000 ISLANDS", "HALF LIVE ON ONE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "17.000 islas, pero la mitad vive en UNA", "desc": "Indonesia tiene unas 17.000 islas, pero más de la mitad de su población vive en Java, una isla del tamaño de Inglaterra con más de 150 millones de personas.",
        "lines": ["Indonesia está formada por unas diecisiete mil islas.", "Extendidas, ocupan más de cinco mil kilómetros de este a oeste. Más que el ancho de Estados Unidos continental.", "Pero la mayoría de esas islas son diminutas, y menos de mil tienen habitantes permanentes.", "Y más de la mitad de todos los indonesios vive en una sola isla: Java.", "Java es más o menos del tamaño de Inglaterra, pero alberga a más de ciento cincuenta millones de personas.", "Eso la convierte en la isla más poblada de la Tierra.", "Su suelo volcánico es increíblemente fértil. Esa es una gran razón por la que tanta gente ha vivido allí durante tanto tiempo.", "Mientras tanto, islas enormes como Borneo y Nueva Guinea tienen mucha menos gente.", "¿Qué isla de Indonesia visitarías primero?"]},
 "pt": {"title": "17 mil ilhas, mas metade vive em UMA", "desc": "A Indonésia tem cerca de 17 mil ilhas, mas mais da metade da população vive em Java, uma ilha do tamanho da Inglaterra com mais de 150 milhões de pessoas.",
        "lines": ["A Indonésia é formada por cerca de dezessete mil ilhas.", "Espalhadas, elas se estendem por mais de cinco mil quilômetros de leste a oeste. Mais largo que os Estados Unidos continentais.", "Mas a maioria dessas ilhas é minúscula, e menos de mil têm moradores permanentes.", "E mais da metade de todos os indonésios vive em uma única ilha: Java.", "Java tem mais ou menos o tamanho da Inglaterra, mas abriga mais de cento e cinquenta milhões de pessoas.", "Isso faz dela a ilha mais populosa da Terra.", "Seu solo vulcânico é incrivelmente fértil. Esse é um grande motivo de tanta gente viver ali há tanto tempo.", "Enquanto isso, ilhas enormes como Bornéu e Nova Guiné têm muito menos gente.", "Qual ilha da Indonésia você visitaria primeiro?"]},
 "hi": {"title": "17,000 द्वीप, लेकिन आधे लोग एक ही पर", "desc": "इंडोनेशिया में लगभग 17,000 द्वीप हैं, लेकिन आधे से ज़्यादा लोग जावा पर रहते हैं, जो इंग्लैंड जितना बड़ा है और जहाँ 15 करोड़ से ज़्यादा लोग हैं।",
        "lines": ["इंडोनेशिया लगभग सत्रह हज़ार द्वीपों से बना है।", "फैले हुए ये पूर्व से पश्चिम तक पाँच हज़ार किलोमीटर से भी ज़्यादा में हैं। यह महाद्वीपीय अमेरिका की चौड़ाई से भी ज़्यादा है।", "लेकिन इनमें से ज़्यादातर द्वीप बहुत छोटे हैं, और हज़ार से भी कम पर लोग स्थायी रूप से रहते हैं।", "और सभी इंडोनेशियाई लोगों में से आधे से ज़्यादा सिर्फ़ एक द्वीप पर रहते हैं: जावा।", "जावा लगभग इंग्लैंड जितना बड़ा है, फिर भी यहाँ पंद्रह करोड़ से ज़्यादा लोग रहते हैं।", "इसी से यह धरती का सबसे ज़्यादा आबादी वाला द्वीप है।", "इसकी ज्वालामुखी मिट्टी बेहद उपजाऊ है। यही एक बड़ी वजह है कि इतने लोग यहाँ इतने लंबे समय से रहते आए हैं।", "वहीं बोर्नियो और न्यू गिनी जैसे विशाल द्वीपों पर कहीं कम लोग रहते हैं।", "आप इंडोनेशिया का कौन-सा द्वीप सबसे पहले देखना चाहेंगे?"]},
 "id": {"title": "17.000 Pulau, tapi Separuh Penduduk Tinggal di SATU", "desc": "Indonesia punya sekitar 17.000 pulau, tetapi lebih dari separuh penduduknya tinggal di Jawa, pulau seluas Inggris dengan lebih dari 150 juta orang.",
        "lines": ["Indonesia terdiri dari sekitar tujuh belas ribu pulau.", "Jika dibentangkan, pulau-pulaunya mencapai lebih dari lima ribu kilometer dari timur ke barat. Lebih lebar dari daratan Amerika Serikat.", "Tetapi sebagian besar pulau itu kecil sekali, dan kurang dari seribu yang dihuni secara tetap.", "Dan lebih dari separuh penduduk Indonesia tinggal di satu pulau saja: Jawa.", "Jawa kira-kira seluas Inggris, namun dihuni lebih dari seratus lima puluh juta orang.", "Itu menjadikannya pulau terpadat penduduknya di Bumi.", "Tanah vulkaniknya sangat subur. Itu alasan besar mengapa begitu banyak orang tinggal di sana sejak lama.", "Sementara itu, pulau-pulau raksasa seperti Kalimantan dan Papua jauh lebih sedikit penduduknya.", "Pulau Indonesia mana yang ingin kamu kunjungi pertama?"]},
 "fr": {"title": "17 000 îles, mais la moitié des habitants sur UNE seule", "desc": "L'Indonésie compte environ 17 000 îles, mais plus de la moitié de sa population vit à Java, une île grande comme l'Angleterre."},
 "de": {"title": "17.000 Inseln, aber die Hälfte lebt auf EINER", "desc": "Indonesien hat rund 17.000 Inseln, doch mehr als die Hälfte der Menschen lebt auf Java, einer Insel so groß wie England."},
 "ar": {"title": "17 ألف جزيرة… ونصف السكان على جزيرة واحدة", "desc": "لدى إندونيسيا نحو 17 ألف جزيرة، لكن أكثر من نصف سكانها يعيشون في جاوة، وهي جزيرة بحجم إنجلترا."},
 "ja": {"title": "1万7000の島、でも半数が住むのは一つの島", "desc": "インドネシアには約1万7000の島があるが、人口の半分以上はイングランドほどの広さのジャワ島に住む。"}}
CUT = [2, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-019-indonesia-java", title=META["title"], seed=219,
      music=[(0, "curious"), (5, "wonder")], emphasis={"seventeen", "Java", "half", "volcanic"})

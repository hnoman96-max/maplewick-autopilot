"""WHY IS CHILE SO LONG AND THIN? Atlas of Why (Short).

Facts: Chile ~4,270-4,300 km long, average width ~175-177 km (Wikipedia "Geography of Chile"; Guinness World
Records; Brilliant Maps). Lisbon-Moscow great-circle distance ~3,900 km. The Andes run the length of the country;
the Chile-Argentina boundary treaty of 1881 follows the highest peaks dividing the waters. The Atacama is one of the
driest places on Earth; the far south has the Southern Patagonian Ice Field and fjords. Santiago Metropolitan Region:
7.11M of Chile's 17.57M people in the 2017 census (~40%) (INE Chile).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
CL = {"CHL": (O, 255)}
S = [
    ("Chile is more than four thousand kilometers long, but on average less than two hundred kilometers wide.",
     {"cam": [(-60, -20, 1.0), (-71, -37, 2.0)], "move": 2.2, "hl": CL, "text": [("big", "4,300 km", 2.2, Y), ("sub", "long, ~175 km wide", 2.5, None)]}),
    ("Laid across Europe, it would stretch further than from Lisbon to Moscow.",
     {"cam": (15, 50, 2.2), "hl": {"PRT": (O, 255), "RUS": ("#e9dcc0", 255)}, "labels": [(-9.1, 38.7, "Lisbon", 0.6), (37.6, 55.8, "Moscow", 1.4)],
      "text": [("big", "> 3,900 km", 2.2, Y)]}),
    ("So why is it so thin? Look to the east. The Andes mountains run along its entire length.",
     {"cam": (-70, -30, 2.6), "hl": {"CHL": (O, 255), "ARG": ("#b98a5a", 255)}, "labels": [(-67.5, -28.0, "Andes", 1.6)], "text": [("pill", "THE ANDES", 1.4, "#b98a5a")]}),
    ("Chile's border with Argentina mostly follows the highest peaks of the Andes.",
     {"cam": (-70, -33, 4.0), "hl": {"CHL": (O, 255), "ARG": ("#b98a5a", 255)}, "text": [("pill", "BORDER = HIGHEST PEAKS", 0.4, Y)]}),
    ("And to the west, there's nothing but the Pacific Ocean.",
     {"cam": (-75, -33, 3.0), "hl": CL, "labels": [(-82, -30, "Pacific Ocean", 0.4)]}),
    ("Squeezed between the mountains and the sea, the country could only grow north and south.",
     {"cam": [(-71, -20, 3.0), (-71, -50, 3.0)], "move": 4.0, "hl": CL, "text": [("pill", "\u2195 NORTH-SOUTH", 0.4, O)]}),
    ("That gives Chile almost every climate: the Atacama in the north, one of the driest places on Earth, and glaciers and fjords in the far south.",
     {"cam": [(-70, -23, 4.0), (-73, -50, 4.0)], "move": 6.0, "hl": CL, "labels": [(-69.5, -24.0, "Atacama Desert", 0.4), (-73.5, -49.5, "Patagonian ice fields", 4.8)]}),
    ("And about four in ten Chileans live in one region: around the capital, Santiago.",
     {"cam": (-70.7, -33.5, 7.0), "hl": CL, "cities": [("CHL", 500000, 2)], "text": [("big", "~40%", 0.6, Y), ("sub", "live around Santiago", 0.9, None)]}),
    ("Would you rather live in the desert, or among the glaciers?",
     {"cam": [(-71, -37, 2.0), (-60, -20, 1.0)], "move": 2.2, "hl": CL, "text": [("title", "DESERT OR ICE?", 0.2, Y)]}),
]
META = {"title": "Why Is Chile So Long and Thin?",
        "desc": "Chile is about 4,300 km long but averages under 200 km wide. The Andes, which mark most of its border with Argentina, wall it in on the east and the Pacific on the west, so it could only grow north and south: from the Atacama Desert to Patagonia's glaciers.",
        "sources": "Wikipedia, 'Geography of Chile'; Guinness World Records (narrowest country); INE Chile 2017 census (Santiago Metropolitan Region 7.11M of 17.57M).",
        "tags": ["chile", "andes", "atacama", "patagonia", "longest country", "south america"],
        "cover": {"line": 0, "off": 3.2, "text": ["4,300 KM LONG", "175 KM WIDE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "¿Por qué Chile es tan largo y delgado?", "desc": "Chile mide unos 4.300 km de largo pero en promedio menos de 200 km de ancho, encerrado entre los Andes y el Pacífico.",
        "lines": ["Chile mide más de cuatro mil kilómetros de largo, pero en promedio menos de doscientos kilómetros de ancho.", "Colocado sobre Europa, iría más allá que de Lisboa a Moscú.", "¿Por qué es tan delgado? Mira al este. La cordillera de los Andes recorre todo su largo.", "La frontera de Chile con Argentina sigue sobre todo las cumbres más altas de los Andes.", "Y al oeste no hay nada más que el océano Pacífico.", "Atrapado entre las montañas y el mar, el país solo podía crecer hacia el norte y el sur.", "Eso le da a Chile casi todos los climas: el desierto de Atacama en el norte, uno de los lugares más secos de la Tierra, y glaciares y fiordos en el extremo sur.", "Y cerca de cuatro de cada diez chilenos viven en una sola región: alrededor de la capital, Santiago.", "¿Preferirías vivir en el desierto o entre glaciares?"]},
 "pt": {"title": "Por que o Chile é tão longo e estreito?", "desc": "O Chile tem cerca de 4.300 km de comprimento, mas em média menos de 200 km de largura, preso entre os Andes e o Pacífico.",
        "lines": ["O Chile tem mais de quatro mil quilômetros de comprimento, mas em média menos de duzentos quilômetros de largura.", "Colocado sobre a Europa, iria mais longe do que de Lisboa a Moscou.", "Por que é tão estreito? Olhe para o leste. A Cordilheira dos Andes percorre todo o seu comprimento.", "A fronteira do Chile com a Argentina segue principalmente os picos mais altos dos Andes.", "E a oeste não há nada além do Oceano Pacífico.", "Espremido entre as montanhas e o mar, o país só podia crescer para o norte e para o sul.", "Isso dá ao Chile quase todos os climas: o Deserto do Atacama no norte, um dos lugares mais secos da Terra, e geleiras e fiordes no extremo sul.", "E cerca de quatro em cada dez chilenos vivem em uma única região: em volta da capital, Santiago.", "Você preferiria viver no deserto ou entre as geleiras?"]},
 "hi": {"title": "चिली इतना लंबा और पतला क्यों है?", "desc": "चिली लगभग 4,300 किमी लंबा है, लेकिन औसतन 200 किमी से भी कम चौड़ा, एंडीज़ और प्रशांत महासागर के बीच दबा हुआ।",
        "lines": ["चिली चार हज़ार किलोमीटर से भी ज़्यादा लंबा है, लेकिन औसतन दो सौ किलोमीटर से भी कम चौड़ा।", "अगर इसे यूरोप पर रखें, तो यह लिस्बन से मॉस्को तक की दूरी से भी आगे तक जाएगा।", "तो यह इतना पतला क्यों है? पूर्व की ओर देखिए। एंडीज़ पर्वत इसकी पूरी लंबाई में फैले हैं।", "अर्जेंटीना के साथ चिली की सीमा ज़्यादातर एंडीज़ की सबसे ऊँची चोटियों के साथ चलती है।", "और पश्चिम में प्रशांत महासागर के सिवा कुछ नहीं है।", "पहाड़ों और समुद्र के बीच दबा यह देश सिर्फ़ उत्तर और दक्षिण की ओर ही बढ़ सकता था।", "इसी से चिली में लगभग हर तरह की जलवायु है: उत्तर में अटाकामा, धरती की सबसे सूखी जगहों में से एक, और सुदूर दक्षिण में ग्लेशियर और फ़्योर्ड।", "और लगभग दस में से चार चिलीवासी एक ही क्षेत्र में रहते हैं: राजधानी सैंटियागो के आसपास।", "आप रेगिस्तान में रहना पसंद करेंगे या ग्लेशियरों के बीच?"]},
 "id": {"title": "Kenapa Chile Begitu Panjang dan Ramping?", "desc": "Chile panjangnya sekitar 4.300 km tetapi rata-rata lebarnya kurang dari 200 km, terjepit di antara Andes dan Pasifik.",
        "lines": ["Panjang Chile lebih dari empat ribu kilometer, tetapi rata-rata lebarnya kurang dari dua ratus kilometer.", "Jika dibentangkan di atas Eropa, panjangnya melebihi jarak dari Lisbon ke Moskow.", "Jadi kenapa begitu ramping? Lihat ke timur. Pegunungan Andes membentang di sepanjang negara ini.", "Perbatasan Chile dengan Argentina sebagian besar mengikuti puncak-puncak tertinggi Andes.", "Dan di barat, tidak ada apa-apa selain Samudra Pasifik.", "Terjepit di antara pegunungan dan laut, negara ini hanya bisa tumbuh ke utara dan selatan.", "Karena itu Chile punya hampir semua iklim: Gurun Atacama di utara, salah satu tempat terkering di Bumi, serta gletser dan fyord di ujung selatan.", "Dan sekitar empat dari sepuluh orang Chile tinggal di satu wilayah: di sekitar ibu kota, Santiago.", "Kamu lebih suka tinggal di gurun, atau di antara gletser?"]},
 "fr": {"title": "Pourquoi le Chili est-il si long et si étroit ?", "desc": "Le Chili mesure environ 4 300 km de long pour moins de 200 km de large en moyenne, coincé entre les Andes et le Pacifique."},
 "de": {"title": "Warum ist Chile so lang und schmal?", "desc": "Chile ist rund 4.300 km lang, aber im Schnitt keine 200 km breit, eingeklemmt zwischen Anden und Pazifik."},
 "ar": {"title": "لماذا تشيلي طويلة ونحيلة إلى هذا الحد؟", "desc": "يبلغ طول تشيلي نحو 4300 كم، بينما يقل عرضها في المتوسط عن 200 كم، محصورة بين جبال الأنديز والمحيط الهادئ."},
 "ja": {"title": "チリはなぜこんなに細長いのか", "desc": "チリは長さ約4300kmなのに平均幅は200km未満。アンデス山脈と太平洋に挟まれているためだ。"}}
CUT = [1, 3, 5]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-016-chile-long", title=META["title"], seed=216,
      music=[(0, "curious"), (5, "drive")], emphasis={"Chile", "Andes", "Pacific", "Atacama", "Santiago"})

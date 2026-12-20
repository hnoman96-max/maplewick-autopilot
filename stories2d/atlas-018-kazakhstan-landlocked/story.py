"""THE BIGGEST COUNTRY WITH NO COASTLINE. Atlas of Why (Short).

Facts: Kazakhstan, 2,724,900 km2, is the world's largest landlocked country (CIA World Factbook; Government of
Kazakhstan; Guinness). Larger than France+Spain+Germany+Italy+UK combined (~2.05M km2). It borders the Caspian Sea,
an endorheic inland water body with no outlet (CIA). The Eurasian pole of inaccessibility (~46.3 N, 86.7 E, Xinjiang,
China) lies near the Kazakh border. Most China-Europe rail freight transits Kazakhstan (e.g. via Khorgos/Dostyk).
Much of the country is steppe and semi-desert.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
KZ = {"KAZ": (O, 255)}
EU5 = {k: (B, 255) for k in ["FRA", "ESP", "DEU", "ITA", "GBR"]}
S = [
    ("The biggest country in the world with no coastline at all is Kazakhstan.",
     {"cam": [(40, 40, 1.0), (67, 48, 2.6)], "move": 2.2, "hl": KZ, "text": [("title", "NO COASTLINE", 2.2, O)]}),
    ("It covers more than two point seven million square kilometers. That's bigger than France, Spain, Germany, Italy and the UK put together.",
     {"cam": [(67, 48, 2.6), (30, 48, 1.5)], "move": 3.0, "hl": dict(KZ, **EU5), "text": [("big", "2.72M km\u00b2", 0.4, O)]}),
    ("It touches the Caspian Sea, but the Caspian doesn't count. It's an inland body of water with no way out to the ocean.",
     {"cam": (52, 44, 5.0), "hl": KZ, "labels": [(50.5, 41.5, "Caspian Sea", 0.4)], "text": [("pill", "NO OCEAN OUTLET", 2.4, B)]}),
    ("From most of Kazakhstan, the nearest ocean is more than a thousand kilometers away.",
     {"cam": (67, 48, 2.2), "hl": KZ, "text": [("big", "1,000+ km", 0.6, Y), ("sub", "to the nearest ocean", 0.9, None)]}),
    ("And just across the border in China lies the point on land that's further from any ocean than anywhere else on Earth.",
     {"cam": (80, 46, 3.6), "hl": dict(KZ, CHN=("#e9dcc0", 255)), "dots": [(86.7, 46.3, Y, 1.6)], "labels": [(86.7, 47.6, "Farthest from the sea", 2.0)]}),
    ("Being landlocked makes trade harder. Everything has to cross another country to reach a port.",
     {"cam": (67, 45, 2.0), "hl": KZ, "lines": [([(67, 48), (60, 41), (57, 33), (60, 25)], Y, 6, 0.8, 2.0)], "text": [("pill", "NO PORT", 0.4, O)]}),
    ("That's one reason so many freight trains between China and Europe run straight across Kazakhstan.",
     {"cam": [(90, 45, 1.6), (40, 50, 1.6)], "move": 3.0, "hl": KZ, "lines": [([(116.4, 39.9), (87.6, 43.8), (80.0, 44.2), (71.4, 51.2), (37.6, 55.8), (13.4, 52.5)], Y, 7, 0.4, 3.0)]}),
    ("Much of the country is steppe: vast, dry grassland that seems to go on forever.",
     {"cam": (67, 48, 3.6), "hl": {"KAZ": ("#c9b37a", 255)}}),
    ("Could you live this far from the sea?",
     {"cam": [(67, 48, 3.0), (40, 40, 1.0)], "move": 2.2, "hl": KZ, "text": [("title", "FAR FROM THE SEA", 0.2, O)]}),
]
META = {"title": "The Biggest Country With NO Coastline",
        "desc": "Kazakhstan covers 2.72 million km², bigger than France, Spain, Germany, Italy and the UK combined, yet it has no ocean coast. The Caspian Sea it borders has no outlet, and the point on land farthest from any ocean lies just across its border in China.",
        "sources": "CIA World Factbook (Kazakhstan, 2,724,900 km²; Caspian Sea); Government of Kazakhstan; Guinness World Records; Wikipedia, 'Pole of inaccessibility'.",
        "tags": ["kazakhstan", "landlocked", "largest landlocked country", "caspian sea", "steppe", "central asia"],
        "cover": {"line": 1, "off": 2.4, "text": ["HUGE COUNTRY", "ZERO COASTLINE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El país más grande SIN costa", "desc": "Kazajistán mide 2,72 millones de km², más que Francia, España, Alemania, Italia y Reino Unido juntos, y no tiene costa oceánica.",
        "lines": ["El país más grande del mundo sin ninguna costa es Kazajistán.", "Mide más de dos coma siete millones de kilómetros cuadrados. Más que Francia, España, Alemania, Italia y el Reino Unido juntos.", "Toca el mar Caspio, pero el Caspio no cuenta. Es una masa de agua interior sin salida al océano.", "Desde la mayor parte de Kazajistán, el océano más cercano está a más de mil kilómetros.", "Y justo al otro lado de la frontera, en China, está el punto de tierra más alejado de cualquier océano del planeta.", "No tener costa complica el comercio. Todo tiene que cruzar otro país para llegar a un puerto.", "Esa es una razón por la que tantos trenes de carga entre China y Europa cruzan Kazajistán de lado a lado.", "Gran parte del país es estepa: una pradera seca e inmensa que parece no terminar nunca.", "¿Podrías vivir tan lejos del mar?"]},
 "pt": {"title": "O maior país SEM litoral", "desc": "O Cazaquistão tem 2,72 milhões de km², mais que França, Espanha, Alemanha, Itália e Reino Unido juntos, e não tem costa oceânica.",
        "lines": ["O maior país do mundo sem nenhum litoral é o Cazaquistão.", "Ele tem mais de dois vírgula sete milhões de quilômetros quadrados. Mais que França, Espanha, Alemanha, Itália e Reino Unido juntos.", "Ele toca o Mar Cáspio, mas o Cáspio não conta. É uma massa de água interior sem saída para o oceano.", "Da maior parte do Cazaquistão, o oceano mais próximo fica a mais de mil quilômetros.", "E logo do outro lado da fronteira, na China, fica o ponto em terra mais distante de qualquer oceano no planeta.", "Não ter litoral dificulta o comércio. Tudo precisa atravessar outro país para chegar a um porto.", "Esse é um dos motivos de tantos trens de carga entre a China e a Europa atravessarem o Cazaquistão.", "Boa parte do país é estepe: um campo seco e imenso que parece não ter fim.", "Você conseguiria viver tão longe do mar?"]},
 "hi": {"title": "बिना समुद्र तट वाला सबसे बड़ा देश", "desc": "कज़ाख़स्तान 27.2 लाख वर्ग किमी का है, फ़्रांस, स्पेन, जर्मनी, इटली और ब्रिटेन को मिलाकर भी बड़ा, फिर भी इसका कोई समुद्री तट नहीं है।",
        "lines": ["दुनिया का सबसे बड़ा देश जिसका कोई समुद्र तट नहीं है, वह है कज़ाख़स्तान।", "यह सत्ताईस लाख वर्ग किलोमीटर से भी ज़्यादा में फैला है। फ़्रांस, स्पेन, जर्मनी, इटली और ब्रिटेन को मिलाकर भी इससे छोटे हैं।", "यह कैस्पियन सागर को छूता है, लेकिन कैस्पियन की गिनती नहीं होती। यह अंदरूनी जलाशय है, जिसका समुद्र तक कोई रास्ता नहीं।", "कज़ाख़स्तान के ज़्यादातर हिस्सों से सबसे नज़दीकी समुद्र भी हज़ार किलोमीटर से ज़्यादा दूर है।", "और सीमा के ठीक उस पार चीन में ज़मीन का वह बिंदु है जो धरती पर किसी भी समुद्र से सबसे ज़्यादा दूर है।", "समुद्र तट न होने से व्यापार मुश्किल होता है। बंदरगाह तक पहुँचने के लिए हर चीज़ को किसी दूसरे देश से गुज़रना पड़ता है।", "यही एक वजह है कि चीन और यूरोप के बीच इतनी मालगाड़ियाँ सीधे कज़ाख़स्तान से होकर गुज़रती हैं।", "देश का बड़ा हिस्सा स्टेपी है: सूखे, विशाल घास के मैदान जो कभी ख़त्म होते नहीं लगते।", "क्या आप समुद्र से इतनी दूर रह सकते हैं?"]},
 "id": {"title": "Negara Terbesar TANPA Garis Pantai", "desc": "Kazakhstan seluas 2,72 juta km², lebih besar dari gabungan Prancis, Spanyol, Jerman, Italia dan Inggris, tetapi tidak punya pantai laut lepas.",
        "lines": ["Negara terbesar di dunia yang sama sekali tidak punya garis pantai adalah Kazakhstan.", "Luasnya lebih dari dua koma tujuh juta kilometer persegi. Lebih besar dari gabungan Prancis, Spanyol, Jerman, Italia, dan Inggris.", "Negara ini menyentuh Laut Kaspia, tapi Kaspia tidak dihitung. Itu perairan pedalaman tanpa jalan keluar ke samudra.", "Dari sebagian besar wilayah Kazakhstan, samudra terdekat berjarak lebih dari seribu kilometer.", "Dan tepat di seberang perbatasan, di Tiongkok, ada titik daratan yang paling jauh dari samudra mana pun di Bumi.", "Tidak punya laut membuat perdagangan lebih sulit. Semuanya harus melewati negara lain untuk mencapai pelabuhan.", "Itu salah satu alasan banyak kereta barang antara Tiongkok dan Eropa melintasi Kazakhstan.", "Sebagian besar negara ini adalah stepa: padang rumput kering yang luas dan seolah tak berujung.", "Bisakah kamu tinggal sejauh ini dari laut?"]},
 "fr": {"title": "Le plus grand pays SANS littoral", "desc": "Le Kazakhstan couvre 2,72 millions de km², plus que la France, l'Espagne, l'Allemagne, l'Italie et le Royaume-Uni réunis, sans aucune côte océanique."},
 "de": {"title": "Das größte Land OHNE Küste", "desc": "Kasachstan ist 2,72 Mio. km² groß, größer als Frankreich, Spanien, Deutschland, Italien und Großbritannien zusammen, und hat keine Meeresküste."},
 "ar": {"title": "أكبر دولة بلا ساحل", "desc": "تبلغ مساحة كازاخستان 2.72 مليون كم²، أكبر من فرنسا وإسبانيا وألمانيا وإيطاليا وبريطانيا مجتمعة، ومع ذلك لا ساحل محيطيًا لها."},
 "ja": {"title": "海岸線のない最大の国", "desc": "カザフスタンの面積は272万km²で、仏・西・独・伊・英を合わせたより広いが、海に面した海岸はない。"}}
CUT = [3, 6, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-018-kazakhstan-landlocked", title=META["title"], seed=218,
      music=[(0, "curious"), (5, "drive")], emphasis={"Kazakhstan", "coastline", "Caspian", "ocean", "trains"})

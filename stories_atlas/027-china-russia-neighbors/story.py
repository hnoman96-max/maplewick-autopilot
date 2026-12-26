"""THE TWO COUNTRIES WITH THE MOST NEIGHBOURS. Atlas of Why (Short).

Facts: China and Russia each share land borders with 14 countries, the most of any country (WorldAtlas; Guinness;
some sources count differently). China: Afghanistan, Bhutan, India, Kazakhstan, Kyrgyzstan, Laos, Mongolia, Myanmar,
Nepal, North Korea, Pakistan, Russia, Tajikistan, Vietnam. Russia: Azerbaijan, Belarus, China, Estonia, Finland,
Georgia, Kazakhstan, Latvia, Lithuania, Mongolia, North Korea, Norway, Poland (via Kaliningrad), Ukraine.
Brazil is next with 10.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
CN_N = ["AFG", "BTN", "IND", "KAZ", "KGZ", "LAO", "MNG", "MMR", "NPL", "PRK", "PAK", "RUS", "TJK", "VNM"]
RU_N = ["AZE", "BLR", "CHN", "EST", "FIN", "GEO", "KAZ", "LVA", "LTU", "MNG", "PRK", "NOR", "POL", "UKR"]
S = [
    ("Two countries are tied for having the most neighbors in the world. Each one borders fourteen other countries.",
     {"cam": [(60, 30, 0.9), (90, 45, 1.4)], "move": 2.2, "hl": {"CHN": (R, 255), "RUS": (B, 255)}, "text": [("big", "14", 2.4, Y), ("sub", "neighbors each", 2.7, None)]}),
    ("The first is China. From Afghanistan and India to Vietnam and North Korea, it touches fourteen countries.",
     {"cam": (100, 32, 2.0), "hl": dict({k: (Y, 220) for k in CN_N if k != "RUS"}, CHN=(R, 255), RUS=(Y, 220))}),
    ("The second is Russia. Its neighbors run all the way from Norway and Poland to China and North Korea.",
     {"cam": (70, 55, 1.4), "hl": dict({k: (Y, 220) for k in RU_N}, RUS=(B, 255))}),
    ("Huge size helps, but so does location. Both sit in the middle of Eurasia, surrounded by many smaller states.",
     {"cam": (80, 45, 1.2), "hl": {"CHN": (R, 255), "RUS": (B, 255)}, "text": [("pill", "MIDDLE OF EURASIA", 1.4, O)]}),
    ("And they're neighbors of each other too, along a border more than four thousand kilometers long.",
     {"cam": (120, 50, 2.4), "hl": {"CHN": (R, 255), "RUS": (B, 255)}, "text": [("big", "4,000+ km", 1.0, Y), ("sub", "China-Russia border", 1.3, None)]}),
    ("How many neighbors does your country have?",
     {"cam": [(90, 45, 1.4), (60, 30, 0.9)], "move": 2.0, "hl": {"CHN": (R, 255), "RUS": (B, 255)}, "text": [("title", "YOUR COUNTRY?", 0.2, Y)]}),
]
META = {"title": "The Two Countries With the Most Neighbors",
        "desc": "China and Russia each share land borders with 14 countries, the most in the world. Both are huge and sit in the middle of Eurasia, surrounded by many smaller states, and they border each other along more than 4,000 km.",
        "sources": "WorldAtlas ('Countries bordering the most other countries'); Guinness World Records (most land boundaries); Wikipedia ('Borders of China', 'Borders of Russia').",
        "tags": ["china", "russia", "most neighbors", "borders", "eurasia", "geography facts"],
        "cover": {"line": 0, "off": 3.2, "text": ["14 NEIGHBORS", "EACH"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Los dos países con más vecinos del mundo", "desc": "China y Rusia comparten frontera terrestre con 14 países cada uno, el récord mundial.",
        "lines": ["Dos países empatan como los que tienen más vecinos del mundo. Cada uno limita con catorce países.", "El primero es China. De Afganistán e India a Vietnam y Corea del Norte, toca catorce países.", "El segundo es Rusia. Sus vecinos van desde Noruega y Polonia hasta China y Corea del Norte.", "El tamaño ayuda, pero también la ubicación. Ambos están en el centro de Eurasia, rodeados de muchos estados más pequeños.", "Y además son vecinos entre sí, con una frontera de más de cuatro mil kilómetros.", "¿Cuántos vecinos tiene tu país?"]},
 "pt": {"title": "Os dois países com mais vizinhos do mundo", "desc": "China e Rússia fazem fronteira terrestre com 14 países cada, o recorde mundial.",
        "lines": ["Dois países empatam como os que têm mais vizinhos no mundo. Cada um faz fronteira com catorze países.", "O primeiro é a China. Do Afeganistão e da Índia ao Vietnã e à Coreia do Norte, ela toca catorze países.", "O segundo é a Rússia. Seus vizinhos vão da Noruega e da Polônia até a China e a Coreia do Norte.", "O tamanho ajuda, mas a localização também. Os dois ficam no meio da Eurásia, cercados de muitos países menores.", "E eles também são vizinhos entre si, numa fronteira de mais de quatro mil quilômetros.", "Quantos vizinhos o seu país tem?"]},
 "hi": {"title": "सबसे ज़्यादा पड़ोसी वाले दो देश", "desc": "चीन और रूस दोनों की 14-14 देशों से ज़मीनी सीमा लगती है, जो दुनिया में सबसे ज़्यादा है।",
        "lines": ["दो देश दुनिया में सबसे ज़्यादा पड़ोसी होने में बराबरी पर हैं। दोनों की सीमा चौदह-चौदह देशों से लगती है।", "पहला है चीन। अफ़ग़ानिस्तान और भारत से लेकर वियतनाम और उत्तर कोरिया तक, यह चौदह देशों को छूता है।", "दूसरा है रूस। इसके पड़ोसी नॉर्वे और पोलैंड से लेकर चीन और उत्तर कोरिया तक फैले हैं।", "बड़ा आकार मदद करता है, लेकिन जगह भी। दोनों यूरेशिया के बीच में हैं, कई छोटे देशों से घिरे हुए।", "और ये दोनों एक-दूसरे के भी पड़ोसी हैं, चार हज़ार किलोमीटर से लंबी सीमा के साथ।", "आपके देश के कितने पड़ोसी हैं?"]},
 "id": {"title": "Dua Negara dengan Tetangga Terbanyak", "desc": "Tiongkok dan Rusia masing-masing berbatasan darat dengan 14 negara, terbanyak di dunia.",
        "lines": ["Dua negara berbagi rekor sebagai yang paling banyak tetangga di dunia. Masing-masing berbatasan dengan empat belas negara.", "Yang pertama Tiongkok. Dari Afganistan dan India sampai Vietnam dan Korea Utara, ia menyentuh empat belas negara.", "Yang kedua Rusia. Tetangganya membentang dari Norwegia dan Polandia sampai Tiongkok dan Korea Utara.", "Ukuran besar membantu, tapi lokasi juga. Keduanya ada di tengah Eurasia, dikelilingi banyak negara yang lebih kecil.", "Dan mereka juga bertetangga satu sama lain, dengan perbatasan lebih dari empat ribu kilometer.", "Berapa tetangga negaramu?"]},
 "fr": {"title": "Les deux pays qui ont le plus de voisins", "desc": "La Chine et la Russie partagent chacune une frontière terrestre avec 14 pays, un record mondial."},
 "de": {"title": "Die zwei Länder mit den meisten Nachbarn", "desc": "China und Russland grenzen jeweils an 14 Länder, mehr als jedes andere Land."},
 "ar": {"title": "الدولتان صاحبتا أكبر عدد من الجيران", "desc": "تشترك الصين وروسيا كل منهما في حدود برية مع 14 دولة، وهو أعلى رقم في العالم."},
 "ja": {"title": "隣国が最も多い2つの国", "desc": "中国とロシアはそれぞれ14か国と陸の国境を接しており、世界最多だ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-027-china-russia-neighbors", title=META["title"], seed=227, music=[(0, "curious"), (3, "drive")], emphasis={"fourteen", "China", "Russia", "neighbors"})

"""NOT ONE BRIDGE CROSSES THE AMAZON. Atlas of Why (Short).

Facts: no bridge spans the main stem of the Amazon (the Rio Negro tributary has one, near Manaus). Reasons given:
the basin is sparsely populated with few roads to connect; ferries and boats already serve towns; soft, unstable
banks and seasonal flooding that widens the river greatly make construction hard (Live Science 'Why are there no
bridges over the Amazon River?'; IFLScience).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
BR = {"BRA": (G, 220), "PER": (G, 160), "COL": (G, 160)}
RIV = ["Amazonas", "Marañón", "Negro"]
S = [
    ("The Amazon is one of the two longest rivers on Earth. And not a single bridge crosses it.",
     {"cam": [(-60, -10, 1.0), (-60, -3.5, 3.2)], "move": 2.2, "hl": BR, "rivers": RIV, "river_glow": 1.0, "text": [("big", "0", 2.4, Y), ("sub", "bridges", 2.7, None)]}),
    ("Why not? First, look at what's around it. Mostly rainforest, with very few roads for a bridge to connect.",
     {"cam": (-62, -3.5, 4.0), "hl": BR, "rivers": RIV, "river_glow": 0.8, "text": [("pill", "FEW ROADS", 1.6, O)]}),
    ("The towns along the river already use boats and ferries. For them, the river is the road.",
     {"cam": (-60, -3.1, 9.0), "hl": BR, "rivers": RIV, "river_glow": 0.8, "dots": [(-60.02, -3.12, Y, 0.4)], "labels": [(-60.02, -2.4, "Manaus", 0.6)]}),
    ("And building one would be hard. The banks are soft mud, and in the rainy season the river floods and spreads far wider.",
     {"cam": (-58, -3, 6.0), "hl": BR, "rivers": RIV, "river_glow": 1.0, "text": [("pill", "SOFT BANKS + FLOODS", 1.0, B)]}),
    ("So for now, if you want to cross the Amazon, you take a boat.",
     {"cam": (-60, -3.1, 9.0), "hl": BR, "rivers": RIV, "river_glow": 0.8}),
    ("Would you cross it by boat?",
     {"cam": [(-60, -3.1, 4.0), (-60, -10, 1.0)], "move": 2.0, "hl": BR, "rivers": RIV, "river_glow": 0.8, "text": [("title", "NO BRIDGES", 0.2, Y)]}),
]
META = {"title": "Not One Bridge Crosses the Amazon",
        "desc": "The Amazon is one of the two longest rivers on Earth, yet no bridge crosses its main channel. Few roads to connect, towns that already run on boats, and soft banks plus huge seasonal floods all explain why.",
        "sources": "Live Science, 'Why are there no bridges over the Amazon River?'; IFLScience.",
        "tags": ["amazon river", "amazon", "no bridges", "brazil", "rainforest", "rivers"],
        "cover": {"line": 0, "off": 3.0, "text": ["ZERO BRIDGES", "CROSS THIS RIVER"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Ningún puente cruza el Amazonas", "desc": "El Amazonas es uno de los dos ríos más largos del mundo y ningún puente cruza su cauce principal.",
        "lines": ["El Amazonas es uno de los dos ríos más largos de la Tierra. Y ni un solo puente lo cruza.", "¿Por qué no? Primero, mira lo que lo rodea. Casi todo selva, con muy pocas carreteras que un puente pueda unir.", "Los pueblos del río ya usan barcos y ferris. Para ellos, el río es la carretera.", "Y construir uno sería difícil. Las orillas son de barro blando, y en la época de lluvias el río se desborda y se ensancha muchísimo.", "Así que, por ahora, si quieres cruzar el Amazonas, tomas un barco.", "¿Lo cruzarías en barco?"]},
 "pt": {"title": "Nenhuma ponte atravessa o Amazonas", "desc": "O Amazonas é um dos dois rios mais longos do mundo e nenhuma ponte atravessa o seu canal principal.",
        "lines": ["O Amazonas é um dos dois rios mais longos da Terra. E nenhuma ponte o atravessa.", "Por quê? Primeiro, veja o que há em volta. Quase só floresta, com pouquíssimas estradas para uma ponte ligar.", "As cidades ao longo do rio já usam barcos e balsas. Para elas, o rio é a estrada.", "E construir uma seria difícil. As margens são de lama mole, e na época das chuvas o rio transborda e fica muito mais largo.", "Então, por enquanto, se você quiser atravessar o Amazonas, vai de barco.", "Você atravessaria de barco?"]},
 "hi": {"title": "अमेज़न नदी पर एक भी पुल नहीं", "desc": "अमेज़न दुनिया की दो सबसे लंबी नदियों में से एक है, फिर भी इसकी मुख्य धारा पर एक भी पुल नहीं है।",
        "lines": ["अमेज़न धरती की दो सबसे लंबी नदियों में से एक है। और इस पर एक भी पुल नहीं है।", "क्यों नहीं? पहले देखिए आसपास क्या है। ज़्यादातर वर्षावन, और जोड़ने के लिए बहुत कम सड़कें।", "नदी किनारे के शहर पहले से नावों और फ़ेरी से काम चलाते हैं। उनके लिए नदी ही सड़क है।", "और पुल बनाना भी मुश्किल होगा। किनारे नरम कीचड़ के हैं, और बारिश के मौसम में नदी उफनकर कहीं ज़्यादा चौड़ी हो जाती है।", "इसलिए अभी, अगर आपको अमेज़न पार करनी है, तो नाव ही लेनी होगी।", "क्या आप इसे नाव से पार करेंगे?"]},
 "id": {"title": "Tak Ada Satu Pun Jembatan di Atas Sungai Amazon", "desc": "Amazon adalah salah satu dari dua sungai terpanjang di dunia, tetapi tak ada jembatan yang melintasi alur utamanya.",
        "lines": ["Amazon adalah salah satu dari dua sungai terpanjang di Bumi. Dan tidak ada satu jembatan pun yang melintasinya.", "Kenapa? Pertama, lihat sekelilingnya. Sebagian besar hutan hujan, dengan sangat sedikit jalan untuk dihubungkan jembatan.", "Kota-kota di sepanjang sungai sudah memakai perahu dan feri. Bagi mereka, sungai adalah jalan.", "Dan membangunnya pun sulit. Tepiannya lumpur lunak, dan saat musim hujan sungai meluap dan melebar jauh.", "Jadi untuk saat ini, kalau mau menyeberangi Amazon, kamu naik perahu.", "Maukah kamu menyeberang dengan perahu?"]},
 "fr": {"title": "Aucun pont ne traverse l'Amazone", "desc": "L'Amazone est l'un des deux plus longs fleuves du monde, et aucun pont ne franchit son cours principal."},
 "de": {"title": "Keine einzige Brücke überquert den Amazonas", "desc": "Der Amazonas ist einer der zwei längsten Flüsse der Welt, doch keine Brücke überspannt seinen Hauptstrom."},
 "ar": {"title": "لا يعبر نهر الأمازون أي جسر", "desc": "الأمازون من أطول نهرين في العالم، ومع ذلك لا يعبر مجراه الرئيسي أي جسر."},
 "ja": {"title": "アマゾン川には橋が一本もない", "desc": "世界最長級のアマゾン川だが、本流に架かる橋は一本もない。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-026-amazon-no-bridges", title=META["title"], seed=226, music=[(0, "curious"), (3, "drive")], emphasis={"Amazon", "bridge", "boat", "floods"})

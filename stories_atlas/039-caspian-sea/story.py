"""THE BIGGEST LAKE IS CALLED A SEA. Atlas of Why (Short).

Facts: the Caspian Sea (~371,000 km2) is the world's largest inland body of water, often classed as the largest
lake; it is bigger than Germany (~357,600 km2); five countries border it (Russia, Kazakhstan, Turkmenistan, Iran,
Azerbaijan); its water is brackish, about a third as salty as seawater; the 2018 Aktau convention gave it a special
legal status, neither a sea nor a lake (Britannica; Wikipedia 'Caspian Sea', 'Convention on the Legal Status of the
Caspian Sea').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
CS = (50.8, 41.8)
FIVE = {k: (Y, 220) for k in ["RUS", "KAZ", "TKM", "IRN", "AZE"]}
S = [
    ("The biggest lake in the world is called a sea. The Caspian Sea.",
     {"cam": [(40, 40, 1.0), (51, 42, 2.6)], "move": 2.2, "dots": [(*CS, B, 2.0)], "labels": [(50.8, 41.8, "Caspian Sea", 2.2)]}),
    ("It covers about three hundred and seventy thousand square kilometers. That's bigger than the whole of Germany.",
     {"cam": (51, 42, 2.6), "text": [("big", "~371,000 km\u00b2", 0.8, B), ("sub", "bigger than Germany", 3.2, None)]}),
    ("Five countries share its shores: Russia, Kazakhstan, Turkmenistan, Iran and Azerbaijan.",
     {"cam": (51, 42, 2.4), "hl": FIVE, "text": [("big", "5", 0.6, Y), ("sub", "countries", 0.9, None)]}),
    ("It has no outlet to the ocean, and its water is only about a third as salty as seawater.",
     {"cam": (51, 42, 2.6), "hl": FIVE, "text": [("pill", "NO WAY TO THE OCEAN", 0.8, O)]}),
    ("So is it a sea or a lake? In 2018, the five countries signed a deal that gave it a special status: officially, it's neither.",
     {"cam": (51, 42, 2.6), "hl": FIVE, "text": [("big", "2018", 2.4, None), ("sub", "neither a sea nor a lake", 2.8, Y)]}),
    ("Sea or lake? What would you call it?",
     {"cam": [(51, 42, 2.6), (40, 40, 1.0)], "move": 2.0, "hl": FIVE, "text": [("title", "SEA OR LAKE?", 0.2, Y)]}),
]
META = {"title": "The Biggest Lake on Earth Is Called a Sea",
        "desc": "The Caspian Sea covers about 371,000 square kilometers, more than Germany, and five countries share its shores. It has no outlet to the ocean, and a 2018 agreement gave it a special legal status: officially neither a sea nor a lake.",
        "sources": "Britannica ('Caspian Sea'); Wikipedia ('Caspian Sea', 'Convention on the Legal Status of the Caspian Sea').",
        "tags": ["caspian sea", "largest lake", "sea or lake", "kazakhstan", "iran", "azerbaijan", "geography"],
        "cover": {"line": 0, "off": 2.4, "text": ["THE BIGGEST LAKE", "IS A \"SEA\""], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El lago más grande del mundo se llama mar", "desc": "El mar Caspio cubre unos 371.000 km², más que Alemania.",
        "lines": ["El lago más grande del mundo se llama mar. El mar Caspio.", "Cubre unos trescientos setenta mil kilómetros cuadrados. Es más grande que toda Alemania.", "Cinco países comparten sus costas: Rusia, Kazajistán, Turkmenistán, Irán y Azerbaiyán.", "No tiene salida al océano, y su agua es solo un tercio de salada que el agua de mar.", "Entonces, ¿es mar o lago? En 2018, los cinco países firmaron un acuerdo que le dio un estatus especial: oficialmente, no es ninguno.", "¿Mar o lago? ¿Cómo lo llamarías tú?"]},
 "pt": {"title": "O maior lago do mundo se chama mar", "desc": "O Mar Cáspio cobre cerca de 371 mil km², mais que a Alemanha.",
        "lines": ["O maior lago do mundo se chama mar. O Mar Cáspio.", "Ele cobre cerca de trezentos e setenta mil quilômetros quadrados. É maior que a Alemanha inteira.", "Cinco países dividem suas margens: Rússia, Cazaquistão, Turcomenistão, Irã e Azerbaijão.", "Ele não tem saída para o oceano, e sua água tem só cerca de um terço do sal da água do mar.", "Então é mar ou lago? Em 2018, os cinco países assinaram um acordo que lhe deu um status especial: oficialmente, não é nenhum dos dois.", "Mar ou lago? Como você chamaria?"]},
 "hi": {"title": "दुनिया की सबसे बड़ी झील को सागर कहते हैं", "desc": "कैस्पियन सागर लगभग 3,71,000 वर्ग किमी में फैला है, जर्मनी से भी बड़ा।",
        "lines": ["दुनिया की सबसे बड़ी झील को सागर कहा जाता है। कैस्पियन सागर।", "यह लगभग तीन लाख सत्तर हज़ार वर्ग किलोमीटर में फैला है। पूरे जर्मनी से भी बड़ा।", "पाँच देश इसके किनारे साझा करते हैं: रूस, कज़ाख़स्तान, तुर्कमेनिस्तान, ईरान और अज़रबैजान।", "इसका समुद्र तक कोई रास्ता नहीं है, और इसका पानी समुद्र के पानी से लगभग एक तिहाई ही खारा है।", "तो यह सागर है या झील? दो हज़ार अठारह में पाँचों देशों ने एक समझौता किया जिसने इसे एक खास दर्जा दिया: आधिकारिक तौर पर, यह दोनों में से कुछ नहीं।", "सागर या झील? आप इसे क्या कहेंगे?"]},
 "id": {"title": "Danau Terbesar di Dunia Disebut Laut", "desc": "Laut Kaspia luasnya sekitar 371.000 km², lebih besar dari Jerman.",
        "lines": ["Danau terbesar di dunia disebut laut. Laut Kaspia.", "Luasnya sekitar tiga ratus tujuh puluh ribu kilometer persegi. Lebih besar dari seluruh Jerman.", "Lima negara berbagi pantainya: Rusia, Kazakhstan, Turkmenistan, Iran, dan Azerbaijan.", "Ia tidak punya jalan keluar ke samudra, dan airnya hanya sekitar sepertiga keasinan air laut.", "Jadi laut atau danau? Pada 2018, kelima negara menandatangani perjanjian yang memberinya status khusus: secara resmi, bukan keduanya.", "Laut atau danau? Kamu sebut apa?"]},
 "fr": {"title": "Le plus grand lac du monde s'appelle une mer", "desc": "La mer Caspienne couvre environ 371 000 km², plus que l'Allemagne."},
 "de": {"title": "Der größte See der Welt heißt Meer", "desc": "Das Kaspische Meer ist mit rund 371.000 km² größer als Deutschland."},
 "ar": {"title": "أكبر بحيرة في العالم اسمها بحر", "desc": "تبلغ مساحة بحر قزوين نحو 371 ألف كم²، أكبر من ألمانيا."},
 "ja": {"title": "世界最大の湖は「海」と呼ばれている", "desc": "カスピ海の面積は約37万1000平方キロメートルで、ドイツより広い。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-039-caspian-sea", title=META["title"], seed=239, music=[(0, "curious"), (4, "wonder")], emphasis={"Caspian", "Germany", "five", "neither"})

"""YOU CAN'T DRIVE TO ALASKA'S CAPITAL. Atlas of Why (Short).

Facts: Juneau, Alaska's capital since 1906 (territorial) and 1959 (state), has no road connection to the rest of
North America because of rugged terrain: mountains and the Juneau Icefield behind it, water in front. Access is by
air or by sea (Alaska Marine Highway ferries, cruise ships). Honolulu is the only other US state capital not connected
by road to the rest of North America (NPS; Wikipedia 'Juneau, Alaska'; Travel Alaska). Flights from Anchorage ~2 h.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
US = {"USA": (B, 220), "CAN": ("#e9dcc0", 255)}
JNU = (-134.42, 58.30)
S = [
    ("There's a state capital in America that you can't drive to.",
     {"cam": [(-110, 45, 1.2), (-134.4, 58.3, 9.0)], "move": 2.2, "hl": US, "dots": [(*JNU, O, 1.8)], "labels": [(-134.42, 59.0, "Juneau", 2.0)]}),
    ("It's Juneau, the capital of Alaska. No road connects it to the rest of North America.",
     {"cam": (-134.4, 58.3, 12.0), "hl": US, "dots": [(*JNU, O, 0.0)], "labels": [(-134.42, 58.85, "Juneau", 0.0)], "text": [("big", "0", 1.4, Y), ("sub", "roads in or out", 1.7, None)]}),
    ("Behind the city are steep mountains and a giant icefield. In front of it is the sea.",
     {"cam": (-134.2, 58.5, 16.0), "hl": {"USA": ("#e6eef8", 255), "CAN": ("#e6eef8", 255)}, "snow": True, "dots": [(*JNU, O, 0.0)], "text": [("pill", "MOUNTAINS + ICE", 0.6, B)]}),
    ("So the only ways in are by plane or by boat, on ferries and cruise ships.",
     {"cam": (-134.4, 58.3, 12.0), "hl": US, "dots": [(*JNU, O, 0.0)], "lines": [([(-149.9, 61.2), (-134.4, 58.3)], Y, 6, 0.4, 1.4), ([(-122.3, 47.6), (-134.4, 58.3)], B, 6, 1.6, 1.6)]}),
    ("The only other US state capital you can't drive to from the mainland is Honolulu, which is on an island.",
     {"cam": [(-134.4, 58.3, 4.0), (-157.9, 21.3, 6.0)], "move": 2.6, "hl": {"USA": (B, 220)}, "dots": [(-157.86, 21.31, O, 2.6)], "labels": [(-157.86, 22.2, "Honolulu", 2.8)]}),
    ("Would you live in a capital with no roads out?",
     {"cam": [(-157.9, 21.3, 3.0), (-110, 45, 1.2)], "move": 2.0, "hl": US, "dots": [(*JNU, O, 0.0)], "text": [("title", "NO ROADS OUT", 0.2, Y)]}),
]
META = {"title": "You Can't Drive to Alaska's Capital",
        "desc": "Juneau, the capital of Alaska, has no road connection to the rest of North America: mountains and a huge icefield behind it, the sea in front. You arrive by plane or boat. Honolulu is the only other US state capital you can't drive to.",
        "sources": "US National Park Service ('Juneau, Alaska'); Wikipedia ('Juneau, Alaska'); Travel Alaska.",
        "tags": ["juneau", "alaska", "capital", "no roads", "state capitals", "usa"],
        "cover": {"line": 1, "off": 2.0, "text": ["YOU CAN'T", "DRIVE HERE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "No puedes llegar en coche a la capital de Alaska", "desc": "Juneau, la capital de Alaska, no tiene conexión por carretera con el resto de Norteamérica: solo se llega en avión o en barco.",
        "lines": ["Hay una capital de estado en Estados Unidos a la que no puedes llegar en coche.", "Es Juneau, la capital de Alaska. Ninguna carretera la une con el resto de Norteamérica.", "Detrás de la ciudad hay montañas empinadas y un enorme campo de hielo. Delante, el mar.", "Así que solo se puede llegar en avión o en barco, en ferris y cruceros.", "La única otra capital estatal a la que no se puede llegar en coche desde el continente es Honolulu, que está en una isla.", "¿Vivirías en una capital sin carreteras de salida?"]},
 "pt": {"title": "Não dá para ir de carro até a capital do Alasca", "desc": "Juneau, a capital do Alasca, não tem ligação por estrada com o resto da América do Norte: só se chega de avião ou barco.",
        "lines": ["Existe uma capital de estado nos Estados Unidos aonde não dá para chegar de carro.", "É Juneau, a capital do Alasca. Nenhuma estrada a liga ao resto da América do Norte.", "Atrás da cidade há montanhas íngremes e um enorme campo de gelo. Na frente, o mar.", "Então, só se chega de avião ou de barco, em balsas e navios de cruzeiro.", "A única outra capital estadual aonde não se chega de carro a partir do continente é Honolulu, que fica numa ilha.", "Você moraria numa capital sem estradas para sair?"]},
 "hi": {"title": "अलास्का की राजधानी तक गाड़ी से नहीं जा सकते", "desc": "अलास्का की राजधानी जूनो सड़क से बाकी उत्तरी अमेरिका से जुड़ी नहीं है: वहाँ सिर्फ़ हवाई जहाज़ या नाव से पहुँचते हैं।",
        "lines": ["अमेरिका में एक राज्य की राजधानी ऐसी है जहाँ आप गाड़ी से नहीं जा सकते।", "यह है जूनो, अलास्का की राजधानी। कोई सड़क इसे बाकी उत्तरी अमेरिका से नहीं जोड़ती।", "शहर के पीछे खड़े पहाड़ और एक विशाल बर्फ़ीला मैदान है। सामने समुद्र है।", "इसलिए यहाँ पहुँचने के रास्ते सिर्फ़ हवाई जहाज़ या नाव हैं, फ़ेरी और क्रूज़ जहाज़।", "मुख्य भूमि से गाड़ी से न पहुँची जा सकने वाली अमेरिका की दूसरी राज्य राजधानी सिर्फ़ होनोलूलू है, जो एक द्वीप पर है।", "क्या आप ऐसी राजधानी में रहेंगे जहाँ से बाहर जाने की कोई सड़क नहीं?"]},
 "id": {"title": "Ibu Kota Alaska Tidak Bisa Dicapai dengan Mobil", "desc": "Juneau, ibu kota Alaska, tidak terhubung jalan dengan bagian lain Amerika Utara: hanya bisa dicapai dengan pesawat atau kapal.",
        "lines": ["Ada ibu kota negara bagian di Amerika yang tidak bisa kamu datangi dengan mobil.", "Itu Juneau, ibu kota Alaska. Tidak ada jalan yang menghubungkannya dengan bagian lain Amerika Utara.", "Di belakang kota ada pegunungan curam dan ladang es raksasa. Di depannya ada laut.", "Jadi satu-satunya cara masuk adalah dengan pesawat atau kapal, naik feri dan kapal pesiar.", "Satu-satunya ibu kota negara bagian lain yang tak bisa dicapai dengan mobil dari daratan adalah Honolulu, yang ada di sebuah pulau.", "Maukah kamu tinggal di ibu kota tanpa jalan keluar?"]},
 "fr": {"title": "Impossible d'aller en voiture à la capitale de l'Alaska", "desc": "Juneau, capitale de l'Alaska, n'est reliée par aucune route au reste de l'Amérique du Nord : on y arrive en avion ou en bateau."},
 "de": {"title": "Zur Hauptstadt Alaskas kann man nicht fahren", "desc": "Juneau, Alaskas Hauptstadt, hat keine Straßenverbindung zum Rest Nordamerikas: Man kommt nur per Flugzeug oder Schiff hin."},
 "ar": {"title": "لا يمكنك القيادة إلى عاصمة ألاسكا", "desc": "جونو، عاصمة ألاسكا، لا يربطها أي طريق ببقية أمريكا الشمالية؛ يُصل إليها بالطائرة أو القارب فقط."},
 "ja": {"title": "車で行けないアラスカの州都", "desc": "アラスカ州の州都ジュノーは北米の他の地域と道路でつながっておらず、飛行機か船でしか行けない。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-028-juneau-no-roads", title=META["title"], seed=228, music=[(0, "curious"), (3, "wonder")], emphasis={"Juneau", "drive", "road", "Honolulu"})

"""SAIL THE PANAMA CANAL TO THE PACIFIC AND YOU END UP FURTHER EAST. Atlas of Why (Short).

Facts: the isthmus of Panama runs roughly east-west where the canal crosses it; the canal runs northwest to
southeast, so the Pacific entrance (Balboa/Panama City, ~79.57 W) is east of the Atlantic entrance (Colon, ~79.90 W):
~0.33 deg of longitude at ~9 N ~= 36 km. Ships from the Atlantic to the Pacific travel southeast. (Wikipedia
"Panama Canal"; Simple English Wikipedia; Linda Hall Library.)
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
PA = {"PAN": (O, 255)}
COLON, BALBOA = (-79.90, 9.35), (-79.57, 8.95)
ROUTE = [COLON, (-79.92, 9.27), (-79.85, 9.15), (-79.75, 9.10), (-79.68, 9.03), BALBOA]
CANAL_L = [(ROUTE, "#1f2c4c", 16, 0.3, 1.4), (ROUTE, Y, 9, 0.3, 1.4)]
CANAL_D = [(*COLON, B, 0.2), (*BALBOA, "#ff4d5e", 0.4)]
S = [
    ("If you sail through the Panama Canal from the Atlantic to the Pacific, you actually end up further east.",
     {"cam": [(-80, 15, 1.4), (-79.74, 9.15, 100.0)], "move": 2.8, "hl": PA, "lines": CANAL_L, "dots": CANAL_D}),
    ("That sounds impossible. The Pacific is supposed to be in the west.",
     {"cam": (-85, 10, 2.6), "hl": PA, "labels": [(-75, 15, "Atlantic", 0.4), (-92, 6, "Pacific", 1.2)]}),
    ("But look at Panama. It doesn't run north to south. It curves sideways, like a letter S.",
     {"cam": (-80, 8.6, 9.0), "hl": PA, "text": [("pill", "S-SHAPED", 1.2, O)]}),
    ("Here, the land runs almost east to west. So the Atlantic side is to the north, and the Pacific side is to the south.",
     {"cam": (-79.7, 9.0, 14.0), "hl": PA, "labels": [(-79.7, 9.85, "Caribbean (Atlantic)", 0.8), (-79.6, 8.3, "Pacific", 2.6)]}),
    ("The canal cuts across this strip, from Colón on the Caribbean, to Panama City on the Pacific.",
     {"cam": (-79.74, 9.15, 120.0), "hl": PA, "lines": CANAL_L, "dots": CANAL_D, "labels": [(-79.90, 9.40, "Colón (Atlantic)", 0.4), (-79.55, 8.90, "Panama City (Pacific)", 2.2)]}),
    ("And it runs from northwest to southeast.",
     {"cam": (-79.74, 9.15, 120.0), "hl": PA, "lines": CANAL_L, "dots": CANAL_D, "text": [("pill", "NW \u2192 SE", 0.4, Y)]}),
    ("So the Pacific entrance ends up more than thirty kilometers east of the Atlantic entrance.",
     {"cam": (-79.74, 9.15, 120.0), "hl": PA, "lines": CANAL_L, "dots": CANAL_D, "text": [("big", "~36 km", 0.6, Y), ("sub", "further EAST", 0.9, None)]}),
    ("Ships heading for the Pacific actually sail southeast.",
     {"cam": (-79.74, 9.15, 110.0), "hl": PA, "lines": CANAL_L, "dots": CANAL_D, "text": [("big", "SOUTHEAST", 0.4, B), ("sub", "to reach the Pacific", 0.7, None)]}),
    ("Would you have guessed that?",
     {"cam": [(-79.74, 9.15, 110.0), (-80, 15, 1.4)], "move": 2.0, "hl": PA, "text": [("title", "WEST IS EAST", 0.2, Y)]}),
]
META = {"title": "Sail to the Pacific, End Up Further EAST",
        "desc": "Panama curves sideways like an S, and the canal runs northwest to southeast. So the Pacific entrance near Panama City is about 36 km east of the Atlantic entrance at Colón, and ships heading for the Pacific sail southeast.",
        "sources": "Wikipedia, 'Panama Canal'; Simple English Wikipedia; Linda Hall Library; entrance longitudes Colón ~79.90 W, Balboa ~79.57 W.",
        "tags": ["panama canal", "panama", "atlantic", "pacific", "map illusion", "geography trivia"],
        "cover": {"line": 6, "off": 1.2, "text": ["PACIFIC IS", "EAST HERE?"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Navega al Pacífico y acabas MÁS AL ESTE", "desc": "Panamá se curva como una S y el canal va de noroeste a sureste: la entrada del Pacífico está unos 36 km al este de la del Atlántico.",
        "lines": ["Si cruzas el canal de Panamá del Atlántico al Pacífico, en realidad terminas más al este.", "Suena imposible. Se supone que el Pacífico está al oeste.", "Pero mira Panamá. No va de norte a sur. Se curva de lado, como una letra S.", "Aquí la tierra va casi de este a oeste. Así que el Atlántico queda al norte y el Pacífico al sur.", "El canal cruza esta franja, desde Colón en el Caribe hasta la Ciudad de Panamá en el Pacífico.", "Y va de noroeste a sureste.", "Así que la entrada del Pacífico queda más de treinta kilómetros al este de la entrada del Atlántico.", "Los barcos que van al Pacífico en realidad navegan hacia el sureste.", "¿Lo habrías adivinado?"]},
 "pt": {"title": "Navegue para o Pacífico e termine MAIS A LESTE", "desc": "O Panamá se curva como um S e o canal vai de noroeste a sudeste: a entrada do Pacífico fica cerca de 36 km a leste da do Atlântico.",
        "lines": ["Se você atravessa o Canal do Panamá do Atlântico para o Pacífico, na verdade termina mais a leste.", "Parece impossível. O Pacífico deveria ficar a oeste.", "Mas olhe o Panamá. Ele não vai de norte a sul. Ele se curva de lado, como uma letra S.", "Aqui, a terra vai quase de leste a oeste. Então o Atlântico fica ao norte e o Pacífico ao sul.", "O canal corta essa faixa, de Colón, no Caribe, até a Cidade do Panamá, no Pacífico.", "E ele vai de noroeste para sudeste.", "Por isso a entrada do Pacífico fica mais de trinta quilômetros a leste da entrada do Atlântico.", "Navios indo para o Pacífico, na verdade, navegam para o sudeste.", "Você teria adivinhado?"]},
 "hi": {"title": "प्रशांत की ओर जाएँ, और पहुँचें और ज़्यादा पूर्व में", "desc": "पनामा S की तरह मुड़ा है और नहर उत्तर-पश्चिम से दक्षिण-पूर्व जाती है: प्रशांत वाला प्रवेश अटलांटिक वाले से लगभग 36 किमी पूर्व में है।",
        "lines": ["अगर आप पनामा नहर से अटलांटिक से प्रशांत महासागर जाएँ, तो आप असल में और पूर्व में पहुँचते हैं।", "यह नामुमकिन लगता है। प्रशांत तो पश्चिम में होना चाहिए।", "लेकिन पनामा को देखिए। यह उत्तर से दक्षिण नहीं जाता। यह अंग्रेज़ी के S अक्षर की तरह बगल में मुड़ता है।", "यहाँ ज़मीन लगभग पूर्व से पश्चिम जाती है। इसलिए अटलांटिक उत्तर में है और प्रशांत दक्षिण में।", "नहर इस पट्टी को पार करती है, कैरेबियन पर कोलोन से प्रशांत पर पनामा सिटी तक।", "और यह उत्तर-पश्चिम से दक्षिण-पूर्व की ओर जाती है।", "इसलिए प्रशांत वाला प्रवेश अटलांटिक वाले प्रवेश से तीस किलोमीटर से ज़्यादा पूर्व में है।", "प्रशांत की ओर जाने वाले जहाज़ असल में दक्षिण-पूर्व की ओर चलते हैं।", "क्या आपने यह अंदाज़ा लगाया होता?"]},
 "id": {"title": "Berlayar ke Pasifik, Malah Sampai Lebih ke TIMUR", "desc": "Panama melengkung seperti huruf S dan terusannya mengarah barat laut ke tenggara: pintu masuk Pasifik sekitar 36 km di timur pintu masuk Atlantik.",
        "lines": ["Kalau kamu melewati Terusan Panama dari Atlantik ke Pasifik, kamu justru berakhir lebih ke timur.", "Kedengarannya mustahil. Pasifik seharusnya di barat.", "Tapi lihat Panama. Negara ini tidak membentang utara ke selatan. Ia melengkung ke samping, seperti huruf S.", "Di sini daratannya hampir membentang timur ke barat. Jadi sisi Atlantik ada di utara, dan sisi Pasifik di selatan.", "Terusan memotong jalur ini, dari Colón di Karibia ke Kota Panama di Pasifik.", "Dan arahnya dari barat laut ke tenggara.", "Jadi pintu masuk Pasifik berada lebih dari tiga puluh kilometer di timur pintu masuk Atlantik.", "Kapal yang menuju Pasifik sebenarnya berlayar ke tenggara.", "Apakah kamu menebaknya?"]},
 "fr": {"title": "Naviguez vers le Pacifique… et finissez plus à l'EST", "desc": "Le Panama est courbé en S : l'entrée Pacifique du canal est environ 36 km à l'est de l'entrée Atlantique."},
 "de": {"title": "Zum Pazifik fahren und weiter im OSTEN ankommen", "desc": "Panama ist S-förmig gekrümmt: Die Pazifik-Einfahrt des Kanals liegt etwa 36 km östlich der Atlantik-Einfahrt."},
 "ar": {"title": "أبحر إلى المحيط الهادئ… فتصل أبعد شرقًا", "desc": "تنحني بنما مثل حرف S، فمدخل القناة على المحيط الهادئ يقع نحو 36 كم شرق مدخلها على الأطلسي."},
 "ja": {"title": "太平洋に向かうと東に着く？パナマ運河の不思議", "desc": "パナマはS字に曲がっているため、運河の太平洋側の入口は大西洋側より約36km東にある。"}}
CUT = [1, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-011-panama-canal", title=META["title"], seed=211,
      music=[(0, "curious"), (5, "wonder")], emphasis={"east", "Pacific", "Atlantic", "southeast", "S"})

"""A LANDLOCKED COUNTRY WITH A NAVY. Atlas of Why (Short).

Facts: Bolivia lost its Pacific coast to Chile in the War of the Pacific (1879-1884); it still maintains a navy
(Armada Boliviana) that operates on Lake Titicaca and its rivers; Titicaca, shared with Peru, lies at about 3,812 m
and is often called the highest navigable lake; Bolivia marks a Day of the Sea every 23 March (Wikipedia 'Bolivian
Navy', 'Lake Titicaca').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
TT = (-69.4, -15.85)
S = [
    ("Bolivia has no coastline. But it still has a navy.",
     {"cam": [(-60, -20, 1.2), (-65, -17, 2.4)], "move": 2.2, "hl": {"BOL": (Y, 255)}, "text": [("pill", "NO COAST", 2.0, O)]}),
    ("It used to have a coast. In a war that ended in 1884, it lost its strip of Pacific shore to Chile.",
     {"cam": (-68, -21, 3.0), "hl": {"BOL": (Y, 255), "CHL": (R, 230)}, "lines": [([(-70.4, -21.5), (-70.6, -23.6)], O, 8, 1.6, 1.4)], "text": [("big", "1884", 0.8, None)]}),
    ("But it kept its navy. Its ships sail on rivers, and on Lake Titicaca, high in the Andes.",
     {"cam": (-69.4, -15.9, 6.0), "hl": {"BOL": (Y, 255), "PER": (G, 200)}, "dots": [(*TT, B, 0.6)], "labels": [(-69.4, -15.1, "Lake Titicaca", 1.0)]}),
    ("Titicaca sits about three thousand eight hundred meters above sea level. It's often called the highest navigable lake in the world.",
     {"cam": (-69.4, -15.9, 7.0), "hl": {"BOL": (Y, 255), "PER": (G, 200)}, "dots": [(*TT, B, 0.0)], "text": [("big", "3,812 m", 0.8, B), ("sub", "above sea level", 1.1, None)]}),
    ("Every year on the twenty-third of March, Bolivia marks the Day of the Sea, and says it still wants its coast back.",
     {"cam": (-68, -21, 2.6), "hl": {"BOL": (Y, 255), "CHL": (R, 230)}, "text": [("pill", "23 MARCH: DAY OF THE SEA", 1.0, B)]}),
    ("Should a country without a sea have a navy?",
     {"cam": [(-65, -17, 2.4), (-60, -20, 1.2)], "move": 2.0, "hl": {"BOL": (Y, 255)}, "text": [("title", "A NAVY WITH NO SEA", 0.2, Y)]}),
]
META = {"title": "This Country Has No Coast but Has a Navy",
        "desc": "Bolivia lost its Pacific coast to Chile in the War of the Pacific (1879-1884), but it kept its navy. Its ships patrol rivers and Lake Titicaca, about 3,812 meters up in the Andes, and every 23 March it marks the Day of the Sea.",
        "sources": "Wikipedia ('Bolivian Navy', 'Lake Titicaca', 'War of the Pacific').",
        "tags": ["bolivia", "bolivian navy", "lake titicaca", "landlocked", "war of the pacific", "chile", "geography"],
        "cover": {"line": 2, "off": 3.2, "text": ["NO SEA.", "STILL A NAVY."], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Un país sin costa que tiene armada", "desc": "Bolivia perdió su costa en 1884, pero mantiene su armada en el lago Titicaca.",
        "lines": ["Bolivia no tiene costa. Pero aun así tiene una armada.", "Antes sí tenía costa. En una guerra que terminó en 1884, perdió su franja del Pacífico ante Chile.", "Pero mantuvo su armada. Sus barcos navegan por ríos, y por el lago Titicaca, en lo alto de los Andes.", "El Titicaca está a unos tres mil ochocientos metros sobre el nivel del mar. Se le suele llamar el lago navegable más alto del mundo.", "Cada veintitrés de marzo, Bolivia celebra el Día del Mar, y dice que todavía quiere recuperar su costa.", "¿Debería tener armada un país sin mar?"]},
 "pt": {"title": "Um país sem litoral que tem marinha", "desc": "A Bolívia perdeu seu litoral em 1884, mas mantém sua marinha no Lago Titicaca.",
        "lines": ["A Bolívia não tem litoral. Mas mesmo assim tem uma marinha.", "Ela já teve litoral. Numa guerra que terminou em 1884, perdeu sua faixa do Pacífico para o Chile.", "Mas manteve a marinha. Seus barcos navegam em rios, e no Lago Titicaca, no alto dos Andes.", "O Titicaca fica a cerca de três mil e oitocentos metros acima do nível do mar. Costuma ser chamado de lago navegável mais alto do mundo.", "Todo dia vinte e três de março, a Bolívia celebra o Dia do Mar, e diz que ainda quer seu litoral de volta.", "Um país sem mar deveria ter marinha?"]},
 "hi": {"title": "बिना समुद्र तट वाला देश, जिसके पास नौसेना है", "desc": "बोलीविया ने 1884 में अपना समुद्र तट खो दिया, पर उसकी नौसेना टिटिकाका झील पर है।",
        "lines": ["बोलीविया के पास कोई समुद्र तट नहीं है। फिर भी उसके पास नौसेना है।", "पहले उसके पास समुद्र तट था। अठारह सौ चौरासी में ख़त्म हुए एक युद्ध में उसने प्रशांत का अपना तट चिली के हाथों खो दिया।", "लेकिन उसने अपनी नौसेना रखी। उसके जहाज़ नदियों पर, और एंडीज़ में ऊँचाई पर बसी टिटिकाका झील पर चलते हैं।", "टिटिकाका समुद्र तल से लगभग तीन हज़ार आठ सौ मीटर ऊपर है। इसे अक्सर दुनिया की सबसे ऊँची नौगम्य झील कहा जाता है।", "हर साल तेईस मार्च को बोलीविया समुद्र दिवस मनाता है, और कहता है कि उसे अपना तट वापस चाहिए।", "क्या बिना समुद्र वाले देश के पास नौसेना होनी चाहिए?"]},
 "id": {"title": "Negara Tanpa Pantai yang Punya Angkatan Laut", "desc": "Bolivia kehilangan pantainya pada 1884, tapi angkatan lautnya tetap ada di Danau Titicaca.",
        "lines": ["Bolivia tidak punya pantai. Tapi tetap punya angkatan laut.", "Dulu ia punya pantai. Dalam perang yang berakhir pada 1884, ia kehilangan pesisir Pasifiknya kepada Chili.", "Tapi angkatan lautnya tetap ada. Kapalnya berlayar di sungai, dan di Danau Titicaca, tinggi di Pegunungan Andes.", "Titicaca berada sekitar tiga ribu delapan ratus meter di atas permukaan laut. Sering disebut danau yang bisa dilayari tertinggi di dunia.", "Setiap tanggal dua puluh tiga Maret, Bolivia memperingati Hari Laut, dan menyatakan masih ingin pantainya kembali.", "Perlukah negara tanpa laut punya angkatan laut?"]},
 "fr": {"title": "Un pays sans côte qui a une marine", "desc": "La Bolivie a perdu sa côte en 1884 mais garde une marine sur le lac Titicaca."},
 "de": {"title": "Ein Land ohne Küste, aber mit Marine", "desc": "Bolivien verlor 1884 seine Küste, hat aber noch eine Marine auf dem Titicacasee."},
 "ar": {"title": "دولة بلا ساحل ولديها بحرية", "desc": "فقدت بوليفيا ساحلها عام 1884 لكنها تحتفظ ببحرية في بحيرة تيتيكاكا."},
 "ja": {"title": "海がないのに海軍がある国", "desc": "ボリビアは1884年に海岸線を失ったが、チチカカ湖で海軍を維持している。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-044-bolivia-navy", title=META["title"], seed=244, music=[(0, "curious"), (3, "drive")], emphasis={"Bolivia", "navy", "Titicaca", "coast"})

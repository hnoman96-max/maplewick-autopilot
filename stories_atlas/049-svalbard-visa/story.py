"""ANYONE CAN LIVE ON SVALBARD. Atlas of Why (Short).

Facts: under the Svalbard Treaty (signed 1920, in force 1925), citizens of the treaty's signatory countries have equal
rights to live and work there; Norway does not require a visa or residence permit for Svalbard itself (though
travel goes through mainland Norway, inside Schengen), but residents must be able to support themselves
(Governor of Svalbard; Wikipedia 'Svalbard Treaty'); Longyearbyen has about 2,500 residents; polar bears live on
the islands, so people are advised to carry protection outside the settlements.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
LYB = (15.63, 78.22)
S = [
    ("There's a place in the Arctic where people from dozens of countries can move without a visa or a work permit.",
     {"cam": [(10, 65, 1.2), (17, 78.5, 3.4)], "move": 2.2, "hl": {"NOR": (B, 255)}, "snow": True}),
    ("It's Svalbard, a group of islands halfway between Norway and the North Pole.",
     {"cam": (17, 78.5, 3.0), "hl": {"NOR": (B, 255)}, "dots": [(*LYB, Y, 0.6)], "labels": [(20.0, 80.5, "Svalbard", 0.8)], "snow": True}),
    ("A treaty from 1920 made it part of Norway, but gave every country that signed it equal rights to live and work there.",
     {"cam": (17, 78.5, 3.0), "hl": {"NOR": (B, 255)}, "dots": [(*LYB, Y, 0.0)], "snow": True, "text": [("big", "1920", 0.6, None), ("sub", "the Svalbard Treaty", 1.0, Y)]}),
    ("The catch: you have to support yourself. There's no welfare safety net, and housing is hard to find.",
     {"cam": (15.6, 78.2, 8.0), "hl": {"NOR": (B, 255)}, "dots": [(*LYB, Y, 0.0)], "labels": [(15.63, 78.6, "Longyearbyen", 0.4)], "snow": True, "text": [("pill", "SUPPORT YOURSELF", 1.0, O)]}),
    ("And outside town, you share the islands with polar bears, so people are told to carry protection when they leave.",
     {"cam": (17, 78.5, 4.0), "hl": {"NOR": (W, 255)}, "snow": True, "text": [("pill", "POLAR BEAR COUNTRY", 1.4, R)]}),
    ("Would you move to Svalbard?",
     {"cam": [(17, 78.5, 3.0), (10, 65, 1.2)], "move": 2.0, "hl": {"NOR": (B, 255)}, "snow": True, "text": [("title", "NO VISA NEEDED", 0.2, Y)]}),
]
META = {"title": "The Arctic Islands Anyone Can Move To",
        "desc": "Under the 1920 Svalbard Treaty, citizens of the signatory countries have equal rights to live and work on Svalbard, and Norway requires no visa or residence permit for the islands themselves. The catch: you must support yourself, and you share the land with polar bears.",
        "sources": "Governor of Svalbard (Sysselmesteren); Wikipedia ('Svalbard Treaty', 'Svalbard').",
        "tags": ["svalbard", "svalbard treaty", "norway", "arctic", "longyearbyen", "polar bears", "geography"],
        "cover": {"line": 1, "off": 2.2, "text": ["NO VISA", "NEEDED HERE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Las islas árticas donde casi cualquiera puede vivir", "desc": "El Tratado de Svalbard de 1920 da a sus firmantes igual derecho a vivir y trabajar allí.",
        "lines": ["Hay un lugar en el Ártico donde gente de decenas de países puede mudarse sin visado ni permiso de trabajo.", "Es Svalbard, un grupo de islas a medio camino entre Noruega y el Polo Norte.", "Un tratado de 1920 lo hizo parte de Noruega, pero dio a todos los países firmantes el mismo derecho a vivir y trabajar allí.", "El truco: tienes que mantenerte solo. No hay red de ayudas sociales, y encontrar vivienda es difícil.", "Y fuera del pueblo compartes las islas con osos polares, así que se recomienda llevar protección al salir.", "¿Te mudarías a Svalbard?"]},
 "pt": {"title": "As ilhas do Ártico onde quase qualquer um pode morar", "desc": "O Tratado de Svalbard, de 1920, dá aos signatários o mesmo direito de morar e trabalhar lá.",
        "lines": ["Existe um lugar no Ártico onde pessoas de dezenas de países podem se mudar sem visto nem permissão de trabalho.", "É Svalbard, um grupo de ilhas no meio do caminho entre a Noruega e o Polo Norte.", "Um tratado de 1920 fez dele parte da Noruega, mas deu a todos os países signatários o mesmo direito de morar e trabalhar lá.", "O porém: você tem que se sustentar. Não há rede de assistência social, e é difícil achar moradia.", "E fora da cidade você divide as ilhas com ursos-polares, então as pessoas são orientadas a levar proteção ao sair.", "Você se mudaria para Svalbard?"]},
 "hi": {"title": "आर्कटिक के द्वीप जहाँ कोई भी जाकर रह सकता है", "desc": "1920 की स्वालबार्ड संधि हस्ताक्षरकर्ता देशों के लोगों को वहाँ रहने और काम करने का बराबर अधिकार देती है।",
        "lines": ["आर्कटिक में एक जगह है जहाँ दर्जनों देशों के लोग बिना वीज़ा या वर्क परमिट के जाकर बस सकते हैं।", "यह है स्वालबार्ड, नॉर्वे और उत्तरी ध्रुव के बीच आधे रास्ते पर द्वीपों का एक समूह।", "उन्नीस सौ बीस की एक संधि ने इसे नॉर्वे का हिस्सा बनाया, लेकिन हस्ताक्षर करने वाले हर देश को वहाँ रहने और काम करने का बराबर हक़ दिया।", "शर्त यह है: आपको ख़ुद अपना ख़र्च उठाना होगा। वहाँ कोई सरकारी मदद नहीं है, और घर मिलना मुश्किल है।", "और शहर के बाहर आप ध्रुवीय भालुओं के साथ रहते हैं, इसलिए बाहर निकलते समय सुरक्षा साथ रखने की सलाह दी जाती है।", "क्या आप स्वालबार्ड में जाकर रहेंगे?"]},
 "id": {"title": "Pulau Arktik yang Bisa Ditinggali Siapa Saja", "desc": "Perjanjian Svalbard 1920 memberi warga negara penandatangan hak yang sama untuk tinggal dan bekerja di sana.",
        "lines": ["Ada tempat di Arktik di mana orang dari puluhan negara bisa pindah tanpa visa atau izin kerja.", "Itulah Svalbard, gugusan pulau di tengah jalan antara Norwegia dan Kutub Utara.", "Perjanjian tahun 1920 menjadikannya bagian Norwegia, tapi memberi setiap negara penandatangan hak yang sama untuk tinggal dan bekerja di sana.", "Syaratnya: kamu harus menghidupi dirimu sendiri. Tidak ada jaring pengaman sosial, dan tempat tinggal sulit dicari.", "Dan di luar kota, kamu berbagi pulau dengan beruang kutub, jadi orang disarankan membawa perlindungan saat keluar.", "Maukah kamu pindah ke Svalbard?"]},
 "fr": {"title": "Les îles arctiques où l'on peut s'installer sans visa", "desc": "Le traité du Svalbard (1920) donne aux ressortissants des pays signataires le droit d'y vivre et d'y travailler."},
 "de": {"title": "Die arktischen Inseln, auf die fast jeder ziehen darf", "desc": "Der Spitzbergenvertrag von 1920 gibt Bürgern der Vertragsstaaten gleiche Rechte, dort zu leben und zu arbeiten."},
 "ar": {"title": "جزر القطب الشمالي التي يمكن لأي شخص العيش فيها", "desc": "تمنح معاهدة سفالبارد لعام 1920 مواطني الدول الموقعة حق العيش والعمل هناك."},
 "ja": {"title": "ビザなしで住める北極の島々", "desc": "1920年のスバールバル条約により、締約国の国民は誰でもそこで暮らし働く権利を持つ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-049-svalbard-visa", title=META["title"], seed=249, music=[(0, "wonder"), (3, "curious")], emphasis={"Svalbard", "visa", "treaty", "polar"})

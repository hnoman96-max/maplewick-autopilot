"""The AMAZON Once Flowed the Other Way. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Rivers in the Amazon basin once flowed west; Andean uplift blocked them, water pooled in a mega-wetland (Pebas), and the Amazon turned east roughly ten million years ago; exact timing is debated (Pesquisa FAPESP; UNC Endeavors; Science News).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R, W = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b", "#ffffff"


def lat(y, a, b, at=0.3, dur=1.4, col=Y):
    """latitude line from longitude a to b"""
    return ([(a + (b - a) * i / 40, y) for i in range(41)], col, 7, at, dur)


def lon(x, a, b, at=0.3, dur=1.4, col=Y):
    """longitude line from latitude a to b"""
    return ([(x, a + (b - a) * i / 40) for i in range(41)], col, 7, at, dur)


from maps import Geo  # noqa: E402
AMZ = [(float(a), float(b)) for n, r in Geo.get().rivers if n == "Amazonas" for a, b in __import__("numpy").degrees(r)][::-1] + [(-51.6, -0.9), (-50.6, -0.2), (-49.8, 0.2)]
ANDES = [(-79, -6), (-77.5, -9.5), (-75, -12.5), (-72, -14.5), (-69, -16.5), (-67.5, -20)]
ANDN = [(-79, -6), (-78.8, -3), (-78, 0), (-76.5, 2.5), (-75.5, 5.5)]
S = [
 ("The Amazon once flowed the other way.", {"arrow": (B, O), "flat": {"cam": (-62, -5, 1500)}, "hl": {"BRA": (G, 215), "PER": (Y, 200), "COL": (Y, 200), "ECU": (Y, 200)}, "lines": [(AMZ[::-1], B, 16, 0.3, 1.8)], "dots": [(*AMZ[-1], W, 0.0)]}),
 ("Today, it runs east, from the Andes to the Atlantic Ocean.", {"arrow": (B, O), "flat": {"cam": (-62, -4, 1500)}, "hl": {"BRA": (G, 215), "PER": (Y, 200), "COL": (Y, 200), "ECU": (Y, 200)}, "lines": [(AMZ, B, 16, 0.4, 2.0)], "text": [("pill", "TODAY: EAST", 0.8, B)]}),
 ("But scientists think that millions of years ago, the rivers here ran west instead.", {"arrow": (B, O), "flat": {"cam": (-63, -5, 1500)}, "hl": {"BRA": (G, 215), "PER": (Y, 200), "COL": (Y, 200), "ECU": (Y, 200)}, "lines": [(AMZ[::-1], O, 16, 1.6, 2.2)], "text": [("pill", "LONG AGO: WEST", 2.0, O)]}),
 ("Then the Andes rose up and blocked the way. The water spread into huge wetlands, until it found a way out to the east.", {"arrow": (B, O), "flat": {"cam": [(-72, -6, 2100), (-63, -5, 1500)], "move": 6.0}, "hl": {"BRA": (G, 215), "PER": (Y, 200), "COL": (Y, 200), "ECU": (Y, 200)}, "lines": [(ANDES, R, 26, 0.3, 1.2), (ANDN, R, 26, 0.3, 1.2), (AMZ, B, 16, 4.6, 1.8)], "text": [("pill", "THE ANDES RISE", 0.6, R)]}),
 ("That was roughly ten million years ago. Can you imagine a river turning around?", {"cam": [(-62, -4, 2.2), (-58, -5, 1.0)], "move": 3.0, "hl": {"BRA": (G, 215)}, "lines": [(AMZ, B, 12, 0.0, 0.1)], "text": [("title", "THE RIVER TURNED", 0.1, Y)]}),
]
META = {'title': 'The AMAZON Once Flowed the Other Way', 'desc': 'Scientists think rivers in the Amazon basin once ran west. When the Andes rose, the water was blocked, spread into huge wetlands, and later drained east to the Atlantic, roughly ten million years ago. The exact timing is still debated.', 'sources': "Pesquisa FAPESP ('Distant past of a great river'); UNC Endeavors; Science News.", 'tags': ['amazon', 'river', 'andes', 'south america', 'geology'], 'cover': {'line': 2, 'off': 3.6, 'text': ['THE AMAZON FLOWED', 'BACKWARDS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El AMAZONAS fluía en sentido contrario', 'desc': 'Hace millones de años, los ríos de aquí corrían hacia el oeste.', 'lines': ['El Amazonas fluía antes en sentido contrario.', 'Hoy corre hacia el este, de los Andes al océano Atlántico.', 'Pero los científicos creen que, hace millones de años, los ríos de aquí corrían hacia el oeste.', 'Luego se levantaron los Andes y cerraron el paso. El agua se extendió en enormes humedales, hasta que encontró una salida al este.', 'Eso fue hace unos diez millones de años. ¿Te imaginas un río que da la vuelta?']}, 'pt': {'title': 'O AMAZONAS já correu ao contrário', 'desc': 'Há milhões de anos, os rios daqui corriam para o oeste.', 'lines': ['O Amazonas já correu no sentido contrário.', 'Hoje ele corre para o leste, dos Andes até o oceano Atlântico.', 'Mas os cientistas acham que, há milhões de anos, os rios daqui corriam para o oeste.', 'Depois os Andes se ergueram e bloquearam o caminho. A água se espalhou em enormes áreas alagadas, até achar uma saída para o leste.', 'Isso foi há cerca de dez milhões de anos. Dá para imaginar um rio dando meia-volta?']}, 'hi': {'title': 'अमेज़न नदी कभी उल्टी बहती थी', 'desc': 'लाखों साल पहले यहाँ की नदियाँ पश्चिम की ओर बहती थीं।', 'lines': ['अमेज़न कभी दूसरी दिशा में बहती थी।', 'आज यह पूर्व की ओर बहती है, एंडीज़ से अटलांटिक महासागर तक।', 'लेकिन वैज्ञानिक मानते हैं कि लाखों साल पहले यहाँ की नदियाँ पश्चिम की ओर बहती थीं।', 'फिर एंडीज़ पर्वत उठे और रास्ता रुक गया। पानी विशाल दलदलों में फैल गया, जब तक उसे पूर्व की ओर रास्ता नहीं मिला।', 'यह लगभग एक करोड़ साल पहले हुआ। क्या आप किसी नदी के मुड़ जाने की कल्पना कर सकते हैं?']}, 'id': {'title': 'Sungai AMAZON Pernah Mengalir ke Arah Sebaliknya', 'desc': 'Jutaan tahun lalu, sungai di sini mengalir ke barat.', 'lines': ['Sungai Amazon dulu mengalir ke arah sebaliknya.', 'Sekarang sungai ini mengalir ke timur, dari Andes ke Samudra Atlantik.', 'Tapi para ilmuwan menduga jutaan tahun lalu, sungai-sungai di sini mengalir ke barat.', 'Lalu Pegunungan Andes naik dan menutup jalannya. Air menyebar menjadi rawa raksasa, sampai menemukan jalan keluar ke timur.', 'Itu kira-kira sepuluh juta tahun lalu. Bisa bayangkan sungai berbalik arah?']}, 'fr': {'title': "L'AMAZONE coulait autrefois dans l'autre sens", 'desc': "L'AMAZONE coulait autrefois dans l'autre sens."}, 'de': {'title': 'Der AMAZONAS floss früher in die andere Richtung', 'desc': 'Der AMAZONAS floss früher in die andere Richtung.'}, 'ar': {'title': 'كان نهر الأمازون يجري في الاتجاه المعاكس', 'desc': 'كان نهر الأمازون يجري في الاتجاه المعاكس.'}, 'ja': {'title': 'アマゾン川は昔、逆向きに流れていた', 'desc': 'アマゾン川は昔、逆向きに流れていた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-103-amazon-backwards", title=META["title"], seed=303, music=[(0, "wonder"), (3, "drive")], emphasis={"Amazon", "west", "Andes", "blocked"})

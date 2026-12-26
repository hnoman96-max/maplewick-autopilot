"""TOKYO and Tehran Are on the Same Latitude. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Tokyo 35.68 N; Tehran 35.69 N; Athens 37.98 N; Rome 41.90 N; Madrid 40.42 N; Beijing 39.90 N; Seoul 37.57 N (city coordinates).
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


TOK, TEH, ATH, ROM, MAD = (139.69, 35.68), (51.39, 35.69), (23.73, 37.98), (12.48, 41.9), (-3.7, 40.42)
S = [
 ("Tokyo and Tehran are on almost exactly the same latitude.", {"flat": {"cam": (95, 34, 500)}, "hl": {"JPN": (R, 235), "IRN": (G, 235)}, "dots": [(*TOK, Y, 0.0), (*TEH, Y, 0.0)], "labels": [(133, 38, "Tokyo", 0.1), (55, 38, "Tehran", 0.1)], "lines": [lat(35.68, 139.69, 51.39, 0.4, 2.0)]}),
 ("They're more than seven thousand kilometers apart, but the difference north to south is only about one kilometer.", {"flat": {"cam": (95, 34, 500)}, "hl": {"JPN": (R, 235), "IRN": (G, 235)}, "dots": [(*TOK, Y, 0.0), (*TEH, Y, 0.0)], "lines": [lat(35.68, 139.69, 51.39, 0.0, 0.01)], "text": [("big", "35.7° N", 0.6, Y), ("sub", "both cities", 1.0, None)]}),
 ("Keep following that line west, and you pass south of Athens, Rome and Madrid.", {"flat": {"cam": [(45, 37, 800), (12, 38, 1300)], "move": 3.4}, "dots": [(*ATH, B, 1.6), (*ROM, B, 2.4), (*MAD, B, 3.0)], "labels": [(*ATH, "Athens", 1.7), (*ROM, "Rome", 2.5), (*MAD, "Madrid", 3.1)], "lines": [lat(35.68, 60, -8, 0.0, 3.0)]}),
 ("So Tokyo is further south than every one of those sunny European capitals.", {"flat": {"cam": (68, 38, 400)}, "hl": {"JPN": (R, 235), "GRC": (B, 230), "ITA": (B, 230), "ESP": (B, 230)}, "dots": [(*TOK, Y, 0.0)], "lines": [lat(35.68, 139.69, -8, 0.0, 0.6)], "text": [("pill", "TOKYO IS FURTHER SOUTH", 1.0, Y)]}),
 ("Did you expect that?", {"cam": [(110, 36, 1.8), (90, 25, 1.0)], "move": 2.2, "hl": {"JPN": (R, 235), "IRN": (G, 235)}, "dots": [(*TOK, Y, 0.0), (*TEH, Y, 0.0)], "text": [("title", "SAME LINE", 0.1, Y)]}),
]
META = {'title': 'TOKYO and Tehran Are on the Same Latitude', 'desc': 'Tokyo and Tehran both sit at about 35.7 degrees north. Follow that line west and it passes south of Athens, Rome and Madrid, so Tokyo is further south than all three.', 'sources': 'City coordinates.', 'tags': ['tokyo', 'tehran', 'latitude', 'japan', 'iran', 'map facts'], 'cover': {'line': 1, 'off': 2.0, 'text': ['TOKYO = TEHRAN', 'SAME LATITUDE'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'TOKIO y Teherán están en la misma latitud', 'desc': 'Ambas están a unos 35,7° norte.', 'lines': ['Tokio y Teherán están casi exactamente en la misma latitud.', 'Las separan más de siete mil kilómetros, pero la diferencia de norte a sur es de solo un kilómetro, más o menos.', 'Sigue esa línea hacia el oeste y pasas al sur de Atenas, Roma y Madrid.', 'Así que Tokio está más al sur que todas esas soleadas capitales europeas.', '¿Te lo esperabas?']}, 'pt': {'title': 'TÓQUIO e Teerã ficam na mesma latitude', 'desc': 'As duas ficam a cerca de 35,7° norte.', 'lines': ['Tóquio e Teerã ficam quase exatamente na mesma latitude.', 'Elas estão a mais de sete mil quilômetros uma da outra, mas a diferença de norte a sul é de apenas cerca de um quilômetro.', 'Siga essa linha para oeste e você passa ao sul de Atenas, Roma e Madri.', 'Então Tóquio fica mais ao sul que todas essas capitais europeias ensolaradas.', 'Você esperava por isso?']}, 'hi': {'title': 'टोक्यो और तेहरान एक ही अक्षांश पर हैं', 'desc': 'दोनों लगभग 35.7° उत्तर पर हैं।', 'lines': ['टोक्यो और तेहरान लगभग ठीक एक ही अक्षांश पर हैं।', 'वे सात हज़ार किलोमीटर से ज़्यादा दूर हैं, लेकिन उत्तर-दक्षिण का अंतर सिर्फ़ लगभग एक किलोमीटर है।', 'उस रेखा पर पश्चिम की ओर चलते रहें, तो आप एथेंस, रोम और मैड्रिड के दक्षिण से गुज़रेंगे।', 'यानी टोक्यो यूरोप की उन सभी धूप वाली राजधानियों से दक्षिण में है।', 'क्या आपको इसकी उम्मीद थी?']}, 'id': {'title': 'TOKYO dan Teheran Berada di Garis Lintang yang Sama', 'desc': 'Keduanya sekitar 35,7° utara.', 'lines': ['Tokyo dan Teheran berada hampir tepat di garis lintang yang sama.', 'Jarak keduanya lebih dari tujuh ribu kilometer, tapi selisih utara-selatannya hanya sekitar satu kilometer.', 'Ikuti garis itu ke barat, dan kamu melewati selatan Athena, Roma, dan Madrid.', 'Jadi Tokyo lebih ke selatan daripada semua ibu kota Eropa yang cerah itu.', 'Apakah kamu menduganya?']}, 'fr': {'title': 'TOKYO et Téhéran sont à la même latitude', 'desc': 'TOKYO et Téhéran sont à la même latitude.'}, 'de': {'title': 'TOKIO und Teheran liegen auf demselben Breitengrad', 'desc': 'TOKIO und Teheran liegen auf demselben Breitengrad.'}, 'ar': {'title': 'طوكيو وطهران على خط العرض نفسه', 'desc': 'طوكيو وطهران على خط العرض نفسه.'}, 'ja': {'title': '東京とテヘランは同じ緯度にある', 'desc': '東京とテヘランは同じ緯度にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-092-tokyo-tehran", title=META["title"], seed=292, music=[(0, "wonder"), (2, "curious")], emphasis={"Tokyo", "Tehran", "latitude", "south"})

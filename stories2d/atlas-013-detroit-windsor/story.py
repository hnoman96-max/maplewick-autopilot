"""DRIVE SOUTH FROM DETROIT AND YOU'LL REACH CANADA. Atlas of Why (Short).

Facts: Windsor, Ontario lies across the Detroit River, directly south of downtown Detroit; Windsor is Canada's
southernmost city (Canadian Encyclopedia; Wikipedia "Windsor, Ontario"); one of the very few places where you go
south to enter Canada (Wikivoyage). Southern Ontario lies between Lakes Huron, Erie and Ontario. The Ambassador
Bridge is described as the busiest international crossing in North America by trade volume (Wikipedia
"Ambassador Bridge").
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
HL = {"USA": (B, 210), "CAN": (R, 210)}
DET, WIN = (-83.05, 42.33), (-83.02, 42.30)
PIN = (-83.03, 42.31)
LBL = [(-83.05, 43.05, "Detroit (USA)", 0.3), (-82.95, 41.55, "Windsor (Canada)", 1.2)]
S = [
    ("Drive south from Detroit, and you'll end up in Canada.",
     {"cam": [(-90, 45, 2.0), (-82.95, 42.3, 14.0)], "move": 2.6, "hl": HL,
      "dots": [(*PIN, Y, 2.4)]}),
    ("Detroit sits on the Detroit River. And right across the water is the Canadian city of Windsor, Ontario.",
     {"cam": (-82.95, 42.3, 14.0), "hl": HL, "dots": [(*PIN, Y, 0.2)], "labels": LBL}),
    ("But Windsor isn't to the north. It's to the south.",
     {"cam": (-82.95, 42.3, 14.0), "hl": HL, "dots": [(*PIN, Y, 0.0)], "labels": [(a, b, n, 0.0) for a, b, n, _ in LBL], "text": [("big", "\u2193 SOUTH", 0.6, Y), ("sub", "to Canada", 0.9, None)]}),
    ("Here, Canada dips far down between the Great Lakes, Huron and Erie.",
     {"cam": [(-82.95, 42.3, 14.0), (-81.5, 43.5, 9.0)], "move": 2.4, "hl": HL,
      "labels": [(-82.2, 44.6, "Lake Huron", 1.6), (-81.2, 42.2, "Lake Erie", 2.2)]}),
    ("The border follows the river sideways, so this part of Canada ends up below Detroit.",
     {"cam": (-82.95, 42.3, 14.0), "hl": HL, "dots": [(*PIN, Y, 0.0)], "labels": [(a, b, n, 0.0) for a, b, n, _ in LBL], "text": [("pill", "BORDER RIVER", 0.4, Y)]}),
    ("Windsor is Canada's southernmost city.",
     {"cam": (-82.95, 42.3, 14.0), "hl": {"CAN": (R, 230), "USA": (B, 200)}, "dots": [(*PIN, Y, 0.0)], "labels": [(-82.95, 41.55, "Windsor", 0.2)],
      "text": [("title", "SOUTHERNMOST CITY", 0.5, R)]}),
    ("It's one of the very few places where you go south to enter Canada.",
     {"cam": (-82.95, 42.3, 14.0), "hl": HL, "dots": [(*PIN, Y, 0.0)], "labels": [(a, b, n, 0.0) for a, b, n, _ in LBL], "text": [("pill", "USA \u2193 CANADA", 0.4, Y)]}),
    ("And the bridge between them, the Ambassador Bridge, carries more trade than almost any other border crossing in North America.",
     {"cam": (-82.95, 42.3, 16.0), "hl": HL, "dots": [(-83.07, 42.31, Y, 0.4)], "labels": [(-83.07, 42.5, "Ambassador Bridge", 0.6)]}),
    ("Did you know Canada could be south of the United States?",
     {"cam": [(-82.95, 42.3, 14.0), (-90, 45, 2.0)], "move": 2.2, "hl": HL, "text": [("title", "CANADA IS SOUTH?", 0.2, Y)]}),
]
META = {"title": "Drive SOUTH From Detroit and You Reach Canada",
        "desc": "Windsor, Ontario sits across the Detroit River directly south of downtown Detroit. Southern Ontario dips down between Lakes Huron and Erie, so Windsor is Canada's southernmost city and one of the few places you go south to enter Canada.",
        "sources": "The Canadian Encyclopedia, 'Windsor'; Wikipedia, 'Windsor, Ontario' and 'Ambassador Bridge'; Wikivoyage, 'Windsor (Ontario)'.",
        "tags": ["detroit", "windsor", "canada", "michigan", "ontario", "ambassador bridge", "map illusion"],
        "cover": {"line": 2, "off": 1.5, "text": ["CANADA IS", "SOUTH OF THE USA?"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Conduce hacia el SUR desde Detroit y llegarás a Canadá", "desc": "Windsor, Ontario, está al otro lado del río Detroit, justo al sur del centro de Detroit: es la ciudad más austral de Canadá.",
        "lines": ["Conduce hacia el sur desde Detroit y terminarás en Canadá.", "Detroit está a orillas del río Detroit. Y justo al otro lado del agua está la ciudad canadiense de Windsor, Ontario.", "Pero Windsor no está al norte. Está al sur.", "Aquí, Canadá baja mucho entre los Grandes Lagos, el Hurón y el Erie.", "La frontera sigue el río de lado, así que esta parte de Canadá queda por debajo de Detroit.", "Windsor es la ciudad más austral de Canadá.", "Es uno de los poquísimos lugares donde vas hacia el sur para entrar en Canadá.", "Y el puente entre ambas, el Ambassador Bridge, mueve más comercio que casi cualquier otro paso fronterizo de Norteamérica.", "¿Sabías que Canadá podía estar al sur de Estados Unidos?"]},
 "pt": {"title": "Dirija para o SUL a partir de Detroit e chegue ao Canadá", "desc": "Windsor, Ontário, fica do outro lado do rio Detroit, bem ao sul do centro de Detroit: é a cidade mais ao sul do Canadá.",
        "lines": ["Dirija para o sul a partir de Detroit e você vai parar no Canadá.", "Detroit fica às margens do rio Detroit. E bem do outro lado da água está a cidade canadense de Windsor, em Ontário.", "Mas Windsor não fica ao norte. Fica ao sul.", "Aqui, o Canadá desce bastante entre os Grandes Lagos, o Huron e o Erie.", "A fronteira segue o rio de lado, então esta parte do Canadá fica abaixo de Detroit.", "Windsor é a cidade mais ao sul do Canadá.", "É um dos pouquíssimos lugares onde você vai para o sul para entrar no Canadá.", "E a ponte entre elas, a Ambassador Bridge, movimenta mais comércio do que quase qualquer outra travessia de fronteira da América do Norte.", "Você sabia que o Canadá podia ficar ao sul dos Estados Unidos?"]},
 "hi": {"title": "डेट्रॉइट से दक्षिण जाइए, और पहुँच जाइए कनाडा", "desc": "विंडसर, ओंटारियो, डेट्रॉइट नदी के उस पार डेट्रॉइट के ठीक दक्षिण में है: यह कनाडा का सबसे दक्षिणी शहर है।",
        "lines": ["डेट्रॉइट से दक्षिण की ओर गाड़ी चलाइए, और आप कनाडा पहुँच जाएँगे।", "डेट्रॉइट, डेट्रॉइट नदी के किनारे बसा है। और पानी के ठीक उस पार है कनाडा का शहर विंडसर, ओंटारियो।", "लेकिन विंडसर उत्तर में नहीं है। वह दक्षिण में है।", "यहाँ कनाडा ग्रेट लेक्स, ह्यूरन और ईरी, के बीच काफ़ी नीचे तक आता है।", "सीमा नदी के साथ बगल में चलती है, इसलिए कनाडा का यह हिस्सा डेट्रॉइट से नीचे रह जाता है।", "विंडसर कनाडा का सबसे दक्षिणी शहर है।", "यह उन गिनी-चुनी जगहों में से है जहाँ कनाडा जाने के लिए आपको दक्षिण जाना पड़ता है।", "और इनके बीच का पुल, एम्बेसडर ब्रिज, उत्तरी अमेरिका के लगभग किसी भी सीमा पार से ज़्यादा व्यापार ढोता है।", "क्या आप जानते थे कि कनाडा अमेरिका के दक्षिण में भी हो सकता है?"]},
 "id": {"title": "Berkendara ke SELATAN dari Detroit, Sampai di Kanada", "desc": "Windsor, Ontario, berada di seberang Sungai Detroit, tepat di selatan pusat kota Detroit: kota paling selatan di Kanada.",
        "lines": ["Berkendara ke selatan dari Detroit, dan kamu akan sampai di Kanada.", "Detroit berada di tepi Sungai Detroit. Dan tepat di seberang air ada kota Kanada, Windsor, Ontario.", "Tapi Windsor tidak di utara. Windsor ada di selatan.", "Di sini, Kanada menjorok jauh ke bawah di antara Danau-Danau Besar, Huron dan Erie.", "Perbatasannya mengikuti sungai ke samping, jadi bagian Kanada ini berada di bawah Detroit.", "Windsor adalah kota paling selatan di Kanada.", "Ini salah satu dari sedikit tempat di mana kamu ke selatan untuk masuk ke Kanada.", "Dan jembatan di antara keduanya, Ambassador Bridge, mengangkut lebih banyak perdagangan daripada hampir semua penyeberangan perbatasan lain di Amerika Utara.", "Tahukah kamu Kanada bisa berada di selatan Amerika Serikat?"]},
 "fr": {"title": "Roulez vers le SUD depuis Detroit… et arrivez au Canada", "desc": "Windsor (Ontario) se trouve de l'autre côté de la rivière Détroit, juste au sud du centre de Detroit : c'est la ville la plus méridionale du Canada."},
 "de": {"title": "Von Detroit nach SÜDEN fahren und in Kanada ankommen", "desc": "Windsor (Ontario) liegt jenseits des Detroit River direkt südlich der Innenstadt von Detroit: Kanadas südlichste Stadt."},
 "ar": {"title": "اتجه جنوبًا من ديترويت… لتصل إلى كندا", "desc": "تقع وندسور في أونتاريو على الضفة الأخرى من نهر ديترويت، جنوب وسط ديترويت مباشرة، وهي أقصى مدينة كندية جنوبًا."},
 "ja": {"title": "デトロイトから南へ行くとカナダに着く", "desc": "オンタリオ州ウィンザーはデトロイト川を挟んでデトロイト中心部の真南にある。カナダ最南端の都市だ。"}}
CUT = [7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-013-detroit-windsor", title=META["title"], seed=213,
      music=[(0, "curious"), (5, "drive")], emphasis={"south", "Canada", "Windsor", "Detroit"})

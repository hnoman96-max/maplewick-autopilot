"""WHY RUSSIA IS SO BIG. Atlas of Why long-form (16:9). Render with FORCE_KOKORO=1 ATLAS_LANDSCAPE=1 (free voice, whole video).

Facts (checked 2026-12-21): Russia 17,098,242 km2 (~11.5% of Earth's ~149M km2 land); Canada 9,984,670 km2; 11 time
zones. Muscovy: Ivan III annexed Novgorod (1478) and ended Golden Horde overlordship (Great Stand on the Ugra, 1480);
Ivan IV took Kazan (1552) and Astrakhan (1556). Yermak's Cossacks, financed by the Stroganovs, crossed the Urals and
defeated the Khanate of Sibir (1582). Ivan Moskvitin reached the Sea of Okhotsk in 1639. Expansion followed river
systems linked by portages and was driven by the fur trade (yasak tribute). Treaty of Nerchinsk with Qing China,
1689; Treaties of Aigun (1858) and Peking (1860) gave Russia the Amur and Primorye; Vladivostok founded 1860.
St Petersburg founded 1703; Russian Empire proclaimed 1721. Bering's second Kamchatka expedition reached Alaska in
1741; Alaska sold to the US in 1867 for .2M. Trans-Siberian Railway built 1891-1916, ~9,289 km Moscow-Vladivostok.
USSR ~22.4M km2; dissolved 1991 into 15 states. Borders 14 countries (tied with China). Baikal deepest lake; Elbrus 5,642 m. Oymyakon -67.7 C (1933). West Siberian oil and gas; Yakutian diamonds (Mirny, Udachny). Tobolsk 1587, Tomsk 1604, Yakutsk 1632. Stolypin-era resettlement moved
millions east before WWI. Gold (Juneau 1880, Nome 1899) and oil (Prudhoe Bay 1968) in Alaska. Population ~144-146M (Rosstat); Bangladesh ~170M. Siberia (with the
Far East) ~3/4 of Russia's area; permafrost under ~65% of Russia. Sources: Britannica ('Russia', 'Siberia',
'Trans-Siberian Railroad', 'Alaska Purchase'); Wikipedia ('Russian conquest of Siberia', 'Treaty of Nerchinsk').
"""
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "engine_atlas"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))

from maps import PAL  # noqa: E402
from flat import continent  # noqa: E402
from scenes import render_spec  # noqa: E402

def gc(a, b, n=60):
    """great-circle points between (lon,lat) a and b"""
    import math
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    x1, y1, z1 = math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)
    x2, y2, z2 = math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2)
    d = math.acos(max(-1, min(1, x1 * x2 + y1 * y2 + z1 * z2)))
    out = []
    for k in range(n + 1):
        f = k / n
        A, Bc = math.sin((1 - f) * d) / math.sin(d), math.sin(f * d) / math.sin(d)
        x, y, z = A * x1 + Bc * x2, A * y1 + Bc * y2, A * z1 + Bc * z2
        out.append((math.degrees(math.atan2(y, x)), math.degrees(math.atan2(z, math.hypot(x, y)))))
    return out


SLUG = "atlas-L007-why-russia-is-so-big"
TITLE = "Why Russia Is So Big"
SEED = 307
MODEL = "eleven_turbo_v2_5"
VOICE_SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 0.88}
VOICES = {"nar": "cjVigY5qzO86Huf0OWal"}
CAPTION_STYLE = {"y": 1010, "hl": (255, 209, 102)}
EMPHASIS = set()
TAIL = 4.5

O, Y, B, G_, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
RU = {"RUS": (R, 230)}
MOSCOW, KAZAN, ASTRAKHAN = (37.62, 55.75), (49.11, 55.79), (48.03, 46.35)
TOBOLSK, YAKUTSK, OKHOTSK = (68.25, 58.2), (129.73, 62.03), (143.3, 59.36)
NERCHINSK, VLADIVOSTOK, SPB = (116.5, 52.0), (131.89, 43.12), (30.31, 59.94)
TRANSSIB = [(37.62, 55.75), (49.1, 56.3), (56.2, 58.0), (60.6, 56.84), (73.37, 54.98), (82.92, 55.03), (92.87, 56.01), (104.3, 52.29),
            (107.6, 51.83), (113.5, 52.03), (120.0, 52.9), (127.5, 50.27), (135.07, 48.48), (131.89, 43.12)]
SIBERIA = [(60, 68), (60, 55), (75, 50), (90, 50), (110, 50), (130, 45), (140, 48), (160, 60), (180, 66), (180, 72), (100, 78), (60, 72)]

S = []


def L(text, spec, pause=0.25):
    S.append((text, spec, pause))


def seg(a, b, col=Y, at=0.6, dur=2.0, w=6):
    return (gc(a, b), col, w, at, dur)


# ---------------------------------------------------------------- intro
L("Russia is the biggest country on Earth. By a very long way.",
  {"cam": [(20, 30, 0.9), (95, 60, 1.0)], "move": 4.0, "hl": RU})
L("It covers more than seventeen million square kilometers. That's about one ninth of all the land on the planet, and about one point seven times the size of Canada, the next biggest country.",
  {"cam": (95, 60, 1.0), "hl": dict(RU, CAN=(B, 230)), "text": [("big", "17.1M km\u00b2", 0.8, R), ("sub", "~1/9 of Earth's land", 1.2, None), ("pill", "CANADA: 9.98M", 6.0, B)]})
L("It stretches across eleven time zones. When people in the far east are getting up in the morning, people in the west are still finishing the evening before.",
  {"cam": (95, 60, 1.0), "hl": RU, "text": [("big", "11", 0.8, Y), ("sub", "time zones", 1.1, None)]})
L("It borders fourteen countries, tied with China for the most of any nation, and its coasts touch the Arctic and the Pacific, and reach the Atlantic through the Baltic and Black Seas.",
  {"cam": (80, 55, 1.0), "hl": dict(RU, NOR=(Y, 220), FIN=(Y, 220), EST=(Y, 220), LVA=(Y, 220), LTU=(Y, 220), POL=(Y, 220), BLR=(Y, 220), UKR=(Y, 220), GEO=(Y, 220), AZE=(Y, 220), KAZ=(Y, 220), CHN=(Y, 220), MNG=(Y, 220), PRK=(Y, 220)),
   "text": [("big", "14", 0.8, Y), ("sub", "neighbors", 1.1, None)]})
L("Inside its borders are the deepest lake on Earth, Lake Baikal, and Europe's highest mountain, Mount Elbrus.",
  {"cam": (80, 52, 1.3), "hl": {"RUS": (R, 160)}, "dots": [(108.0, 53.5, B, 0.6), (42.44, 43.35, W, 2.6)], "labels": [(108.0, 55.2, "Lake Baikal", 0.8), (42.44, 45.0, "Elbrus", 2.8)]})
L("But five hundred years ago, Russia was a small state around one city: Moscow. So how did it get this big?",
  {"cam": [(95, 60, 1.0), (38, 56, 3.0)], "move": 4.0, "dots": [(*MOSCOW, Y, 3.0)], "labels": [(37.62, 57.4, "Moscow", 3.2)], "text": [("title", "HOW DID IT GET SO BIG?", 5.0, Y)]})

# ---------------------------------------------------------------- 1. Muscovy
L("The story starts with the Grand Duchy of Moscow, often called Muscovy. For more than two centuries, the Russian princes had to pay tribute to the Mongols of the Golden Horde.",
  {"cam": (40, 55, 2.6), "dots": [(*MOSCOW, Y, 0.0)], "text": [("pill", "MUSCOVY", 1.0, Y), ("pill", "THE GOLDEN HORDE", 5.0, O)]})
L("By 1480, under Ivan the Third, Moscow had thrown off that rule. It had also swallowed its biggest rival, the city of Novgorod, with lands stretching up to the Arctic.",
  {"cam": (40, 58, 2.2), "dots": [(*MOSCOW, Y, 0.0), (31.27, 58.52, B, 3.6)], "labels": [(31.27, 60.0, "Novgorod", 3.8)], "text": [("big", "1480", 0.6, None)]})
L("Then, in the 1550s, Ivan the Fourth, known as Ivan the Terrible, conquered the khanates of Kazan and Astrakhan.",
  {"cam": (45, 52, 2.4), "dots": [(*MOSCOW, Y, 0.0), (*KAZAN, R, 1.6), (*ASTRAKHAN, R, 3.4)], "labels": [(49.11, 57.3, "Kazan", 1.8), (48.03, 44.8, "Astrakhan", 3.6)], "rivers": ["Volga"], "river_glow": 0.8})
L("That gave Moscow the whole length of the Volga River, all the way to the Caspian Sea. And it opened the door to the east.",
  {"cam": (48, 52, 2.4), "rivers": ["Volga"], "river_glow": 1.0, "dots": [(*MOSCOW, Y, 0.0), (*KAZAN, R, 0.0), (*ASTRAKHAN, R, 0.0)], "text": [("pill", "THE VOLGA", 0.8, B)]})

# ---------------------------------------------------------------- 2. Siberia
L("Beyond the Ural Mountains lay Siberia: a vast region of forest, tundra and frozen ground, bigger than the whole of the United States.",
  {"cam": [(50, 55, 2.0), (100, 62, 1.3)], "move": 4.0, "hl": RU, "poly": (SIBERIA, W, None, False), "text": [("title", "SIBERIA", 2.0, W)]})
L("In 1582, a band of Cossack fighters led by a man called Yermak crossed the Urals, paid for by a wealthy merchant family, the Stroganovs.",
  {"cam": (65, 58, 2.6), "hl": RU, "dots": [(*TOBOLSK, Y, 2.0)], "lines": [seg((56.2, 58.0), TOBOLSK, Y, 1.0, 2.0)], "text": [("big", "1582", 0.6, None), ("sub", "Yermak crosses the Urals", 1.0, Y)]})
L("They defeated the Khanate of Sibir, a remnant of the old Mongol empire. And after that, Russians pushed east at an astonishing speed.",
  {"cam": (68, 58, 3.0), "hl": RU, "dots": [(*TOBOLSK, R, 0.0)], "labels": [(68.25, 59.6, "Sibir", 0.6)]})
L("Siberia was not empty. Dozens of peoples lived there, such as the Khanty, the Evenks, and the Sakha, also called the Yakuts.",
  {"cam": (100, 62, 1.4), "hl": RU, "text": [("pill", "KHANTY", 2.0, B), ("pill", "EVENKS", 3.0, G_), ("pill", "SAKHA", 4.0, Y)]})
L("As the Cossacks advanced, they built small wooden forts along the rivers. Many grew into cities: Tobolsk in 1587, Tomsk in 1604, and Yakutsk in 1632.",
  {"cam": (100, 58, 1.5), "hl": {"RUS": (R, 160)}, "dots": [(*TOBOLSK, Y, 2.6), (84.95, 56.49, Y, 3.6), (*YAKUTSK, Y, 4.6)], "labels": [(68.25, 56.8, "Tobolsk 1587", 2.8), (84.95, 55.1, "Tomsk 1604", 3.8), (129.73, 60.6, "Yakutsk 1632", 4.8)]})
L("By 1639, less than sixty years later, they had reached the Pacific Ocean.",
  {"cam": [(68, 58, 1.6), (125, 60, 1.6)], "move": 4.0, "hl": RU, "lines": [(gc(TOBOLSK, YAKUTSK) + gc(YAKUTSK, OKHOTSK), Y, 7, 0.6, 3.6)], "dots": [(*OKHOTSK, B, 4.0)], "text": [("big", "1639", 4.0, None), ("sub", "the Pacific", 4.4, B)]})

L("That's a journey of thousands of kilometers, through forest, swamp and frozen ground, made mostly by boat and on foot.",
  {"cam": (110, 60, 1.4), "hl": RU, "lines": [(gc(TOBOLSK, YAKUTSK) + gc(YAKUTSK, OKHOTSK), Y, 7, 0.0, 0.01)], "text": [("pill", "BY BOAT AND ON FOOT", 1.4, Y)]})
# ---------------------------------------------------------------- 3. why so fast
L("How could a few thousand men cross an area that big, that fast? Three things made it possible.",
  {"cam": (100, 62, 1.3), "hl": RU, "text": [("title", "WHY SO FAST?", 0.8, Y)]})
L("The first was rivers. Siberia's giant rivers, the Ob, the Yenisey and the Lena, flow north to the Arctic. But their branches spread east and west, and come close to one another.",
  {"cam": (100, 62, 1.4), "hl": {"RUS": (R, 140)}, "rivers": ["Ob", "Irtysh", "Yenisey", "Lena"], "river_glow": 1.0, "text": [("pill", "1. RIVERS", 0.8, B)]})
L("By rowing up one river and dragging their boats a short way over land to the next, small groups could travel thousands of kilometers.",
  {"cam": (100, 62, 1.4), "hl": {"RUS": (R, 140)}, "rivers": ["Ob", "Irtysh", "Yenisey", "Lena"], "river_glow": 1.0, "lines": [(gc(TOBOLSK, YAKUTSK), Y, 6, 1.0, 3.0)]})
L("And in winter, the frozen rivers themselves became roads, for sledges pulled by horses and dogs.",
  {"cam": (100, 62, 1.4), "hl": {"RUS": (W, 200)}, "snow": True, "rivers": ["Ob", "Irtysh", "Yenisey", "Lena"], "river_glow": 1.0, "text": [("pill", "FROZEN RIVERS = ROADS", 1.4, B)]})
L("The second was fur. In Europe and China, furs like sable were worth a fortune. Siberia's forests were full of them, and the state collected furs as tribute from the peoples who lived there.",
  {"cam": (100, 62, 1.4), "hl": RU, "text": [("pill", "2. FUR", 0.8, Y), ("pill", "'SOFT GOLD'", 4.4, O)]})
L("Furs were so valuable that, for a time, they were one of the biggest sources of income for the Russian state.",
  {"cam": (100, 62, 1.4), "hl": RU, "text": [("pill", "FURS = STATE INCOME", 1.0, Y)]})
L("The third was that, across most of northern Asia, there were no large states strong enough to stop them. The Indigenous peoples of Siberia resisted, but they were spread thinly over enormous distances.",
  {"cam": (110, 62, 1.4), "hl": RU, "text": [("pill", "3. FEW STRONG RIVALS", 0.8, G_)]})
L("The one power that could stop them was China. In 1689, the Treaty of Nerchinsk drew a border between the two empires, and kept Russia out of the Amur valley for more than a century and a half.",
  {"cam": (118, 50, 2.4), "hl": dict(RU, CHN=(Y, 230)), "dots": [(*NERCHINSK, W, 1.0)], "labels": [(116.5, 53.4, "Nerchinsk", 1.2)], "text": [("big", "1689", 3.6, None), ("sub", "Treaty of Nerchinsk", 4.0, Y)]})

# ---------------------------------------------------------------- 4. empire
L("In the 1700s, Peter the Great turned Muscovy into the Russian Empire. He built a new capital on the Baltic Sea, Saint Petersburg, his window on Europe.",
  {"cam": (34, 58, 3.0), "hl": RU, "dots": [(*SPB, Y, 1.0)], "labels": [(30.31, 61.3, "St Petersburg", 1.2)], "text": [("big", "1703", 3.4, None)]})
L("Russia also sent the explorer Vitus Bering east. In 1741, Bering's expedition reached Alaska, and Russian fur traders followed.",
  {"cam": (-170, 60, 1.8), "hl": dict(RU, USA=(B, 200)), "lines": [seg((158.6, 53.0), (-140, 59.5), Y, 1.0, 3.0)], "text": [("big", "1741", 1.0, None), ("sub", "Alaska", 1.4, B)]})
L("Russian settlements in America lasted for decades. But they were far away and hard to defend. In 1867, Russia sold Alaska to the United States for seven point two million dollars.",
  {"cam": (-150, 62, 2.0), "hl": {"USA": (B, 230), "RUS": (R, 230)}, "text": [("big", "1867", 0.8, None), ("big", "$7.2M", 5.6, G_), ("sub", "Alaska sold to the US", 6.0, None)]})
L("Many Americans mocked the deal at the time. Later, gold and then oil were found in Alaska.",
  {"cam": (-150, 64, 2.2), "hl": {"USA": (B, 230)}, "text": [("pill", "GOLD", 2.6, Y), ("pill", "OIL", 3.6, O)]})
L("In the 1800s, the empire grew south instead. It took the Caucasus, the steppes of Kazakhstan, and the oasis cities of Central Asia.",
  {"cam": (60, 45, 1.8), "hl": dict(RU, KAZ=(O, 230), UZB=(O, 230), TKM=(O, 230), GEO=(O, 230), ARM=(O, 230), AZE=(O, 230)), "text": [("pill", "CAUCASUS", 1.0, O), ("pill", "CENTRAL ASIA", 3.6, O)]})
L("Each new border pushed Russia up against rival empires: the Ottomans, Persia, and in Central Asia, the British Empire in India.",
  {"cam": (55, 40, 1.6), "hl": dict(RU, TUR=(Y, 220), IRN=(G_, 220), IND=(B, 220), PAK=(B, 220)), "text": [("pill", "OTTOMANS", 1.6, Y), ("pill", "PERSIA", 3.0, G_), ("pill", "BRITISH INDIA", 5.0, B)]})
L("And in 1858 and 1860, while China was weakened by war, Russia took the lands north of the Amur and along the Pacific coast. There it founded the port of Vladivostok, which means 'ruler of the east'.",
  {"cam": (130, 47, 3.0), "hl": dict(RU, CHN=(Y, 220)), "rivers": ["Amur"], "river_glow": 1.0, "dots": [(*VLADIVOSTOK, Y, 4.6)], "labels": [(131.89, 41.7, "Vladivostok", 4.8)], "text": [("big", "1860", 0.8, None)]})

# ---------------------------------------------------------------- 5. railway
L("Holding all of this together was a problem of distance. Crossing Siberia by road could take months.",
  {"cam": (100, 58, 1.2), "hl": RU, "text": [("pill", "MONTHS TO CROSS", 1.6, O)]})
L("So in 1891, Russia began building the Trans-Siberian Railway. Finished in 1916, it runs about nine thousand three hundred kilometers from Moscow to Vladivostok, the longest railway line in the world.",
  {"cam": (90, 55, 1.2), "hl": {"RUS": (R, 160)}, "lines": [(TRANSSIB, Y, 7, 1.6, 6.0)], "dots": [(*MOSCOW, Y, 1.6), (*VLADIVOSTOK, Y, 7.6)], "text": [("big", "~9,300 km", 7.6, Y), ("sub", "Moscow to Vladivostok", 8.0, None)]})
L("The railway helped millions of settlers move east, to farm the southern edge of Siberia, before the First World War.",
  {"cam": (85, 54, 1.6), "hl": {"RUS": (R, 160)}, "lines": [(TRANSSIB, Y, 7, 0.0, 0.01)], "text": [("pill", "MILLIONS MOVE EAST", 1.0, G_)]})
L("Even today, the full trip takes about a week.",
  {"cam": (90, 55, 1.2), "hl": {"RUS": (R, 160)}, "lines": [(TRANSSIB, Y, 7, 0.0, 0.01)], "text": [("pill", "~1 WEEK BY TRAIN", 0.8, Y)]})

# ---------------------------------------------------------------- 6. USSR and today
L("After the revolution of 1917, most of the empire became the Soviet Union. At its largest, it covered more than twenty-two million square kilometers.",
  {"cam": (80, 55, 1.0), "hl": dict(RU, UKR=(R, 230), BLR=(R, 230), KAZ=(R, 230), UZB=(R, 230), TKM=(R, 230), KGZ=(R, 230), TJK=(R, 230), GEO=(R, 230), ARM=(R, 230), AZE=(R, 230), MDA=(R, 230), LTU=(R, 230), LVA=(R, 230), EST=(R, 230)),
   "text": [("big", "22.4M km\u00b2", 3.0, R), ("sub", "the Soviet Union", 3.3, None)]})
L("In the Soviet era, new mines, factories and cities spread across Siberia. So did prison labor camps, the Gulag.",
  {"cam": (100, 60, 1.3), "hl": {"RUS": (R, 200)}, "text": [("pill", "MINES + CITIES", 1.0, Y), ("pill", "THE GULAG", 4.4, R)]})
L("When it broke up in 1991 into fifteen countries, Russia kept about three quarters of the land, including almost all of Siberia.",
  {"cam": (80, 55, 1.0), "hl": RU, "text": [("big", "1991", 0.6, None), ("pill", "RUSSIA KEPT ~3/4", 3.0, R)]})
L("It even kept a piece of land cut off from the rest of the country: Kaliningrad, on the Baltic Sea, between Poland and Lithuania.",
  {"cam": (21, 54.7, 8.0), "hl": {"RUS": (R, 255), "POL": (Y, 200), "LTU": (B, 200)}, "labels": [(20.5, 54.95, "Kaliningrad", 1.0)]})
L("But size isn't the same as people. Russia has around a hundred and forty-five million people, fewer than Bangladesh. Most of them live in the west, in the European part of the country.",
  {"cam": (60, 55, 1.4), "hl": dict(RU, BGD=(G_, 255)), "text": [("big", "~145M", 0.8, Y), ("sub", "people", 1.1, None), ("pill", "MOSTLY IN THE WEST", 6.6, B)]})
L("Siberia makes up about three quarters of Russia's land, but only a small share of its population lives there. About two thirds of the country sits on permafrost, ground that stays frozen all year.",
  {"cam": (110, 65, 1.4), "hl": {"RUS": (W, 230)}, "snow": True, "text": [("pill", "~65% PERMAFROST", 4.6, B)]})

L("Yet that cold land is also where much of Russia's wealth comes from: oil and gas from western Siberia, timber from its forests, and diamonds from Yakutia.",
  {"cam": (95, 62, 1.4), "hl": {"RUS": (R, 160)}, "dots": [(73.0, 61.5, O, 1.6), (114.0, 62.5, W, 5.6)], "text": [("pill", "OIL + GAS", 1.6, O), ("pill", "TIMBER", 3.8, G_), ("pill", "DIAMONDS", 5.6, B)]})
L("Its winters are brutal. The village of Oymyakon, in eastern Siberia, once recorded minus sixty-seven point seven degrees Celsius.",
  {"cam": (143, 63.5, 8.0), "hl": {"RUS": (B, 110)}, "dots": [(143.15, 63.46, Y, 0.6)], "snow": True, "text": [("big", "\u221267.7\u00b0C", 2.6, B)]})
# ---------------------------------------------------------------- outro
L("So that's how Russia got so big. Rivers that made Siberia passable. Furs that made it profitable. And few powers strong enough to stand in the way.",
  {"cam": [(110, 65, 1.4), (95, 60, 1.0)], "move": 4.0, "hl": RU, "rivers": ["Ob", "Irtysh", "Yenisey", "Lena", "Amur", "Volga"], "river_glow": 0.8})
L("In about three hundred years, a small state around Moscow grew all the way to the Pacific, and once even into America.",
  {"cam": (95, 60, 1.0), "hl": RU, "dots": [(*MOSCOW, Y, 0.4), (*OKHOTSK, B, 1.6)], "text": [("title", "MOSCOW TO THE PACIFIC", 2.4, Y)]})
L("And for all its size, much of Russia is still a land of forest, ice and rivers, crossed by only a handful of roads and railways.",
  {"cam": (110, 62, 1.3), "hl": {"RUS": (W, 200)}, "snow": True, "rivers": ["Ob", "Irtysh", "Yenisey", "Lena"], "river_glow": 0.6})
L("Which part of Russia would you most like to see? Tell us in the comments. And subscribe, to see the rest of the world explained, one map at a time.",
  {"cam": [(95, 60, 1.0), (95, 60, 0.9)], "text": [("title", "ATLAS OF WHY", 0.3, O), ("sub", "the world, explained", 0.8, None)]}, pause=0.2)

SECTION_STARTS = ("The story starts with", "Beyond the Ural", "How could a few", "In the 1700s", "Holding all of this", "After the revolution", "So that's how Russia")
LINES = [{"voice": "nar", "text": t, "pause": (2.4 if (i + 1 < len(S) and S[i + 1][0].startswith(SECTION_STARTS)) else max(p, 0.8))}
         for i, (t, _s, p) in enumerate(S)]


def _mk(spec):
    def draw(c, t, T, ctx):
        render_spec(c, spec, t, T, ctx.frame)
    return draw


SHOTS = [{"line": i, "draw": _mk(spec), "grain": 3, "vignette": 0.2} for i, (_t, spec, _p) in enumerate(S)]
SFX = [(0, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.6)]
for i, (_t, spec, _p) in enumerate(S):
    if isinstance(spec.get("cam"), list) and spec.get("move"):
        SFX.append((i, 0.0, "el:deep cinematic whoosh zooming down toward earth from space|1.5", 0.45))
AMBIENCE = []
STINGERS = []
_secs = [i for i, (t, _s, _p) in enumerate(S) if t.startswith(SECTION_STARTS)]
_lib = ["curious", "drive", "wonder", "somber", "curious", "drive", "wonder"]
MUSIC_LIB = [(0, "curious")] + [(i, _lib[k % len(_lib)]) for k, i in enumerate(_secs)]
MUSIC = [(0, "mystery")]

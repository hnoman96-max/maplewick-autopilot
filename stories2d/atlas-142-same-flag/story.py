"""Chad and Romania: blue-yellow-red vertical tricolours, slightly different blue. Indonesia 2:3 and Monaco 4:5, both red over white. Ireland green-white-orange, Ivory Coast orange-white-green. Luxembourg and the Netherlands red-white-blue, Luxembourg light blue. Australia six white stars; New Zealand four red stars. Nepal: the only non-rectangular national flag.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("These two countries have the same flag. And neither one is changing it.", duo(ch("ROU", "COPYCAT!", "angry", say_at=-0.35), ch("TCD", "ME?!", "shock", say_at=1.2))),
 line("Romania and Chad. Same blue, same yellow, same red. Only the shade of blue is a tiny bit different.", duo(ch("ROU", mood="smug"), ch("TCD", "MINE'S\nDARKER.", "smug", say_at="@only")), cam(22, 25, 640)),
 line("Indonesia and Monaco both picked red over white. Monaco's flag is just a little less wide.", duo(ch("IDN", mood="shock"), ch("MCO", "MINE'S\nCLASSY.", "smug", at="@monaco", say_at="@monaco's")), cam(60, 20, 480)),
 line("Ireland and Ivory Coast have the same colors. Just backwards.", duo(ch("IRL", mood="happy"), ch("CIV", "TURN AROUND!", "happy", say_at="@just")), cam(-7, 30, 620)),
 line("Luxembourg looks like it copied the Netherlands' homework. In a lighter blue.", duo(ch("NLD", "SERIOUSLY?", "angry", say_at="@homework"), ch("LUX", mood="smug", at=0.1)), cam(6, 51, 2400)),
 line("Australia has six white stars. New Zealand has four red ones. Try remembering that.", duo(ch("AUS", "6 WHITE", say_at="@six"), ch("NZL", "4 RED!", "angry", say_at="@four")), cam(150, -28, 640)),
 line("And then there's Nepal. Nobody has ever mixed up Nepal.", one("NPL", "TWO TRIANGLES.\nDEAL WITH IT.", "smug", y=1150, h=560, say_at="@nobody")),
 line("Which two flags do you always mix up?", trio(ch("ROU", at=0.1), ch("MCO", at=0.3, mood="smug"), ch("CIV", at=0.5)), title("WHICH TWO?"), cam(10, 25, 500)),
]
HOOK = ["COUNTRIES WITH", "THE SAME FLAG"]
META = meta("These Countries Have the SAME Flag", "Romania and Chad, Indonesia and Monaco, Ireland and Ivory Coast. Which two flags do you always mix up?", "CIA World Factbook flag descriptions.", ["same flag", "chad romania flag", "indonesia monaco flag", "flags", "flag quiz", "country characters"], ["SAME", "FLAG?!"], (0, 1.9))
I18N = names(es=("Estos países tienen la MISMA bandera", "Rumanía y Chad, Indonesia y Mónaco."), pt=("Estes países têm a MESMA bandeira", "Romênia e Chade, Indonésia e Mônaco."), hi=("इन देशों का झंडा एक जैसा है", "रोमानिया और चाड, इंडोनेशिया और मोनाको।"), id=("Negara dengan Bendera yang SAMA", "Indonesia dan Monako, Rumania dan Chad."), fr=("Ces pays ont le MÊME drapeau", "La Roumanie et le Tchad, l'Indonésie et Monaco."), de=("Diese Länder haben DIESELBE Flagge", "Rumänien und Tschad, Indonesien und Monaco."))
go(globals(), "142-same-flag")

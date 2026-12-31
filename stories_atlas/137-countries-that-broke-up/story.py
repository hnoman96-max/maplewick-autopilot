"""Czechoslovakia split peacefully on 1 January 1993 (Velvet Divorce). Norway 1905 referendum: 368,208 for leaving Sweden, 184 against. Singapore separated from Malaysia on 9 August 1965. Iceland became a republic on 17 June 1944 while Denmark was occupied; King Christian X sent congratulations. South Sudan independent since 9 July 2011, the newest UN member.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("These countries broke up. And one of them got only a hundred and eighty-four votes to stay.", duo(ch("CZE", "IT'S NOT YOU...", "sad", say_at=-0.35, w=520), ch("SVK", mood="shock", w=520))),
 line("Czechia and Slovakia split in nineteen ninety-three. No war, no drama. It's called the Velvet Divorce.", duo(ch("CZE", "STILL FRIENDS?", say_at="@no war", say_dur=2.0), ch("SVK", "OF COURSE!", say_at="@it's called")), big("1993", "@nineteen")),
 line("In nineteen oh five, Norway asked its voters: should we leave Sweden? Only a hundred and eighty-four said no.", duo(ch("NOR", "BYE!", "smug", say_at="@only", x=300), ch("SWE", "184?!", "shock", say_at="@said no")), big("184", "@hundred", "votes to stay")),
 line("Malaysia pushed Singapore out in nineteen sixty-five. Today, Singapore is much richer per person.", duo(ch("MYS", mood="shock"), ch("SGP", "THANKS!", "sad", w=360, mood2=("smug", "@today"), say_at="@much"))),
 line("Iceland left Denmark in nineteen forty-four. The king wasn't happy, but he sent congratulations anyway.", duo(ch("ISL", mood="happy"), ch("DNK", "CONGRATS,\nI GUESS", "sad", say_at="@he sent"))),
 line("And the newest breakup? South Sudan left Sudan in twenty eleven. It's the youngest country in the United Nations.", duo(ch("SDN", mood="sad"), ch("SDS", "I'M NEW HERE!", at="@south", say_at="@youngest")), big("2011", "@twenty")),
 line("Which countries should get back together? Be careful in the comments.", duo(ch("CZE", "US?", "happy", at=0.1, say_at="@back"), ch("SVK", mood="shock", at=0.3)), title("GET BACK TOGETHER?")),
]
HOOK = ["COUNTRIES THAT", "BROKE UP"]
META = meta("Countries That BROKE UP", "Czechia and Slovakia had a Velvet Divorce, only 184 Norwegians voted to stay with Sweden, and Iceland's old king sent congratulations. The jokes are made up, the breakups are real.", "Statistics Norway (1905 referendum); Encyclopaedia Britannica; United Nations.", ["countries that split", "velvet divorce", "czechoslovakia", "south sudan", "norway sweden", "country characters"], ["THEY", "BROKE UP"], (1, 3.8))
I18N = names(es=("Países que ROMPIERON", "Solo 184 noruegos votaron por quedarse con Suecia."), pt=("Países que TERMINARAM", "Só 184 noruegueses votaram para ficar com a Suécia."), hi=("देश जिनका ब्रेकअप हुआ", "सिर्फ़ 184 लोगों ने स्वीडन के साथ रहने के लिए वोट दिया।"), id=("Negara yang PUTUS", "Hanya 184 orang Norwegia memilih tetap bersama Swedia."), fr=("Ces pays ont ROMPU", "Seuls 184 Norvégiens ont voté pour rester avec la Suède."), de=("Länder, die SCHLUSS gemacht haben", "Nur 184 Norweger stimmten für den Verbleib bei Schweden."))
go(globals(), "137-countries-that-broke-up")

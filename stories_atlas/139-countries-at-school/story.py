"""Russia has 11 time zones; Switzerland is permanently neutral; France uses 12 time zones with its overseas parts; Bolivia has no coast but a navy; Egypt has about 5,000 years of written history; South Sudan independent since 2011.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("If countries were kids at school, who would you sit next to?", one("RUS", "THIS SEAT\nIS TAKEN", "smug", w=1040, say_at=-0.35)),
 line("Russia needs eleven chairs. One for every time zone.", one("RUS", "AND THIS ONE.", "smug", w=960, say_at="@one for"), big("11", "@eleven", "time zones")),
 line("Switzerland never takes sides. Not even in dodgeball.", one("CHE", "I'M NOT\nPLAYING", "happy", w=780, say_at="@not even")),
 line("France is always late. But it has an excuse: it really uses twelve time zones.", one("FRA", "IN TAHITI\nI'M EARLY!", "smug", h=680, say_at="@excuse"), big("12", "@twelve", "time zones")),
 line("Bolivia joined the swimming team. It has no sea. But it does have a navy.", one("BOL", "ANY DAY NOW", "sad", h=680, mood2=("happy", "@but it"), say_at="@navy")),
 line("Egypt doesn't study for history class. Egypt remembers it.", one("EGY", "I WAS THERE.", "smug", h=640, say_at="@remembers"), big("5,000", "@remembers", "years of history")),
 line("And South Sudan is the new kid. It only joined in twenty eleven. Be nice.", one("SDS", "HI, EVERYONE!", "happy", w=820, say_at="@it only")),
 line("So what kind of kid is your country? Be honest.", trio(ch("CAN", "SORRY!", at=0.1, say_at=1.2), ch("ITA", at=0.3), ch("JPN", at=0.5, mood="smug")), title("AND YOURS?"), cam(10, 25, 500)),
]
HOOK = ["IF COUNTRIES", "WENT TO SCHOOL"]
META = meta("If Countries Were KIDS in Your Class", "Russia needs eleven chairs, Switzerland won't play dodgeball, and Bolivia joined the swimming team without a sea. The class is made up, the facts are real.", "CIA World Factbook; UN member states list.", ["countries as students", "if countries were people", "funny geography", "bolivia navy", "country characters"], ["COUNTRIES", "AT SCHOOL"], (1, 2.4))
I18N = names(es=("Si los países fueran NIÑOS de tu clase", "Rusia necesita once sillas y Suiza no juega."), pt=("Se os países fossem ALUNOS da sua sala", "A Rússia precisa de onze cadeiras."), hi=("अगर देश आपकी क्लास के बच्चे होते", "रूस को ग्यारह कुर्सियाँ चाहिए।"), id=("Jika Negara Jadi ANAK di Kelasmu", "Rusia butuh sebelas kursi."), fr=("Si les pays étaient des ÉLÈVES de ta classe", "La Russie a besoin de onze chaises."), de=("Wenn Länder KINDER in deiner Klasse wären", "Russland braucht elf Stühle."))
go(globals(), "139-countries-at-school")

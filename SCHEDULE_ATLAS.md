# Atlas of Why: upload queue (UTC publish times)

Rule: each day right after the 08:00 UTC quota reset, upload every row whose date is today OR tomorrow and that is
not yet in posts.jsonl (match by slug), as long as quota allows (Short ~3,300 units with 4 caption tracks,
long-form ~2,100). Long-forms only after QA PASS. Command:
  python3 engine_atlas/publish.py stories_atlas/<dir> --publish-at <date>T<time>:00Z
(Long-forms need ATLAS_LANDSCAPE=1 only for rendering, not for publishing.)

| date | time | dir | status |
|---|---|---|---|
| 2026-12-18 | 13:00 | 001-egypt-nile | uploaded |
| 2026-12-18 | 16:00 | L001-where-everyone-lives | uploaded |
| 2026-12-18 | 22:00 | 002-mongolia-one-city | uploaded |
| 2026-12-19 | 13:00 | 003-canada-border | uploaded |
| 2026-12-19 | 22:00 | 004-china-hu-line | uploaded |
| 2026-12-20 | 13:00 | 005-bangladesh-russia | uploaded |
| 2026-12-20 | 22:00 | 006-japan-tokyo | uploaded |
| 2026-12-21 | 13:00 | 007-diomede-islands | uploaded (video 3mvi-FdV-p8), scheduled, verified |
| 2026-12-21 | 16:00 | L002-strangest-borders | uploaded (video UDtsPiXOwFU); en captions added 2026-12-21 |
| 2026-12-21 | 22:00 | 008-bir-tawil | uploaded (video vJ698sMUQbg), scheduled, verified |
| 2026-12-22 | 13:00 | 009-france-time-zones | uploaded (video E1cGH8chcmc), scheduled, verified |
| 2026-12-22 | 22:00 | 010-alaska-east-west | uploaded (video hUw3PhTeAc4), scheduled, verified |
| 2026-12-23 | 13:00 | 011-panama-canal | uploaded (video tSCcjMmjqsY), scheduled, verified |
| 2026-12-23 | 16:00 | L003-time-zones | uploaded (video dkgyuTm_QKI), scheduled, verified, en captions |
| 2026-12-23 | 22:00 | 012-reno-los-angeles | uploaded (video jlTG19rWdU8), scheduled, verified; id captions added Dec 24 |
| 2026-12-24 | 13:00 | 013-detroit-windsor | uploaded (video c2WhWDyr4TU), scheduled, verified |
| 2026-12-24 | 22:00 | 014-greenland-africa | uploaded (video j06HfqhfbRU), scheduled, verified |
| 2026-12-25 | 13:00 | 015-kiribati-date-line | uploaded (video 7J1HeItLXCE), scheduled, verified |
| 2026-12-25 | 16:00 | L004-maps-are-wrong | uploaded (video VXuSD_o52TM), scheduled, verified, en captions |
| 2026-12-25 | 22:00 | 016-chile-long | uploaded (video 8haaqvm9q44), scheduled, verified (all 5 caption languages) |
| 2026-12-26 | 13:00 | 017-lake-baikal | uploaded (video q_qmnCvAqWs), scheduled, verified, 5 caption languages |
| 2026-12-26 | 22:00 | 018-kazakhstan-landlocked | uploaded (video UsDRnvw0mQM), scheduled, verified, 5 caption languages |
| 2026-12-27 | 13:00 | 019-indonesia-java | uploaded (video AGD1RFgOYoI), scheduled, verified, captions queued |
| 2026-12-27 | 22:00 | 020-perth-isolated | uploaded (video aq9fli9h3Dk), scheduled, verified, captions queued |
| 2026-12-28 | 13:00 | 021-china-one-time-zone | uploaded (video 3txbbY2xS7k), scheduled, verified, captions queued |
| 2026-12-28 | 22:00 | 022-nepal-time-zone | uploaded (video 3HYPHcm5iQg), scheduled, verified, captions queued |
| 2026-12-29 | 13:00 | 023-point-nemo | uploaded (video PBsDmVrVOIk), scheduled, verified, captions queued |
| 2026-12-29 | 18:00 | 121-sea-rise-100m | uploaded (video Ggr6Tnq6FCI), scheduled, verified, captions queued |
| 2026-12-29 | 22:00 | 024-chimborazo-everest | uploaded (video MKFkZLxgLhQ), scheduled, verified, captions queued |
| 2026-12-30 | 13:00 | 025-australia-moon | uploaded (video DFsOlBHj43k), scheduled, verified, captions queued |
| 2026-12-30 | 16:00 | L005-most-remote-places | uploaded (video FTAQR6vrpA0), scheduled, verified, captions queued |
| 2026-12-30 | 18:00 | 127-nearest-capital | uploaded (video oae0lvH3dsg), scheduled, verified, captions queued |
| 2026-12-30 | 20:00 | 130-true-size-map | uploaded (video vv9gI7UM4J0), scheduled, verified, captions queued |
| 2026-12-30 | 22:00 | 026-amazon-no-bridges | uploaded (video AZEMk2lsc6o), scheduled, verified, captions queued |
| 2026-12-31 | 13:00 | 027-china-russia-neighbors | uploaded (video Uw7fGYrC80A), scheduled, verified, captions queued |
| 2026-12-31 | 18:00 | 122-opposite-side | uploaded (video nagFej9iPms), scheduled, verified, captions queued |
| 2026-12-31 | 20:00 | 133-longer-name-more-land | uploaded (video nnuxJDSEt9w), scheduled, verified, captions queued |
| 2026-12-31 | 22:00 | 028-juneau-no-roads | uploaded (video 6ZeZjV9cVXw), scheduled, verified, captions queued |
| 2027-01-01 | 00:00 | 125-new-year-same-second | uploaded (video iFCLbEAD08Y), scheduled, verified, captions queued |
| 2027-01-01 | 13:00 | 029-vatican-smallest | uploaded (video cFhiCVv3IGQ), scheduled, verified, captions queued |
| 2027-01-01 | 16:00 | L006-weird-country-shapes | uploaded (video 3bG39ma8uok), scheduled, verified, captions queued |
| 2027-01-01 | 18:00 | 134-new-year-resolutions | uploaded (video XkqyjzQwEQ4), scheduled, verified, captions queued |
| 2027-01-01 | 20:00 | 163-babies-are-land | uploaded (video BkLdP-i7C7o), scheduled, verified, captions queued |
| 2027-01-01 | 22:00 | 030-monaco-density | uploaded (video lZYFOFPQ3bE), scheduled, verified, captions queued |
| 2027-01-02 | 00:00 | 150-ten-smallest-rule | uploaded (video qTjk7KNmudw), scheduled, verified, captions queued |
| 2027-01-02 | 13:00 | 031-double-landlocked | uploaded (video gmnSDd3Nvck), scheduled, verified, captions queued |
| 2027-01-02 | 18:00 | 123-lost-coast | uploaded (video S4mxfesQHzU), scheduled, verified, captions queued |
| 2027-01-02 | 20:00 | 135-hide-and-seek | uploaded (video p34sHrCvZe4), scheduled, verified, captions queued |
| 2027-01-02 | 22:00 | 032-istanbul-two-continents | uploaded (video Ywf8zXPzxu0), scheduled, verified, captions queued |
| 2027-01-03 | 00:00 | 151-world-cup-land | uploaded (video D5dB6DIN6Gs), scheduled, verified, captions queued |
| 2027-01-03 | 02:00 | 164-trains-are-land | uploaded (video khvmBlG7KGg), scheduled, verified, captions queued |
| 2027-01-03 | 13:00 | 033-sahara-usa | uploaded (video IEQGx72UJAY), scheduled, verified, captions queued |
| 2027-01-03 | 18:00 | 124-crowded-bangladesh | uploaded (video UQeFyTh5c-U), scheduled, verified, captions queued |
| 2027-01-03 | 20:00 | 138-everyone-in-luxembourg | uploaded (video -WMWT0wF5rk), scheduled, verified, captions queued |
| 2027-01-03 | 22:00 | 034-antarctica-desert | uploaded (video iCuaYBQk3PU), scheduled, verified, captions queued |
| 2027-01-04 | 00:00 | 152-five-countries-rule | uploaded (video 2sA_7bERB0Y), scheduled, verified, captions queued |
| 2027-01-04 | 02:00 | 166-alphabet-land | uploaded (video 9fey8tJrleo), scheduled, verified, captions queued |
| 2027-01-04 | 13:00 | 035-brazil-borders | uploaded (video Qlc5Pixv6M0), scheduled, verified, captions queued |
| 2027-01-04 | 18:00 | 126-last-country-sea | uploaded (video Zv1RXboQ-cg), scheduled, verified, captions queued |
| 2027-01-04 | 20:00 | 136-alphabetical-order | uploaded (video LYyl2Kh_KhY), scheduled, verified, captions queued |
| 2027-01-04 | 22:00 | 036-canada-coastline | uploaded (video U0z_lwd1Ltg), scheduled, verified, captions queued |
| 2027-01-05 | 00:00 | 155-who-owns-the-sea | uploaded (video uPiRdPGP1KU), scheduled, verified, captions queued |
| 2027-01-05 | 02:00 | 167-trees-are-land | uploaded (video SWwMEoo7DCU), scheduled, verified, captions queued |
| 2027-01-05 | 13:00 | 037-dead-sea | uploaded (video l0c3NagwN5Y), scheduled, verified, captions queued |
| 2027-01-05 | 16:00 | L009-strange-rules-world-map | uploaded (video 66dOzEXkQcw), scheduled, verified, captions queued |
| 2027-01-05 | 18:00 | 129-same-size-countries | uploaded (video X0VbdWmdZw0), scheduled, verified, captions queued |
| 2027-01-05 | 20:00 | 137-countries-that-broke-up | uploaded (video FcgeSUzvUj4), scheduled, verified, captions queued |
| 2027-01-05 | 22:00 | 038-everest-border | uploaded (video nmXpoB1tmVY), scheduled, verified, captions queued |
| 2027-01-06 | 00:00 | 153-neighbors-are-land | uploaded (video IUXp_Vl0KLU), scheduled, verified, captions queued |
| 2027-01-06 | 02:00 | 165-smallest-becomes-biggest | uploaded (video Sq9fISoH0lk), scheduled, verified, captions queued |
| 2027-01-06 | 13:00 | 039-caspian-sea | uploaded (video w5hhOQu_32Y), scheduled, verified, captions queued |
| 2027-01-06 | 18:00 | 128-sea-drops-100m | uploaded (video 28BCXcwco0o), scheduled, verified, captions queued |
| 2027-01-06 | 20:00 | 139-countries-at-school | uploaded (video nuy6vszKhtc), scheduled, verified, captions queued |
| 2027-01-06 | 22:00 | 040-mariana-trench | uploaded (video OIqOHb9KR3c), scheduled, verified, captions queued |
| 2027-01-07 | 00:00 | 154-money-buys-land | uploaded (video WHB45VtsISQ), scheduled, verified, captions queued |
| 2027-01-07 | 02:00 | 168-grandparents-land | uploaded (video v7OVO7N9Vjs), scheduled, verified, captions queued |
| 2027-01-07 | 13:00 | 041-iceland-rift | uploaded (video rPQi98-eAww), scheduled, verified, captions queued |
| 2027-01-07 | 18:00 | 131-empty-as-mongolia | uploaded (video WeL68kLlVHM), scheduled, verified, captions queued |
| 2027-01-07 | 20:00 | 141-only-one-neighbor | uploaded (video ZuqDyrbG7tw), scheduled, verified, captions queued |
| 2027-01-07 | 22:00 | 042-netherlands-below-sea | uploaded (video kJEvb_TDH90), scheduled, verified, captions queued |
| 2027-01-08 | 00:00 | 156-nearest-king | uploaded (video nKu5hKUAKAk), scheduled, verified, captions queued |
| 2027-01-08 | 02:00 | 169-coffee-is-land | uploaded (video Vdqa7Iga2fc), scheduled, verified, captions queued |
| 2027-01-08 | 13:00 | 043-oymyakon-coldest | uploaded (video rvOyqlCjj8k), scheduled, verified, captions queued |
| 2027-01-08 | 16:00 | L010-map-almost-changed | uploaded (video yEl2H3s2_cs), scheduled, verified, captions queued |
| 2027-01-08 | 18:00 | 132-size-by-population | uploaded (video XmsjRRFHMKs), scheduled, verified, captions queued |
| 2027-01-08 | 20:00 | 140-countries-share-an-island | uploaded (video 0r9FBISlDrk), scheduled, verified, captions queued |
| 2027-01-08 | 22:00 | 044-bolivia-navy | uploaded (video FDUAyhj5RaY), scheduled, verified, captions queued |
| 2027-01-09 | 00:00 | 157-oil-is-land | uploaded (video wh19reHBlbo), scheduled, verified, captions queued |
| 2027-01-09 | 02:00 | 170-time-zones-are-land | uploaded (video JfZlw_GfAUI), scheduled, verified, captions queued |
| 2027-01-09 | 13:00 | 045-japan-islands | uploaded (video fu3ob6iultI), scheduled, verified, captions queued |
| 2027-01-09 | 18:00 | 142-same-flag | uploaded (video JmxcoJNcCG8), scheduled, verified, captions queued |
| 2027-01-09 | 20:00 | 145-most-islands | uploaded (video QNrNcgWHGhs), scheduled, verified, captions queued |
| 2027-01-09 | 22:00 | 046-canada-lakes | uploaded (video Q3tjBMd1cl4), scheduled, verified, captions queued |
| 2027-01-10 | 00:00 | 158-landlocked-revenge | uploaded (video oLtnlqRaG2Y), scheduled, verified, captions queued |
| 2027-01-10 | 02:00 | 171-potatoes-are-land | uploaded (video NSKpXo95Skg), scheduled, verified, captions queued |
| 2027-01-10 | 13:00 | 047-equator-countries | uploaded (video HhFAd3q_UR8), scheduled, verified, captions queued |
| 2027-01-10 | 18:00 | 143-countries-you-mix-up | uploaded (video VQ7HxguVqKc), scheduled, verified, captions queued |
| 2027-01-10 | 20:00 | 149-wrong-side-of-the-road | uploaded (video 5sjjYNDdJIg), scheduled, verified, captions queued |
| 2027-01-10 | 22:00 | 048-null-island | uploaded (video KxZnOr0KzbM), scheduled, verified, captions queued |
| 2027-01-11 | 00:00 | 159-coast-is-land | uploaded (video EpebMqP1tnM), scheduled, verified, captions queued |
| 2027-01-11 | 02:00 | 172-languages-are-land | uploaded (video yxiARiBk020), scheduled, verified, captions queued |
| 2027-01-11 | 13:00 | 049-svalbard-visa | uploaded (video mBUYVTdkH_s), scheduled, verified, captions queued |
| 2027-01-11 | 18:00 | 144-what-countries-call-themselves | uploaded (video bFxoGPGC6q4), scheduled, verified, captions queued |
| 2027-01-11 | 20:00 | 147-wrong-capital | uploaded (video hYux2zzemaI), scheduled, verified, captions queued |
| 2027-01-11 | 22:00 | 050-lake-chad | uploaded (video j2dBa4xb7uk), scheduled, verified, captions queued |
| 2027-01-12 | 00:00 | 160-airports-are-land | uploaded (video STkIUR3Gp0w), scheduled, verified, captions queued |
| 2027-01-12 | 02:00 | 173-bananas-are-land | uploaded (video gD4-kyCgy60), scheduled, verified, captions queued |
| 2027-01-12 | 13:00 | 051-france-brazil | uploaded (video fgKlngh7MuI), scheduled, verified, captions queued |
| 2027-01-12 | 16:00 | L007-why-russia-is-so-big | uploaded (video 1b14oZLn6T0), scheduled, verified, captions queued |
| 2027-01-12 | 18:00 | 148-world-group-chat | uploaded (video EBIbv9UYzKs), scheduled, verified, captions queued |
| 2027-01-12 | 20:00 | 146-countries-that-changed-names | uploaded (video nAg2fhalzvA), scheduled, verified, captions queued |
| 2027-01-12 | 22:00 | 052-sudan-pyramids | uploaded (video AK458u3dDvc), scheduled, verified, captions queued |
| 2027-01-13 | 02:00 | 174-famous-places-land | uploaded (video 46XZN_rDxGQ), scheduled, verified, captions queued |
| 2027-01-13 | 00:00 | 179-chocolate-is-land | rendering (hook-method Short) |
| 2027-01-14 | 00:00 | 177-volcanoes-are-land | rendering (hook-method Short) |
| 2027-01-14 | 02:00 | 175-cows-are-land | rendering (hook-method Short) |
| 2027-01-14 | 18:00 | 176-rain-is-land | rendering (hook-method Short) |
| 2027-01-14 | 20:00 | 178-mountains-are-land | rendering (hook-method Short) |
| 2027-01-13 | 13:00 | 053-angel-falls | uploaded (video oSs8auFVKLk), scheduled, verified, captions queued |
| 2027-01-13 | 18:00 | 162-official-names-land | uploaded (video Y0CQDiDQM_c), scheduled, verified, captions queued |
| 2027-01-13 | 20:00 | 161-most-people-most-land | uploaded (video yeCPX_XShX4), scheduled, verified, captions queued |
| 2027-01-13 | 22:00 | 054-hans-island | uploaded (video ubuynJ6pK5I), scheduled, verified, captions queued |
| 2027-01-14 | 13:00 | 055-danube-countries | uploaded (video S4Wsx4mVryM), scheduled, verified, captions queued |
| 2027-01-14 | 22:00 | 056-pacific-vs-land | uploaded (video tcPjQXUXS-0), scheduled, verified, captions queued |
| 2027-01-15 | 13:00 | 057-gibraltar-strait | uploaded (video wc0rufwo0GI), scheduled, verified, captions queued |
| 2027-01-15 | 16:00 | L008-why-sahara-is-a-desert | uploaded (video PooxjEMs6nM), scheduled, verified, captions queued |
| 2027-01-15 | 22:00 | 058-la-paz-altitude | uploaded (video YddzDHW1vJI), scheduled, verified, captions queued |
| 2027-01-16 | 13:00 | 059-andorra-princes | uploaded (video Rlt7OZgLFFA), scheduled, verified, captions queued |
| 2027-01-16 | 22:00 | 060-swiss-languages | uploaded (video cWPDOtZSqfs), scheduled, verified, captions queued |
| 2027-01-17 | 13:00 | 061-saudi-no-rivers | uploaded (video 6cmd0vyf1g8), scheduled, verified, captions queued |
| 2027-01-17 | 22:00 | 062-kilimanjaro-ice | uploaded (video NK25ioFTx-A), scheduled, verified, captions queued |
| 2027-01-18 | 13:00 | 063-hawaii-moving | uploaded (video IOWVIHb0UIM), scheduled, verified, captions queued |
| 2027-01-18 | 22:00 | 064-galapagos-equator | uploaded (video DYx-qcYqqaU), scheduled, verified, captions queued |
| 2027-01-19 | 13:00 | 065-rome-new-york | uploaded (video lCQlUpMlEc4), scheduled, verified, captions queued |
| 2027-01-19 | 22:00 | 070-norway-north-korea | uploaded (video vGWoE6G71P0), scheduled, verified, captions queued |
| 2027-01-20 | 13:00 | 073-africa-north-europe | uploaded (video lEje6puY5yM), scheduled, verified, captions queued |
| 2027-01-20 | 22:00 | 069-maine-africa | uploaded (video XO3e7HilERk), scheduled, verified, captions queued |
| 2027-01-21 | 13:00 | 078-spain-new-zealand | uploaded (video ra_BSbFEnCI), scheduled, verified, captions queued |
| 2027-01-21 | 22:00 | 066-london-canada | uploaded (video 8Op2XuFocfk), scheduled, verified, captions queued |
| 2027-01-22 | 13:00 | 077-prague-vienna | uploaded (video rSQwi6bS9Mc), scheduled, verified, captions queued |
| 2027-01-22 | 22:00 | 068-south-america-east | uploaded (video 95Z5s7He1Wk), scheduled, verified, captions queued |
| 2027-01-23 | 13:00 | 071-brazil-africa | uploaded (video OQSvanA7e0g), scheduled, verified, captions queued |
| 2027-01-23 | 22:00 | 074-canada-california | uploaded (video TcrLKAX1ZuY), scheduled, verified, captions queued |
| 2027-01-24 | 13:00 | 067-africa-hemispheres | uploaded (video 8v2v6e4E_Ao), scheduled, verified, captions queued |
| 2027-01-24 | 22:00 | 075-el-paso-california | uploaded (video e4nF5PTycXk), scheduled, verified, captions queued |
| 2027-01-25 | 13:00 | 072-toronto-minneapolis | uploaded (video mZbEDhqAn80), scheduled, verified, captions queued |
| 2027-01-25 | 22:00 | 076-virginia-west | uploaded (video u-li0bHYAfw), scheduled, verified, captions queued |
| 2027-01-26 | 13:00 | 084-india-indonesia | uploaded (video wybD_JMUFVk), scheduled, verified, captions queued |
| 2027-01-26 | 22:00 | 081-eu-africa-border | uploaded (video GnpTnNkJ5zI), scheduled, verified, captions queued |
| 2027-01-27 | 13:00 | 083-longest-sail | uploaded (video y-fcwnaLPpI), scheduled, verified, captions queued |
| 2027-01-27 | 22:00 | 079-norway-istanbul | uploaded (video L5L8qX_8TCw), scheduled, verified, captions queued |
| 2027-01-28 | 13:00 | 085-australia-png | uploaded (video OQRWnBZcJJ0), scheduled, verified, captions queued |
| 2027-01-28 | 22:00 | 082-france-netherlands | uploaded (video VOQQG3vv9RA), scheduled, verified, captions queued |
| 2027-01-29 | 13:00 | 087-cape-agulhas | uploaded (video qN5tJ0nCHTE), scheduled, verified, captions queued |
| 2027-01-29 | 22:00 | 080-ireland-north | uploaded (video rcWri4c0oZU), scheduled, verified, captions queued |
| 2027-01-30 | 13:00 | 086-edinburgh-bristol | uploaded (video W8QW8ROVVNA), scheduled, verified, captions queued |
| 2027-01-30 | 22:00 | 092-tokyo-tehran | uploaded (video 2hB9inCHDNU), scheduled, verified, captions queued |
| 2027-01-31 | 13:00 | 088-madagascar-size | uploaded (video Ky4ADNeO5bg), scheduled, verified, captions queued |
| 2027-01-31 | 22:00 | 091-atlanta-detroit | uploaded (video Eg4vWvOL0GQ), scheduled, verified, captions queued |
| 2027-02-01 | 13:00 | 089-kaliningrad-warsaw | uploaded (video 8ZeKDhiRUSg), scheduled, verified, captions queued |
| 2027-02-01 | 22:00 | 090-cuba-length | uploaded (video gWMaUKyQDfo), scheduled, verified, captions queued |
| 2027-02-02 | 13:00 | 093-doggerland | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-02 | 22:00 | 095-brazil-canada | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-03 | 13:00 | 104-st-johns-ireland | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-03 | 22:00 | 096-zealandia | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-04 | 13:00 | 100-mauna-kea | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-04 | 22:00 | 102-two-congo-capitals | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-05 | 13:00 | 098-bering-land-bridge | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-05 | 22:00 | 099-ethiopia-calendar | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-06 | 13:00 | 094-lesotho-inside | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-06 | 22:00 | 106-florida-ice-age | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-07 | 13:00 | 097-paris-reunion | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-07 | 22:00 | 103-amazon-backwards | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-08 | 13:00 | 101-sundaland | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-08 | 22:00 | 105-suez-no-locks | scripted, faster openings 2026-12-28, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-09 | 13:00 | 107-pheasant-island | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-09 | 22:00 | 111-india-island | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-10 | 13:00 | 116-three-capitals | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-10 | 22:00 | 110-point-roberts | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-11 | 13:00 | 120-malacca-strait | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-11 | 22:00 | 108-africa-splitting | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-12 | 13:00 | 117-japan-paris | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-12 | 22:00 | 114-nile-ethiopia | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-13 | 13:00 | 118-nauru-no-capital | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-13 | 22:00 | 119-mawsynram-rain | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-14 | 13:00 | 109-cape-town-antarctica | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-14 | 22:00 | 113-png-languages | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-15 | 13:00 | 115-unclaimed-land | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-15 | 22:00 | 112-arica-no-rain | scripted, previews checked (voice after the Jan 4 credit reset) |

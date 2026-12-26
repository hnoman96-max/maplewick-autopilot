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
| 2026-12-29 | 22:00 | 024-chimborazo-everest | uploaded (video MKFkZLxgLhQ), scheduled, verified, captions queued |
| 2026-12-30 | 13:00 | 025-australia-moon | uploaded (video DFsOlBHj43k), scheduled, verified, captions queued |
| 2026-12-30 | 16:00 | L005-most-remote-places | uploaded (video FTAQR6vrpA0), scheduled, verified, captions queued |
| 2026-12-30 | 22:00 | 026-amazon-no-bridges | uploaded (video AZEMk2lsc6o), scheduled, verified, captions queued |
| 2026-12-31 | 13:00 | 027-china-russia-neighbors | uploaded (video Uw7fGYrC80A), scheduled, verified, captions queued |
| 2026-12-31 | 22:00 | 028-juneau-no-roads | uploaded (video 6ZeZjV9cVXw), scheduled, verified, captions queued |
| 2027-01-01 | 13:00 | 029-vatican-smallest | uploaded (video cFhiCVv3IGQ), scheduled, verified, captions queued |
| 2027-01-01 | 16:00 | L006-weird-country-shapes | ready (facts checked; bridge line corrected; QA 85.4 from final frames) |
| 2027-01-01 | 22:00 | 030-monaco-density | uploaded (video lZYFOFPQ3bE), scheduled, verified, captions queued |
| 2027-01-02 | 13:00 | 031-double-landlocked | uploaded (video gmnSDd3Nvck), scheduled, verified, captions queued |
| 2027-01-02 | 22:00 | 032-istanbul-two-continents | uploaded (video Ywf8zXPzxu0), scheduled, verified, captions queued |
| 2027-01-03 | 13:00 | 033-sahara-usa | uploaded (video IEQGx72UJAY), scheduled, verified, captions queued |
| 2027-01-03 | 22:00 | 034-antarctica-desert | uploaded (video iCuaYBQk3PU), scheduled, verified, captions queued |
| 2027-01-04 | 13:00 | 035-brazil-borders | uploaded (video Qlc5Pixv6M0), scheduled, verified, captions queued |
| 2027-01-04 | 22:00 | 036-canada-coastline | uploaded (video U0z_lwd1Ltg), scheduled, verified, captions queued |
| 2027-01-05 | 13:00 | 037-dead-sea | uploaded (video l0c3NagwN5Y), scheduled, verified, captions queued |
| 2027-01-05 | 22:00 | 038-everest-border | uploaded (video nmXpoB1tmVY), scheduled, verified, captions queued |
| 2027-01-06 | 13:00 | 039-caspian-sea | uploaded (video w5hhOQu_32Y), scheduled, verified, captions queued |
| 2027-01-06 | 22:00 | 040-mariana-trench | uploaded (video OIqOHb9KR3c), scheduled, verified, captions queued |
| 2027-01-07 | 13:00 | 041-iceland-rift | uploaded (video rPQi98-eAww), scheduled, verified, captions queued |
| 2027-01-07 | 22:00 | 042-netherlands-below-sea | uploaded (video kJEvb_TDH90), scheduled, verified, captions queued |
| 2027-01-08 | 13:00 | 043-oymyakon-coldest | uploaded (video rvOyqlCjj8k), scheduled, verified, captions queued |
| 2027-01-08 | 22:00 | 044-bolivia-navy | uploaded (video FDUAyhj5RaY), scheduled, verified, captions queued |
| 2027-01-09 | 13:00 | 045-japan-islands | uploaded (video fu3ob6iultI), scheduled, verified, captions queued |
| 2027-01-09 | 22:00 | 046-canada-lakes | uploaded (video Q3tjBMd1cl4), scheduled, verified, captions queued |
| 2027-01-10 | 13:00 | 047-equator-countries | uploaded (video HhFAd3q_UR8), scheduled, verified, captions queued |
| 2027-01-10 | 22:00 | 048-null-island | uploaded (video KxZnOr0KzbM), scheduled, verified, captions queued |
| 2027-01-11 | 13:00 | 049-svalbard-visa | uploaded (video mBUYVTdkH_s), scheduled, verified, captions queued |
| 2027-01-11 | 22:00 | 050-lake-chad | uploaded (video j2dBa4xb7uk), scheduled, verified, captions queued |
| 2027-01-12 | 13:00 | 051-france-brazil | uploaded (video fgKlngh7MuI), scheduled, verified, captions queued |
| 2027-01-12 | 16:00 | L007-why-russia-is-so-big | ready |
| 2027-01-12 | 22:00 | 052-sudan-pyramids | uploaded (video AK458u3dDvc), scheduled, verified, captions queued |
| 2027-01-13 | 13:00 | 053-angel-falls | uploaded (video oSs8auFVKLk), scheduled, verified, captions queued |
| 2027-01-13 | 22:00 | 054-hans-island | uploaded (video ubuynJ6pK5I), scheduled, verified, captions queued |
| 2027-01-14 | 13:00 | 055-danube-countries | uploaded (video S4Wsx4mVryM), scheduled, verified, captions queued |
| 2027-01-14 | 22:00 | 056-pacific-vs-land | uploaded (video tcPjQXUXS-0), scheduled, verified, captions queued |
| 2027-01-15 | 13:00 | 057-gibraltar-strait | uploaded (video wc0rufwo0GI), scheduled, verified, captions queued |
| 2027-01-15 | 16:00 | L008-why-sahara-is-a-desert | ready |
| 2027-01-15 | 22:00 | 058-la-paz-altitude | uploaded (video YddzDHW1vJI), scheduled, verified, captions queued |
| 2027-01-16 | 13:00 | 059-andorra-princes | uploaded (video Rlt7OZgLFFA), scheduled, verified, captions queued |
| 2027-01-16 | 22:00 | 060-swiss-languages | uploaded (video cWPDOtZSqfs), scheduled, verified, captions queued |
| 2027-01-17 | 13:00 | 061-saudi-no-rivers | uploaded (video 6cmd0vyf1g8), scheduled, verified, captions queued |
| 2027-01-17 | 22:00 | 062-kilimanjaro-ice | uploaded (video NK25ioFTx-A), scheduled, verified, captions queued |
| 2027-01-18 | 13:00 | 063-hawaii-moving | ready |
| 2027-01-18 | 22:00 | 064-galapagos-equator | ready |
| 2027-01-19 | 13:00 | 065-rome-new-york | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-19 | 22:00 | 070-norway-north-korea | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-20 | 13:00 | 073-africa-north-europe | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-20 | 22:00 | 069-maine-africa | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-21 | 13:00 | 078-spain-new-zealand | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-21 | 22:00 | 066-london-canada | ready (facts checked; original narrator; labels fixed; QA passed from final frames; cover done) |
| 2027-01-22 | 13:00 | 077-prague-vienna | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-22 | 22:00 | 068-south-america-east | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-23 | 13:00 | 071-brazil-africa | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-23 | 22:00 | 074-canada-california | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-24 | 13:00 | 067-africa-hemispheres | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-24 | 22:00 | 075-el-paso-california | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-25 | 13:00 | 072-toronto-minneapolis | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-25 | 22:00 | 076-virginia-west | ready (web-checked or map-calculated facts; original narrator; QA passed from final frames; cover done) |
| 2027-01-26 | 13:00 | 084-india-indonesia | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-26 | 22:00 | 081-eu-africa-border | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-27 | 13:00 | 083-longest-sail | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-27 | 22:00 | 079-norway-istanbul | ready (facts checked; original narrator; labels fixed; QA passed from final frames; cover done) |
| 2027-01-28 | 13:00 | 085-australia-png | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-28 | 22:00 | 082-france-netherlands | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-29 | 13:00 | 087-cape-agulhas | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-29 | 22:00 | 080-ireland-north | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-30 | 13:00 | 086-edinburgh-bristol | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-30 | 22:00 | 092-tokyo-tehran | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-01-31 | 13:00 | 088-madagascar-size | ready (facts checked; original narrator; labels fixed; QA passed from final frames; cover done) |
| 2027-01-31 | 22:00 | 091-atlanta-detroit | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-02-01 | 13:00 | 089-kaliningrad-warsaw | ready (facts checked; original narrator; labels fixed; QA passed from final frames; cover done) |
| 2027-02-01 | 22:00 | 090-cuba-length | ready (facts checked; original narrator; QA passed from final frames; cover done) |
| 2027-02-02 | 13:00 | 093-doggerland | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-02 | 22:00 | 095-brazil-canada | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-03 | 13:00 | 104-st-johns-ireland | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-03 | 22:00 | 096-zealandia | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-04 | 13:00 | 100-mauna-kea | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-04 | 22:00 | 102-two-congo-capitals | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-05 | 13:00 | 098-bering-land-bridge | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-05 | 22:00 | 099-ethiopia-calendar | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-06 | 13:00 | 094-lesotho-inside | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-06 | 22:00 | 106-florida-ice-age | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-07 | 13:00 | 097-paris-reunion | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-07 | 22:00 | 103-amazon-backwards | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-08 | 13:00 | 101-sundaland | scripted, previews checked (voice after the Jan 4 credit reset) |
| 2027-02-08 | 22:00 | 105-suez-no-locks | scripted, previews checked (voice after the Jan 4 credit reset) |

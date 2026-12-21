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
| 2026-12-22 | 13:00 | 009-france-time-zones | ready |
| 2026-12-22 | 22:00 | 010-alaska-east-west | ready |
| 2026-12-23 | 13:00 | 011-panama-canal | ready |
| 2026-12-23 | 16:00 | L003-time-zones | ready |
| 2026-12-23 | 22:00 | 012-reno-los-angeles | ready |
| 2026-12-24 | 13:00 | 013-detroit-windsor | ready |
| 2026-12-24 | 22:00 | 014-greenland-africa | ready |
| 2026-12-25 | 13:00 | 015-kiribati-date-line | ready |
| 2026-12-25 | 16:00 | L004-maps-are-wrong | ready |
| 2026-12-25 | 22:00 | 016-chile-long | ready |
| 2026-12-26 | 13:00 | 017-lake-baikal | ready |
| 2026-12-26 | 22:00 | 018-kazakhstan-landlocked | ready |
| 2026-12-27 | 13:00 | 019-indonesia-java | ready |
| 2026-12-27 | 22:00 | 020-perth-isolated | ready |
| 2026-12-28 | 13:00 | 021-china-one-time-zone | ready |
| 2026-12-28 | 22:00 | 022-nepal-time-zone | ready |
| 2026-12-29 | 13:00 | 023-point-nemo | ready |
| 2026-12-29 | 22:00 | 024-chimborazo-everest | ready |
| 2026-12-30 | 13:00 | 025-australia-moon | ready |
| 2026-12-30 | 16:00 | L005-most-remote-places | in production: rendering (resume.sh); then QA judge + thumb_wide, upload only on PASS |
| 2026-12-30 | 22:00 | 026-amazon-no-bridges | ready |
| 2026-12-31 | 13:00 | 027-china-russia-neighbors | ready |
| 2026-12-31 | 22:00 | 028-juneau-no-roads | ready |
| 2027-01-01 | 13:00 | 029-vatican-smallest | ready |
| 2027-01-01 | 22:00 | 030-monaco-density | ready |
| 2027-01-02 | 13:00 | 031-double-landlocked | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-02 | 22:00 | 032-istanbul-two-continents | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-03 | 13:00 | 033-sahara-usa | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-03 | 22:00 | 034-antarctica-desert | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-04 | 13:00 | 035-brazil-borders | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-04 | 22:00 | 036-canada-coastline | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-05 | 13:00 | 037-dead-sea | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-05 | 22:00 | 038-everest-border | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-06 | 13:00 | 039-caspian-sea | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-06 | 22:00 | 040-mariana-trench | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-07 | 13:00 | 041-iceland-rift | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-07 | 16:00 | L006-weird-country-shapes | TODO voice after ElevenLabs reset (2027-01-04 09:14 UTC) with NO_KOKORO_FALLBACK=1 ATLAS_LANDSCAPE=1, preview, render, QA, thumb, meta (chapters from timeline) |
| 2027-01-07 | 22:00 | 042-netherlands-below-sea | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-08 | 13:00 | 043-oymyakon-coldest | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-08 | 22:00 | 044-bolivia-navy | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-09 | 13:00 | 045-japan-islands | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-09 | 22:00 | 046-canada-lakes | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-10 | 13:00 | 047-equator-countries | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-10 | 22:00 | 048-null-island | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-11 | 13:00 | 049-svalbard-visa | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |
| 2027-01-11 | 22:00 | 050-lake-chad | in production: upload only once QA PASS + cover exist (queue: scratchpad resume.sh) |

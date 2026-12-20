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
| 2026-12-21 | 13:00 | 007-diomede-islands | ready |
| 2026-12-21 | 16:00 | L002-strangest-borders | uploaded (video UDtsPiXOwFU); TODO add en captions: python3 engine_atlas/add_captions.py stories_atlas/L002-strangest-borders UDtsPiXOwFU en |
| 2026-12-21 | 22:00 | 008-bir-tawil | ready |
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

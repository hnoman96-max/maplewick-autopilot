# Atlas of Why: upload queue (UTC)

| date | 13:00 | 16:00 (long-form) | 22:00 |
|---|---|---|---|
| Fri 2026-12-18 | 001 Egypt (uploaded) | L001 Where everyone lives (uploaded) | 002 Mongolia (uploaded) |
| Sat 2026-12-19 | 003 Canada (ready) | - | 004 Hu Line (ready) |
| Sun 2026-12-20 | 005 Bangladesh (ready) | - | 006 Japan (ready) |
| Mon 2026-12-21 | 007 Diomede (rendering) | L002 Strangest borders (rendering) | 008 Bir Tawil (rendering) |

Quota: two Shorts ~6,600 units; a long-form ~2,100. Mon has 2 Shorts + long-form = ~8,700, so upload the Mon
long-form on Sun after Sun's Shorts if Sun has room (Sun ~6,600 + 2,100 = 8,700 < 9,400).
Upload right after the 08:00 UTC quota reset: python3 engine_atlas/publish.py stories_atlas/<dir> --publish-at <ISO>

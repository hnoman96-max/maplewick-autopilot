# Atlas of Why: production runbook

Channel UCuKGjBZCQPHlf1iKFh-iNAw ("Atlas of Why", the world explained with maps).
Target cadence: 2 Shorts a day (13:00 and 22:00 UTC) and 3 long-form videos a week (Mon/Wed/Fri 16:00 UTC).

## Daily YouTube quota (10,000 units, resets 00:00 Pacific)
| item | units |
|---|---|
| Short: upload 1600 + thumbnail 50 + playlist 50 + 2-4 caption tracks x400 | 2,500-3,300 |
| Long-form: upload 1600 + thumbnail 50 + playlist 50 + en captions 400 | 2,100 |
`engine_atlas/publish.py` keeps a ledger (`quota.jsonl`), keeps a 600-unit reserve and drops
caption languages before it would go over. Two Shorts plus one long-form fit in one day.
Upload scheduled videos 1-2 days ahead, so one missed day never breaks the cadence.

## Make one video
1. Research: every number needs a primary source (CIA Factbook, UN, national statistics). Put sources in meta.json.
2. Write `stories_atlas/<NNN-slug>/story.py` (spec-based shots, `engine_atlas/scenes.py`), `meta.json`, `i18n.json`.
   Shorts 20-30 s (hard max 35 s): hook in line 1, one core fact, payoff, closing question. Completion rate drives Shorts reach. Long-form 8-12 min: set `ATLAS_LANDSCAPE=1`.
3. `python3 engine2d/produce.py stories_atlas/<dir>/story.py --stage voice`, then `--preview`, and check the frames.
4. Run the render, audio and final stages. validate() must pass (−14 LUFS, length, resolution).
5. QA: copy the dir to `stories2d/<slug>/`, run `engine2d/qa.py`, write `work2d/<slug>/qa_judged.json`. You need ≥85 and no critical score below 7.
6. Cover: `engine2d/cover.py` gives `output/<slug>_thumb.png`.
7. Publish: `python3 engine_atlas/publish.py stories_atlas/<dir> --publish-at 2026-12-19T13:00:00Z`

## Rules
- No invented facts. Fiction is never labeled "true".
- Voice: ElevenLabs eleven_turbo_v2_5 (0.5 credit/char), narrator Eric. Reuse cached SFX.
- Multi-language audio tracks are Studio-only. Titles, descriptions and captions are localized via the API.

## Engagement
- After each video goes public, `python3 engine_atlas/comment.py` posts its closing question as a channel comment (50 units).
  The API cannot pin; the owner pins in Studio.


## Voice policy (owner decision 2026-12-21)
- Shorts: ElevenLabs Eric (`NO_KOKORO_FALLBACK=1`).
- Long-forms: Eric while the monthly credits allow about one. Any other long-form is narrated **entirely** by the free Kokoro voice: `FORCE_KOKORO=1 ATLAS_LANDSCAPE=1`.
- Never mix voices inside one video.

## Measured voice cost (2026-12-24, corrects earlier estimates)
- `eleven_turbo_v2_5`: ~0.2 credits/character, so ~100 per Short and ~1,400 per 8-minute long-form.
- `eleven_multilingual_v2`: ~0.4 credits/character, so ~200 per Short and ~2,800 per long-form.
- 60 Shorts + 8 long-forms a month on the better model is ~34,000 of 40,000 credits. The free voice is not needed for budget reasons.

## Fact checks
- Look every claim up online before voicing. Do not write "checked" in a story file from memory.
- 048 and 050 were corrected on 2026-12-24 after a web check found errors.

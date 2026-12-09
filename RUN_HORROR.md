# Maplewick horror studio: production run (one Short per run)

Each run produces, checks and schedules ONE original animated horror Short. Every step is idempotent;
skip what is already done for a slug (see `python3 engine2d/db.py report`).

## Guard rails (never break)
- Fiction only. Never call a story "true". No gore, real crimes, real people, or copied scripts/characters.
- `engine/upload.py` is the only uploader; it checks the channel is UCuKGjBZCQPHlf1iKFh-iNAw before uploading.
- Upload private + publishAt; never publish immediately; never re-upload a slug; max 2 per UTC day.
- Never print or commit secrets. ElevenLabs and YouTube keys live only in the environment.
- Don't buy anything. Check ElevenLabs balance first; stop if fewer than 3,000 characters are left.
- No vidIQ. Quality over quantity: a Short that fails QA is fixed or dropped, never uploaded.

## Steps
1. `git pull`; `python3 engine2d/db.py report`. If 3+ approved Shorts are queued and unscheduled, skip to step 8.
2. Read `STORY_GUIDE_HORROR.md` (mandatory rules for hooks, shown twists, endings, shots). Pick a premise: read `research/horror_research.md`, `research/concepts.json` and `db.py concepts`.
   Category mix: 50% everyday horror, 30% disturbing encounters, 20% supernatural. No repeated premise or twist.
3. Write `stories2d/<NNN-slug>/story.py` (LINES, SHOTS, SFX, MUSIC) + `meta.json`, using existing
   cast/sets where they fit; add new designs to `engine2d/cast.py` / `engine2d/sets.py` when needed.
   Runtime 25-45 s; the first line is the hook; the first frame shows the anomaly.
4. `python3 engine2d/produce.py stories2d/<slug>/story.py --preview`. Look at every preview still and fix
   framing, darkness and caption overlap. Repeat until clean.
5. Render: `python3 engine2d/produce.py stories2d/<slug>/story.py --stage render` then `--stage audio`
   then `--stage final` (each <= 2 h; run in the background and resume, since stages cache).
6. QA: `python3 engine2d/qa.py <slug>`, look at `work2d/<slug>/qa_strips.png`, write the judged scores
   honestly to `work2d/<slug>/qa_judged.json`, run qa.py again. PASS needs >= 85 and no critical < 7.
7. Cover: `python3 engine2d/cover.py <slug>` (writes output/<slug>_thumb.png).
8. Upload: `python3 engine/upload.py stories2d/<slug>/meta.json output/<slug>.mp4 --publish-at "$(python3 engine/upload.py --next-slot | tail -1)"`.
   Then `python3 engine2d/db.py` records come from upload; confirm the VERIFY line says ok.
9. `python3 engine2d/analytics.py` (24h/72h/7d checkpoints), then commit and push (`git add -A; git commit; git push`).

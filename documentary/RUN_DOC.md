# Documentary run: produce ONE 8–15 minute animated history documentary

Agent: `.claude/agents/documentary-producer.md`. Shorts keep using `RUN.md`; nothing here changes them.
A full run takes **about 10–14 hours** on a 4-CPU machine with no GPU (the 3D render is ~6–8 h of it).

## 0. Guard rails (same spirit as RUN.md)
- Recurring production is **off**: `documentary/config.json` → `"enabled": false`. Only the owner turns it on,
  after watching a sample and creating `documentary/APPROVED`.
- Uploads go through `engine/upload.py --profile documentary` only: not made for kids, category 27
  (Education), "altered or synthetic content" disclosed, **private with no publish time** while
  `hold_uploads` is true. The owner publishes from YouTube Studio.
- Never re-upload a slug in `posts.jsonl`. Never commit `output/`, `work/`, `voices/`. No secrets anywhere.

## 1. Setup
```bash
cd /home/user/maplewick-autopilot && bash setup.sh
```

## 2. Pick a topic
Niches: `documentary/config.json` → `niches`. Choose an event with (a) at least two independent, reachable
sources for every key fact, (b) a physical setting the 3D world can show, (c) no living private individuals.
Avoid topics already in `documentary/projects/`.

## 3. Research → `documentary/projects/<NNN-slug>/research.json`
Copy the structure of `001-molasses-flood/research.json`: `sources` (title, url, kind), `claims`
(text, sources, status verified|disputed, note), `rejected` (text, reason).
```bash
python3 documentary/engine/produce.py <slug> --to research-qc
```

## 4. Script → `doc.json`
Copy `001-molasses-flood/doc.json`. Shot kinds: `3d`, `map`, `timeline`, `chart`, `card`, `title`,
`memorial`, `archival`, `end`. Include the disclaimer card, `real_cast`, `portrayal` notes, `hook`,
`hook_claims`, `title_options`, `thumb_text`, `tags`. Then:
```bash
python3 documentary/engine/produce.py <slug> --from narrate --to stills
```
Look at every still in `work/doc-<slug>/stills/`. Fix cameras and re-run `render3d.py <slug> --stills --shots sNN`.

## 5. Render (resumable; safe to re-run after any interruption)
In a cloud session the container is recycled a few minutes after the session goes idle, which kills a
detached (`nohup`) render. Run the render as a **tracked background command** (Bash `run_in_background`,
timeout 2 h) so the session stays alive, and re-run it each time it is stopped; finished frames are kept:
```bash
python3 documentary/engine/render3d.py <slug> --samples 2 >> work/doc-<slug>/render.log 2>&1
```
Before the full render, smoke-test every 3D shot with one still each (catches scene bugs in minutes, not hours):
`python3 documentary/engine/scene3d.py documentary/projects/<slug>/doc.json <shot> /tmp/smoke/<shot> 1 --still --samples 1`
Progress: `work/doc-<slug>/3d/progress.json`.

## 6. Finish and check
```bash
python3 documentary/engine/produce.py <slug> --from audio --to final-qc
```
Then make a contact sheet (one frame every 10 s) and look at it. QC must print `QC PASSED final`.

## 7. Upload (only when allowed)
```bash
python3 documentary/engine/produce.py <slug> --from upload --to upload
```
It refuses with the reason if `documentary/APPROVED`, `"enabled": true` or a passed final QC is missing.

## Enabling recurring production (owner only)
1. Watch the sample, read its description and sources.
2. `touch documentary/APPROVED`, set `"enabled": true` in `documentary/config.json`, commit.
3. Schedule a weekly session that runs this file (max `max_per_week` films). Keep `hold_uploads` true
   until you trust the output; then set it false to let uploads schedule themselves at `slots_utc`.

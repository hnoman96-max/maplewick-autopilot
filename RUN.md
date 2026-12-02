# Autopilot run: produce and schedule ONE 3D "In this town" Short

Each scheduled session runs these steps in order, then stops. A run takes about 5–6 hours
(the 3D render is CPU-only). Two runs a day produce two videos a day.

Tracker page: see `config.json` → `tracker`. Update it with the `ArtifactData` tool at every
step marked **[tracker]** (collection `episodes`, doc id = slug; doc `status/autopilot` → append
to `events`, keep the last 40).

## 0. Guard rails
- Never upload anything until `APPROVED` exists in the repo root (the owner approved the sample).
- Never schedule more than `max_per_day` videos on one UTC day (`engine/upload.py` enforces this).
- Never re-upload a slug that is in `posts.jsonl`.
- Never put secrets in git, chat, or the tracker.
- `engine/upload.py` is the ONLY uploader. Never use ultimate-youtube's `yt_publish.py`, Blotato, or any
  other publishing tool, and never sign up for or pay for any service.
- While `config.json` has `"hold_uploads": true`, uploads go up PRIVATE with no publish time. Leave them
  for the owner to review in YouTube Studio; only the owner sets `hold_uploads` back to false.

## 1. Setup
The repo is github.com/hnoman96-max/maplewick-autopilot. If it is not already in the session:
call `add_repo` (owner hnoman96-max, repo maplewick-autopilot, access push), clone it to
/home/user/maplewick-autopilot, then:
```bash
cd /home/user/maplewick-autopilot && bash setup.sh
```
`setup.sh` installs the pinned YouTube skills (yt-* and ultimate-youtube). Optional env vars that unlock
research: `YOUTUBE_API_KEY` (free Data API key) and `YT_READ_REFRESH_TOKEN` (read-only analytics token).
Without them those research sections are skipped, never invented.

## 2. Learn from what's live
If `posts.jsonl` has uploads and the YouTube keys exist: `python3 engine/stats.py`.
Update each live episode's `views` in the tracker **[tracker]**. Note which rules, moods and hooks
have the highest `views_per_hour`; lean the next story toward them.

Then research and competitor analysis (read-only, safe to run every time):
```bash
python3 engine/research.py      # -> research/latest.md
```
Read `research/latest.md`: our 28-day analytics, competitor breakout Shorts, niche Shorts pulling far
beyond their subscribers, autocomplete phrases. Take patterns (rule types, numbers, stakes, title
shapes), never titles or scripts. Sections marked SKIPPED or FAILED: note the reason in the tracker
event and carry on.

## 3. Pick or write the story
- Use the lowest-numbered `stories/*/story3d.json` that is not in `posts.jsonl` and has no
  `RESERVED` or `CLAIMED` file. Immediately create `stories/<slug>/CLAIMED` (with the date) and push,
  so two runs never pick the same story. If a CLAIMED story is older than 24 h and not uploaded,
  the earlier run died: you may take it over.
- If fewer than 3 unrendered stories remain, write new ones first (keep the backlog at 3+):
  - Read `STORY_GUIDE.md`, `VOICE.md`, and every existing story's hook and title.
  - Use `/yt-script`: write 5 hooks in the shape "In this town, <rule>. <number>. So why <stakes>?",
    score them with `python3 ~/.claude/skills/yt-script/hookscore.py`; write 10+ and keep one that scores 90+ and sounds natural (see STORY_GUIDE "The bar").
  - Use `/yt-package`: 3+ title/thumbnail pairs through `title.py`, keep one that scores 100.
  - Read `stats.json` (if present): favor the rule families, moods and endings with the highest views_per_hour.
  - Read `research/latest.md`: let competitor breakouts and search demand steer the rule and stakes.
  - Follow "US audience" in STORY_GUIDE.md (American English, US settings and seasonal dates).
  - Structure: hook → rule shown → exception (me) → problem with a deadline → twist → payoff →
    one-line ending question. 7–10 shots, 140–180 words, at least one line by another character.
  - Use only supported sets/times/actions/props/camera presets (see `engine3d/build.py`).
  - `python3 engine/dupcheck.py stories/<slug>/story3d.json` must print `OK unique`.
  - `python3 engine/qc.py stories/<slug>/story3d.json` must print `QC OK` (hook >= 90, title 100,
    SEO lint 0 errors, unique, basics). Fix and re-run until it does.
- **[tracker]** set the episode to `scripted` (title, hook_score, thumb_text).

## 4. Voice + preview stills (quality gate 1)
```bash
python3 engine3d/make3d.py stories/<slug>/story3d.json --stage voice
python3 engine3d/make3d.py stories/<slug>/story3d.json --stage stills
```
Look at the 3 stills of EVERY shot. Fix and re-run that shot if: a face is hidden or seen from
behind when it matters, the camera is inside an object, someone is cut off, the frame is too
dark, or characters overlap. Total length should be 45–75 s.

## 5. Render (resumable) **[tracker]** status `rendering`, update `progress` every ~30 min
```bash
# Background commands are stopped after 2 hours, so render in batches of 2 shots per command
# (each batch ~30-60 min). Already-rendered frames are skipped, so re-running is always safe.
python3 engine3d/make3d.py stories/<slug>/story3d.json --stage render --shots 1,2
python3 engine3d/make3d.py stories/<slug>/story3d.json --stage render --shots 3,4   # ...and so on to the last shot
python3 engine3d/thumb.py stories/<slug>/story3d.json
python3 engine3d/make3d.py stories/<slug>/story3d.json --stage final
```

## 6. Final QA (quality gate 2)
- Pull ~12 frames across the MP4 with ffmpeg and look at them: subtitles readable and not
  overlapping faces, counters correct, no black or broken frames.
- `ffmpeg -i output/<slug>.mp4 -af ebur128 -f null -` → integrated loudness between -16 and -13 LUFS.
- Duration matches the narration. If anything fails, fix and re-render only the affected shot.
- `python3 engine/qc.py stories/<slug>/story3d.json` still prints `QC OK` (metadata may have changed).
**[tracker]** status `ready`, duration.

## 7. Upload and schedule (only if `APPROVED` exists)
```bash
python3 engine/upload.py stories/<slug>/story3d.json output/<slug>.mp4
```
It picks the next free slot (19:00 / 23:00 UTC) and attaches the thumbnail. With `hold_uploads` on it
uploads private with no publish time instead: **[tracker]** status `held`, and tell the owner the URL.
If it prints NOT CONNECTED / AUTH FAILED: leave the episode `ready`, log the message in the
tracker, and stop. **[tracker]** status `scheduled`, scheduled_for, video_url.
After the publish time passes, later runs move it to `live`.

## 8. Save
```bash
git add stories posts.jsonl stats.json research/latest.md && git commit -m "Short <slug>" && git push
```
Never commit `output/`, `work/`, `voices/`, `cache/`.

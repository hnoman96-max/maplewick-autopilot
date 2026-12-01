# Autopilot run: one new Short for Maplewick Stories

Each scheduled session follows these steps exactly, then stops.

## 1. Setup
```bash
bash setup.sh
```

## 2. Check the daily limit
Count the lines in `posts.jsonl` dated today (UTC). If there are already `max_per_day` (see
`config.json`), report "daily limit reached" and stop.

## 3. Write a NEW story
- Read `STORY_GUIDE.md` and `~/.claude/youtube/voice.md` (fall back to `VOICE.md` in this repo).
- Read every `stories/*/story.json` title and premise. **Never repeat a town rule**, and vary the
  setting, mood and main character.
- If a past video's `posts.jsonl` entry ends in "Part 2?" and no part 2 exists yet, you MAY write
  that part 2 instead (at most one in three videos).
- Score 5 hook lines with `python3 ~/.claude/skills/yt-script/hookscore.py` if it is installed;
  otherwise pick the hook that best names a weird rule and a personal stake.
- Save it as `stories/NNN-short-slug/story.json` (NNN = next number).

## 4. Render and check
```bash
python3 engine/render.py stories/NNN-slug/story.json --preview
```
Open 2-3 `output/preview_*.png` files and look at them. Fix overlapping characters, captions
that are cut off, or a story longer than 58 seconds, then render again.

## 5. Upload
```bash
python3 engine/upload.py stories/NNN-slug/story.json output/NNN-slug.mp4
```
If it prints NOT CONNECTED or AUTH FAILED, do not retry. Commit the story anyway, and report the
exact message.

## 6. Save history
```bash
git add stories posts.jsonl && git commit -m "Short NNN: <title>" && git push
```
Never commit `output/`, `voices/` or any secret.

## 7. Update the status page
If the `ArtifactData` tool is available and `STATUS_ARTIFACT` is set in `config.json`, add a row
to the `posts` collection: `{slug, title, url, privacy, posted_at, status}` (status = "posted",
"limit", or "failed: <reason>").

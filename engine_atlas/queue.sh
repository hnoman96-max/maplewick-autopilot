#!/bin/bash
# Restart-safe render queue for Atlas videos. Re-run any time (e.g. after a container restart):
#   nohup setsid bash engine_atlas/queue.sh > /tmp/atlas_queue.log 2>&1 < /dev/null &
# Each line of engine_atlas/queue.txt is "<story dir> <mode>", mode = short | short-free | long-el | long-free.
# QUEUE=<file> uses another list; REDO=1 also renders videos that are already on YouTube (re-made Shorts, see replace.py).
# A job is skipped when output/atlas-<dir>.mp4 is newer than its story.py. Shorts never fall back to the free voice.
cd "$(dirname "$0")/.."
unset ATLAS_LANDSCAPE FORCE_KOKORO NO_KOKORO_FALLBACK  # each job sets its own; a leaked landscape flag rendered Shorts sideways on 2026-12-24
LOCK=/tmp/atlas_queue.lock
exec 9>"$LOCK"; flock -n 9 || { echo "queue already running"; exit 0; }
while read -r d mode <&3; do
  [ -z "$d" ] && continue; case "$d" in \#*) continue;; esac
  out="output/atlas-$d.mp4"; st="stories_atlas/$d/story.py"
  if [ -f "$out" ] && [ "$out" -nt "$st" ]; then echo "skip $d (done)"; continue; fi
  # a new container has no mp4 files: never re-render what is already on YouTube
  if [ -z "$REDO" ] && grep -qF "| $d | uploaded" SCHEDULE_ATLAS.md; then echo "skip $d (uploaded)"; continue; fi
  echo "=== $d ($mode) $(date -u +%FT%TZ)"
  case "$mode" in
    short) env="NO_KOKORO_FALLBACK=1"; python3 engine_atlas/short_kit.py "stories_atlas/$d" >/dev/null;;
    short-free) env="FORCE_KOKORO=1"; python3 engine_atlas/short_kit.py "stories_atlas/$d" >/dev/null;;
    long-el) env="NO_KOKORO_FALLBACK=1 ATLAS_LANDSCAPE=1";;
    long-free) env="FORCE_KOKORO=1 ATLAS_LANDSCAPE=1";;
  esac
  w="work2d/atlas-$d"
  # segment cache (seg*.done) does not notice story/voice changes: drop it when the story is newer than the cached segments
  if [ -f "$w/segs.txt" ] && [ "$st" -nt "$w/segs.txt" ]; then echo "story changed: clearing cached segments"; rm -f "$w"/seg*; fi
  ok=1
  for stage in voice render audio final; do
    env $env python3 engine2d/produce.py "$st" --stage $stage 2>&1 | grep -E "voice:|\"pass\"|Traceback|failed|Error" || true
    [ "${PIPESTATUS[0]}" = "0" ] || { ok=0; echo "FAILED $d at $stage"; break; }
  done
  [ $ok = 1 ] || continue
  mkdir -p "stories2d/atlas-$d"; cp "stories_atlas/$d"/{story.py,meta.json,i18n.json} "stories2d/atlas-$d/"
  echo "== $d $(timeout 1200 python3 engine2d/qa.py atlas-$d 2>&1 | grep -E 'TOTAL' | tr -s ' ')"
done 3< "${QUEUE:-engine_atlas/queue.txt}"
echo QUEUE_DONE

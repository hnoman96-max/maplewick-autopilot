#!/usr/bin/env bash
# Fresh-container setup for the 3D pipeline: Blender (bpy), software OpenGL for Eevee,
# FluidSynth + MIT SoundFont, Kokoro voice, Python deps. Safe to run repeatedly.
set -e
cd "$(dirname "$0")"
if ! python3 -c "import bpy" 2>/dev/null; then pip install -q bpy; fi
pip install -q kokoro-onnx soundfile mido numpy pillow requests
if ! command -v fluidsynth >/dev/null || [ ! -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ]; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
    fluidsynth fluid-soundfont-gm libegl1 libegl-mesa0 libgl1-mesa-dri libgles2 \
    libxkbcommon0 libxi6 libxrender1 libsm6 ffmpeg >/dev/null
fi
mkdir -p voices
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "voices/$f" ] || curl -sSfL -o "voices/$f" "https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/$f"
done
# Third-party YouTube skills, each pinned to a commit that was read in full before adoption.
# To update: read the new commit's diff, then change the hash here. Never install from a moving branch.
#   yt-*             hook scorer + title/thumbnail linter (RUN.md step 3, engine/qc.py)
#   ultimate-youtube research, competitors, analytics, SEO lint (engine/research.py, engine/qc.py)
# Not installed on purpose: forks that duplicate yt-* (kevin-kang-tido, nessalazne, utillayer; one
# rescores hooks differently), Blotato publishing (paid), ultimate-youtube's yt_publish.py
# (engine/upload.py is the only uploader).
install_skill() {  # repo commit src_subdir dest_marker
  pin="$HOME/.claude/skills/.pin-${1//\//_}"
  [ -f "$HOME/.claude/skills/$4" ] && [ "$(cat "$pin" 2>/dev/null)" = "$2" ] && return 0
  tmp=$(mktemp -d)
  git clone -q "https://github.com/$1" "$tmp/r" && git -C "$tmp/r" checkout -q "$2"
  mkdir -p "$HOME/.claude/skills"
  for d in "$tmp/r/$3"/*; do rm -rf "$HOME/.claude/skills/$(basename "$d")"; cp -r "$d" "$HOME/.claude/skills/"; done
  echo "$2" > "$pin"
  rm -rf "$tmp"
}
install_skill jakeschincariol/youtube-agent-skill a2feb21 skills yt-script/hookscore.py
install_skill ksriramreddy/ultimate-youtube-skill e5f1bf8 skills ultimate-youtube/SKILL.md
pip install -q "google-api-python-client>=2.100" "google-auth>=2.23" "google-auth-oauthlib>=1.2" \
  "youtube-transcript-api>=1.0" tzdata
python3 engine/ytbridge.py
mkdir -p "$HOME/.claude/youtube" && cp -n VOICE.md "$HOME/.claude/youtube/voice.md" 2>/dev/null || true
# 2D horror studio (engine2d): skia renderer, Whisper QA, Rhubarb lip-sync (MIT, pinned release)
pip install -q skia-python faster-whisper
if [ ! -x tools/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb ]; then
  mkdir -p tools && tmp=$(mktemp -d)
  curl -sSfL -o "$tmp/r.zip" https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip
  python3 -c "import zipfile,sys;zipfile.ZipFile(sys.argv[1]).extractall('tools')" "$tmp/r.zip"
  chmod +x tools/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb; rm -rf "$tmp"
fi
python3 engine2d/db.py init
echo "setup ok"

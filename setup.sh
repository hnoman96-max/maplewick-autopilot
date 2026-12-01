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
# YouTube writing skills (hook scorer, title/thumbnail linter)
if [ ! -f "$HOME/.claude/skills/yt-script/hookscore.py" ]; then
  tmp=$(mktemp -d) && git clone -q --depth 1 https://github.com/jakeschincariol/youtube-agent-skill "$tmp/yas" \
    && mkdir -p "$HOME/.claude/skills" && cp -r "$tmp"/yas/skills/yt-* "$HOME/.claude/skills/"
fi
mkdir -p "$HOME/.claude/youtube" && cp -n VOICE.md "$HOME/.claude/youtube/voice.md" 2>/dev/null || true
echo "setup ok"

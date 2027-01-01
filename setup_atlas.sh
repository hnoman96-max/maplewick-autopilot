#!/usr/bin/env bash
# Fresh-container setup for the Atlas of Why videos only (no Blender, no 3D). Safe to run repeatedly; about a minute.
# Flag SVGs for engine_atlas/chars.py land in tools/flags/package/flags/4x3.
set -e
cd "$(dirname "$0")"
mkdir -p voices tools/flags
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "voices/$f" ] || { curl -sSfL --retry 3 -o "voices/$f.part" "https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/$f" && mv "voices/$f.part" "voices/$f"; } &
done
[ -d tools/flags/package ] || (cd tools/flags && npm pack --silent flag-icons >/dev/null && tar xzf flag-icons-*.tgz && rm -f flag-icons-*.tgz) &
if ! ldconfig -p | grep -q libEGL.so.1 || ! command -v ffmpeg >/dev/null; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgles2 libgl1-mesa-dri fontconfig ffmpeg >/dev/null
fi
pip install -q --root-user-action=ignore skia-python faster-whisper kokoro-onnx soundfile mido numpy scipy pillow requests tzdata
wait
for f in voices/kokoro-v1.0.onnx voices/voices-v1.0.bin tools/flags/package/flags/4x3/fr.svg; do [ -s "$f" ] || { echo "MISSING $f"; exit 1; }; done
python3 -c "import skia, kokoro_onnx, faster_whisper, soundfile, scipy"
echo "atlas setup ok"

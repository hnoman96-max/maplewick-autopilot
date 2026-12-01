#!/usr/bin/env bash
# One-time (per fresh container) setup: Python deps + the free offline Piper voice.
set -e
cd "$(dirname "$0")"
pip install -q piper-tts numpy pillow requests
mkdir -p voices
for ext in onnx onnx.json; do
  f="voices/en_US-ryan-high.$ext"
  [ -s "$f" ] || curl -sSfL -o "$f" \
    "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/ryan/high/en_US-ryan-high.$ext"
done
echo "setup ok"

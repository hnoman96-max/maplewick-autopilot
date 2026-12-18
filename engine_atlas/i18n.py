"""Multi-language publishing helpers: translated subtitle tracks (SRT from the narration timeline) and
localized titles/descriptions. Translations live in the story folder as i18n.json:
  {"es": {"title": ..., "description": ..., "lines": [...one per LINES entry...]}, ...}
Captions cost 400 API units per track, so pick languages per video (see LANG_PRIORITY).
"""
import io
import json
import os
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://www.googleapis.com"
LANG_PRIORITY = ["es", "pt", "hi", "ar", "id", "fr", "de", "ja"]


def ts(t):
    h, rem = divmod(max(0.0, t), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"


def srt(timeline, lines, max_chars=42):
    """one cue per narration line; long lines split in two timed halves"""
    out, k = [], 1
    for ln, text in zip(timeline["lines"], lines):
        if not text:
            continue
        a, b = ln["start"], ln["end"] + 0.25
        parts = [text]
        if len(text) > max_chars:
            words = text.split()
            mid = len(words) // 2
            parts = [" ".join(words[:mid]), " ".join(words[mid:])]
        step = (b - a) / len(parts)
        for i, ptxt in enumerate(parts):
            out.append(f"{k}\n{ts(a + i * step)} --> {ts(a + (i + 1) * step)}\n{ptxt}\n")
            k += 1
    return "\n".join(out)


def upload_caption(tok, video_id, lang, srt_text, name=None):
    meta = {"snippet": {"videoId": video_id, "language": lang, "name": name or "", "isDraft": False}}
    boundary = "atlasboundary"
    body = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n"
            f"--{boundary}\r\nContent-Type: application/octet-stream\r\n\r\n{srt_text}\r\n--{boundary}--\r\n").encode("utf-8")
    r = requests.post(f"{API}/upload/youtube/v3/captions?uploadType=multipart&part=snippet", data=body,
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/related; boundary={boundary}"}, timeout=60)
    return r.status_code, (r.json().get("id") if r.status_code == 200 else r.text[:200])


def localizations(i18n):
    return {lang: {"title": v["title"][:100], "description": v.get("description", "")[:4900]}
            for lang, v in i18n.items() if v.get("title")}

"""Packaging for a finished documentary: thumbnail, title, description (chapters + sources + disclosure), tags.

usage: python3 documentary/engine/metadata.py <slug>

Writes output/<slug>_thumb.png (1280x720) and output/<slug>_meta.json, which engine/upload.py reads
with --profile documentary. Every factual sentence in the description must come from a verified claim
(hook_claims in doc.json); qc.py checks that.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load, work_dir  # noqa: E402
import graphics as G  # noqa: E402

CREDITS = """Credits and licenses
Narration voice: Kokoro-82M text-to-speech (Apache-2.0), synthetic voice.
Music: composed for this film and rendered with the FluidR3_GM SoundFont (MIT).
Sound effects, 3D scenes, maps and charts: generated for this film with Blender (GPL tool; output is ours), Python and FFmpeg.
Map data: us-atlas / world-atlas (ISC), from U.S. Census Bureau and Natural Earth public-domain data.
Fonts: Caladea, Inter, Liberation Serif (SIL Open Font License)."""

DISCLOSURE = """About this film
The 3D scenes are dramatized reconstructions made with computer graphics; they are labelled DRAMATIZATION on screen. \
People shown in them are portrayals, not likenesses, and no dialogue has been invented. \
Maps, timelines and charts show the historical record and are labelled as such. \
Every narrated fact was checked against at least two independent sources, listed below; \
where sources disagree (for example the wave's speed and the damage totals) the film says so."""


def fmt(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def chapters(doc, timing):
    titles = {c["id"]: c["title"] for c in doc["chapters"]}
    out = [(0.0, titles[doc["chapters"][0]["id"]])]
    for seg in timing["shots"]:
        if seg.get("chapter_card"):
            out.append((seg["start"], titles.get(seg["chapter_card"], seg["chapter_card"])))
    return out


def used_sources(doc, research):
    keys = []
    for s in doc["shots"]:
        for c in s.get("claims", []):
            for k in research["claims"].get(c, {}).get("sources", []):
                if k not in keys:
                    keys.append(k)
    return [research["sources"][k] for k in keys if k in research["sources"]]


def description(doc, research, timing, limit=4900):
    from assemble import short_source
    head = [doc["hook"], "", "Chapters"] + [f"{fmt(t)} {name}" for t, name in chapters(doc, timing)]
    head += ["", DISCLOSURE, "", CREDITS, "", "Sources"]
    srcs = sorted(used_sources(doc, research), key=lambda s: s.get("kind") == "tertiary")  # primary/secondary first
    lines = [f"- {short_source(s)}: {s['url']}" for s in srcs]
    while lines and len("\n".join(head + lines)) > limit:  # YouTube limit 5000: drop tertiary sources last-listed
        lines.pop()
        dropped = len(srcs) - len(lines)
        tail = f"(+{dropped} more sources in the research file)"
        if len("\n".join(head + lines + [tail])) <= limit:
            return "\n".join(head + lines + [tail])
    return "\n".join(head + lines)


def frame_for_thumb(doc, slug):
    work = work_dir(slug)
    sid, at = doc.get("thumb_shot"), float(doc.get("thumb_at", 0.5))
    d = os.path.join(work, "3d", sid or "")
    frames = sorted(f for f in os.listdir(d) if f.startswith("f_")) if sid and os.path.isdir(d) else []
    if frames:
        return Image.open(os.path.join(d, frames[min(len(frames) - 1, int(len(frames) * at))])).convert("RGB")
    st = os.path.join(work, "stills", sid or "")
    if os.path.isdir(st) and os.listdir(st):
        return Image.open(os.path.join(st, sorted(os.listdir(st))[-1])).convert("RGB")
    return G.paper_bg(0, (60, 30, 12))


def thumbnail(doc, slug, out):
    im = frame_for_thumb(doc, slug).resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.12)
    shade = Image.new("L", (1280, 720), 0)
    sd = ImageDraw.Draw(shade)
    for x in range(1280):  # dark gradient on the left for legible text
        sd.line([(x, 0), (x, 720)], fill=int(max(0, 210 - x * 0.33)))
    im = Image.composite(Image.new("RGB", im.size, (8, 5, 3)), im, shade)
    d = ImageDraw.Draw(im)
    y = 170
    for i, line in enumerate(doc.get("thumb_text", [doc["title"]])):
        f = G.F("bold", 112)
        col = (255, 248, 232) if i == 0 else (240, 150, 40)
        for dx, dy in ((4, 5), (2, 2)):
            d.text((60 + dx, y + dy), line, font=f, fill=(0, 0, 0))
        d.text((60, y), line, font=f, fill=col)
        y += 128
    if doc.get("thumb_sub"):
        f = G.F("semi", 46)
        d.rounded_rectangle([60, y + 24, 80 + d.textlength(doc["thumb_sub"], font=f) + 20, y + 92], 8, fill=(170, 30, 20))
        d.text((80, y + 32), doc["thumb_sub"], font=f, fill=(255, 255, 255))
    im = im.filter(ImageFilter.UnsharpMask(2, 60, 2))
    im.save(out)
    return out


def run(slug):
    doc, research = load(slug)
    slug = doc["slug"]
    timing = json.load(open(os.path.join(work_dir(slug), "timing.json")))
    out_dir = os.path.join(ROOT, "output")
    os.makedirs(out_dir, exist_ok=True)
    thumb = thumbnail(doc, slug, os.path.join(out_dir, slug + "_thumb.png"))
    meta = {"slug": slug, "title": doc["title"][:100], "title_options": doc.get("title_options", []),
            "description": description(doc, research, timing), "tags": doc.get("tags", [])[:15],
            "chapters": [[round(t, 2), n] for t, n in chapters(doc, timing)],
            "thumbnail": os.path.relpath(thumb, ROOT), "captions": f"output/{slug}.srt",
            "contains_synthetic_media": True, "made_for_kids": False}
    path = os.path.join(out_dir, slug + "_meta.json")
    json.dump(meta, open(path, "w"), indent=1)
    print("OK", path, thumb)
    return meta


if __name__ == "__main__":
    run(sys.argv[1])

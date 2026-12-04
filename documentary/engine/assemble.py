"""Assemble the final documentary: 3D (interpolated to 30 fps) + motion graphics + overlays + mix.

usage: python3 documentary/engine/assemble.py <slug> [--preview SECONDS] [--allow-missing]

Overlays make the fact/fiction line visible at all times:
  * a label on every segment: DRAMATIZATION (3D), MAP, TIMELINE, REPORTED DATA, RESEARCH ESTIMATE, ILLUSTRATION, HISTORICAL RECORD
  * the sources behind each narrated claim, shown for the first seconds of the shot
  * "dramatized portrayal" notes whenever a real person is depicted
  * burned-in captions (also exported as .srt / .vtt for YouTube)
"""
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, FPS, H, ROOT, W, load, work_dir  # noqa: E402
import graphics as G  # noqa: E402

XFADE = 8  # frames of crossfade between 3D shots

LABELS = {"3d": ("DRAMATIZATION", "3D reconstruction"), "map": ("MAP", None), "timeline": ("TIMELINE", None),
          "memorial": ("HISTORICAL RECORD", None), "archival": ("ILLUSTRATION", None)}
CHART_LABELS = {"temperature": ("REPORTED DATA", "values as reported"), "viscosity": ("RESEARCH ESTIMATE", None),
                "gravity": ("ILLUSTRATION", "simplified physics")}


def short_source(src):
    m = re.search(r"\(([^,()]+)(?:,[^()]*)?\)\s*$", src["title"])
    return m.group(1).strip() if m else src["title"].split(":")[0][:40]


def sources_for(shot, research):
    names = []
    for c in shot.get("claims", []):
        cl = research["claims"].get(c)
        if not cl:
            continue
        ranked = sorted(cl["sources"], key=lambda s: research["sources"].get(s, {}).get("kind") == "tertiary")
        for s in ranked:
            if s in research["sources"]:
                nm = short_source(research["sources"][s])
                if nm not in names:
                    names.append(nm)
    return names[:3]


def badge_layer(shot, research):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    kind = shot["kind"] if shot else None
    lab = CHART_LABELS.get(shot.get("chart")) if kind == "chart" else LABELS.get(kind)
    if lab:
        main, sub = lab
        f = G.F("bold", 24)
        w = d.textlength(main, font=f) + 8 * len(main) * 0.3
        d.rounded_rectangle([44, 38, 44 + w + 36, 84], 6, fill=(0, 0, 0, 120), outline=(222, 146, 52, 230), width=2)
        x = 62
        for ch in main:
            d.text((x, 47), ch, font=f, fill=(242, 234, 216, 255))
            x += d.textlength(ch, font=f) + 2.4
        if sub:
            d.text((48, 92), sub, font=G.F("italic", 24), fill=(242, 234, 216, 200))
    if kind == "3d" and shot.get("portrayal"):
        d.text((48, 130 if lab and lab[1] else 96), shot["portrayal"], font=G.F("italic", 24), fill=(242, 234, 216, 210))
    if kind == "3d" and shot.get("dramatized_detail"):
        d.text((48, 130), "Scene details are illustrative", font=G.F("italic", 24), fill=(242, 234, 216, 210))
    return lay


def source_layer(names):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not names:
        return lay
    d = ImageDraw.Draw(lay)
    s = "Source: " + " · ".join(names)
    f = G.F("sans", 24)
    w = d.textlength(s, font=f)
    d.rounded_rectangle([W - w - 80, 38, W - 44, 84], 6, fill=(0, 0, 0, 120))
    d.text((W - w - 62, 47), s, font=f, fill=(242, 234, 216, 235))
    return lay


def caption_cues(timing):
    cues = []
    for seg in timing["shots"]:
        words = seg.get("words") or []
        cur = []
        for w in words:
            cur.append(w)
            text = " ".join(x[0] for x in cur)
            if len(text) > 44 or w[0].endswith((".", "?", "!")) or (w[0].endswith(",") and len(text) > 26):
                cues.append([seg["start"] + cur[0][1], seg["start"] + cur[-1][2] + 0.15, text])
                cur = []
        if cur:
            cues.append([seg["start"] + cur[0][1], seg["start"] + cur[-1][2] + 0.15, " ".join(x[0] for x in cur)])
    for i in range(len(cues) - 1):  # never overlap
        cues[i][1] = min(cues[i][1], cues[i + 1][0] - 0.02)
    return cues


def ts(t, sep=","):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s % 1) * 1000)) % 1000:03d}"


def write_subs(cues, base):
    with open(base + ".srt", "w") as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
    with open(base + ".vtt", "w") as f:
        f.write("WEBVTT\n\n")
        for a, b, t in cues:
            f.write(f"{ts(a, '.')} --> {ts(b, '.')}\n{t}\n\n")


_CAP = {}


def caption_img(text):
    if text not in _CAP:
        f = G.F("semi", 40)
        tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        w = tmp.textlength(text, font=f)
        im = Image.new("RGBA", (int(w) + 48, 66), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, im.width - 1, 65], 10, fill=(0, 0, 0, 150))
        d.text((24, 9), text, font=f, fill=(250, 246, 236, 255))
        _CAP[text] = im
    return _CAP[text]


TARGET_LUMA = 0.22


def auto_gamma(src, frames, max_gamma=2.2):
    """Gamma (>1 brightens) that brings the shot's mean luma up to TARGET_LUMA; 1.0 if bright enough."""
    lums = []
    for f in frames[:: max(1, len(frames) // 6)]:
        a = np.asarray(Image.open(os.path.join(src, f)).convert("RGB").resize((320, 180)), np.float32) / 255
        lums.append(float((a @ np.array([0.299, 0.587, 0.114], np.float32)).mean()))
    lum = float(np.mean(lums)) if lums else 1.0
    if lum >= TARGET_LUMA:
        return 1.0
    return min(max_gamma, np.log(lum) / np.log(TARGET_LUMA)) if lum > 1e-3 else max_gamma


def interp_3d(work, sid, nout, allow_missing=False):
    """15 fps PNGs -> 30 fps motion-interpolated mp4 (cached)."""
    src = os.path.join(work, "3d", sid)
    out = os.path.join(work, "3d30", sid + ".mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    frames = sorted(f for f in os.listdir(src)) if os.path.isdir(src) else []
    frames = [f for f in frames if f.startswith("f_")]
    if os.path.exists(out) and os.path.getmtime(out) > max((os.path.getmtime(os.path.join(src, f)) for f in frames), default=0):
        return out
    if not frames:
        if allow_missing:
            return None
        sys.exit(f"MISSING 3D frames for {sid}: render it first")
    vf = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    g = auto_gamma(src, frames)
    if g > 1.01:  # auto-exposure: lift dark dusk/night renders so the scene stays readable on any screen
        e = f"255*pow(val/255\\,{1 / g:.4f})"
        vf = f"lutrgb=r='{e}':g='{e}':b='{e}'," + vf
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "15", "-i", os.path.join(src, "f_%04d.png"),
                    "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out],
                   check=True)
    return out


def video_frames(path, n):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-"], stdout=subprocess.PIPE)
    last = None
    for _ in range(n):
        buf = p.stdout.read(W * H * 3)
        if len(buf) == W * H * 3:
            last = Image.frombuffer("RGB", (W, H), buf)
        yield last.copy() if last is not None else Image.new("RGB", (W, H))
    p.stdout.close()
    p.wait()


def placeholder(shot, n):
    for f in range(n):
        im = G.paper_bg(f / FPS, (40, 20, 20))
        d = ImageDraw.Draw(im)
        G.text_center(d, 500, f"[3D shot {shot['id']} not rendered yet]", G.F("semi", 48), (240, 200, 160))
        yield im


def run(slug, preview=None, allow_missing=False):
    doc, research = load(slug)
    work = work_dir(doc["slug"])
    timing = json.load(open(os.path.join(work, "timing.json")))
    shots = {s["id"]: s for s in doc["shots"]}
    out_dir = os.path.join(ROOT, "output")
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, doc["slug"])
    cues = caption_cues(timing)
    write_subs(cues, base)
    total = timing["total"] if not preview else min(preview, timing["total"])
    out = base + (".mp4" if not preview else "_preview.mp4")
    mix = os.path.join(work, "mix.wav")
    grade = "noise=alls=3:allf=t,vignette=angle=PI/6"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", mix, "-t", f"{total:.3f}", "-vf", grade,
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-r", str(FPS), "-af", "alimiter=limit=0.83:level=false", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    burn = CONFIG.get("burn_captions", True)
    chap_n = 0
    prev_last = None
    prev_kind = None
    written = 0
    limit = int(round(total * FPS))
    for seg in timing["shots"]:
        if written >= limit:
            break
        n = int(round(seg["dur"] * FPS))
        shot = shots.get(seg["id"])
        if seg.get("chapter_card"):
            chap_n += 1
            gen = G.chapter(seg["chapter_card"], chap_n + 0, seg["dur"])
            kind = "chapter"
        elif shot["kind"] == "3d":
            path = interp_3d(work, shot["id"], n, allow_missing)
            gen = video_frames(path, n) if path else placeholder(shot, n)
            kind = "3d"
        else:
            gen = G.GEN[shot["kind"]](shot, seg["dur"], {"archival": {}})
            kind = shot["kind"]
        badge = badge_layer(shot, research) if shot else None
        src = source_layer(sources_for(shot, research)) if shot else None
        for f, img in enumerate(gen):
            if f >= n or written >= limit:
                break
            t_glob = seg["start"] + f / FPS
            frame = img.convert("RGBA")
            if badge is not None:
                frame.alpha_composite(badge)
            if src is not None and f < int(5.5 * FPS):
                a = min(1.0, f / 12, (5.5 * FPS - f) / 12)
                if a >= 1:
                    frame.alpha_composite(src)
                else:
                    frame = Image.alpha_composite(frame, Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), src, a))
            if burn:
                for a_, b_, text in cues:
                    if a_ <= t_glob < b_:
                        ci = caption_img(text)
                        frame.alpha_composite(ci, ((W - ci.width) // 2, H - 150))
                        break
            rgb = frame.convert("RGB")
            if f < XFADE and prev_last is not None and kind == "3d" and prev_kind == "3d":
                rgb = Image.blend(prev_last, rgb, (f + 1) / (XFADE + 1))
            ff.stdin.write(rgb.tobytes())
            written += 1
            if f == n - 1:
                prev_last = rgb
        while written < min(limit, int(round((seg["start"] + seg["dur"]) * FPS))):  # pad short generators
            ff.stdin.write(prev_last.tobytes() if prev_last is not None else bytes(W * H * 3))
            written += 1
        prev_kind = kind
        print(f"{seg['id']:10s} {written / FPS:7.1f}s", flush=True)
    ff.stdin.close()
    ff.wait()
    print("OK", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--preview", type=float)
    ap.add_argument("--allow-missing", action="store_true")
    a = ap.parse_args()
    run(a.slug, a.preview, a.allow_missing)

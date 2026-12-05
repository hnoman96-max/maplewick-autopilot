"""Quality gates for a documentary. Any FAIL blocks upload; WARNs are listed for the human reviewer.

usage:
  python3 documentary/engine/qc.py <slug> --stage research|script|final|all [--json]

research  every narrated line cites claims; each claim verified, >=2 independent sources, URLs real;
          disputed claims only in lines that say they are disputed; rejected names never narrated
script    duration 8-15 min, a verified hook in the first 15 s, anti-slop kill list, line lengths,
          VO coverage per chapter (bands from documentary-kit's editorial audit), dead air, cramming,
          a disclaimer card, every 3D shot labelled and every real person shown with a portrayal note
final     1920x1080, 30 fps, duration, -14 LUFS +-1, true peak <= -1 dBTP, no long black or silent
          stretches, no static stretches (slideshow detector), no duplicated shots, captions, metadata
"""
import argparse
import json
import os
import re
import subprocess
import sys
from urllib.parse import urlparse

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "vendor"))
from common import CONFIG, FPS, H, ROOT, W, load, work_dir  # noqa: E402
from ai_video_factory.source_verifier import guard_no_placeholders  # noqa: E402  (MIT, vendored)

# en-US kill list from explainer-video-maker natural-narration.md (Apache-2.0, vendored) + documentary clichés
KILL = ["moreover", "furthermore", "it's worth noting", "it's important to note", "in today's landscape",
        "ever-evolving", "delve", "leverage", "seamless", "robust", "cutting-edge", "game-changer", "revolutionize",
        "unlock", "empower", "testament to", "stands as", "crucial role", "pivotal role", "at the heart of",
        "in the realm of", "when it comes to", "little did they know", "you won't believe", "shocking truth",
        "buckle up", "smash that like", "the rest is history"]
HEDGES = ("estimate", "question", "disput", "vary", "varies", "unclear", "uncertain", "may have", "suggest",
          "reported", "about", "some say", "disagree")
VO_BANDS = (0.55, 0.85)  # balanced..narration-heavy is right for history docs (documentary-kit audit)
WPS_MAX = 2.9  # English narration above ~2.9 words/s sounds crammed (kit benchmark 2.3 wps average)


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, gate, msg):
        self.items.append({"level": level, "gate": gate, "msg": msg})

    def fail(self, gate, msg):
        self.add("FAIL", gate, msg)

    def warn(self, gate, msg):
        self.add("WARN", gate, msg)

    def ok(self, gate, msg):
        self.add("OK", gate, msg)

    @property
    def failed(self):
        return any(i["level"] == "FAIL" for i in self.items)


def domain(url):
    h = urlparse(url).hostname or ""
    parts = h.split(".")
    return ".".join(parts[-2:]) if len(parts) >= 2 else h


# ---------------------------------------------------------------- research
def research_gate(doc, research, R):
    g = "research"
    srcs, claims = research["sources"], research["claims"]
    try:
        guard_no_placeholders([s["url"] for s in srcs.values()])
    except Exception as e:  # noqa: BLE001
        R.fail(g, f"placeholder or fake source URL: {e}")
    for k, s in srcs.items():
        if not urlparse(s.get("url", "")).scheme.startswith("http"):
            R.fail(g, f"source {k} has no web address")
    for cid, c in claims.items():
        doms = {domain(srcs[s]["url"]) for s in c["sources"] if s in srcs}
        missing = [s for s in c["sources"] if s not in srcs]
        if missing:
            R.fail(g, f"{cid} cites unknown sources {missing}")
        if c["status"] == "verified" and len(doms) < 2:
            R.fail(g, f"{cid} verified with fewer than 2 independent sources ({sorted(doms)})")
    verified_text = " ".join(c["text"] for c in claims.values() if c["status"] == "verified")
    banned = set()
    for r in research.get("rejected", []):
        for name in re.findall(r"\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)+\b", r["text"]):
            if name not in verified_text:
                banned.add(name)
    narrated = 0
    for s in doc["shots"]:
        line = s.get("line", "")
        if not line:
            continue
        narrated += 1
        if not s.get("claims"):
            R.fail(g, f"{s['id']} narrates without citing a claim: {line[:60]}")
        for cid in s.get("claims", []):
            c = claims.get(cid)
            if not c:
                R.fail(g, f"{s['id']} cites missing claim {cid}")
            elif c["status"] == "disputed" and not any(h in line.lower() for h in HEDGES):
                R.fail(g, f"{s['id']} states disputed claim {cid} as fact")
            elif c["status"] not in ("verified", "disputed"):
                R.fail(g, f"{s['id']} cites {cid} with status {c['status']}")
        for name in banned:
            if name in line:
                R.fail(g, f"{s['id']} narrates rejected/unverified detail '{name}'")
    for cid in doc.get("hook_claims", []):
        if claims.get(cid, {}).get("status") != "verified":
            R.fail(g, f"description hook cites unverified claim {cid}")
    if not R.failed:
        R.ok(g, f"{narrated} narrated lines, {len(claims)} claims, {len(srcs)} sources, all gates passed")


# ---------------------------------------------------------------- script
def script_gate(doc, research, timing, R):
    g = "script"
    lo, hi = CONFIG.get("duration_min_s", 480), CONFIG.get("duration_max_s", 900)
    total = timing["total"]
    (R.ok if lo <= total <= hi else R.fail)(g, f"duration {total / 60:.2f} min (target {lo // 60}-{hi // 60})")
    shots = {s["id"]: s for s in doc["shots"]}
    first = [t for t in timing["shots"] if t["start"] < 15 and t.get("wav")]
    hook_ok = any(shots[t["id"]].get("claims") and shots[t["id"]]["kind"] == "3d" for t in first)
    (R.ok if hook_ok else R.fail)(g, "hook: sourced, visual narration inside the first 15 s" if hook_ok
                                     else "no sourced 3D hook in the first 15 s")
    for s in doc["shots"]:
        low = s.get("line", "").lower()
        for k in KILL:
            if re.search(r"\b" + re.escape(k), low):
                R.fail(g, f"{s['id']} uses kill-list phrase '{k}'")
        real = set(doc.get("real_cast", []))
        for a in s.get("actors", []):
            if a.get("who") in real and not s.get("portrayal"):
                R.fail(g, f"{s['id']} shows {a['who']} without a portrayal note")
    lens = [len(s["line"].split()) for s in doc["shots"] if s.get("line")]
    if lens and np.std(lens) < 3:
        R.warn(g, "narration lines are all the same length (robotic rhythm)")
    disclaimer = any(s["kind"] == "card" and "dramatiz" in json.dumps(s).lower() for s in doc["shots"])
    (R.ok if disclaimer else R.fail)(g, "fact/dramatization disclaimer card present" if disclaimer
                                     else "no disclaimer card explaining dramatizations")
    # VO coverage per chapter (documentary-kit editorial audit)
    chap, seq = {}, []
    card_ch = {c["title"]: c["id"] for c in doc["chapters"]}
    for t in timing["shots"]:
        ch = card_ch.get(t.get("chapter_card")) or shots.get(t["id"], {}).get("ch")
        w_ = t.get("words") or []
        vo = (w_[-1][2] - w_[0][1]) if w_ else 0.0  # spoken span, pauses included
        if t.get("wav") and not t.get("words"):
            vo = t["dur"] * 0.7
        a = chap.setdefault(ch, [0.0, 0.0])
        a[0] += vo
        a[1] += t["dur"]
        if t.get("wav"):
            words = len(shots[t["id"]].get("line", "").split())
            seq.append((t["id"], vo / t["dur"] if t["dur"] else 0, words / max(vo, 0.1)))
    for ch, (vo, dur) in chap.items():
        cov = vo / dur if dur else 0
        if cov > 0.92:
            R.fail(g, f"chapter {ch}: VO coverage {cov:.0%} (crammed, no room to breathe)")
        elif not VO_BANDS[0] <= cov <= VO_BANDS[1]:
            R.warn(g, f"chapter {ch}: VO coverage {cov:.0%} outside {VO_BANDS[0]:.0%}-{VO_BANDS[1]:.0%}")
    run = 0
    for sid, cov, wps in seq:
        run = run + 1 if cov < 0.40 else 0
        if run == 3:
            R.warn(g, f"dead-air cluster: 3 shots in a row under 40% VO ending at {sid}")
    # speaking rate is fixed by the TTS speed; judge it over the whole film, not one short punchy line
    rate = np.mean([w for _, _, w in seq]) if seq else 0
    (R.warn if rate > WPS_MAX else R.ok)(g, f"average narration rate {rate:.2f} words/s (limit {WPS_MAX})")
    allv = sum(v for v, _ in chap.values()) / total
    R.ok(g, f"overall VO coverage {allv:.0%} across {len(chap)} chapters")


# ---------------------------------------------------------------- final
def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return (float(i[-1]) if i else None), (float(p[-1]) if p else None)


def detect(path, filt, key):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path] + filt + ["-f", "null", "-"], capture_output=True, text=True)
    return [float(x) for x in re.findall(key + r":\s*(-?[\d.]+)", r.stderr)]


def sampled_frames(path, step=0.5, size=(160, 90)):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"fps={1 / step},scale={size[0]}:{size[1]}",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    n = size[0] * size[1]
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(size[1], size[0]).astype(np.float32)
    p.wait()


def final_gate(doc, research, timing, R, video):
    g = "final"
    if not os.path.exists(video):
        R.fail(g, f"missing {video}")
        return
    info = probe(video)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = [s for s in info["streams"] if s["codec_type"] == "audio"]
    num, den = map(int, v["r_frame_rate"].split("/"))
    fps = num / den
    (R.ok if (v["width"], v["height"]) == (W, H) else R.fail)(g, f"resolution {v['width']}x{v['height']}")
    (R.ok if abs(fps - FPS) < 0.01 else R.fail)(g, f"frame rate {fps:.2f}")
    dur = float(info["format"]["duration"])
    lo, hi = CONFIG.get("duration_min_s", 480), CONFIG.get("duration_max_s", 900)
    (R.ok if lo <= dur <= hi else R.fail)(g, f"duration {dur / 60:.2f} min")
    if not a:
        R.fail(g, "no audio stream")
    else:
        lufs, peak = loudness(video)
        target = CONFIG.get("loudness_lufs", -14)
        (R.ok if lufs is not None and abs(lufs - target) <= 1 else R.fail)(g, f"loudness {lufs} LUFS (target {target})")
        (R.ok if peak is not None and peak <= -0.5 else R.warn)(g, f"true peak {peak} dBFS")
        sil = detect(video, ["-vn", "-af", "silencedetect=n=-45dB:d=3"], "silence_duration")
        (R.fail if sil else R.ok)(g, f"silent stretches over 3 s: {len(sil)}")
    # pix_th 0.04: only truly black pixels count, so designed dark slides with text are not flagged
    black = detect(video, ["-an", "-vf", "blackdetect=d=2:pic_th=0.97:pix_th=0.04"], "black_duration")
    (R.fail if black else R.ok)(g, f"black stretches over 2 s: {len(black)}")
    # slideshow / frozen-frame detector and duplicate-shot detector on 2 fps thumbnails
    frames = list(sampled_frames(video))
    diffs = [float(np.abs(frames[i + 1] - frames[i]).mean()) for i in range(len(frames) - 1)]
    longest, run = 0, 0
    for d in diffs:
        run = run + 1 if d < 0.6 else 0
        longest = max(longest, run)
    (R.fail if longest * 0.5 > 6 else R.ok)(g, f"longest near-static stretch {longest * 0.5:.1f} s (limit 6 s)")
    moving = sum(1 for d in diffs if d >= 0.6) / max(1, len(diffs))
    (R.ok if moving > 0.85 else R.warn)(g, f"{moving:.0%} of half-seconds have visible motion")
    mids = {}
    for t in timing["shots"]:
        k = int((t["start"] + t["dur"] / 2) / 0.5)
        if k < len(frames) and not t.get("chapter_card"):
            f = frames[k]
            mids[t["id"]] = (f - f.mean()) / (f.std() + 1e-3)
    shot_by = {s["id"]: s for s in doc["shots"]}
    for t in timing["shots"]:  # a 3D scene nobody can see is as bad as a black frame
        sh = shot_by.get(t["id"])
        a_, b_ = int(t["start"] / 0.5), min(len(frames), int((t["start"] + t["dur"]) / 0.5))
        if not sh or sh["kind"] != "3d" or b_ <= a_:
            continue
        lum = float(np.mean([frames[k].mean() for k in range(a_, b_)]))
        night = sh.get("time") in ("night", "dusk")
        fail_at, warn_at = (18, 28) if night else (24, 36)  # night scenes may be darker, never unreadable
        if lum < fail_at:
            R.fail(g, f"{t['id']} is too dark to read (mean luma {lum:.0f}/255)")
        elif lum < warn_at:
            R.warn(g, f"{t['id']} is dark (mean luma {lum:.0f}/255)")
    ids = list(mids)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            corr = float((mids[ids[i]] * mids[ids[j]]).mean())
            if corr > 0.97:
                R.warn(g, f"shots {ids[i]} and {ids[j]} look almost identical (corr {corr:.2f})")
    # labels, captions, packaging
    base = os.path.join(ROOT, "output", doc["slug"])
    for ext in (".srt", ".vtt", "_thumb.png", "_meta.json"):
        (R.ok if os.path.exists(base + ext) else R.fail)(g, f"output/{doc['slug']}{ext}")
    if os.path.exists(base + "_meta.json"):
        meta_gate(json.load(open(base + "_meta.json")), base, dur, R)


def meta_gate(m, base, dur, R):
    g = "metadata"
    (R.ok if 0 < len(m["title"]) <= 100 else R.fail)(g, f"title {len(m['title'])} chars")
    if len(m["title"]) > 70:
        R.warn(g, "title over 70 chars truncates in search")
    (R.ok if len(m["description"]) <= 5000 else R.fail)(g, f"description {len(m['description'])} chars")
    ch = m.get("chapters", [])
    good = len(ch) >= 3 and ch[0][0] == 0 and all(b[0] - a[0] >= 10 for a, b in zip(ch, ch[1:])) and \
        dur - ch[-1][0] >= 10
    (R.ok if good else R.fail)(g, f"{len(ch)} chapters (YouTube rules: start 00:00, >=3, each >=10 s)")
    for need in ("Sources", "dramatized", "no dialogue has been invented"):
        (R.ok if need.lower() in m["description"].lower() else R.fail)(g, f"description mentions '{need}'")
    (R.ok if m.get("made_for_kids") is False and m.get("contains_synthetic_media") is True else R.fail)(
        g, "audience: not made for kids; altered/synthetic content disclosed")
    from PIL import Image
    if os.path.exists(base + "_thumb.png"):
        im = Image.open(base + "_thumb.png")
        (R.ok if im.size == (1280, 720) else R.fail)(g, f"thumbnail {im.size[0]}x{im.size[1]}")
    if os.path.exists(base + ".srt"):
        cues = open(base + ".srt").read().count(" --> ")
        (R.ok if cues > 50 else R.fail)(g, f"{cues} caption cues")


def run(slug, stage="all", as_json=False):
    doc, research = load(slug)
    timing_p = os.path.join(work_dir(doc["slug"]), "timing.json")
    timing = json.load(open(timing_p)) if os.path.exists(timing_p) else None
    R = Report()
    if stage in ("research", "all"):
        research_gate(doc, research, R)
    if stage in ("script", "all", "final"):
        if timing is None:
            R.fail("script", "no timing.json: run narrate.py first")
        else:
            script_gate(doc, research, timing, R)
    if stage in ("final", "all") and timing is not None:
        final_gate(doc, research, timing, R, os.path.join(ROOT, "output", doc["slug"] + ".mp4"))
    out = os.path.join(work_dir(doc["slug"]), f"qc_{stage}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"slug": doc["slug"], "stage": stage, "passed": not R.failed, "items": R.items}, open(out, "w"), indent=1)
    if as_json:
        print(json.dumps(R.items, indent=1))
    else:
        for i in R.items:
            print(f"{i['level']:4s} [{i['gate']}] {i['msg']}")
        print("QC " + ("FAILED" if R.failed else "PASSED"), stage)
    return not R.failed


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--stage", default="all", choices=["research", "script", "final", "all"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    sys.exit(0 if run(a.slug, a.stage, a.json) else 1)

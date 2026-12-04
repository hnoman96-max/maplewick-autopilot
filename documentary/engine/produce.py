"""Documentary pipeline orchestrator: runs each stage in order and stops at the first failed gate.

usage:
  python3 documentary/engine/produce.py <slug> [--from STAGE] [--to STAGE] [--samples 2]
  python3 documentary/engine/produce.py <slug> --status

stages: research-qc -> narrate -> script-qc -> stills -> render -> audio -> assemble -> metadata -> final-qc -> upload

Uploading needs ALL of:
  * documentary/APPROVED exists (the owner approved a sample film), and
  * documentary/config.json "enabled": true, and
  * the final QC report passed, and
  * the slug is not already in posts.jsonl.
Even then it goes up through engine/upload.py --profile documentary, which keeps it PRIVATE with no
publish time while documentary/config.json has "hold_uploads": true.
"""
import argparse
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, DOC_ROOT, ROOT, load, project_dir, work_dir  # noqa: E402

E = os.path.dirname(os.path.abspath(__file__))
STAGES = ["research-qc", "narrate", "script-qc", "stills", "render", "audio", "assemble", "metadata", "final-qc",
          "upload"]


def sh(*args):
    print("$", " ".join(args), flush=True)
    return subprocess.run([sys.executable] + list(args), cwd=ROOT).returncode == 0


def status(slug):
    doc, _ = load(slug)
    w = work_dir(doc["slug"])
    out = os.path.join(ROOT, "output", doc["slug"])
    prog = os.path.join(w, "3d", "progress.json")
    rows = {
        "timing": os.path.exists(os.path.join(w, "timing.json")),
        "render": json.load(open(prog)) if os.path.exists(prog) else None,
        "mix": os.path.exists(os.path.join(w, "mix.wav")),
        "video": os.path.exists(out + ".mp4"),
        "meta": os.path.exists(out + "_meta.json"),
    }
    for st in ("research", "script", "final"):
        p = os.path.join(w, f"qc_{st}.json")
        rows[f"qc_{st}"] = json.load(open(p))["passed"] if os.path.exists(p) else None
    print(json.dumps(rows, indent=1))
    return rows


def upload_allowed(slug):
    reasons = []
    if not os.path.exists(os.path.join(DOC_ROOT, "APPROVED")):
        reasons.append("documentary/APPROVED is missing (owner has not approved a sample)")
    if not CONFIG.get("enabled"):
        reasons.append('documentary/config.json "enabled" is false')
    qc = os.path.join(work_dir(slug), "qc_final.json")
    if not (os.path.exists(qc) and json.load(open(qc))["passed"]):
        reasons.append("final QC has not passed")
    log = os.path.join(ROOT, "posts.jsonl")
    if os.path.exists(log) and any(json.loads(l).get("slug") == slug for l in open(log) if l.strip()):
        reasons.append("already in posts.jsonl")
    return reasons


def run(slug, start, stop, samples):
    doc, _ = load(slug)
    slug = doc["slug"]
    out = os.path.join(ROOT, "output", slug)
    steps = {
        "research-qc": lambda: sh(f"{E}/qc.py", slug, "--stage", "research"),
        "narrate": lambda: sh(f"{E}/narrate.py", slug),
        "script-qc": lambda: sh(f"{E}/qc.py", slug, "--stage", "script"),
        "stills": lambda: sh(f"{E}/render3d.py", slug, "--stills"),
        "render": lambda: sh(f"{E}/render3d.py", slug, "--samples", str(samples)),
        "audio": lambda: sh(f"{E}/audio.py", slug),
        "assemble": lambda: sh(f"{E}/assemble.py", slug),
        "metadata": lambda: sh(f"{E}/metadata.py", slug),
        "final-qc": lambda: sh(f"{E}/qc.py", slug, "--stage", "final"),
        "upload": lambda: do_upload(slug, out),
    }
    for st in STAGES[STAGES.index(start): STAGES.index(stop) + 1]:
        t0 = time.time()
        print(f"== {st}", flush=True)
        if not steps[st]():
            sys.exit(f"STOPPED at {st}: fix the problem above, then re-run with --from {st}")
        print(f"== {st} ok ({time.time() - t0:.0f}s)", flush=True)
        if st == "stills":
            print("REVIEW the stills in work/doc-%s/stills before rendering (camera, faces, lighting)." % slug)


def do_upload(slug, out):
    reasons = upload_allowed(slug)
    if reasons:
        print("UPLOAD BLOCKED:\n  - " + "\n  - ".join(reasons))
        return False
    return subprocess.run([sys.executable, os.path.join(ROOT, "engine", "upload.py"), "--profile", "documentary",
                           out + "_meta.json", out + ".mp4"], cwd=ROOT).returncode == 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--from", dest="start", default=STAGES[0], choices=STAGES)
    ap.add_argument("--to", dest="stop", default="final-qc", choices=STAGES)
    ap.add_argument("--samples", type=int, default=2)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.status:
        status(a.slug)
    else:
        run(a.slug, a.start, a.stop, a.samples)

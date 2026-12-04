"""Render the 3D shots of a documentary (resumable).

usage:
  python3 documentary/engine/render3d.py <slug> --stills [--shots s01,s02]     # 3 preview stills per shot (960x540)
  python3 documentary/engine/render3d.py <slug> [--shots ...] [--samples 2]     # full 1920x1080 frames at 15 fps

Frames go to work/doc-<slug>/3d/<shot>/f_NNNN.png; already-rendered frames are skipped, so re-running
after an interruption only renders what is missing. Progress is written to work/doc-<slug>/3d/progress.json.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import RENDER_FPS, load, project_dir, work_dir  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def nframes(dur):
    return int(math.ceil(dur * RENDER_FPS)) + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--shots")
    ap.add_argument("--samples", type=int, default=2)
    a = ap.parse_args()
    doc, _ = load(a.slug)
    work = work_dir(doc["slug"])
    timing = {t["id"]: t for t in json.load(open(os.path.join(work, "timing.json")))["shots"]}
    docp = os.path.join(project_dir(doc["slug"]), "doc.json")
    want = a.shots.split(",") if a.shots else None
    shots = [s for s in doc["shots"] if s["kind"] == "3d" and (want is None or s["id"] in want)]
    prog_path = os.path.join(work, "3d", "progress.json")
    os.makedirs(os.path.dirname(prog_path), exist_ok=True)
    total = sum(nframes(timing[s["id"]]["dur"]) for s in shots)
    for s in shots:
        n = nframes(timing[s["id"]]["dur"])
        out = os.path.join(work, "3d" if not a.stills else "stills", s["id"])
        if not a.stills and os.path.exists(os.path.join(out, f"f_{n - 1:04d}.png")) and \
                len([f for f in os.listdir(out) if f.startswith("f_")]) >= n:
            continue
        t0 = time.time()
        cmd = [sys.executable, os.path.join(HERE, "scene3d.py"), docp, s["id"], out, str(n),
               "--samples", str(a.samples)] + (["--still"] if a.stills else [])
        print("render", s["id"], n, "frames", flush=True)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or "DONE" not in r.stdout:
            print(r.stdout[-1500:], r.stderr[-3000:])
            sys.exit(f"FAILED {s['id']}")
        if not a.stills:
            done = sum(len([f for f in os.listdir(os.path.join(work, "3d", x["id"])) if f.startswith("f_")])
                       for x in shots if os.path.isdir(os.path.join(work, "3d", x["id"])))
            json.dump({"done": done, "total": total, "last": s["id"], "sec_per_frame": round((time.time() - t0) / n, 2)},
                      open(prog_path, "w"))
        print(f"  {s['id']} {time.time() - t0:.0f}s", flush=True)
    print("ALL DONE")


if __name__ == "__main__":
    main()

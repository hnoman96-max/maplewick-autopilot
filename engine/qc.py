"""Metadata quality gate for one story, run before rendering and again before upload.

usage: python3 engine/qc.py stories/<slug>/story3d.json [--json]     (exit 1 = fix before going on)

Checks, all offline (no quota, no network):
  hook      first narration line through yt-script/hookscore.py      >= 90   (RUN.md "The bar")
  package   title + thumbnail text through yt-package/title.py        == 100
  seo       title/description/tags through ultimate-youtube yt_seo.py lint --short: 0 errors
  unique    engine/dupcheck.py                                        OK unique
  basics    #shorts in title, description present, made-for-kids set in config, 3-15 tags
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ytbridge  # noqa: E402

HOOK_MIN, TITLE_MIN = 90, 100


def check(path):
    story = json.load(open(path))
    res = []

    def add(name, ok, detail):
        res.append({"check": name, "ok": bool(ok), "detail": detail})

    hook = story["shots"][0]["line"]
    ok, d = ytbridge.run_json(ytbridge.HOOKSCORE, "--json", "--hook", hook)
    v = d[0]["verdict"] if ok and isinstance(d, list) else None
    add("hook", v is not None and v >= HOOK_MIN, f"{v} (need {HOOK_MIN})" if v is not None else d)

    thumb = (story.get("thumbnail") or {}).get("text", "")
    ok, d = ytbridge.run_json(ytbridge.TITLE, "--json", "--title", story["title"], "--thumb", thumb)
    s = d[0]["score"] if ok and isinstance(d, list) else None
    add("package", s is not None and s >= TITLE_MIN,
        f"{s} (need {TITLE_MIN}) {'; '.join(i[1] if isinstance(i, (list, tuple)) else str(i) for i in d[0]['issues'])}"
        if s is not None else d)

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
        fh.write(story.get("description", ""))
        desc = fh.name
    try:
        ok, d = ytbridge.uy("yt_seo.py", "lint", "--short", "--title", story["title"],
                            "--description", "@" + desc, "--tags", ",".join(story.get("tags", [])))
    finally:
        os.unlink(desc)
    if isinstance(d, dict) and "errors" in d:
        issues = "; ".join(i if isinstance(i, str) else json.dumps(i) for i in d.get("issues", []))
        add("seo", d["errors"] == 0, f"score {d['score']}, {d['errors']} errors, {d['warnings']} warnings {issues}".strip())
    else:
        add("seo", False, d)

    p = subprocess.run([sys.executable, os.path.join(ytbridge.ROOT, "engine", "dupcheck.py"), path],
                       capture_output=True, text=True)
    add("unique", p.returncode == 0 and "OK unique" in p.stdout, p.stdout.strip().splitlines()[-1] if p.stdout else p.stderr[-200:])

    cfg = json.load(open(os.path.join(ytbridge.ROOT, "config.json")))
    problems = []
    if "#shorts" not in story["title"].lower():
        problems.append("title lacks #shorts")
    if not story.get("description", "").strip():
        problems.append("empty description")
    if not 3 <= len(story.get("tags", [])) <= 15:
        problems.append(f"{len(story.get('tags', []))} tags (want 3-15)")
    if "made_for_kids" not in cfg:
        problems.append("config.json lacks made_for_kids")
    add("basics", not problems, "; ".join(problems) or "ok")
    return res


def main():
    path = sys.argv[1]
    res = check(path)
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f"  {'PASS' if r['ok'] else 'FAIL'}  {r['check']:<8} {r['detail']}")
    failed = [r["check"] for r in res if not r["ok"]]
    print("QC OK" if not failed else "QC FAILED: " + ", ".join(failed))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

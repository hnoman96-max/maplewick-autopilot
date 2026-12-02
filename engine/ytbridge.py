"""Glue between the studio and the installed third-party YouTube skills.

Two skill packs are used, each pinned to a commit that was read before it was adopted (see setup.sh):
  * yt-*             jakeschincariol/youtube-agent-skill   hook scorer, title/thumbnail linter
  * ultimate-youtube ksriramreddy/ultimate-youtube-skill   research, competitors, analytics, SEO lint

Credentials (all optional; every step that lacks one is skipped with a reason, never faked):
  YOUTUBE_API_KEY        free Data API key: public research (competitors, trending, search)
  YT_READ_REFRESH_TOKEN  refresh token granted ONLY youtube.readonly + yt-analytics.readonly,
                         made with the same YT_CLIENT_ID / YT_CLIENT_SECRET as the upload token.
                         ultimate-youtube refuses read tokens that can write, so the upload token
                         (YT_REFRESH_TOKEN) is never handed to it.

Uploading stays in engine/upload.py only. ultimate-youtube's yt_publish.py is not used.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(os.path.expanduser("~"), ".claude", "skills")
UY = os.path.join(SKILLS, "ultimate-youtube", "scripts")
HOOKSCORE = os.path.join(SKILLS, "yt-script", "hookscore.py")
TITLE = os.path.join(SKILLS, "yt-package", "title.py")
REPORTS = os.path.join(ROOT, "work", "research")
READ_SCOPES = ["https://www.googleapis.com/auth/youtube.readonly",
               "https://www.googleapis.com/auth/yt-analytics.readonly"]


def skill_home():
    return os.environ.get("YT_SKILL_HOME") or os.path.join(os.path.expanduser("~"), ".ultimate-youtube")


def write_read_token():
    """Turn YT_READ_REFRESH_TOKEN into ultimate-youtube's token_read.json (chmod 600, outside git)."""
    need = ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_READ_REFRESH_TOKEN")
    if not all(os.environ.get(k) for k in need):
        return False
    home = skill_home()
    os.makedirs(home, exist_ok=True)
    path = os.path.join(home, "token_read.json")
    data = {"client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
            "refresh_token": os.environ["YT_READ_REFRESH_TOKEN"], "token_uri": "https://oauth2.googleapis.com/token",
            "scopes": READ_SCOPES}
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as fh:
        json.dump(data, fh)
    return True


def env():
    e = dict(os.environ)
    e.setdefault("YT_REPORTS_DIR", REPORTS)
    os.makedirs(e["YT_REPORTS_DIR"], exist_ok=True)
    return e


def run_json(script_path, *args, timeout=300):
    """Run a skill script (isolated interpreter, argument list, no shell). Returns (ok, parsed_or_text)."""
    if not os.path.exists(script_path):
        return False, f"not installed: {script_path} (run setup.sh)"
    try:
        p = subprocess.run([sys.executable, "-I", script_path, *args], capture_output=True, text=True,
                           timeout=timeout, env=env(), cwd=ROOT)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    out = p.stdout.strip()
    try:
        data = json.loads(out) if out else None
    except json.JSONDecodeError:
        data = None
    if data is None:
        return False, (p.stderr.strip() or out)[-500:]
    if isinstance(data, dict) and data.get("error"):
        return False, data
    if isinstance(data, dict) and p.stderr.strip():
        data["_warnings"] = p.stderr.strip()[-500:]  # e.g. per-channel "skip @x: <error>" lines
    return p.returncode == 0, data


def uy(script, *args, timeout=300):
    return run_json(os.path.join(UY, script), *args, timeout=timeout)


def have_public():
    return bool(os.environ.get("YOUTUBE_API_KEY")) or os.path.exists(os.path.join(skill_home(), "token_read.json"))


def have_analytics():
    return os.path.exists(os.path.join(skill_home(), "token_read.json"))


if __name__ == "__main__":
    print("read token written" if write_read_token() else "no YT_READ_REFRESH_TOKEN: analytics will be skipped")
    print("public research:", "ready" if have_public() else "no YOUTUBE_API_KEY: competitor/trending research will be skipped")

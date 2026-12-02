"""Integration tests for the YouTube skill wiring. Offline: no credentials, no uploads, no quota.

run: python3 -m unittest discover -s tests -v      (after setup.sh)
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import ytbridge  # noqa: E402

STORY = os.path.join(ROOT, "stories", "008-lunch-lady-4000", "story3d.json")
CLEAN_ENV = {k: v for k, v in os.environ.items()
             if k not in ("YOUTUBE_API_KEY", "YT_READ_REFRESH_TOKEN", "YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}


def run(*args, env=None):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=ROOT, env=env or CLEAN_ENV)


class Skills(unittest.TestCase):
    def test_installed(self):
        for p in (ytbridge.HOOKSCORE, ytbridge.TITLE, os.path.join(ytbridge.UY, "yt_seo.py")):
            self.assertTrue(os.path.exists(p), p + " missing: run setup.sh")

    def test_hookscore_calibration(self):
        # The 90+ bar in RUN.md is calibrated to this exact scorer; a swapped fork would move it.
        ok, d = ytbridge.run_json(ytbridge.HOOKSCORE, "--json", "--hook",
                                  "In this town, your number shows who remembers you. New kid: 0. "
                                  "Lunch lady: 4,000. But why did she never tell anyone before Friday?")
        self.assertTrue(ok)
        self.assertEqual(d[0]["verdict"], 91)


class QC(unittest.TestCase):
    def test_good_story_passes(self):
        p = run("engine/qc.py", STORY)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("QC OK", p.stdout)

    def test_bad_story_fails(self):
        s = json.load(open(STORY))
        s["slug"] = "999-test"
        s["title"] = "An amazing incredible story you will never believe in a million years ever honestly no joke"
        s["tags"] = []
        s["shots"][0]["line"] = "Hi."
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(s, fh)
        try:
            p = run("engine/qc.py", fh.name, "--json")
        finally:
            os.unlink(fh.name)
        self.assertEqual(p.returncode, 1)
        failed = {r["check"] for r in json.loads(p.stdout[:p.stdout.rindex("]") + 1]) if not r["ok"]}
        self.assertTrue({"hook", "package", "basics"} <= failed, failed)


class Research(unittest.TestCase):
    def test_skips_without_credentials(self):
        path = os.path.join(ROOT, "research", "latest.md")
        saved = open(path).read() if os.path.exists(path) else None
        try:
            with tempfile.TemporaryDirectory() as home:
                p = run("engine/research.py", env={**CLEAN_ENV, "YT_SKILL_HOME": home})
            self.assertEqual(p.returncode, 0, p.stderr)
            status = json.loads(p.stdout.strip().splitlines()[-1])["status"]
            self.assertIn(status["analytics"], ("skipped",))
            self.assertIn(status["trends"], ("skipped",))
            with open(path) as fh:
                self.assertIn("SKIPPED", fh.read())
        finally:  # leave the committed brief as it was
            if saved is None:
                os.remove(path)
            else:
                with open(path, "w") as fh:
                    fh.write(saved)

    def test_read_token_refuses_without_env(self):
        with tempfile.TemporaryDirectory() as home:
            os.environ["YT_SKILL_HOME"] = home
            try:
                for k in ("YT_READ_REFRESH_TOKEN",):
                    os.environ.pop(k, None)
                self.assertFalse(ytbridge.write_read_token())
            finally:
                os.environ.pop("YT_SKILL_HOME")

    def test_read_token_file_is_private_and_read_only(self):
        with tempfile.TemporaryDirectory() as home:
            env = {"YT_SKILL_HOME": home, "YT_CLIENT_ID": "id", "YT_CLIENT_SECRET": "s", "YT_READ_REFRESH_TOKEN": "r"}
            old = {k: os.environ.get(k) for k in env}
            os.environ.update(env)
            try:
                self.assertTrue(ytbridge.write_read_token())
                path = os.path.join(home, "token_read.json")
                self.assertEqual(os.stat(path).st_mode & 0o777, 0o600)
                scopes = json.load(open(path))["scopes"]
                self.assertFalse([s for s in scopes if "upload" in s or s.endswith("/youtube") or "force-ssl" in s])
            finally:
                for k, v in old.items():
                    os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)


class Upload(unittest.TestCase):
    def test_hold_has_no_publish_time(self):
        p = run("engine/upload.py", STORY, "/dev/null", "--dry-run", "--hold")
        self.assertEqual(p.returncode, 0, p.stderr)
        body = json.loads(p.stdout[:p.stdout.rindex("}") + 1])
        self.assertEqual(body["status"]["privacyStatus"], "private")
        self.assertNotIn("publishAt", body["status"])
        self.assertIn("HELD", p.stdout)

    def test_config_hold_applies_without_flag(self):
        with open(os.path.join(ROOT, "config.json")) as fh:
            cfg = json.load(fh)
        p = run("engine/upload.py", STORY, "/dev/null", "--dry-run")
        body = json.loads(p.stdout[:p.stdout.rindex("}") + 1])
        self.assertEqual("publishAt" not in body["status"], bool(cfg.get("hold_uploads")))
        self.assertEqual(body["status"]["privacyStatus"], "private")

    def test_never_reuploads(self):
        p = run("engine/upload.py", os.path.join(ROOT, "stories", "001-secret-helper", "story3d.json"),
                "/dev/null", "--dry-run", "--hold")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("ALREADY UPLOADED", p.stdout + p.stderr)

    def test_no_credentials_means_not_connected(self):
        p = run("-c", "import sys; sys.path.insert(0,'engine'); import upload; upload.access_token()")
        self.assertIn("NOT CONNECTED", p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()

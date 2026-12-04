"""Documentary pipeline: uploader profile and quality gates (no network, no rendering)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "001-molasses-flood"


def run(*args):
    return subprocess.run([sys.executable] + list(args), cwd=ROOT, capture_output=True, text=True,
                          env={k: v for k, v in os.environ.items() if not k.startswith("YT_")})


def body_of(p):
    return json.loads(p.stdout[:p.stdout.rindex("}") + 1])


class DocumentaryUpload(unittest.TestCase):
    def meta(self):
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump({"slug": "zz-test-documentary", "title": "Test film", "description": "d", "tags": ["a"]}, f)
        f.close()
        return f.name

    def test_profile_settings(self):
        p = run("engine/upload.py", "--profile", "documentary", self.meta(), "/dev/null", "--dry-run")
        self.assertEqual(p.returncode, 0, p.stderr)
        st = body_of(p)
        self.assertFalse(st["status"]["selfDeclaredMadeForKids"])
        self.assertTrue(st["status"]["containsSyntheticMedia"])
        self.assertEqual(st["snippet"]["categoryId"], "27")
        self.assertEqual(st["status"]["privacyStatus"], "private")
        self.assertNotIn("publishAt", st["status"])  # held by documentary/config.json
        self.assertIn("HELD", p.stdout)

    def test_shorts_default_unchanged(self):
        p = run("engine/upload.py", self.meta(), "/dev/null", "--dry-run", "--hold")
        st = body_of(p)
        with open(os.path.join(ROOT, "config.json")) as fh:
            cfg = json.load(fh)
        self.assertEqual(st["status"]["selfDeclaredMadeForKids"], bool(cfg.get("made_for_kids")))
        self.assertFalse(st["status"]["containsSyntheticMedia"])
        self.assertEqual(st["snippet"]["categoryId"], str(cfg.get("category_id", "24")))


class Gates(unittest.TestCase):
    def test_research_gate_passes_sample(self):
        p = run("documentary/engine/qc.py", SLUG, "--stage", "research")
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_upload_blocked_without_approval(self):
        if os.path.exists(os.path.join(ROOT, "documentary", "APPROVED")):
            self.skipTest("owner approved")
        p = run("documentary/engine/produce.py", SLUG, "--from", "upload", "--to", "upload")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("UPLOAD BLOCKED", p.stdout)

    def test_disputed_claim_as_fact_fails(self):
        sys.path.insert(0, os.path.join(ROOT, "documentary", "engine"))
        import qc
        from common import load
        doc, research = load(SLUG)
        doc = json.loads(json.dumps(doc))
        doc["shots"][0] = dict(doc["shots"][0], line="The wave moved at 35 miles an hour.", claims=["C07"])
        R = qc.Report()
        qc.research_gate(doc, research, R)
        self.assertTrue(any("disputed" in i["msg"] for i in R.items if i["level"] == "FAIL"))


if __name__ == "__main__":
    unittest.main()

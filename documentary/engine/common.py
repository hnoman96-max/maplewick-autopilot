"""Shared paths and constants for the documentary pipeline (16:9 long-form).

Kept separate from engine/ and engine3d/ (the Shorts pipeline) so neither can break the other.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC_ROOT = os.path.dirname(HERE)                 # documentary/
ROOT = os.path.dirname(DOC_ROOT)                 # repo root
W, H, FPS = 1920, 1080, 30
RENDER_FPS = 15                                  # 3D is rendered at 15 fps, motion-interpolated to 30
SR = 24000
ASR = 48000
CONFIG = json.load(open(os.path.join(DOC_ROOT, "config.json")))


def project_dir(slug):
    return os.path.join(DOC_ROOT, "projects", slug)


def work_dir(slug):
    d = os.path.join(ROOT, "work", "doc-" + slug)
    os.makedirs(d, exist_ok=True)
    return d


def load(slug_or_path):
    p = slug_or_path
    if not p.endswith(".json"):
        p = os.path.join(project_dir(p), "doc.json")
    doc = json.load(open(p))
    rp = os.path.join(os.path.dirname(p), "research.json")
    research = json.load(open(rp)) if os.path.exists(rp) else {"claims": {}, "sources": {}}
    return doc, research


def font(size, bold=False, serif=False):
    from PIL import ImageFont
    names = (["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"] if serif else ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"])
    name = names[0] if bold else names[1]
    for d in ("/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu", "/usr/share/fonts/TTF"):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

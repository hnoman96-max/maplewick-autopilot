"""Render a dedicated 3D thumbnail for a story: a posed hero frame + counters + big text.

usage: python3 engine3d/thumb.py stories/<slug>/story3d.json
Writes output/<slug>_thumb.png (1080x1920, for Shorts) and output/<slug>_thumb_wide.jpg (1280x720).
The pose comes from story["thumbnail"]["shot"] (actors/camera reused) unless "actors"/"camera" are given.
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import overlay  # noqa: E402


def main(story_path):
    story = json.load(open(story_path))
    th = story.get("thumbnail", {})
    base = dict(story["shots"][th.get("shot", 1) - 1])
    shot = json.loads(json.dumps(base))
    shot.pop("banner", None)
    shot["sfx"] = []
    shot["coin_flights"] = []
    if "actors" in th:
        shot["actors"] = th["actors"]
    if "camera" in th:
        shot["camera"] = th["camera"]
    shot["exposure"] = shot.get("exposure", 0.0) + 0.1
    tmp = tempfile.mkdtemp(prefix="thumb_")
    st = dict(story)
    st["shots"] = [shot]
    sp = os.path.join(tmp, "story.json")
    json.dump(st, open(sp, "w"))
    out_dir = os.path.join(tmp, "r")
    env = dict(os.environ, MW_EEVEE=json.dumps({"taa_render_samples": 32, "shadow_ray_count": 2,
                                                "shadow_step_count": 4, "shadow_resolution_scale": 1.0}))
    subprocess.run([sys.executable, os.path.join(HERE, "build.py"), sp, "0", out_dir, "60", "--still",
                    "--res", "1080"], check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    frame = th.get("frame", 0.95)
    img = Image.open(os.path.join(out_dir, f"still_{int(frame * 100):02d}.png")).convert("RGB")
    W, H = img.size
    track = json.load(open(os.path.join(out_dir, "track.json")))
    ov = overlay.Overlay(W, H)
    fidx = int(frame * 59)
    for a in shot["actors"]:
        if "counter" in a and a["who"] in track["heads"]:
            p = track["heads"][a["who"]][fidx]
            val = [v for at, v in a["counter"] if at <= frame][-1]
            if p[2] > 0:
                ov.counter(img, p[0] * W, p[1] * H, val, 0.6, story.get("counter_icon", "coin"))
    # punchy grade
    from PIL import ImageEnhance
    img = ImageEnhance.Color(img).enhance(1.25)
    img = ImageEnhance.Contrast(img).enhance(1.08)
    text = th.get("text", "")
    base = img.copy()
    draw_text(img, text, 150)
    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    tall = os.path.join(ROOT, "output", story["slug"] + "_thumb.png")
    img.save(tall)
    # 16:9 version: crop a band centred on the characters' faces, then re-draw the text for that shape
    ys = [track["heads"][a["who"]][fidx][1] for a in shot["actors"]
          if a["who"] in track["heads"] and track["heads"][a["who"]][fidx][2] > 0]
    cy = (sum(ys) / len(ys) * H) if ys else H * 0.45
    bh = int(W * 9 / 16)
    top = int(max(0, min(H - bh, cy - bh * 0.12)))  # head tops -> faces sit mid-band
    wide = base.crop((0, top, W, top + bh)).resize((1280, 720), Image.LANCZOS)
    draw_text(wide, text, 120, top_frac=0.06)
    wide.save(os.path.join(ROOT, "output", story["slug"] + "_thumb_wide.jpg"), quality=92)
    print("OK", tall)


def draw_text(img, text, size, top_frac=0.08):
    """Big two-line thumbnail text: white + yellow last line, heavy outline and soft shadow."""
    W, H = img.size
    d = ImageDraw.Draw(img)
    f = overlay.font(size)
    while d.textlength(max(text.split(" "), key=len), font=f) > W - 80 and size > 60:
        size -= 6
        f = overlay.font(size)
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=f) <= W - 80:
            cur = test
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    y = int(H * top_frac)
    sw = max(8, size // 11)
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for i, line in enumerate(lines):
        tw = d.textlength(line, font=f)
        sd.text(((W - tw) / 2 + 8, y + i * (size + 20) + 12), line, font=f, fill=(0, 0, 0, 160))
    blur = shadow.filter(ImageFilter.GaussianBlur(6))
    img.paste(blur, (0, 0), blur)
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        tw = d.textlength(line, font=f)
        col = (255, 214, 10) if i == len(lines) - 1 else (255, 255, 255)
        d.text(((W - tw) / 2, y + i * (size + 20)), line, font=f, fill=col, stroke_width=sw, stroke_fill=(10, 10, 16))


if __name__ == "__main__":
    main(sys.argv[1])

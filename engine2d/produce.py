"""Maplewick 2D horror production pipeline: story module -> finished, validated Short.

    python3 engine2d/produce.py stories2d/<slug>/story.py [--stage voice|render|audio|final|all] [--preview]

Stages are cached under work2d/<slug>/ and resume: narration (ElevenLabs, with character timestamps),
lip-sync (Rhubarb), frames (skia, 4 parallel workers -> H.264 segments), audio (narration + score +
SFX + ducking, loudness-normalised), final mux (H.264 yuv420p 30fps, AAC 48 kHz, faststart).
"""
import argparse
import base64
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
ROOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
import requests
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "engine3d"))
from fx import W, H, film  # noqa: E402

FPS = 30
SR = 44100
RHUBARB = next((os.path.join(ROOT, "tools", d, "rhubarb") for d in os.listdir(os.path.join(ROOT, "tools"))
                if d.startswith("Rhubarb")), None) if os.path.isdir(os.path.join(ROOT, "tools")) else None
EL = "https://api.elevenlabs.io/v1"
ELH = {"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")}


def load_story(path):
    spec = importlib.util.spec_from_file_location("story", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ------------------------------------------------------------------ voice

def tts(voice, text, model, work, settings=None):
    if os.environ.get("FORCE_KOKORO"):  # whole video on the free voice (owner's choice for extra long-forms); never mix
        return kokoro_tts(text, work)
    key = hashlib.sha1(f"{voice}|{model}|{text}|{settings}".encode()).hexdigest()[:16]
    mp3, js = os.path.join(work, f"tts_{key}.mp3"), os.path.join(work, f"tts_{key}.json")
    if not os.path.exists(js):
        body = {"text": text, "model_id": model}
        if settings:
            body["voice_settings"] = settings
        r = requests.post(f"{EL}/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
                          headers=ELH, json=body, timeout=180)
        if r.status_code != 200:
            low = r.text.lower()
            if os.environ.get("NO_KOKORO_FALLBACK") or not (r.status_code in (401, 402, 429) and
                                                            ("quota" in low or "credit" in low or "limit" in low)):
                sys.exit(f"ElevenLabs TTS failed {r.status_code}: {r.text[:300]}")
            print("voice: ElevenLabs credits exhausted -> free Kokoro voice", flush=True)
            return kokoro_tts(text, work)
        d = r.json()
        open(mp3, "wb").write(base64.b64decode(d["audio_base64"]))
        json.dump(d.get("alignment") or {}, open(js, "w"))
    return mp3, json.load(open(js))


_KOKORO = None
KOKORO_VOICE = os.environ.get("KOKORO_VOICE", "af_heart")  # Kokoro's top-rated voice; chosen for the channel


# words the free voice gets wrong: caption spelling -> (its own reading, the right one), in phonemes
SAY = {"Kiribati": ("kˌɪɹɪbˈɑːɾi", "kˈɪɹɪbˌæs")}


def kokoro_tts(text, work, voice=None, speed=None):
    """Free local narration (Kokoro-82M ONNX). Returns (mp3, alignment) in the ElevenLabs alignment format;
    character times come from Whisper word timestamps (falls back to proportional timing)."""
    global _KOKORO
    voice = voice or KOKORO_VOICE
    speed = speed or float(os.environ.get("KOKORO_SPEED", "1.0"))
    fix = [w for w in SAY if w in text]
    key = hashlib.sha1(f"kokoro|{voice}|{speed}|{text}{'|say' if fix else ''}".encode()).hexdigest()[:16]
    mp3, js = os.path.join(work, f"tts_{key}.mp3"), os.path.join(work, f"tts_{key}.json")
    if os.path.exists(js):
        return mp3, json.load(open(js))
    if "/usr/local/lib/python3.13/dist-packages" not in sys.path:
        sys.path.append("/usr/local/lib/python3.13/dist-packages")
    from kokoro_onnx import Kokoro
    if _KOKORO is None:
        vd = os.path.join(ROOT_DIR, "voices")
        _KOKORO = Kokoro(os.path.join(vd, "kokoro-v1.0.onnx"), os.path.join(vd, "voices-v1.0.bin"))
    lang = "en-gb" if voice.startswith("b") else "en-us"
    if fix:
        ph = _KOKORO.tokenizer.phonemize(text, lang)
        for w in fix:
            if SAY[w][0] not in ph:
                sys.exit(f"voice: cannot fix the pronunciation of {w}: {ph}")
            ph = ph.replace(*SAY[w])
        audio, sr = _KOKORO.create(ph, voice=voice, speed=speed, lang=lang, is_phonemes=True)
    else:
        audio, sr = _KOKORO.create(text, voice=voice, speed=speed, lang=lang)
    audio = np.asarray(audio, np.float32)
    wav = mp3[:-4] + ".wav"
    import wave
    with wave.open(wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "128k", "-ar", "44100", mp3], check=True)
    os.remove(wav)
    words = text.split()
    times = None
    try:
        from faster_whisper import WhisperModel
        a16 = decode(mp3, 16000)
        segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(a16, word_timestamps=True)
        ww = [w for sg in segs for w in sg.words]
        if len(ww) == len(words):
            times = [(w.start, w.end) for w in ww]
    except Exception as e:  # noqa: BLE001
        print("kokoro align: whisper unavailable", e)
    if times is None:  # proportional over the voiced span
        env = np.abs(decode(mp3, 16000))
        on = np.where(env > 0.02)[0]
        t0, t1 = (on[0] / 16000, on[-1] / 16000) if len(on) else (0.0, len(audio) / sr)
        tot = sum(len(w) + 1 for w in words)
        times, acc = [], 0
        for w in words:
            a = t0 + (t1 - t0) * acc / tot
            acc += len(w) + 1
            times.append((a, t0 + (t1 - t0) * (acc - 1) / tot))
    chars, st, en = [], [], []
    for i, (w, (a, b)) in enumerate(zip(words, times)):
        for j, ch in enumerate(w):
            chars.append(ch); st.append(a + (b - a) * j / len(w)); en.append(a + (b - a) * (j + 1) / len(w))
        if i + 1 < len(words):
            chars.append(" "); st.append(b); en.append(times[i + 1][0])
    al = {"characters": chars, "character_start_times_seconds": st, "character_end_times_seconds": en}
    json.dump(al, open(js, "w"))
    return mp3, al


def decode(path, sr=SR, af=None):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path] + (["-af", af] if af else []) +
                         ["-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def words_from_alignment(al, offset, text_shown):
    """character alignment -> list of (word, start, end) for the caption, skipping [audio tags]"""
    chars = al.get("characters", [])
    st, en = al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])
    out, cur, cs, ce, depth = [], "", None, None, 0
    for ch, a, b in zip(chars, st, en):
        if ch == "[":
            depth += 1
            continue
        if ch == "]":
            depth -= 1
            continue
        if depth:
            continue
        if ch.isspace():
            if cur:
                out.append((cur, cs + offset, ce + offset))
            cur, cs = "", None
            continue
        if cs is None:
            cs = a
        cur += ch
        ce = b
    if cur:
        out.append((cur, cs + offset, ce + offset))
    return out


def voice_stage(story, work):
    os.makedirs(work, exist_ok=True)
    t = story.LEAD_IN if hasattr(story, "LEAD_IN") else 0.25
    timeline = []
    for i, ln in enumerate(story.LINES):
        voice = story.VOICES[ln["voice"]]
        model = ln.get("model", getattr(story, "MODEL", "eleven_v3"))
        # audio tags like [whispers] only work on v3; other models would read them aloud
        text = (ln.get("tag", "") + " " + ln["text"]).strip() if model == "eleven_v3" else ln["text"]
        mp3, al = tts(voice, text, model, work, ln.get("settings") or getattr(story, "VOICE_SETTINGS", None))
        sp = getattr(story, "SPEED", 1.0)
        audio = decode(mp3, af=f"atempo={sp}" if sp != 1.0 else None)
        if sp != 1.0:  # alignment follows the tempo change
            al = dict(al)
            for k_ in ("character_start_times_seconds", "character_end_times_seconds"):
                al[k_] = [x / sp for x in al.get(k_, [])]
        # trim leading/trailing silence so pacing is controlled by the script, not the TTS
        nz = np.where(np.abs(audio) > 0.01)[0]
        a0 = max(0, nz[0] - int(0.03 * SR)) if len(nz) else 0
        a1 = min(len(audio), nz[-1] + int(0.08 * SR)) if len(nz) else len(audio)
        np.save(os.path.join(work, f"line{i:02d}.npy"), audio[a0:a1])
        dur = (a1 - a0) / SR
        words = words_from_alignment(al, t - a0 / SR, ln["text"]) if ln.get("caption", True) else []
        cues = []
        if ln.get("onscreen") and RHUBARB:
            wav = os.path.join(work, f"line{i:02d}.wav")
            import wave
            with wave.open(wav, "wb") as wf:
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
                wf.writeframes((np.clip(audio[a0:a1], -1, 1) * 32767).astype(np.int16).tobytes())
            r = subprocess.run([RHUBARB, "-f", "json", "--dialogFile", "/dev/stdin", "-q", wav],
                               input=ln["text"], capture_output=True, text=True)
            if r.returncode == 0:
                cues = [(c_["start"] + t, c_["value"]) for c_ in json.loads(r.stdout)["mouthCues"]]
        timeline.append({"i": i, "start": t, "dur": dur, "end": t + dur, "words": words, "cues": cues,
                         "onscreen": ln.get("onscreen")})
        t += dur + ln.get("pause", 0.35)
    total = t + getattr(story, "TAIL", 1.2)
    json.dump({"lines": timeline, "total": total}, open(os.path.join(work, "timeline.json"), "w"), indent=1)
    print(f"voice: {len(timeline)} lines, {total:.1f}s")
    return timeline, total


# ------------------------------------------------------------------ shots / frames

def shot_spans(story, tl, total):
    """each shot covers a list of line indices; it starts at its first line (or the previous shot's
    end) and ends where the next shot starts. `at` can shift a cut inside a line (fraction)."""
    spans = []
    for k, sh in enumerate(story.SHOTS):
        li = sh["line"]
        ln = tl["lines"][li]
        start = 0.0 if k == 0 else ln["start"] + sh.get("at", 0.0) * ln["dur"] + sh.get("shift", 0.0)
        spans.append(start)
    spans.append(total)
    return [(spans[k], spans[k + 1]) for k in range(len(story.SHOTS))]


class Ctx:
    def __init__(self, tl, frame, t):
        self.tl, self.frame, self.t = tl, frame, t

    def mouth(self, who):
        """current Rhubarb mouth shape for an on-screen speaker, else X"""
        for ln in self.tl["lines"]:
            if ln.get("onscreen") == who and ln["start"] - 0.05 <= self.t <= ln["end"] + 0.1:
                shape = "X"
                for st, sh in ln["cues"]:
                    if st <= self.t:
                        shape = sh
                return shape
        return "X"

    def line_t(self, i):
        """seconds since line i started (negative before)"""
        return self.t - self.tl["lines"][i]["start"]


FONT = None


def captions(c, tl, t, emph, style):
    global FONT
    if FONT is None:
        FONT = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf") or skia.Typeface("Inter")
    # only one line on screen: the latest captioned line that has started (a lingering line yields to the next)
    active = [ln for ln in tl["lines"] if ln["words"] and ln["words"][0][1] - 0.05 <= t <= ln["words"][-1][2] + 0.35]
    for ln in active[-1:]:
        ws = ln["words"]
        # chunk into groups of <= 3 words / 18 chars; show the group containing t
        groups, g = [], []
        for w in ws:
            if g and (len(g) >= 3 or sum(len(x[0]) for x in g) + len(w[0]) > 17 or g[-1][0][-1] in ".?!,…"):
                groups.append(g); g = []
            g.append(w)
        if g:
            groups.append(g)
        cur = None
        for gi, gr in enumerate(groups):
            end = groups[gi + 1][0][1] if gi + 1 < len(groups) else gr[-1][2] + 0.35
            if gr[0][1] - 0.05 <= t < end:
                cur = gr
        if not cur:
            continue
        size = 74
        font = skia.Font(FONT, size)
        texts = [w[0].upper() for w in cur]
        space = font.measureText(" ")
        widths = [font.measureText(x) for x in texts]
        total_w = sum(widths) + space * (len(texts) - 1)
        if total_w > 820:
            size = int(size * 820 / total_w)
            font = skia.Font(FONT, size)
            widths = [font.measureText(x) for x in texts]
            space = font.measureText(" ")
            total_w = sum(widths) + space * (len(texts) - 1)
        x = (W - total_w) / 2
        y = style.get("y", 1290)
        pop = min(1.0, (t - cur[0][1] + 0.05) / 0.08)
        for (w, ws_, we), txt, wd in zip(cur, texts, widths):
            active = ws_ - 0.02 <= t
            key = re.sub(r"[^a-z0-9']", "", w.lower()) in emph
            hl = style.get("hl", (255, 70, 70))
            color = skia.Color(*hl) if (key and active) else (skia.Color(255, 255, 255) if active else skia.Color(200, 200, 200))
            blob = skia.TextBlob(txt, font)
            sc = 0.92 + 0.08 * pop
            c.save()
            c.translate(x + wd / 2, y)
            c.scale(sc, sc)
            c.drawTextBlob(blob, -wd / 2, 0, skia.Paint(AntiAlias=True, Color=0xEE000000, Style=skia.Paint.kStroke_Style,
                                                           StrokeWidth=size * 0.16, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, -wd / 2, 0, skia.Paint(AntiAlias=True, Color=color))
            c.restore()
            x += wd + space


def render_frame(story, tl, spans, f, with_captions=True):
    t = f / FPS
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.ColorBLACK)
    for k, (a, b) in enumerate(spans):
        if a <= t < b or (k == len(spans) - 1 and t >= a):
            sh = story.SHOTS[k]
            ctx = Ctx(tl, f, t)
            c.save()
            sh["draw"](c, t - a, b - a, ctx)
            c.restore()
            film(c, f, grain=sh.get("grain", 16), vignette=sh.get("vignette", 0.5))
            # dips to black at cuts marked dip
            fade = sh.get("fade_in", 0.0)
            if fade and t - a < fade:
                c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(0, 0, 0, int(255 * (1 - (t - a) / fade)))))
            fo = sh.get("fade_out", 0.0)
            if fo and b - t < fo:
                c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color(0, 0, 0, int(255 * (1 - (b - t) / fo)))))
            break
    if with_captions:
        captions(c, tl, t, getattr(story, "EMPHASIS", set()), getattr(story, "CAPTION_STYLE", {}))
    return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)


def _render_chunk(args):
    story_path, work, f0, f1, idx = args
    story = load_story(story_path)
    tl = json.load(open(os.path.join(work, "timeline.json")))
    spans = shot_spans(story, tl, tl["total"])
    out = os.path.join(work, f"seg{idx:02d}.mp4")
    if os.path.exists(out + ".done"):
        return out
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(render_frame(story, tl, spans, f).tobytes())
    p.stdin.close()
    p.wait()
    open(out + ".done", "w").write("ok")
    return out


def render_stage(story_path, work, workers=4, preview=False):
    tl = json.load(open(os.path.join(work, "timeline.json")))
    n = int(math.ceil(tl["total"] * FPS))
    if preview:  # stills at the middle of every shot
        story = load_story(story_path)
        spans = shot_spans(story, tl, tl["total"])
        os.makedirs(os.path.join(work, "preview"), exist_ok=True)
        for k, (a, b) in enumerate(spans):
            for tag, u in (("a", 0.1), ("b", 0.6)):
                f = int((a + (b - a) * u) * FPS)
                arr = render_frame(story, tl, spans, f)
                skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType).save(
                    os.path.join(work, "preview", f"shot{k:02d}{tag}.png"))
        return
    per = int(math.ceil(n / (workers * 3)))
    jobs = [(story_path, work, f0, min(n, f0 + per), i) for i, f0 in enumerate(range(0, n, per))]
    with Pool(workers) as pool:
        segs = pool.map(_render_chunk, jobs)
    lst = os.path.join(work, "segs.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    os.path.join(work, "video.mp4")], check=True)
    print("render:", n, "frames")


# ------------------------------------------------------------------ audio

def elsfx(prompt, dur, work):
    """ElevenLabs sound effect (cached). Falls back to None on failure."""
    key = hashlib.sha1(f"{prompt}|{dur}".encode()).hexdigest()[:12]
    path = os.path.join(ROOT, "assets", "sfx2d", f"{key}.mp3")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        r = requests.post(f"{EL}/sound-generation", headers=ELH, json={"text": prompt, "duration_seconds": dur,
                                                                        "prompt_influence": 0.5}, timeout=120)
        if r.status_code != 200:
            print("sfx failed", r.status_code, r.text[:200])
            return None
        open(path, "wb").write(r.content)
    return decode(path)


def place(buf, clip, t, gain=1.0):
    s = int(t * SR)
    if s >= len(buf) or clip is None:
        return
    e = min(len(buf), s + len(clip))
    buf[s:e] += clip[: e - s] * gain


def lowpass(x, k=12):
    ker = np.ones(k, np.float32) / k
    return np.convolve(x, ker, mode="same")


def reverb(x, wet=0.35):
    out = x.copy()
    for d, g in ((0.043, 0.5), (0.071, 0.4), (0.113, 0.3), (0.167, 0.22), (0.229, 0.15)):
        n = int(d * SR)
        out[n:] += x[:-n] * g * wet
    return out


MOOD_TO_LIB = {"calm": "curious", "mystery": "curious", "reveal": "wonder", "triumph": "wonder", "warm": "wonder",
               "sad": "somber", "tension": "somber", "dread": "somber", "creep": "somber", "drive": "drive"}


def _lib_track(name):
    """decode + gently compress a library bed once (cached as wav next to the mp3)"""
    src = os.path.join(ROOT_DIR, "assets", "music_lib", name + ".mp3")
    wav = os.path.join(ROOT_DIR, "assets", "music_lib", name + ".prepped.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                        "acompressor=threshold=-24dB:ratio=3:attack=50:release=400,loudnorm=I=-20:TP=-3:LRA=6",
                        "-ar", str(SR), "-ac", "1", wav], check=True)
    return decode(wav)


def lib_music(story, tl, sections, n):
    """Music from the pre-made library: MUSIC_LIB = [(line, track), ...] or MUSIC moods mapped to tracks.
    Each section continues its track where it left off (looping), with 1.5 s crossfades between sections."""
    if getattr(story, "MUSIC_LIB", None):
        secs = [{"start": tl["lines"][li]["start"] if li else 0.0, "track": tr} for li, tr in story.MUSIC_LIB]
    else:
        secs = [{"start": s["start"], "track": MOOD_TO_LIB.get(s["mood"], "curious")} for s in sections]
    total = n / SR
    out = np.zeros(n, np.float32)
    pos = {}
    xf = int(1.5 * SR)
    for k, s in enumerate(secs):
        a = int(s["start"] * SR)
        b = int(secs[k + 1]["start"] * SR) if k + 1 < len(secs) else n
        a0, b1 = max(0, a - (xf if k else 0)), min(n, b + (xf if k + 1 < len(secs) else 0))
        clip = _lib_track(s["track"])
        L = b1 - a0
        p = pos.get(s["track"], 0)
        idx = (np.arange(L) + p) % len(clip)
        seg = clip[idx].astype(np.float32)
        pos[s["track"]] = (p + L) % len(clip)
        env = np.ones(L, np.float32)
        if k:
            env[:xf] = np.linspace(0, 1, xf)
        if k + 1 < len(secs):
            env[-xf:] = np.minimum(env[-xf:], np.linspace(1, 0, xf))
        out[a0:b1] += seg * env
    fade = int(min(2.5, total / 6) * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    out[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
    return out


def audio_stage(story, work):
    import make3d
    import music
    tl = json.load(open(os.path.join(work, "timeline.json")))
    total = tl["total"]
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    for ln, spec in zip(tl["lines"], story.LINES):
        a = np.load(os.path.join(work, f"line{ln['i']:02d}.npy"))
        fx_ = spec.get("fx")
        if fx_ == "muffled":  # through a door, down a hallway
            a = reverb(lowpass(a, 18), 0.6) * 0.75
        place(voice, a, ln["start"], spec.get("gain", 1.0))
    rng = np.random.default_rng(11)
    sfxbuf = np.zeros(n, np.float32)
    for (li, off, kind, gain) in getattr(story, "SFX", []):
        t = tl["lines"][li]["start"] + off if li is not None else off
        if kind.startswith("el:"):
            prompt, dur = kind[3:].rsplit("|", 1)
            clip = elsfx(prompt, float(dur), work)
        else:
            clip = make3d.sfx(kind, rng)
        place(sfxbuf, clip, t, gain)
    amb = getattr(story, "AMBIENCE", None)
    if amb:
        for (kind, gain) in amb:
            if kind.startswith("el:"):
                prompt, dur = kind[3:].rsplit("|", 1)
                clip = elsfx(prompt, float(dur), work)
                if clip is not None:
                    reps = int(math.ceil(n / len(clip)))
                    loop = np.tile(clip, reps)[:n]
                    sfxbuf += loop * gain
            else:
                sfxbuf += make3d.ambience(kind, n / SR, rng)[:n] * gain
    mwav = os.path.join(work, "music.wav")
    sections = [{"start": tl["lines"][li]["start"] if li else 0.0, "mood": mood} for li, mood in story.MUSIC]
    for k, s in enumerate(sections):
        s["dur"] = (sections[k + 1]["start"] if k + 1 < len(sections) else total) - s["start"]
    stingers = [(tl["lines"][li]["start"] + off, kind) for li, off, kind in getattr(story, "STINGERS", [])]
    use_lib = getattr(story, "MUSIC_LIB", None) or (str(getattr(story, "SLUG", "")).startswith("atlas-") and
                                                     os.path.isdir(os.path.join(ROOT_DIR, "assets", "music_lib")))
    if use_lib:
        mus = lib_music(story, tl, sections, n)
        mus *= 0.22 * (np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2)) if np.any(np.abs(voice) > 0.01) else 0.1) / \
            max(1e-6, np.sqrt(np.mean(mus ** 2))) / 0.42  # music RMS ~ -13 dB under the voice before ducking
    else:
        music.compose(sections, stingers, total, mwav, seed=getattr(story, "SEED", 1))
        mus = decode(mwav)[:n]
        mus = np.pad(mus, (0, n - len(mus)))
    # duck music under narration
    env = np.abs(voice)
    win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win, np.float32) / win, mode="same")
    duck = 1.0 - 0.55 * np.clip(env / 0.05, 0, 1)
    for (t0, t1) in getattr(story, "SILENCE", []):  # hard silences for scares
        a, b = int(t0 * SR), int(t1 * SR)
        mus[a:b] *= 0.0
    mix = voice * 1.0 + mus * 0.42 * duck + sfxbuf * 0.8
    raw = os.path.join(work, "mix_raw.wav")
    import wave
    with wave.open(raw, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(work, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "2", out], check=True)
    # second pass: measure, then correct the integrated loudness to -14 LUFS (peak-safe)
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    li = re.findall(r"I:\s+(-?[\d.]+) LUFS", st)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", st)
    if li:
        gain = -14.0 - float(li[-1])
        if pk:
            gain = min(gain, -1.5 - float(pk[-1]))
        if abs(gain) > 0.2:
            tmp = out + ".tmp.wav"
            os.replace(out, tmp)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain:.2f}dB", out], check=True)
            os.remove(tmp)
    print("audio: mixed", f"{total:.1f}s")


# ------------------------------------------------------------------ final

def final_stage(story, work, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(work, "video.mp4"), "-i",
                    os.path.join(work, "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)
    least = getattr(story, "MIN_SECONDS", 480)
    rep = validate(out, least)
    if not rep["checks"]["no_clipping"]:   # the AAC encoder can overshoot: limit the peaks and encode the sound again
        tmp = out + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(work, "video.mp4"), "-i", os.path.join(work, "mix.wav"), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "alimiter=limit=0.7:attack=2:release=60:level=false", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                        "-shortest", "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, out)
        rep = validate(out, least)
    return rep


def validate(path, least=480):
    """least = shortest allowed long video in seconds (480 = 8 minutes, needed for ads in the middle; a story can set MIN_SECONDS)"""
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                                   capture_output=True, text=True, check=True).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next((s for s in pr["streams"] if s["codec_type"] == "audio"), None)
    num, den = map(int, v["r_frame_rate"].split("/"))
    dur = float(pr["format"]["duration"])
    head = open(path, "rb").read(64 * 1024)
    checks = {
        "resolution_ok": (v["width"], v["height"]) in ((1080, 1920), (1920, 1080)),
        "fps_30": abs(num / den - 30) < 0.01,
        "h264": v["codec_name"] == "h264",
        "yuv420p": v.get("pix_fmt") == "yuv420p",
        "aac_48k": bool(a) and a["codec_name"] == "aac" and a["sample_rate"] == "48000",
        "duration_ok": (15 <= dur <= 60) if v["height"] > v["width"] else (dur >= least),
        "faststart": head.find(b"moov") != -1 and (head.find(b"mdat") == -1 or head.find(b"moov") < head.find(b"mdat")),
    }
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"], capture_output=True, text=True)
    checks["decodes_clean"] = dec.returncode == 0 and not dec.stderr.strip()
    ln = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", ln)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", ln)
    lufs = float(m[-1]) if m else None
    peak = float(pk[-1]) if pk else None
    checks["loudness_-16_to_-12"] = lufs is not None and -16 <= lufs <= -12
    checks["no_clipping"] = peak is not None and peak <= -0.5
    rep = {"file": path, "duration": round(dur, 2), "lufs": lufs, "true_peak": peak, "checks": checks,
           "pass": all(checks.values())}
    print(json.dumps(rep, indent=1))
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--stage", default="all")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    story = load_story(a.story)
    work = os.path.join(ROOT, "work2d", story.SLUG)
    out = os.path.join(ROOT, "output", f"{story.SLUG}.mp4")
    if a.stage in ("voice", "all") or not os.path.exists(os.path.join(work, "timeline.json")):
        voice_stage(story, work)
    if a.preview:
        render_stage(a.story, work, preview=True)
        return
    if a.stage in ("render", "all"):
        render_stage(a.story, work, a.workers)
    if a.stage in ("audio", "all"):
        audio_stage(story, work)
    if a.stage in ("final", "all"):
        final_stage(story, work, out)


if __name__ == "__main__":
    main()

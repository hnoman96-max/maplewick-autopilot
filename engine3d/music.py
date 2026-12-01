"""Score composer: writes a MIDI cue sheet that follows the story, then renders it with
FluidSynth + FluidR3_GM (MIT-licensed SoundFont), so the music is original and safe to monetize.

sections: list of dicts {start, dur, mood}  mood in calm | mystery | tension | sad | reveal | triumph
stingers: list of (time, kind)  kind in coin | hit | riser | magic
"""
import os
import subprocess
import tempfile

import mido

SF2 = next((p for p in ("/usr/share/sounds/sf2/FluidR3_GM.sf2", "/usr/share/soundfonts/FluidR3_GM.sf2")
            if os.path.exists(p)), None)
TPB = 480
BPM = 90
SEC_PER_TICK = 60.0 / BPM / TPB

# General MIDI programs
STRINGS, PIZZ, PIANO, CELESTA, TIMPANI, CHOIR, BASS, HARP, BRASS = 48, 45, 0, 8, 47, 52, 32, 46, 61

# key -> (root midi note, minor?)
MOODS = {
    "calm":    dict(root=60, minor=False, prog=[0, 5, 3, 4], ost=PIZZ, density=0.5, vel=58),
    "mystery": dict(root=57, minor=True,  prog=[0, 5, 3, 4], ost=PIZZ, density=0.75, vel=62),
    "tension": dict(root=57, minor=True,  prog=[0, 0, 5, 4], ost=PIZZ, density=1.0, vel=74),
    "sad":     dict(root=55, minor=True,  prog=[0, 3, 5, 4], ost=PIANO, density=0.35, vel=52),
    "reveal":  dict(root=57, minor=True,  prog=[0, 5, 1, 4], ost=PIZZ, density=1.0, vel=82),
    "triumph": dict(root=60, minor=False, prog=[0, 4, 5, 3], ost=HARP, density=0.9, vel=80),
}
MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]


def chord(root, minor, degree):
    sc = MIN if minor else MAJ
    return [root + sc[(degree + k) % 7] + 12 * ((degree + k) // 7) for k in (0, 2, 4)]


def compose(sections, stingers, total, out_wav, seed=1):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    events = []  # (tick, channel, msg_type, note/prog, vel)

    def t2k(t):
        return int(round(t / SEC_PER_TICK))

    def note(ch, n, start, dur, vel):
        events.append((t2k(start), ch, "on", n, vel))
        events.append((t2k(start + dur), ch, "off", n, 0))

    beat = 60.0 / BPM
    bar = beat * 4
    import random
    rnd = random.Random(seed)
    for s in sections:
        m = MOODS[s["mood"]]
        t = s["start"]
        end = s["start"] + s["dur"]
        i = 0
        while t < end - 0.05:
            ln = min(bar, end - t)
            ch3 = chord(m["root"], m["minor"], m["prog"][i % 4])
            # strings pad (ch0), low + mid voicing
            for n in [ch3[0] - 12] + ch3:
                note(0, n, t, ln, m["vel"] - 8)
            # bass (ch1)
            note(1, ch3[0] - 24, t, ln * 0.95, m["vel"])
            # ostinato (ch2): eighth notes
            step = beat / 2
            k = 0
            while k * step < ln - 0.01:
                if rnd.random() < m["density"]:
                    n = [ch3[0], ch3[2], ch3[1] + 12, ch3[2]][k % 4] + (12 if m["ost"] == HARP else 0)
                    note(2 if m["ost"] != PIANO else 3, n, t + k * step, step * 0.9, m["vel"] - 10)
                k += 1
            # tension: timpani pulse on beats 1 and 3
            if s["mood"] in ("tension", "reveal"):
                for b in (0, 2):
                    if b * beat < ln:
                        note(9 if False else 4, ch3[0] - 24, t + b * beat, beat * 0.8, m["vel"])
            # triumph: brass melody
            if s["mood"] == "triumph":
                note(6, ch3[2] + 12, t, ln * 0.9, m["vel"] - 15)
            t += ln
            i += 1
    for when, kind in stingers:
        if kind == "coin":
            for j, n in enumerate((88, 95)):
                note(5, n, when + j * 0.08, 0.5, 100)
        elif kind == "magic":
            for j, n in enumerate((76, 79, 83, 88, 91, 95)):
                note(5, n, when + j * 0.07, 0.6, 90)
        elif kind == "hit":
            note(4, 33, when, 1.2, 120)
            for n in (45, 52, 57, 60):
                note(7, n, when, 1.4, 100)
        elif kind == "riser":
            for j in range(12):
                note(0, 57 + j, when + j * 0.12, 0.2, 60 + j * 4)

    progs = {0: STRINGS, 1: BASS, 2: PIZZ, 3: PIANO, 4: TIMPANI, 5: CELESTA, 6: BRASS, 7: CHOIR}
    if any(MOODS[s["mood"]]["ost"] == HARP for s in sections):
        progs[2] = PIZZ
    track = mido.MidiTrack()
    mid.tracks.append(track)
    track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
    for ch, p in progs.items():
        track.append(mido.Message("program_change", channel=ch, program=p, time=0))
        track.append(mido.Message("control_change", channel=ch, control=91, value=70, time=0))  # reverb
        track.append(mido.Message("control_change", channel=ch, control=7, value=100, time=0))
    # harp for triumph sections uses channel 8
    for s in sections:
        if s["mood"] == "triumph":
            track.append(mido.Message("program_change", channel=8, program=HARP, time=0))
            break
    events.sort(key=lambda e: (e[0], e[2] == "on"))
    last = 0
    for tick, ch, kind, n, vel in events:
        n = max(0, min(127, n))
        msg = mido.Message("note_on" if kind == "on" else "note_off", channel=ch, note=n,
                           velocity=max(0, min(127, vel)), time=max(0, tick - last))
        track.append(msg)
        last = tick
    tmp = tempfile.mkdtemp(prefix="mus_")
    mpath = os.path.join(tmp, "score.mid")
    mid.save(mpath)
    raw = os.path.join(tmp, "raw.wav")
    subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", "44100", "-F", raw, SF2, mpath],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-t", f"{total:.2f}",
                    "-af", f"afade=t=out:st={max(0, total - 2):.2f}:d=2", "-ac", "2", out_wav], check=True)
    return out_wav

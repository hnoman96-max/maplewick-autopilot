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
    # suspense palette
    "warm":    dict(root=60, minor=False, prog=[0, 5, 3, 4], ost=PIANO, density=0.55, vel=60),
    "dread":   dict(root=50, minor=True, prog=[0, 0, 5, 5], vel=66),
    "creep":   dict(root=57, minor=True, prog=[0, 5, 0, 1], vel=58),
}
MELODY = {"calm", "sad", "triumph", "reveal", "warm"}
TREM, BOWED = 44, 92
FLUTE, MUSICBOX = 73, 10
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
    # pick this episode's motif: scale-degree offsets from the chord root, in beats
    shapes = [[(0, 1), (2, 1), (4, 1.5), (2, 0.5)], [(4, 1), (2, 1), (0, 1), (1, 1)],
              [(0, 1.5), (1, 0.5), (2, 1), (4, 1)], [(2, 1), (4, 1), (5, 1), (4, 1)],
              [(4, 2), (2, 1), (0, 1)], [(0, 1), (4, 1), (2, 2)]]
    motif = shapes[sum(int(x["dur"] * 10) for x in sections) % len(shapes)]
    for s in sections:
        m = MOODS[s["mood"]]
        t = s["start"]
        end = s["start"] + s["dur"]
        i = 0
        if s["mood"] in ("dread", "creep"):
            while t < end - 0.05:
                ln = min(bar, end - t)
                r = m["root"] + [0, 0, -4, -3][i % 4] * (1 if s["mood"] == "dread" else 0)
                note(12, r - 12, t, ln, m["vel"])                      # bowed drone
                note(1, r - 24, t, ln, m["vel"] - 6)                    # sub bass
                if s["mood"] == "dread":
                    for n in (r, r + 1, r + 7):                          # cluster with a minor 2nd
                        note(0, n, t, ln, m["vel"] - 18)
                    for b in (0, 2):                                     # slow heartbeat, lub-dub
                        if b * beat < ln:
                            note(4, r - 24, t + b * beat, 0.25, m["vel"] + 30)
                            note(4, r - 24, t + b * beat + 0.24, 0.25, m["vel"] + 12)
                else:
                    note(11, r + 24, t, ln, m["vel"] - 16)               # high tremolo strings
                    note(11, r + 27, t, ln, m["vel"] - 22)
                    for _ in range(3):                                   # lonely music-box notes
                        k = rnd.randint(0, 7)
                        n = r + 24 + MIN[rnd.randint(0, 6)]
                        note(10, n, t + k * beat / 2, beat * 1.5, m["vel"] - 8)
                t += ln
                i += 1
            continue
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
                    och = {PIANO: 3, HARP: 8}.get(m["ost"], 2)
                    note(och, n, t + k * step, step * 0.9, m["vel"] - 10)
                k += 1
            # melody (ch10): a per-episode 4-note motif over the chord, varied every other bar
            if s["mood"] in MELODY:
                sc = MIN if m["minor"] else MAJ
                base = m["root"] + 12
                deg0 = m["prog"][i % 4]
                for j, (off, dur) in enumerate(motif):
                    if j * beat >= ln - 0.05:
                        break
                    d = deg0 + off + (1 if (i % 2 and j == len(motif) - 1) else 0)
                    n = base + sc[d % 7] + 12 * (d // 7)
                    note(10, n, t + j * beat, min(dur * beat, ln - j * beat) * 0.95, m["vel"] - 4)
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
        elif kind == "sting":
            note(4, 33, when, 1.4, 127)
            for n in (57, 58, 63):
                note(7, n, when, 1.6, 105)
            for n in (81, 82):
                note(11, n, when, 1.4, 100)
        elif kind == "heartbeat":
            for j in range(4):
                note(4, 31, when + j * 0.8, 0.25, 118)
                note(4, 31, when + j * 0.8 + 0.22, 0.25, 96)
        elif kind == "riser":
            for j in range(12):
                note(0, 57 + j, when + j * 0.12, 0.2, 60 + j * 4)

    lead = PIANO if any(s["mood"] in ("sad", "warm") for s in sections) and \
        not any(s["mood"] == "creep" for s in sections) else MUSICBOX
    progs = {0: STRINGS, 1: BASS, 2: PIZZ, 3: PIANO, 4: TIMPANI, 5: CELESTA, 6: BRASS, 7: CHOIR,
             8: HARP, 10: lead, 11: TREM, 12: BOWED}
    pan = {0: 64, 1: 64, 2: 40, 3: 74, 4: 64, 5: 84, 6: 56, 7: 64, 8: 88, 10: 70}
    vol = {10: 84, 0: 92}
    track = mido.MidiTrack()
    mid.tracks.append(track)
    track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
    for ch, p in progs.items():
        track.append(mido.Message("program_change", channel=ch, program=p, time=0))
        track.append(mido.Message("control_change", channel=ch, control=91, value=70, time=0))  # reverb
        track.append(mido.Message("control_change", channel=ch, control=7, value=vol.get(ch, 100), time=0))
        track.append(mido.Message("control_change", channel=ch, control=10, value=pan.get(ch, 64), time=0))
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

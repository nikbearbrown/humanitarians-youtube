"""How MIDI Works: write a Standard MIDI File by hand (an original 8-bar tune in C major: melody, bass, drums), parse
it back with my own parser, time it on the original 31.25 kbit/s cable, and play the same file through two
different instruments of my own (a soft electric piano and a bright pluck) to show the file holds no sound.

Every number the video shows or says comes from evidence/run.log / results.json:
  1. the file: size in bytes, chunks, messages, the first Note On's three bytes
  2. vs audio: the same 16 s as CD-quality WAV (44.1 kHz, 16-bit, stereo)
  3. the wire: 10 bits per byte at 31.25 kbit/s = 320 us a byte; when each note of a chord arrives, with and without
     running status; the whole song's worst send delay
  4. edits: change the tempo (3 bytes) or the instrument (1 byte) and the music changes; the audio would be re-recorded
  5. listening: the same file rendered by both instruments (evidence/piano.wav, pluck.wav)

    python midi.py
"""
import json
import struct
from pathlib import Path

import numpy as np
from scipy.io import wavfile

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
LOG = []
SR = 44100
TPQ = 480               # ticks per quarter note


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


# ---------------------------------------------------------------- the tune (original; C major, 120 BPM, 8 bars of 4/4)
# melody: (beat position in quarters, length in quarters, MIDI note, velocity)
MEL = []
phrase = [  # bar-by-bar, quarters
    [(0, 1, 64), (1, 1, 67), (2, 1.5, 72), (3.5, 0.5, 71)],
    [(4, 1, 69), (5, 1, 67), (6, 2, 64)],
    [(8, 1, 65), (9, 1, 69), (10, 1.5, 72), (11.5, 0.5, 74)],
    [(12, 1, 72), (13, 1, 71), (14, 2, 67)],
    [(16, 1, 64), (17, 1, 67), (18, 1.5, 72), (19.5, 0.5, 76)],
    [(20, 1, 74), (21, 1, 72), (22, 2, 69)],
    [(24, 1, 71), (25, 0.5, 72), (25.5, 0.5, 74), (26, 1, 71), (27, 1, 67)],
    [(28, 3, 72)],
]
for bar in phrase:
    for i, (p, l, n) in enumerate(bar):
        MEL.append((p, l, n, 96 if i == 0 else 78))
CHORDS = [(0, [48, 55, 64]), (4, [45, 52, 60]), (8, [41, 48, 57]), (12, [43, 50, 59]),
          (16, [48, 55, 64]), (20, [45, 52, 60]), (24, [43, 50, 59]), (28, [48, 55, 64])]   # C Am F G C Am G C
BASS = [(b, 4, c[0] - 12 if c[0] > 47 else c[0], 88) for b, c in CHORDS]
PADS = [(b, 4, n, 52) for b, c in CHORDS for n in c]
DRUMS = []
for bar in range(8):
    t = bar * 4
    for q in range(4):
        DRUMS.append((t + q, 0.25, 36 if q in (0, 2) else 38, 100 if q in (0, 2) else 84))
        DRUMS.append((t + q + 0.5, 0.25, 42, 60))
        DRUMS.append((t + q, 0.25, 42, 70))


# ---------------------------------------------------------------- writing a Standard MIDI File
def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def track(events, running=True):
    """events: (tick, bytes-message). Returns an MTrk chunk."""
    events = sorted(events, key=lambda e: (e[0], e[1][0] & 0xF0 != 0x80))   # note-offs before note-ons at a tick
    body, last_t, last_status = b"", 0, None
    for t, msg in events:
        body += vlq(t - last_t)
        last_t = t
        st = msg[0]
        if running and st < 0xF0 and st == last_status:
            body += bytes(msg[1:])
        else:
            body += bytes(msg)
        last_status = st if st < 0xF0 else None
    body += vlq(0) + b"\xFF\x2F\x00"
    return b"MTrk" + struct.pack(">I", len(body)) + body


def notes_to_events(notes, ch):
    ev = []
    for p, l, n, v in notes:
        a, b = round(p * TPQ), round((p + l) * TPQ) - 10
        ev.append((a, [0x90 | ch, n, v]))
        ev.append((b, [0x80 | ch, n, 64]))
    return ev


def build(tempo_us=500000, programs=(4, 33, 89), running=True):
    """Format 1: track 0 = tempo + time signature; then melody (ch 1), bass (ch 2), pad (ch 3), drums (ch 10)."""
    t0 = [(0, [0xFF, 0x51, 0x03, (tempo_us >> 16) & 0xFF, (tempo_us >> 8) & 0xFF, tempo_us & 0xFF]),
          (0, [0xFF, 0x58, 0x04, 4, 2, 24, 8])]
    tracks = [track(t0, running)]
    for ch, notes, prog in ((0, MEL, programs[0]), (1, BASS, programs[1]), (2, PADS, programs[2])):
        tracks.append(track([(0, [0xC0 | ch, prog])] + notes_to_events(notes, ch), running))
    tracks.append(track(notes_to_events(DRUMS, 9), running))
    head = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), TPQ)
    return head + b"".join(tracks)


# ---------------------------------------------------------------- my own parser
def parse(data):
    assert data[:4] == b"MThd"
    _, fmt, ntr, tpq = struct.unpack(">IHHH", data[4:14])
    pos, tracks = 14, []
    for _ in range(ntr):
        assert data[pos:pos + 4] == b"MTrk"
        ln = struct.unpack(">I", data[pos + 4:pos + 8])[0]
        body, pos = data[pos + 8:pos + 8 + ln], pos + 8 + ln
        i, t, status, ev = 0, 0, None, []
        while i < len(body):
            d = 0
            while True:
                b = body[i]
                i += 1
                d = (d << 7) | (b & 0x7F)
                if not b & 0x80:
                    break
            t += d
            b = body[i]
            if b == 0xFF:
                typ, ln2 = body[i + 1], body[i + 2]
                ev.append((t, "meta", typ, bytes(body[i + 3:i + 3 + ln2])))
                i += 3 + ln2
                continue
            if b & 0x80:
                status = b
                i += 1
            n = 1 if status & 0xF0 in (0xC0, 0xD0) else 2
            ev.append((t, "msg", status, bytes(body[i:i + n])))
            i += n
        tracks.append(ev)
    return fmt, tpq, tracks


def notes_from(tracks, tpq):
    tempo = 500000
    for t, k, typ, d in tracks[0]:
        if k == "meta" and typ == 0x51:
            tempo = int.from_bytes(d, "big")
    sec = lambda tick: tick / tpq * tempo / 1e6
    out, progs = [], {}
    for tr in tracks[1:]:
        on = {}
        for t, k, st, d in tr:
            if k != "msg":
                continue
            ch, kind = st & 0x0F, st & 0xF0
            if kind == 0xC0:
                progs[ch] = d[0]
            elif kind == 0x90 and d[1] > 0:
                on[(ch, d[0])] = (t, d[1])
            elif kind in (0x80, 0x90):
                if (ch, d[0]) in on:
                    a, v = on.pop((ch, d[0]))
                    out.append(dict(ch=ch, note=d[0], vel=v, t0=sec(a), t1=sec(t)))
    return sorted(out, key=lambda n: (n["t0"], n["ch"])), progs, tempo


# ---------------------------------------------------------------- my own instruments (no samples; pure maths)
def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def env(n, a, d, s, r, dur):
    t = np.arange(n) / SR
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / d))
    rel = np.clip((t - dur) / r, 0, 1)
    return e * (1 - rel)


def voice(note, vel, dur, kind):
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    f = hz(note)
    g = (vel / 127) ** 1.6
    if kind == "piano":          # soft electric piano: sine + a touch of 2nd/3rd harmonic, bell-like decay
        x = np.sin(2 * np.pi * f * t) + 0.18 * (vel / 127) * np.sin(2 * np.pi * 2 * f * t) + 0.05 * np.sin(2 * np.pi * 3 * f * t)
        x *= env(n, 0.004, 0.55, 0.25, 0.25, dur)
    elif kind == "pluck":        # bright pluck: band-limited saw, brightness follows velocity
        x = np.zeros(n)
        k = 1
        bright = 6 + int(18 * vel / 127)
        while k * f < SR / 2.2 and k <= bright:
            x += np.sin(2 * np.pi * k * f * t) / k
            k += 1
        x *= env(n, 0.002, 0.18, 0.12, 0.12, dur) * 0.55
    elif kind == "bass":
        x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
        x *= env(n, 0.006, 0.4, 0.5, 0.15, dur) * 0.9
    else:                        # pad
        x = sum(np.sin(2 * np.pi * f * (1 + dt) * t) for dt in (-0.003, 0, 0.003)) / 3
        x *= env(n, 0.25, 1.0, 0.7, 0.4, dur) * 0.35
    return x * g


def drum(note, vel):
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    R = np.random.default_rng(note)
    g = (vel / 127) ** 1.4
    if note == 36:      # kick: falling sine
        f = 50 + 90 * np.exp(-t * 30)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    elif note == 38:    # snare: noise + body
        x = 0.6 * R.standard_normal(n) * np.exp(-t * 18) + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
        x *= 0.5
    else:               # closed hat: high-passed noise
        w = R.standard_normal(n)
        x = (w - np.convolve(w, np.ones(8) / 8, "same")) * np.exp(-t * 60) * 0.35
    return x * g


def render(notes, lead):
    dur = max(n["t1"] for n in notes) + 1.2
    out = np.zeros(int(dur * SR))
    for nt in notes:
        a = int(nt["t0"] * SR)
        if nt["ch"] == 9:
            x = drum(nt["note"], nt["vel"]) * 0.55
        else:
            kind = {0: lead, 1: "bass", 2: "pad"}[nt["ch"]]
            x = voice(nt["note"], nt["vel"], nt["t1"] - nt["t0"], kind) * (0.5 if nt["ch"] == 0 else 0.4)
        out[a:a + len(x)] += x[:len(out) - a]
    out /= np.abs(out).max() * 1.12
    return out


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def main():
    R = {}
    log("MIDI run, 2026-12-03 · an original 8-bar tune in C major at 120 BPM: melody, bass, chords, drums")
    data = build()
    (EV / "tune.mid").write_bytes(data)
    data_nors = build(running=False)
    fmt, tpq, tracks = parse(data)
    notes, progs, tempo = notes_from(tracks, tpq)
    msgs = sum(1 for tr in tracks for e in tr if e[1] == "msg")
    dur = max(n["t1"] for n in notes)
    R["file"] = {"bytes": len(data), "bytes_no_running_status": len(data_nors), "format": fmt, "tracks": len(tracks),
                 "tpq": tpq, "tempo_us": tempo, "bpm": round(60e6 / tempo, 1), "messages": msgs, "notes": len(notes),
                 "seconds": round(dur, 2), "programs": progs}
    log(f"file: {len(data)} bytes (format {fmt}, {len(tracks)} tracks, {tpq} ticks per quarter note), {msgs} channel messages, "
        f"{len(notes)} notes, {dur:.2f} s at {60e6 / tempo:.0f} BPM; without running status it would be {len(data_nors)} bytes")
    # round trip: what I wrote is what I read
    wrote = sorted((round(p * TPQ), n, v) for p, l, n, v in MEL)
    read = sorted((round(nn["t0"] * 1e6 / tempo * tpq), nn["note"], nn["vel"]) for nn in notes if nn["ch"] == 0)
    R["roundtrip_ok"] = wrote == read
    log("parser round trip (melody: start tick, note, velocity):", "identical" if wrote == read else "MISMATCH")
    first = next(e for e in tracks[1] if e[1] == "msg" and e[2] & 0xF0 == 0x90)
    fb = bytes([first[2]]) + first[3]
    R["first_note_on"] = fb.hex(" ").upper()
    log(f"first Note On in the melody track: {R['first_note_on']}  (status 0x90 = Note On, channel 1; note {fb[1]}; velocity {fb[2]})")
    # file layout for the screen: the header bytes and the first bytes of track 1
    R["header_hex"] = data[:14].hex(" ").upper()
    t1 = data.index(b"MTrk", 14 + 8)
    R["track1_hex"] = data[t1:t1 + 24].hex(" ").upper()
    log("header bytes:", R["header_hex"])
    log("melody track starts:", R["track1_hex"])

    # 2. vs audio
    wav_bytes = int(round(dur * SR)) * 2 * 2 + 44
    R["wav_bytes"] = wav_bytes
    R["ratio"] = round(wav_bytes / len(data))
    log(f"the same {dur:.2f} s as CD-quality audio (44.1 kHz, 16-bit, stereo WAV): {wav_bytes:,} bytes, {wav_bytes / len(data):,.0f} times the MIDI file")

    # 3. the wire: 31.25 kbit/s, 10 bits per byte
    BYTE_US = 10 / 31250 * 1e6
    R["byte_us"] = BYTE_US
    chord = [48, 55, 64, 72]
    full = [BYTE_US * 3 * (i + 1) for i in range(4)]
    rs = [BYTE_US * (3 + 2 * i) for i in range(4)]
    R["chord"] = {"notes": chord, "arrive_us_full": full, "arrive_us_running": rs}
    log(f"wire: {BYTE_US:.0f} us per byte (10 bits at 31.25 kbit/s); a Note On = 3 bytes = {3 * BYTE_US:.0f} us")
    log(f"a 4-note chord pressed at once arrives note by note: {[round(x) for x in full]} us; with running status "
        f"{[round(x) for x in rs]} us (last note {rs[-1] / 1000:.2f} ms after the press)")
    # whole song down one cable: every message queued at its time, sent one byte after another
    q = []
    for tr in tracks[1:]:
        st_prev = None
        for t, k, st, d in tr:
            if k != "msg":
                continue
            nb = len(d) + (0 if st == st_prev else 1)
            st_prev = st
            q.append((t / tpq * tempo / 1e6, nb, st & 0xF0))
    q.sort()
    free, worst, delays = 0.0, 0.0, []
    for t, nb, kind in q:
        start = max(t, free)
        free = start + nb * BYTE_US / 1e6
        if kind == 0x90:
            delays.append((free - t) * 1000)
    R["song_wire"] = {"messages": len(q), "worst_ms": round(max(delays), 2), "median_ms": round(float(np.median(delays)), 2),
                      "bytes_per_s_max": round(1e6 / BYTE_US)}
    log(f"the whole song on one cable (one running-status stream for simplicity): note-on arrival delay median "
        f"{R['song_wire']['median_ms']} ms, worst {R['song_wire']['worst_ms']} ms (a downbeat: 4 tracks start notes at once)")

    # 4. edits
    fast = build(tempo_us=375000)
    diff_t = sum(a != b for a, b in zip(data, fast)) if len(fast) == len(data) else None
    prog2 = build(programs=(81, 33, 89))
    diff_p = sum(a != b for a, b in zip(data, prog2)) if len(prog2) == len(data) else None
    R["edits"] = {"tempo_bytes_changed": diff_t, "tempo_new_bpm": 160, "program_bytes_changed": diff_p,
                  "length_at_160": round(dur * 375000 / 500000, 2)}
    log(f"edit: tempo 120 -> 160 BPM changes {diff_t} bytes of the file (song {dur:.2f} s -> {dur * 0.75:.2f} s); "
        f"a different melody instrument number changes {diff_p} byte")

    # 5. two instruments, same file
    for lead in ("piano", "pluck"):
        y = render(notes, lead)
        wavfile.write(EV / f"{lead}.wav", SR, (y * 32767).astype(np.int16))
        R[lead] = {"seconds": round(len(y) / SR, 2), "rms_db": round(rms_db(y), 1)}
    log(f"rendered the same file twice with my own instruments: piano.wav and pluck.wav ({R['piano']['seconds']} s each)")
    # velocity in my synth: the same note at 40 and 110
    lo, hi = voice(60, 40, 0.5, "piano"), voice(60, 110, 0.5, "piano")
    R["velocity_db"] = round(rms_db(hi) - rms_db(lo), 1)
    log(f"velocity: in my piano the same C at velocity 110 is {R['velocity_db']} dB louder than at velocity 40 (my instrument decides that)")

    scene = {"mel": [[p, l, n, v] for p, l, n, v in MEL], "bass": [[p, l, n, v] for p, l, n, v in BASS],
             "pads": [[p, l, n, v] for p, l, n, v in PADS], "drums": [[p, l, n, v] for p, l, n, v in DRUMS],
             "sec_per_q": tempo / 1e6, "results": R,
             "bytes": list(data[:200])}
    (EV / "scene.json").write_text(json.dumps(scene), encoding="utf-8")
    (EV / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    (EV / "run.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

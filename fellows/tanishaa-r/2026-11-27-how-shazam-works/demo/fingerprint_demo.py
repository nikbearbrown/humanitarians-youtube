"""fingerprint_demo.py — a tiny Shazam-style audio fingerprinter, run for real.

1. Synthesize four public-domain tunes (the "database") and one tune that is NOT in it.
2. For each: spectrogram -> keep only the loudest peaks ("constellation") -> hash pairs of peaks
   as (freq1, freq2, time gap) -> store each hash with (song, time).
   Note: Ode to Joy's second half repeats its first, so its hits split between two offsets
   5.76 s apart; the song is still identified, so the video doesn't claim a position in the song.
3. Query: a 4-second clip from the middle of one song, buried in loud white noise.
   Look up its hashes; for each hit, note (song, database time - clip time). The right song
   piles up many hits at ONE offset; wrong songs scatter.
Writes fingerprint_output.json (numbers + peak coordinates for the video).
"""
import json
from collections import Counter, defaultdict
import numpy as np
from scipy.signal import stft
from scipy.ndimage import maximum_filter

SR = 8000
BEAT = 0.42
rng = np.random.default_rng(3)

# (MIDI note, beats); 0 = rest. Traditional tunes, public domain.
TUNES = {
 "Twinkle Twinkle": [(60,1),(60,1),(67,1),(67,1),(69,1),(69,1),(67,2),(65,1),(65,1),(64,1),(64,1),(62,1),(62,1),(60,2),
                     (67,1),(67,1),(65,1),(65,1),(64,1),(64,1),(62,2),(67,1),(67,1),(65,1),(65,1),(64,1),(64,1),(62,2)],
 "Ode to Joy":      [(64,1),(64,1),(65,1),(67,1),(67,1),(65,1),(64,1),(62,1),(60,1),(60,1),(62,1),(64,1),(64,1.5),(62,.5),(62,2),
                     (64,1),(64,1),(65,1),(67,1),(67,1),(65,1),(64,1),(62,1),(60,1),(60,1),(62,1),(64,1),(62,1.5),(60,.5),(60,2)],
 "Frère Jacques":   [(60,1),(62,1),(64,1),(60,1),(60,1),(62,1),(64,1),(60,1),(64,1),(65,1),(67,2),(64,1),(65,1),(67,2),
                     (67,.5),(69,.5),(67,.5),(65,.5),(64,1),(60,1),(67,.5),(69,.5),(67,.5),(65,.5),(64,1),(60,1),(60,1),(55,1),(60,2)],
 "Row Your Boat":   [(60,1.5),(60,1.5),(60,1),(62,.5),(64,1.5),(64,1),(62,.5),(64,1),(65,.5),(67,3),
                     (72,.5),(72,.5),(72,.5),(67,.5),(67,.5),(67,.5),(64,.5),(64,.5),(64,.5),(60,.5),(60,.5),(60,.5),
                     (67,1),(65,.5),(64,1),(62,.5),(60,3)],
}
UNKNOWN = ("Mary Had a Little Lamb", [(64,1),(62,1),(60,1),(62,1),(64,1),(64,1),(64,2),(62,1),(62,1),(62,2),(64,1),(67,1),(67,2),
                                      (64,1),(62,1),(60,1),(62,1),(64,1),(64,1),(64,1),(64,1),(62,1),(62,1),(64,1),(62,1),(60,4)])


# Each tune gets its own key, tempo and timbre, as real recordings differ.
STYLE = {"Twinkle Twinkle": (0, 0.42, (1, .5, .25)), "Ode to Joy": (2, 0.36, (1, .2, .6)),
         "Frère Jacques": (5, 0.46, (1, .7, .1)), "Row Your Boat": (7, 0.33, (1, .3, .3)),
         "Mary Had a Little Lamb": (4, 0.40, (1, .5, .25))}


def synth(notes, name):
    shift, beat, (a1, a2, a3) = STYLE[name]
    out = []
    for midi, beats in notes:
        midi = midi + shift if midi else 0
        n = int(SR * beat * beats)
        t = np.arange(n) / SR
        if midi == 0:
            out.append(np.zeros(n)); continue
        f = 440 * 2 ** ((midi - 69) / 12)
        tone = a1*np.sin(2*np.pi*f*t) + a2*np.sin(2*np.pi*2*f*t) + a3*np.sin(2*np.pi*3*f*t)
        env = np.minimum(1, t / 0.02) * np.exp(-2.5 * t)
        out.append(tone * env)
    x = np.concatenate(out)
    return x / np.max(np.abs(x))


NPER, HOP = 1024, 256
FRAME_S = HOP / SR
PER_SEC = 8
MIN_HITS = 10


def peaks(x):
    f, t, Z = stft(x, fs=SR, nperseg=NPER, noverlap=NPER - HOP)
    S = 20 * np.log10(np.abs(Z) + 1e-9)
    loc = maximum_filter(S, size=(25, 15)) == S
    fi, ti = np.nonzero(loc)
    # keep only the strongest PER_SEC peaks in each second: the "constellation"
    keep = []
    win = int(round(1 / FRAME_S))
    for w0 in range(0, S.shape[1], win):
        idx = [k for k in range(len(ti)) if w0 <= ti[k] < w0 + win]
        idx.sort(key=lambda k: -S[fi[k], ti[k]])
        keep += idx[:PER_SEC]
    keep.sort(key=lambda k: (ti[k], fi[k]))
    return [(int(ti[k]), int(fi[k])) for k in keep], f


def hashes(pk, fan=5, max_dt=60):
    hs = []
    for i, (t1, f1) in enumerate(pk):
        n = 0
        for t2, f2 in pk[i + 1:]:
            dt = t2 - t1
            if dt < 1: continue
            if dt > max_dt or n >= fan: break
            hs.append(((f1, f2, dt), t1)); n += 1
    return hs


db = defaultdict(list)
songs = {}
for name, notes in TUNES.items():
    x = synth(notes, name)
    pk, freqs = peaks(x)
    hs = hashes(pk)
    for h, t in hs:
        db[h].append((name, t))
    songs[name] = {"seconds": round(len(x) / SR, 1), "peaks": len(pk), "hashes": len(hs),
                   "samples": len(x)}

out = {"sample_rate": SR, "frame_seconds": FRAME_S, "database": songs,
       "database_hashes": sum(len(v) for v in db.values()),
       "database_samples": sum(s["samples"] for s in songs.values())}


def query(x, label):
    pk, freqs = peaks(x)
    hs = hashes(pk)
    votes = defaultdict(Counter)
    pairs = defaultdict(list)
    for h, tq in hs:
        for name, tdb in db.get(h, []):
            votes[name][tdb - tq] += 1
            pairs[name].append((round(tq * FRAME_S, 3), round(tdb * FRAME_S, 3)))
    result = {}
    for name in TUNES:
        c = votes.get(name, Counter())
        best = c.most_common(1)
        result[name] = {"best_offset_count": best[0][1] if best else 0,
                        "best_offset_s": round(best[0][0] * FRAME_S, 2) if best else None,
                        "all_hits": sum(c.values()),
                        "hit_pairs_clip_vs_song_s": sorted(set(pairs.get(name, []))),
                        "offset_histogram": sorted(((round(k * FRAME_S, 2), v) for k, v in c.items()))}
    ranked = sorted(result, key=lambda n: -result[n]["best_offset_count"])
    top, second = result[ranked[0]]["best_offset_count"], result[ranked[1]]["best_offset_count"]
    # decision rule: enough hits that line up at one offset, and well clear of the runner-up
    verdict = ranked[0] if top >= MIN_HITS and top >= 3 * max(second, 1) else "no match"
    return {"label": label, "peaks": len(pk), "hashes": len(hs), "per_song": result, "verdict": verdict,
            "top_hits": top, "runner_up_hits": second,
            "peak_points": [{"t": round(t * FRAME_S, 3), "hz": round(float(freqs[f]), 1)} for t, f in pk]}


def add_noise(x, snr_db):
    noise = rng.normal(0, 1, len(x))
    p_sig, p_noise = np.mean(x ** 2), np.mean(noise ** 2)
    noise *= np.sqrt(p_sig / (p_noise * 10 ** (snr_db / 10)))
    return x + noise


START, LEN = round(5.3 / FRAME_S) * FRAME_S, 4.0  # 5.28 s, on a frame boundary
ode = synth(TUNES["Ode to Joy"], "Ode to Joy")
clip = ode[int(round(START * SR)): int(round((START + LEN) * SR))]
out["query_clip"] = {"song": "Ode to Joy", "start_s": round(START, 2), "length_s": LEN}
out["clean"] = query(clip, "clean clip")
for snr in (0, -6):
    out[f"noisy_snr_{snr}db"] = query(add_noise(clip, snr), f"white noise, SNR {snr} dB")
mary = synth(UNKNOWN[1], UNKNOWN[0])
out["unknown"] = query(add_noise(mary[int(round(START*SR)): int(round((START+LEN)*SR))], 0), f"{UNKNOWN[0]} (not in database), SNR 0 dB")
out["unknown"]["song"] = UNKNOWN[0]

# a "cover": same tune, played 3 semitones higher and a little faster -> different stars
STYLE["Ode to Joy (cover)"] = (5, 0.33, (1, .4, .4))
cover = synth(TUNES["Ode to Joy"], "Ode to Joy (cover)")
out["cover"] = query(cover[int(round(START*SR)): int(round((START+LEN)*SR))], "Ode to Joy cover: 3 semitones higher, faster, clean")

# spectrogram picture of the clean clip, with its peaks, for the video
from PIL import Image
f_, t_, Z = stft(clip, fs=SR, nperseg=NPER, noverlap=NPER - HOP)
S = 20 * np.log10(np.abs(Z) + 1e-9)
S = S[: int(len(f_) * 1500 / (SR / 2))]           # show 0-1500 Hz, where these tunes live
lo, hi = np.percentile(S, 60), S.max()
v = np.clip((S - lo) / (hi - lo), 0, 1)[::-1]       # low pitch at the bottom
bg, ink = np.array([250, 249, 245]), np.array([61, 57, 41])
img = (bg[None, None] * (1 - v[..., None]) + ink[None, None] * v[..., None]).astype(np.uint8)
Image.fromarray(img).resize((1600, 800), Image.NEAREST).save("clip_spectrogram.png")
cpk, cf = peaks(clip)
out["clip_spectrogram"] = {"file": "clip_spectrogram.png", "max_hz": 1500, "seconds": LEN,
                           "peaks": [{"t": round(t * FRAME_S, 3), "hz": round(float(cf[f]), 1)} for t, f in cpk]}

# spectrogram peaks of the full clean Ode to Joy, for drawing the constellation
pk, freqs = peaks(ode)
out["ode_constellation"] = [{"t": round(t * FRAME_S, 3), "hz": round(float(freqs[f]), 1)} for t, f in pk]
out["ode_seconds"] = round(len(ode) / SR, 1)
out["clip_samples"] = len(clip)
out["clip_hashes"] = out["clean"]["hashes"]

open("fingerprint_output.json", "w").write(json.dumps(out, indent=1, ensure_ascii=False))
for k in ("clean", "noisy_snr_0db", "noisy_snr_-6db", "unknown", "cover"):
    q = out[k]
    print(q["label"], "| hashes", q["hashes"], "| verdict:", q["verdict"], q["top_hits"], "vs", q["runner_up_hits"])
    for s, r in q["per_song"].items():
        print(f"   {s:16s} best-offset hits {r['best_offset_count']:4d} at {r['best_offset_s']} s   (all hits {r['all_hits']})")
print({k: v for k, v in out.items() if k in ("database", "database_hashes")})

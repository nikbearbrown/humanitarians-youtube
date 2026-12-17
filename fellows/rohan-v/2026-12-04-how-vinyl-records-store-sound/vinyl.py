"""How Vinyl Records Store Sound: cut a synthetic pop track into a simulated groove and play it back.

Every number the video shows or says comes from evidence/run.log / results.json:
  1. the RIAA curves from their three time constants (3180, 318, 75 us): cutting and playback response vs 1 kHz,
     computed exactly and checked on the digital filters used below
  2. why cut the bass: the groove's sideways swing for the track cut flat vs cut with the RIAA curve
     (same level at 1 kHz); the swing is what sets how far apart the grooves must be
  3. why boost the treble: surface noise added on the groove; after playback EQ, how much quieter the hiss is
     than with no EQ at all
  4. stereo: lateral motion = (L+R), vertical = (L-R); the track's vertical vs lateral swing, and what happens to
     the vertical swing if the bass is panned to one side instead of the middle
  5. the spiral: one 20-minute side at 33 1/3 rpm between a 146 mm and a 60.3 mm radius: turns, groove spacing,
     groove length, speed past the needle outside vs inside, and the length of one wiggle of 1 kHz / 10 kHz there
  6. listening: the track as cut and played back (evidence/riaa.wav), and the same groove noise without the
     RIAA round trip (evidence/flat.wav)
A simulation: no lathe, no real record. The track is synthesised here (Western pop: drums, bass, chords, melody).

    python vinyl.py
"""
import json
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
LOG = []
FS = 96000
T1, T2, T3 = 3180e-6, 318e-6, 75e-6
T_HI = 3.18e-6          # an extra pole far above hearing so the cutting filter is realisable (affects < 0.1 dB at 20 kHz? measured below)


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


# ---------------------------------------------------------------- RIAA
def play_resp(f):
    s = 2j * np.pi * f
    return (1 + s * T2) / ((1 + s * T1) * (1 + s * T3))


def db_rel(H, f):
    return 20 * np.log10(np.abs(H(f)) / np.abs(H(np.array([1000.0])))[0])


def filters():
    # playback: (1 + s T2) / ((1 + s T1)(1 + s T3)); cutting: the inverse with the extra high pole
    bp, ap = signal.bilinear([T2, 1], np.polymul([T1, 1], [T3, 1]), FS)
    bc, ac = signal.bilinear(np.polymul([T1, 1], [T3, 1]), np.polymul([T2, 1], [T_HI, 1]), FS)
    # normalise both to 0 dB at 1 kHz
    for b, a in ((bp, ap), (bc, ac)):
        w, h = signal.freqz(b, a, worN=[1000.0], fs=FS)
        b /= np.abs(h[0])
    return (bp, ap), (bc, ac)


# ---------------------------------------------------------------- a synthetic pop track (stereo, 96 kHz)
def track(seconds=9.6, bass_side=None):
    n = int(seconds * FS)
    t = np.arange(n) / FS
    L, R = np.zeros(n), np.zeros(n)
    rng = np.random.default_rng(1204)
    bpm, spb = 100, 60 / 100
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    prog = [(36, [60, 64, 67]), (33, [57, 60, 64]), (29, [57, 60, 65]), (31, [59, 62, 67])]   # C Am F G
    for bar in range(int(seconds / (4 * spb))):
        root, chord = prog[bar % 4]
        t0 = bar * 4 * spb
        for beat in range(4):        # bass on every beat
            a = int((t0 + beat * spb) * FS)
            m = int(0.55 * FS)
            tt = np.arange(m) / FS
            x = (np.sin(2 * np.pi * hz(root) * tt) + 0.35 * np.sin(2 * np.pi * 2 * hz(root) * tt)) * np.exp(-tt * 3.5) * 0.5
            if bass_side == "left":
                L[a:a + m] += x[:n - a] * 1.4
            else:
                L[a:a + m] += x[:n - a]
                R[a:a + m] += x[:n - a]
        for k, mnote in enumerate(chord):    # chords, spread a little left/right
            m = int(4 * spb * FS)
            a = int(t0 * FS)
            tt = np.arange(m) / FS
            x = sum(np.sin(2 * np.pi * hz(mnote) * j * tt) / j ** 1.6 for j in range(1, 7)) * 0.07 * (1 - np.exp(-tt * 8)) * np.exp(-tt * 0.5)
            pan = (k - 1) * 0.35
            L[a:a + m] += x[:n - a] * (1 - pan) * 0.8
            R[a:a + m] += x[:n - a] * (1 + pan) * 0.8
        for e in range(8):           # hats, a little to the right
            a = int((t0 + e * spb / 2) * FS)
            m = int(0.06 * FS)
            w = rng.standard_normal(m)
            w = signal.lfilter(*signal.butter(2, 7000, "high", fs=FS), w) * np.exp(-np.arange(m) / FS * 70) * 0.12
            L[a:a + m] += w[:n - a] * 0.7
            R[a:a + m] += w[:n - a] * 1.0
        for beat in (0, 2):          # kick
            a = int((t0 + beat * spb) * FS)
            m = int(0.3 * FS)
            tt = np.arange(m) / FS
            x = np.sin(2 * np.pi * np.cumsum(48 + 80 * np.exp(-tt * 35)) / FS) * np.exp(-tt * 10) * 0.6
            L[a:a + m] += x[:n - a]
            R[a:a + m] += x[:n - a]
        for beat in (1, 3):          # snare
            a = int((t0 + beat * spb) * FS)
            m = int(0.2 * FS)
            tt = np.arange(m) / FS
            x = (rng.standard_normal(m) * 0.5 + np.sin(2 * np.pi * 200 * tt)) * np.exp(-tt * 20) * 0.25
            L[a:a + m] += x[:n - a]
            R[a:a + m] += x[:n - a]
        mel = [72, 74, 76, 79, 76, 74, 72, 67]
        for e, mnote in enumerate(mel):   # melody, eighth notes, centre
            a = int((t0 + e * spb / 2) * FS)
            m = int(spb / 2 * FS)
            tt = np.arange(m) / FS
            x = sum(np.sin(2 * np.pi * hz(mnote + (bar % 2) * 2) * j * tt) / j ** 2 for j in range(1, 5)) * 0.12 * np.exp(-tt * 5)
            L[a:a + m] += x[:n - a]
            R[a:a + m] += x[:n - a]
    peak = max(np.abs(L).max(), np.abs(R).max())
    return L / peak * 0.8, R / peak * 0.8


def rms(x):
    return float(np.sqrt(np.mean(x ** 2)))


def to48(x):
    return signal.resample_poly(x, 1, 2)


def main():
    R = {}
    log("Vinyl run, 2026-12-04 · a simulation: synthetic pop track, simulated groove, RIAA EQ from its three time constants")
    (bp, ap), (bc, ac) = filters()

    # 1. curves
    fs_pts = np.array([20.0, 50, 100, 500, 1000, 2122, 10000, 20000])
    cut_db = -db_rel(play_resp, fs_pts)
    play_db = db_rel(play_resp, fs_pts)
    w, hc = signal.freqz(bc, ac, worN=fs_pts, fs=FS)
    w, hp = signal.freqz(bp, ap, worN=fs_pts, fs=FS)
    R["riaa"] = {"f": fs_pts.tolist(), "cut_db": np.round(cut_db, 2).tolist(), "play_db": np.round(play_db, 2).tolist(),
                 "cut_filter_db": np.round(20 * np.log10(np.abs(hc)), 2).tolist(),
                 "play_filter_db": np.round(20 * np.log10(np.abs(hp)), 2).tolist(),
                 "turnovers_hz": [round(1 / (2 * np.pi * x), 2) for x in (T1, T2, T3)],
                 "round_trip_max_err_db": round(float(np.max(np.abs(20 * np.log10(np.abs(hc * hp))))), 3)}
    log("RIAA turnover frequencies from 3180 / 318 / 75 us:", R["riaa"]["turnovers_hz"], "Hz")
    log("cutting curve vs 1 kHz (exact):", dict(zip([int(f) for f in fs_pts], R["riaa"]["cut_db"])))
    log("playback curve vs 1 kHz (exact):", dict(zip([int(f) for f in fs_pts], R["riaa"]["play_db"])))
    log("digital filters used below (96 kHz): cut", R["riaa"]["cut_filter_db"], "· play", R["riaa"]["play_filter_db"],
        f"· round trip within {R['riaa']['round_trip_max_err_db']} dB")
    curve_f = np.geomspace(20, 20000, 120)
    R["curve"] = {"f": np.round(curve_f, 1).tolist(), "cut": np.round(-db_rel(play_resp, curve_f), 2).tolist(),
                  "play": np.round(db_rel(play_resp, curve_f), 2).tolist()}

    # 2. groove swing (lateral) with and without the bass cut; the cutter records velocity -> swing = integral
    Lt, Rt = track()
    mid = (Lt + Rt) / 2
    side = (Lt - Rt) / 2

    def swing(vel):
        d = np.cumsum(vel) / FS
        d = signal.lfilter(*signal.butter(1, 5, "high", fs=FS), d)       # no DC drift
        return d

    v_flat = mid
    v_riaa = signal.lfilter(bc, ac, mid)
    d_flat, d_riaa = swing(v_flat), swing(v_riaa)
    ratio = np.percentile(np.abs(d_flat), 99.9) / np.percentile(np.abs(d_riaa), 99.9)
    R["swing"] = {"flat_vs_riaa": round(float(ratio), 2)}
    log(f"groove swing (sideways, 99.9th percentile) for the track cut flat vs cut with the RIAA curve, same level at 1 kHz: "
        f"{ratio:.1f} times wider without the bass cut")
    # side time scales with groove spacing; with a fixed land between grooves the spacing ~ 2 x swing (+ land)
    R["swing"]["note"] = "groove spacing grows with the swing; same side length -> fewer minutes"

    # 3. surface noise: white noise in groove velocity, the same for both paths
    rng = np.random.default_rng(42)
    noise = rng.standard_normal(len(mid)) * rms(v_riaa) * 0.03
    noise_out_riaa = signal.lfilter(bp, ap, noise)
    noise_out_flat = noise
    sig_out_riaa = signal.lfilter(bp, ap, v_riaa)
    sig_out_flat = v_flat
    band = signal.butter(4, [2000, 20000], "band", fs=FS, output="sos")
    hi_r, hi_f = rms(signal.sosfilt(band, noise_out_riaa)), rms(signal.sosfilt(band, noise_out_flat))
    snr_r = 20 * np.log10(rms(sig_out_riaa) / rms(noise_out_riaa))
    snr_f = 20 * np.log10(rms(sig_out_flat) / rms(noise_out_flat))
    # the flat path's hiss scaled to the same signal level
    R["hiss"] = {"hiss_2k_20k_db_quieter": round(20 * np.log10(hi_f / hi_r), 1), "snr_riaa_db": round(snr_r, 1),
                 "snr_flat_db": round(snr_f, 1), "snr_gain_db": round(snr_r - snr_f, 1)}
    log(f"surface noise on the groove, then played back: with the RIAA round trip the hiss above 2 kHz is "
        f"{R['hiss']['hiss_2k_20k_db_quieter']} dB quieter; signal-to-noise {snr_r:.1f} dB vs {snr_f:.1f} dB with no EQ "
        f"({snr_r - snr_f:+.1f} dB)")

    # 4. stereo: lateral = L+R, vertical = L-R
    vert_lat = rms(side) / rms(mid)
    Lb, Rb = track(bass_side="left")
    mid_b, side_b = (Lb + Rb) / 2, (Lb - Rb) / 2
    dv_c = np.percentile(np.abs(swing(signal.lfilter(bc, ac, side))), 99.9)
    dv_b = np.percentile(np.abs(swing(signal.lfilter(bc, ac, side_b))), 99.9)
    dl_c = np.percentile(np.abs(d_riaa), 99.9)
    R["stereo"] = {"vertical_over_lateral_rms": round(float(vert_lat), 3), "vertical_swing_bass_left_x": round(float(dv_b / dv_c), 1),
                   "vertical_vs_lateral_swing_centre": round(float(dv_c / dl_c), 3),
                   "vertical_vs_lateral_swing_bass_left": round(float(dv_b / np.percentile(np.abs(swing(signal.lfilter(bc, ac, mid_b))), 99.9)), 2)}
    log(f"stereo: the track's up-down motion (L-R) is {vert_lat * 100:.0f}% of its sideways motion (L+R) by level; "
        f"move the bass to the left speaker and the up-down swing grows {dv_b / dv_c:.0f} times "
        f"(to {R['stereo']['vertical_vs_lateral_swing_bass_left'] * 100:.0f}% of the sideways swing)")

    # 5. the spiral
    rpm, r_out, r_in, minutes = 100 / 3, 0.146, 0.0603, 20
    turns = rpm * minutes
    pitch_um = (r_out - r_in) / turns * 1e6
    length = sum(2 * np.pi * (r_out - (r_out - r_in) * k / turns) for k in range(int(turns)))
    v_out, v_in = 2 * np.pi * r_out * rpm / 60, 2 * np.pi * r_in * rpm / 60
    R["spiral"] = {"turns": round(turns), "pitch_um": round(pitch_um), "length_m": round(length), "v_out": round(v_out, 3),
                   "v_in": round(v_in, 3), "ratio": round(v_out / v_in, 2),
                   "wl_1k_out_mm": round(v_out / 1000 * 1000, 3), "wl_1k_in_mm": round(v_in / 1000 * 1000, 3),
                   "wl_10k_out_um": round(v_out / 10000 * 1e6, 1), "wl_10k_in_um": round(v_in / 10000 * 1e6, 1)}
    log(f"spiral: a 20-minute side at 33 1/3 rpm from r = 146 mm to 60.3 mm: {turns:.0f} turns, "
        f"{pitch_um:.0f} um between grooves on average, groove length {length:.0f} m")
    log(f"   speed past the needle: {v_out:.2f} m/s outside, {v_in:.2f} m/s inside ({v_out / v_in:.1f}x slower near the label); "
        f"one wiggle of 1 kHz: {v_out:.2f} mm outside, {v_in:.2f} mm inside; of 10 kHz: {v_out / 10000 * 1e6:.0f} um vs {v_in / 10000 * 1e6:.0f} um")

    # 6. listening clips (48 kHz stereo): RIAA path and the flat path with the same groove noise
    def stereo_path(eq):
        outL, outR = [], []
        for ch in (Lt, Rt):
            if eq:
                v = signal.lfilter(bc, ac, ch)
                v = v + rng.standard_normal(len(v)) * rms(v_riaa) * 0.03
                y = signal.lfilter(bp, ap, v)
            else:
                y = ch + rng.standard_normal(len(ch)) * rms(v_riaa) * 0.03
            outL.append(y) if not outL else outR.append(y)
        return outL[0], outR[0]
    for name, eq in (("riaa", True), ("flat", False)):
        a, b = stereo_path(eq)
        y = np.stack([to48(a), to48(b)], 1)
        y = y / np.abs(y).max() * 0.9
        wavfile.write(EV / f"{name}.wav", 48000, (y * 32767).astype(np.int16))
    log("the groove noise is set far louder than a real record's (3% of the music's level) so the difference can be heard")
    log("listening clips: evidence/riaa.wav (cut with RIAA, groove noise, played back with RIAA) and evidence/flat.wav "
        "(the same groove noise, no EQ)")

    # 3D scene: a short stretch of the groove (lateral + vertical swing), every 4th sample of 40 ms of the track
    i0 = int(2.4 * FS)
    seg = slice(i0, i0 + int(0.04 * FS), 24)
    dl = swing(signal.lfilter(bc, ac, mid))[seg]
    dvv = swing(signal.lfilter(bc, ac, side))[seg]
    dlf = d_flat[seg]
    scene = {"results": R, "groove": {"lat": np.round(dl / np.abs(dl).max(), 4).tolist(),
                                      "vert": np.round(dvv / np.abs(dl).max(), 4).tolist(),
                                      "lat_flat": np.round(dlf / np.abs(dl).max(), 4).tolist()}}
    (EV / "scene.json").write_text(json.dumps(scene), encoding="utf-8")
    (EV / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    (EV / "run.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

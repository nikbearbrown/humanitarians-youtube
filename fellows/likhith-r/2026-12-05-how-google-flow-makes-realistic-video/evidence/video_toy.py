"""video_toy.py — TOY evidence for claude-hai-google-flow (not Veo: a 1-D blob, 16 frames x 32 pixels).

Why clip-level denoising gives smooth motion and frame-level denoising flickers.

Dataset: clips of one Gaussian blob (width SIGMA_BLOB px) moving at a steady speed. Speeds are drawn
from SPEEDS (px/frame, both directions); the start position is drawn so the blob stays inside the frame.
The "frame dataset" is every single frame of every training clip, pooled (time order thrown away).

Denoiser: the EXACT optimal (minimum-MSE) denoiser for a finite dataset under x_s = x0 + s*eps:
    D(x, s) = sum_i w_i x_i,   w = softmax(-|x - x_i|^2 / (2 s^2))
i.e. a softmax-weighted average of training examples given the noisy input. No network, no training.

Sampler: deterministic probability-flow Euler steps on a geometric noise schedule from S_MAX to S_MIN,
then one final D(x, S_MIN) — the same "start from static, remove a little at a time" loop as DDPM/DDIM.
  (a) frame-level: each of the 16 frames is denoised ON ITS OWN against the frame dataset.
  (b) clip-level:  the whole 16x32 clip is denoised at once against the clip dataset.
Metric: blob position per frame = centre of mass of the positive part; jitter = mean |pos[t+1]-pos[t]|.
Also: the error from steady motion (|second difference|), and the largest training speed for reference.

Honest note: with an exact denoiser on a finite dataset, clip-level sampling reproduces training clips
(memorisation). That is a property of the toy; Veo's denoiser is a trained network that generalises.
"""
import json
import pathlib
import numpy as np

SEED, T, X = 2025, 16, 32
SIGMA_BLOB = 1.5
SPEEDS = np.array([0.5, 1.0, 1.5])
N_CLIPS, N_SAMPLES = 240, 500
S_MAX, S_MIN, STEPS = 40.0, 0.02, 60
SHOW_AT = [0, 15, 30, 45]  # step indices kept for the noise -> clip progression (plus the final clip)

rng = np.random.default_rng(SEED)
xs = np.arange(X)


def blob(c):
    return np.exp(-0.5 * ((xs - c) / SIGMA_BLOB) ** 2)


def make_clip(x0, v):
    return np.stack([blob(x0 + v * t) for t in range(T)])


clips, meta = [], []
for _ in range(N_CLIPS):
    v = rng.choice(SPEEDS) * rng.choice([-1, 1])
    lo, hi = 3.0, X - 4.0
    a, b = (lo, hi - v * (T - 1)) if v > 0 else (lo - v * (T - 1), hi)
    x0 = rng.uniform(a, b)
    clips.append(make_clip(x0, v)); meta.append((x0, v))
clips = np.stack(clips)                     # (N, T, X)
clip_data = clips.reshape(N_CLIPS, T * X)   # (N, 512)
frame_data = clips.reshape(N_CLIPS * T, X)  # (N*T, 32)


def denoise(x, s, data):
    """Exact optimal denoiser. x: (B, D) noisy, data: (M, D). Returns (B, D)."""
    d2 = (x * x).sum(1)[:, None] - 2 * x @ data.T + (data * data).sum(1)[None, :]
    logits = -d2 / (2 * s * s)
    logits -= logits.max(1, keepdims=True)
    w = np.exp(logits); w /= w.sum(1, keepdims=True)
    return w @ data


sig = np.geomspace(S_MAX, S_MIN, STEPS + 1)


def sample(x, data, keep=False):
    hist = []
    for k in range(STEPS):
        if keep and k in SHOW_AT:
            hist.append(x.copy())
        d = denoise(x, sig[k], data)
        x = x + (sig[k + 1] - sig[k]) / sig[k] * (x - d)
    x = denoise(x, S_MIN, data)
    if keep:
        hist.append(x.copy())
    return x, hist


def positions(clip):  # clip (T, X) -> centre of mass per frame
    p = np.clip(clip, 0, None)
    return (p * xs).sum(1) / np.maximum(p.sum(1), 1e-9)


# draw the starting static for every sample: the same noise feeds both methods
noise = rng.standard_normal((N_SAMPLES, T, X)) * S_MAX

clip_out, clip_hist = sample(noise.reshape(N_SAMPLES, T * X), clip_data, keep=True)
clip_out = clip_out.reshape(N_SAMPLES, T, X)
frame_out, frame_hist = sample(noise.reshape(N_SAMPLES * T, X), frame_data, keep=True)
frame_out = frame_out.reshape(N_SAMPLES, T, X)


def stats(out):
    pos = np.stack([positions(c) for c in out])     # (S, T)
    jump = np.abs(np.diff(pos, axis=1))              # (S, T-1)
    accel = np.abs(np.diff(pos, n=2, axis=1))        # deviation from steady speed
    return pos, dict(mean_jump=float(jump.mean()), median_jump=float(np.median(jump)),
                     max_jump=float(jump.max()), mean_accel=float(accel.mean()),
                     share_jumps_over_max_speed=float((jump > SPEEDS.max() + 1e-6).mean()))


pos_c, st_c = stats(clip_out)
pos_f, st_f = stats(frame_out)

# memorisation check: distance of each clip-level sample to its nearest training clip
nn = np.sqrt(((clip_out.reshape(N_SAMPLES, -1)[:, None, :] - clip_data[None]) ** 2).sum(-1)).min(1)

# toy "latent": how few numbers describe these 512-number clips (PCA via SVD)
cen = clip_data - clip_data.mean(0)
sv = np.linalg.svd(cen, compute_uv=False)
var = sv ** 2 / (sv ** 2).sum()
k99 = int(np.searchsorted(np.cumsum(var), 0.99) + 1)

# raw-size arithmetic for the latent beat (8 s of 1080p at 24 fps, 8-bit RGB, uncompressed)
raw_1080p_8s = 1920 * 1080 * 3 * 24 * 8

ex = 0  # sample shown on screen (first sample, not cherry-picked)

res = {
    "label": "TOY — not Veo. 1-D blob clips, 16 frames x 32 pixels, exact optimal denoiser.",
    "seed": SEED, "numpy": np.__version__, "T": T, "X": X, "sigma_blob": SIGMA_BLOB,
    "speeds_px_per_frame": SPEEDS.tolist(), "n_train_clips": N_CLIPS, "n_train_frames": N_CLIPS * T,
    "n_samples": N_SAMPLES, "sigma_max": S_MAX, "sigma_min": S_MIN, "steps": STEPS,
    "clip_level": st_c, "frame_level": st_f,
    "jitter_ratio_frame_over_clip": st_f["mean_jump"] / st_c["mean_jump"],
    "clip_level_nearest_train_dist": {"max": float(nn.max()), "median": float(np.median(nn))},
    "pca_components_for_99pct": k99, "clip_numbers": T * X,
    "raw_1080p_8s_24fps_bytes": raw_1080p_8s,
    "example": {
        "index": ex,
        "clip_level": np.round(clip_out[ex], 3).tolist(), "frame_level": np.round(frame_out[ex], 3).tolist(),
        "clip_pos": np.round(pos_c[ex], 2).tolist(), "frame_pos": np.round(pos_f[ex], 2).tolist(),
        "progression_steps": SHOW_AT + [STEPS],
        "progression_sigma": [float(sig[k]) for k in SHOW_AT] + [0.0],
        "progression": [np.round(h.reshape(N_SAMPLES, T, X)[ex], 3).tolist() for h in clip_hist],
    },
}
out = pathlib.Path(__file__).with_suffix(".json")
out.write_text(json.dumps(res) + "\n")
print(res["label"])
print(f"train: {N_CLIPS} clips ({N_CLIPS*T} frames), speeds ±{SPEEDS.tolist()} px/frame; samples: {N_SAMPLES}; steps: {STEPS}")
for name, s in (("clip-level", st_c), ("frame-level", st_f)):
    print(f"{name:12s} mean jump {s['mean_jump']:.3f} px/frame | median {s['median_jump']:.3f} | max {s['max_jump']:.2f} | "
          f"mean |2nd diff| {s['mean_accel']:.3f} | jumps > {SPEEDS.max()} px: {s['share_jumps_over_max_speed']*100:.1f}%")
print(f"ratio frame/clip mean jump: {res['jitter_ratio_frame_over_clip']:.1f}x")
print(f"clip-level nearest-train distance: median {np.median(nn):.4f}, max {nn.max():.4f} (memorises: toy property)")
print(f"PCA components for 99% variance: {k99} of {T*X}")
print(f"raw 1080p, 8 s, 24 fps, 8-bit RGB: {raw_1080p_8s:,} bytes = {raw_1080p_8s/1e9:.2f} GB")
print("example clip pos:", np.round(pos_c[ex], 1).tolist())
print("example frame pos:", np.round(pos_f[ex], 1).tolist())

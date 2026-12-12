"""Evidence for "How Green Screens Work": a synthetic studio shot where the right answer is known, and keyers measured against it.

The scene is made up (no footage, no people): a figure with a white shirt, fine "hair" strands and a semi-transparent veil,
filmed in front of a coloured screen. Because the program builds the shot, it knows the true alpha (how much of each
pixel is foreground) and can score each keyer exactly.

  python greenscreen.py        -> evidence/run.log, evidence/measurements.json, evidence/*.png (stills for the scenes)

Stages (all deterministic, seed 7):
  1  true scene: foreground colours + true alpha
  2  the shot: alpha * foreground + (1 - alpha) * screen, plus spill (screen light bouncing onto the subject's edges),
     then a simulated camera sensor: colour-filter mosaic (2 green photosites per 2x2, 1 red, 1 blue), per-photosite noise,
     bilinear demosaic
  3  keyers: hard colour-distance threshold (best threshold chosen by sweep, to be fair) vs colour difference
     alpha = 1 - (G - max(R,B)) / (screen's G - max(R,B))
  4  spill: green excess on the subject's edge pixels before/after suppression G' = min(G, max(R,B))
  5  why green: the same shot on a blue screen (keyer uses B - max(R,G)); noise in the key; a green scarf on both screens
  6  even vs uneven screen lighting
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
W, H = 960, 540
RNG = np.random.default_rng(7)
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s)


def save(img, name):
    Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).save(EV / name)


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def smooth_disc(cx, cy, rx, ry, soft=1.2):
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    return np.clip((1 - d) * min(rx, ry) / soft + 0.5, 0, 1)


def scene(scarf=False):
    """True foreground colour (H, W, 3) and true alpha (H, W)."""
    a = np.zeros((H, W), np.float32)
    fg = np.zeros((H, W, 3), np.float32)

    def put(mask, col):
        nonlocal a, fg
        m = mask[..., None]
        fg[:] = fg * (1 - m) + np.array(col, np.float32) * m
        a[:] = np.maximum(a, mask)

    put(smooth_disc(480, 600, 230, 260), (0.80, 0.80, 0.78))        # light grey shirt (shoulders, off the bottom)
    put(smooth_disc(480, 250, 88, 108), (0.78, 0.58, 0.47))         # head
    put(smooth_disc(480, 205, 98, 80) * (yy < 230), (0.20, 0.13, 0.09))   # hair cap
    if scarf:
        put(smooth_disc(480, 372, 120, 34), (0.16, 0.62, 0.30))     # a green scarf
    # fine hair strands: thin, partly transparent curves around the head
    for k in range(70):
        ang = RNG.uniform(np.pi * 1.05, np.pi * 1.95)
        r0, r1 = 95, RNG.uniform(120, 175)
        t = np.linspace(0, 1, 400)
        bend = RNG.uniform(-0.25, 0.25)
        px = 480 + np.cos(ang + bend * t) * (r0 + (r1 - r0) * t)
        py = 215 + np.sin(ang + bend * t) * (r0 + (r1 - r0) * t) * 0.9
        strand = np.zeros((H, W), np.float32)
        ok = (px >= 0) & (px < W) & (py >= 0) & (py < H)          # drop points outside the frame
        strand[py[ok].astype(int), px[ok].astype(int)] = RNG.uniform(0.35, 0.8)
        put(strand, (0.22, 0.15, 0.10))
    # a semi-transparent veil (true alpha 0.4) to the right
    veil = (smooth_disc(700, 300, 70, 140) > 0.5).astype(np.float32) * 0.4
    put(veil, (0.95, 0.80, 0.85))
    return fg, a


GREEN = np.array([0.12, 0.68, 0.26], np.float32)
BLUE = np.array([0.10, 0.24, 0.72], np.float32)


def screen_plate(col, uneven=False):
    s = np.broadcast_to(col, (H, W, 3)).copy()
    if uneven:   # one corner 35% darker, plus a soft fold shadow down the screen
        fall = 1 - 0.35 * np.clip((xx / W) * 0.6 + (yy / H) * 0.4, 0, 1)
        fold = 1 - 0.18 * np.exp(-((xx - 210) / 18) ** 2)
        s *= (fall * fold)[..., None]
    return s


def edge_band(a, width=8):
    """Foreground pixels within `width` px of the background (where bounce light lands)."""
    fgm = a > 0.5
    near = np.zeros_like(fgm)
    bg = ~fgm
    for dy in range(-width, width + 1, 2):
        for dx in range(-width, width + 1, 2):
            near |= np.roll(np.roll(bg, dy, 0), dx, 1)
    return fgm & near


def mosaic(img, sigma):
    """Mosaic RGGB, add per-photosite noise, bilinear demosaic."""
    m = np.zeros((H, W), np.float32)
    R = (yy % 2 == 0) & (xx % 2 == 0)
    B = (yy % 2 == 1) & (xx % 2 == 1)
    G = ~(R | B)
    m[R], m[G], m[B] = img[..., 0][R], img[..., 1][G], img[..., 2][B]
    m += RNG.normal(0, sigma, m.shape).astype(np.float32)
    out = np.zeros_like(img)
    k = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]], np.float32)
    for c, mask in enumerate((R, G, B)):
        v = np.where(mask, m, 0)
        w = mask.astype(np.float32)
        num = sum(np.roll(np.roll(v, dy, 0), dx, 1) * k[dy + 1, dx + 1] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        den = sum(np.roll(np.roll(w, dy, 0), dx, 1) * k[dy + 1, dx + 1] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        out[..., c] = num / den
    return out


def shoot(fg, a, screen, spill=0.22, sigma=0.03):
    fg_lit = fg.copy()
    band = edge_band(a)
    fg_lit[band] = np.clip(fg_lit[band] + spill * screen[band], 0, 1)    # bounce light from the screen
    shot = a[..., None] * fg_lit + (1 - a[..., None]) * screen
    return np.clip(mosaic(shot, sigma), 0, 1), band


def key_distance(shot, key, t):
    return (np.linalg.norm(shot - key, axis=2) > t).astype(np.float32)


CLIP = {}


def key_difference(shot, key, ch, clip=None):
    """Colour difference. ch = index of the screen's channel (1 green, 2 blue). clip = (black, white) levels: raw alpha
    below black becomes 0, above white becomes 1, as real keyers do; chosen per screen by sweep against the truth."""
    others = [c for c in (0, 1, 2) if c != ch]
    d = shot[..., ch] - np.maximum(shot[..., others[0]], shot[..., others[1]])
    dk = key[ch] - max(key[others[0]], key[others[1]])
    raw = np.clip(1 - d / dk, 0, 1)
    lo, hi = clip if clip else (0.0, 1.0)
    return np.clip((raw - lo) / (hi - lo), 0, 1)


def tune(shot, key, ch, a):
    best = None
    for lo in np.arange(0.0, 0.42, 0.02):
        for hi in np.arange(0.70, 1.001, 0.02):
            e = score(key_difference(shot, key, ch, (lo, hi)), a)["mean_abs_alpha_error"]
            if best is None or e < best[0]:
                best = (e, (round(float(lo), 2), round(float(hi), 2)))
    return best[1]


def despill(img, ch):
    others = [c for c in (0, 1, 2) if c != ch]
    out = img.copy()
    out[..., ch] = np.minimum(img[..., ch], np.maximum(img[..., others[0]], img[..., others[1]]))
    return out


def score(alpha, a):
    err = np.abs(alpha - a)
    strands = (a > 0.2) & (a < 0.85)
    return {"mean_abs_alpha_error": round(float(err.mean()), 4),
            "pct_pixels_off_by_10pct": round(float((err > 0.1).mean() * 100), 2),
            "soft_pixels_mean_error": round(float(err[strands].mean()), 3)}


M = {}
newbg = np.dstack([0.15 + 0.5 * (yy / H), 0.25 + 0.3 * (yy / H), 0.55 + 0.1 * (xx / W)]).astype(np.float32)

# 1-2  the shot
fg, a = scene()
scr = screen_plate(GREEN)
shot, band = shoot(fg, a, scr)
truth_comp = a[..., None] * fg + (1 - a[..., None]) * newbg
save(shot, "shot-green.png"); save(np.dstack([a] * 3), "alpha-true.png"); save(truth_comp, "composite-true.png")
M["image"] = {"w": W, "h": H, "fg_pixels_pct": round(float((a > 0.5).mean() * 100), 1),
              "soft_pixels": int(((a > 0.2) & (a < 0.85)).sum()), "veil_true_alpha": 0.4}
log(f"scene {W}x{H}: foreground {M['image']['fg_pixels_pct']}% of pixels; {M['image']['soft_pixels']} soft (partly see-through) pixels")

# 3  keyers
best = None
for t in np.arange(0.05, 0.80, 0.01):
    s = score(key_distance(shot, GREEN, t), a)
    if best is None or s["mean_abs_alpha_error"] < best[1]["mean_abs_alpha_error"]:
        best = (round(float(t), 2), s)
hard = key_distance(shot, GREEN, best[0])
raw_diff = key_difference(shot, GREEN, 1)
CLIP["green"] = tune(shot, GREEN, 1, a)
diff = key_difference(shot, GREEN, 1, CLIP["green"])
M["hard_key"] = {"best_threshold": best[0], **best[1],
                 "veil_alpha_measured": round(float(hard[(a > 0.39) & (a < 0.41)].mean()), 2),
                 "levels_used": int(len(np.unique(hard)))}
M["difference_key"] = {"clip_black_white": CLIP["green"], "unclipped": score(raw_diff, a), **score(diff, a), "veil_alpha_measured": round(float(diff[(a > 0.39) & (a < 0.41)].mean()), 2)}
save(np.dstack([hard] * 3), "alpha-hard.png"); save(np.dstack([diff] * 3), "alpha-difference.png")
log(f"hard key (best threshold {best[0]}): mean alpha error {best[1]['mean_abs_alpha_error']}, "
    f"{best[1]['pct_pixels_off_by_10pct']}% of pixels off by >10%, soft pixels error {best[1]['soft_pixels_mean_error']}; "
    f"veil reads alpha {M['hard_key']['veil_alpha_measured']} (true 0.4); only {M['hard_key']['levels_used']} levels")
log(f"colour-difference key: mean alpha error {M['difference_key']['mean_abs_alpha_error']}, "
    f"{M['difference_key']['pct_pixels_off_by_10pct']}% off by >10%, soft pixels error {M['difference_key']['soft_pixels_mean_error']}; "
    f"veil reads alpha {M['difference_key']['veil_alpha_measured']}")

# 4  spill
def green_excess(img, m):
    return float(np.mean(np.clip(img[..., 1] - np.maximum(img[..., 0], img[..., 2]), 0, None)[m]))

soft = (a > 0.2) & (a < 0.85)
core = (a > 0.98) & band & (yy > 400)          # the shirt's edges (skin is redder than green, so spill hides there)
fg_rec = shot - (1 - diff[..., None]) * scr                 # pull the screen out of each pixel
fg_rec_ds = despill(np.clip(fg_rec, 0, 1), 1)
comp_raw = np.clip(fg_rec, 0, 1) + (1 - diff[..., None]) * newbg
comp_ds = fg_rec_ds + (1 - diff[..., None]) * newbg
hard_comp = hard[..., None] * shot + (1 - hard[..., None]) * newbg
true_edge = green_excess(fg, core)
M["spill"] = {"edge_pixels": int(core.sum()),
              "green_excess_true_0_255": round(true_edge * 255, 1),
              "green_excess_in_shot_0_255": round(green_excess(shot, core) * 255, 1),
              "green_excess_after_suppression_0_255": round(green_excess(fg_rec_ds, core) * 255, 1),
              "composite_error_hard_0_255": round(float(np.abs(hard_comp - truth_comp).mean() * 255), 1),
              "composite_error_difference_no_despill_0_255": round(float(np.abs(comp_raw - truth_comp).mean() * 255), 1),
              "composite_error_difference_despill_0_255": round(float(np.abs(comp_ds - truth_comp).mean() * 255), 1),
              "soft_composite_error_hard_0_255": round(float(np.abs(hard_comp - truth_comp)[soft].mean() * 255), 1),
              "soft_composite_error_difference_despill_0_255": round(float(np.abs(comp_ds - truth_comp)[soft].mean() * 255), 1)}
save(hard_comp, "composite-hard.png"); save(comp_raw, "composite-spill.png"); save(comp_ds, "composite-despill.png")
log(f"spill on {core.sum()} edge pixels: green excess {M['spill']['green_excess_in_shot_0_255']} levels in the shot "
    f"(true {M['spill']['green_excess_true_0_255']}), {M['spill']['green_excess_after_suppression_0_255']} after suppression")
log(f"composite error (0-255): hard {M['spill']['composite_error_hard_0_255']}, difference "
    f"{M['spill']['composite_error_difference_no_despill_0_255']}, difference + despill {M['spill']['composite_error_difference_despill_0_255']}; on the soft pixels only: hard {M['spill']['soft_composite_error_hard_0_255']}, difference + despill {M['spill']['soft_composite_error_difference_despill_0_255']}")

# 5  why green
flat = a == 0
noise = {}
for name, col, ch in (("green", GREEN, 1), ("blue", BLUE, 2)):
    sh, _ = shoot(fg, a, screen_plate(col))
    CLIP.setdefault(name, tune(sh, col, ch, a))
    al = key_difference(sh, col, ch, CLIP[name])
    noise[name] = {"channel_noise_0_255": round(float(sh[..., ch][flat].std() * 255), 2),
                   "alpha_noise_on_screen": round(float(al[flat].std()), 4),
                   **score(al, a)}
    fgs, as_ = scene(scarf=True)
    shs, _ = shoot(fgs, as_, screen_plate(col))
    scarf = smooth_disc(480, 372, 120, 34) > 0.6
    noise[name]["scarf_keyed_out_pct"] = round(float((key_difference(shs, col, ch, CLIP[name])[scarf] < 0.5).mean() * 100), 1)
    if name == "green":
        save(shs, "shot-scarf-green.png"); save(np.dstack([key_difference(shs, col, ch, CLIP[name])] * 3), "alpha-scarf-green.png")
    else:
        save(sh, "shot-blue.png")
# per-photosite noise is the same for every colour; green has 2 of every 4 photosites
mosaic_green_share = 0.5
M["why_green"] = {"green_photosite_share": mosaic_green_share, "clip": {k: CLIP[k] for k in ("green", "blue")}, **noise}
log(f"why green: same sensor noise per photosite; after demosaic the green channel noise is "
    f"{noise['green']['channel_noise_0_255']} levels vs blue {noise['blue']['channel_noise_0_255']}; "
    f"alpha noise on the screen {noise['green']['alpha_noise_on_screen']} (green) vs {noise['blue']['alpha_noise_on_screen']} (blue)")
log(f"green scarf: {noise['green']['scarf_keyed_out_pct']}% of it keyed out on green, {noise['blue']['scarf_keyed_out_pct']}% on blue")

# 6  lighting
un = screen_plate(GREEN, uneven=True)
shu, _ = shoot(fg, a, un)
alu = key_difference(shu, GREEN, 1, CLIP["green"])
ale = diff
M["lighting"] = {"darkest_corner_pct": 35,
                 "even_bg_leak_pct": round(float((ale[flat] > 0.1).mean() * 100), 2),
                 "uneven_bg_leak_pct": round(float((alu[flat] > 0.1).mean() * 100), 2),
                 "uneven_mean_abs_alpha_error": score(alu, a)["mean_abs_alpha_error"]}
save(shu, "shot-uneven.png"); save(np.dstack([alu] * 3), "alpha-uneven.png")
log(f"lighting: background pixels that fail to vanish (alpha > 0.1): even {M['lighting']['even_bg_leak_pct']}%, "
    f"uneven {M['lighting']['uneven_bg_leak_pct']}% (corner 35% darker + a fold shadow)")

(EV / "measurements.json").write_text(json.dumps(M, indent=1), encoding="utf-8")
(EV / "run.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")

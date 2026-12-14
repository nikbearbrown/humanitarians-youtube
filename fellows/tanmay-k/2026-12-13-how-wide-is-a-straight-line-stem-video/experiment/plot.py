"""Two panels from analysis.json + run_N*.npz: compensated spectrum, and fitted slope vs window position. PIL only."""
import json, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1800, 800
img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
try: F = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22); Fs = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
except Exception: F = Fs = ImageFont.load_default()
runs = []
for f in sorted(glob.glob("run_N*.npz"), key=lambda s: int(s.split("N")[1].split(".")[0].split("_")[0])):
    if "_s" in f: continue
    z = np.load(f, allow_pickle=True); info = json.loads(str(z["info"])); runs.append((info, z["spec"]))
cols = ["#8a8a8a", "#1f77b4", "#d62728", "#2ca02c"]
def panel(x0, y0, w, h, xlim, ylim, xlog, title, xl, yl, yticks, xticks):
    d.rectangle([x0, y0, x0 + w, y0 + h], outline="black")
    fx = (lambda v: (np.log10(v) - np.log10(xlim[0])) / (np.log10(xlim[1]) - np.log10(xlim[0]))) if xlog else (lambda v: (v - xlim[0]) / (xlim[1] - xlim[0]))
    fy = lambda v: (v - ylim[0]) / (ylim[1] - ylim[0])
    P = lambda x, y: (x0 + fx(x) * w, y0 + h - fy(y) * h)
    for t in yticks:
        p = P(xlim[0], t); d.line([x0 - 5, p[1], x0, p[1]], fill="black"); d.text((x0 - 12, p[1]), f"{t:g}", fill="black", font=Fs, anchor="rm")
        d.line([x0, p[1], x0 + w, p[1]], fill="#e6e6e6")
    for t in xticks:
        p = P(t, ylim[0]); d.line([p[0], y0 + h, p[0], y0 + h + 5], fill="black"); d.text((p[0], y0 + h + 8), f"{t:g}", fill="black", font=Fs, anchor="mt")
    d.text((x0 + w / 2, y0 - 34), title, fill="black", font=F, anchor="mm"); d.text((x0 + w / 2, y0 + h + 44), xl, fill="black", font=Fs, anchor="mm"); d.text((x0, y0 - 10), yl, fill="black", font=Fs, anchor="lb")
    return P
P1 = panel(110, 90, 760, 560, (1, 45), (0, 2.8), True, "Compensated spectrum  E(k) k^(5/3) / eps^(2/3)   (flat = a -5/3 range)", "k (wavenumber)", "", [0, 0.5, 1, 1.5, 2, 2.5], [1, 2, 5, 10, 20, 40])
P2 = panel(990, 90, 760, 560, (2.5, 22), (-7.5, -1), True, "Slope fitted over [k1, 2 k1] against where the window starts", "k1 (window start)", "fitted slope", [-7, -6, -5, -4, -3, -2], [3, 4, 5, 7, 10, 15, 20])
for xs in (P2(2.5, -5 / 3), P2(22, -5 / 3)): pass
a, b = P2(2.5, -5 / 3), P2(22, -5 / 3)
for i in range(int(a[0]), int(b[0]), 14): d.line([i, a[1], i + 7, a[1]], fill="black", width=2)
d.text((b[0] - 4, a[1] - 14), "-5/3", fill="black", font=Fs, anchor="rb")
for P_, ytop, ybot in ((P1, 2.8, 0), (P2, -1, -7.5)):
    x_a, y_a = P_(1 if P_ is P1 else 2.5, ytop); x_b, y_b = P_(2.5, ybot)
    d.rectangle([x_a, y_a, x_b, y_b], fill="#f0ece0")
d.text((P1(1.05, 0.12)[0], P1(1.05, 0.12)[1]), "forcing", fill="#8a7f60", font=Fs, anchor="lb")
for i, (info, spec) in enumerate(runs):
    c = cols[i % 4]; kc = int(np.floor(info["kmax"] - 0.5)); k = np.arange(1, kc + 1); E = spec[:, 1:kc + 1].mean(0)
    C = E * k ** (5 / 3) / info["eps_mean"] ** (2 / 3)
    pts = [P1(kk, cc) for kk, cc in zip(k, C)]; d.line(pts, fill=c, width=4)
    for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=c)
    ks, sl = [], []
    for k1 in range(3, kc // 2 + 1):
        sel = (k >= k1) & (k <= 2 * k1)
        if sel.sum() < 3: continue
        ks.append(k1); sl.append(np.polyfit(np.log(k[sel]), np.log(E[sel]), 1)[0])
    pts2 = [P2(a_, b_) for a_, b_ in zip(ks, sl)]
    if len(pts2) > 1: d.line(pts2, fill=c, width=4)
    for p in pts2: d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=c)
    lab = f"{info['N']}^3   Re_lambda = {info['Re_lambda']:.0f}"
    d.rectangle([560, 110 + 32 * i, 580, 126 + 32 * i], fill=c); d.text((590, 118 + 32 * i), lab, fill="black", font=F, anchor="lm")
d.text((W / 2, H - 24), "Our own solver, forced 3D turbulence, kmax*eta = 1.5 on every grid, time-averaged. A flat stretch in the left panel would be a -5/3 range.", fill="#444444", font=Fs, anchor="mm")
img.save("spectra.png"); print("saved spectra.png", len(runs), "runs")

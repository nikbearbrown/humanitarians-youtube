"""Analyse run_N*.npz: compensated spectrum, window sweep of the fitted slope, plateau width.

Definitions (fixed here, before looking at results):
 - complete shells only: k = 1 .. floor(kmax - 0.5)
 - compensated spectrum  C(k) = E(k) k^(5/3) / eps^(2/3)   (flat = a -5/3 range; the flat height estimates the Kolmogorov constant)
 - plateau: the widest k-range [k1, k2], k1 >= 3 (above the forcing band), over which max C / min C <= 1.2
   (a +/-10% band). Width reported as k2/k1 and log10(k2/k1). Computed on the mean spectrum and on each time block.
 - window sweep: least-squares slope of log E against log k over [k1, 2*k1], k1 = 3 ... kcomplete/2.
"""
import sys, json, glob
import numpy as np

res = {}
for f in sorted(glob.glob("run_N*.npz")):
    if "_s" in f: continue
    d = np.load(f, allow_pickle=True)
    info = json.loads(str(d["info"]))
    N = info["N"]; spec = d["spec"]; eps = info["eps_mean"]
    kc = int(np.floor(info["kmax"] - 0.5))
    k = np.arange(1, kc + 1)
    E_blocks = spec[:, 1:kc + 1]
    E = E_blocks.mean(0)
    C = lambda e: e * k ** (5 / 3) / eps ** (2 / 3)

    def plateau(c, tol=1.2, kmin=3):
        best = (1.0, None, None)
        for i in range(len(k)):
            if k[i] < kmin: continue
            for j in range(i + 1, len(k)):
                seg = c[i:j + 1]
                if seg.max() / seg.min() <= tol:
                    r = k[j] / k[i]
                    if r > best[0]: best = (r, k[i], k[j])
                else:
                    break
        return best

    pm = plateau(C(E))
    pb = [plateau(C(e))[0] for e in E_blocks]
    sweep = []
    for k1 in range(3, kc // 2 + 1):
        sel = (k >= k1) & (k <= 2 * k1)
        if sel.sum() < 3: continue
        s_all = [np.polyfit(np.log(k[sel]), np.log(e[sel]), 1)[0] for e in E_blocks]
        sweep.append((k1, float(np.polyfit(np.log(k[sel]), np.log(E[sel]), 1)[0]), float(np.std(s_all))))
    cmax = float(C(E)[k >= 3].max()); kat = int(k[k >= 3][np.argmax(C(E)[k >= 3])])
    res[N] = dict(Re_lambda=info["Re_lambda"], kmax_eta=info["kmax_eta"], kc=kc, plateau_ratio=pm[0], plateau_k=[pm[1], pm[2]],
                  plateau_ratio_blocks=[round(x, 3) for x in pb], C_peak=cmax, C_peak_at_k=kat, sweep=sweep,
                  budget_resid_rel=info["budget_residual"] / max(info["budget_in"], 1e-12), eps=eps)
    print(f"N={N}: Re_lam={info['Re_lambda']:.1f} kmax*eta={info['kmax_eta']:.2f} complete shells to k={kc}")
    print(f"   plateau (+/-10% band): k {pm[1]}..{pm[2]}  ratio {pm[0]:.2f}  blocks {[round(x,2) for x in pb]}")
    print(f"   compensated peak {cmax:.2f} at k={kat}   energy-budget residual {res[N]['budget_resid_rel']:.1e} of input")
    print("   window sweep [k1,2*k1] slope (std over blocks):", ", ".join(f"{a}:{b:.2f}({c:.2f})" for a, b, c in sweep))
json.dump(res, open("analysis.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

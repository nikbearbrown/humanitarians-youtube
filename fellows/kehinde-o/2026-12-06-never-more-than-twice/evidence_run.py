"""Week 13 evidence run for 'Never More Than Twice'.

Uses github.com/Kenny0bi/gradmesh's own test helpers unmodified
(tests/test_ring.py::run_world and tests/test_parity.py::run), which spawn real
OS processes that talk TCP over loopback. Nothing is simulated. Writes
evidence.json next to this file, not into the repo.

    GRADMESH_REPO=~/path/to/gradmesh python3 evidence_run.py
"""
import json, multiprocessing as mp, os, sys
from pathlib import Path

import numpy as np

REPO = Path(os.environ.get("GRADMESH_REPO", "gradmesh")).expanduser()
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(REPO / "tests"))
import test_parity, test_ring  # noqa: E402

OUT = Path(__file__).with_name("evidence.json")

if __name__ == "__main__":
    mp.set_start_method("spawn")
    out = {"numpy": np.__version__}

    # 1. Bytes per worker, ring vs naive, 1,000,000 float32 values (4 MB)
    n = 1_000_000
    for w in (2, 3, 4, 5, 8):
        res, exp = test_ring.run_world(w, n, 26000 + w * 20)
        resn, expn = test_ring.run_world(w, n, 27000 + w * 20, naive=True)
        out[f"bytes_world{w}"] = {
            "ring": res[0][3], "naive": resn[0][3], "bound_2D(N-1)/N": 2 * n * 4 * (w - 1) / w,
            "naive_D(N-1)": n * 4 * (w - 1),
            "ring_all_ranks_match_sum": all(np.allclose(r[2], exp, rtol=1e-5, atol=1e-5) for r in res),
            "naive_all_ranks_match_sum": all(np.allclose(r[2], expn, rtol=1e-5, atol=1e-5) for r in resn)}

    # 2. Float order: world=3, 100,000 values, ring result against the plain reference sum
    res, exp = test_ring.run_world(3, 100_000, 28100)
    o = res[0][2]; d = np.abs(o - exp)
    out["order_world3_n100000"] = {
        "max_abs_diff": float(d.max()), "not_bit_equal": int((o != exp).sum()),
        "beyond_rtol_1e-5": int((d > 1e-5 * np.abs(exp)).sum()),
        "ranks_bitwise_identical": all(np.array_equal(r[2], o) for r in res)}

    # 3. Parity: 60 steps, world=1 against world=4
    sp, sl = test_parity.run(1, 60, None)
    R = test_parity.run(4, 60, 24500); p0 = R[0][0]
    out["parity_60_steps"] = {
        "params": int(sum(a.size for a in sp)),
        "workers_bitwise_identical": all(all(np.array_equal(a, b) for a, b in zip(p0, R[r][0])) for r in (1, 2, 3)),
        "max_abs_diff_vs_single": float(max(np.abs(a - b).max() for a, b in zip(sp, p0))),
        "exactly_equal_vs_single": int(sum((a == b).sum() for a, b in zip(sp, p0))),
        "loss_first": float(sl[0]), "loss_single_last": float(sl[-1]), "loss_world4_last": float(R[0][1][-1])}

    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))

"""Find figures in the bio-art library that are near-identical images under different prompts.

Each figure's transparent PNG is composited on white, reduced to 64x64 greyscale, and
compared to every other figure by mean absolute pixel difference (0-255). Pairs under the
threshold are joined into clusters (single linkage).

The threshold is calibrated against the hand audit of the 49 molecule/drug figures
(audit-molecule-drug-figures.md, templates A-E): for each candidate threshold, pairs the
detector joins are compared with pairs the audit put in the same template.

usage: python dupdetect.py <bio-art repo> <out dir>
"""
import collections, csv, itertools, json, re, sys
from pathlib import Path

import numpy as np
from PIL import Image

SIZE = 64
THRESHOLD = 2.0


def load(repo):
    ix = json.loads((repo / "index.json").read_text())
    figs = {k: e for k, e in ix.items() if "file_png" in e}
    vecs = {}
    for k, e in figs.items():
        im = Image.open(repo / e["file_png"]).convert("RGBA")
        bg = Image.new("RGBA", im.size, "white")
        bg.alpha_composite(im)
        vecs[k] = np.asarray(bg.convert("L").resize((SIZE, SIZE)), dtype=np.float32)
    return figs, vecs


def distances(vecs):
    keys = sorted(vecs)
    m = np.stack([vecs[k].ravel() for k in keys])
    d = np.abs(m[:, None, :] - m[None, :, :]).mean(axis=2)
    return keys, d


def clusters(keys, d, t):
    parent = list(range(len(keys)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in zip(*np.where(np.triu(d < t, 1))):
        parent[root(i)] = root(j)
    groups = collections.defaultdict(list)
    for i, k in enumerate(keys):
        groups[root(i)].append(k)
    return sorted(groups.values(), key=len, reverse=True)


def hand_labels(audit_md, keys):
    """Index key -> template letter (A-E) or a unique id, from the audit's full table.

    The audit names figures by a short id; the index key is either that id or a long
    slug ending in the same Illustrae number (oncogenes-383428 -> ...-383428)."""
    by_num = collections.defaultdict(list)
    for k in keys:
        m = re.search(r"-(\d{5,})$", k)
        if m:
            by_num[m.group(1)].append(k)
    out, unmatched = {}, []
    for line in audit_md.read_text().splitlines():
        c = [x.strip() for x in line.split("|")]
        if len(c) > 5 and c[1].isdigit():
            short = c[2]
            m = re.search(r"Template ([A-E])", c[4])
            label = m.group(1) if m else f"unique:{short}"
            num = re.search(r"-(\d{5,})$", short)
            if short in keys:
                out[short] = label
            elif num and len(by_num[num.group(1)]) == 1:
                out[by_num[num.group(1)][0]] = label
            else:
                unmatched.append(short)
    return out, unmatched


def pair_scores(groups, labels):
    ids = [k for k in labels]
    gid = {k: n for n, g in enumerate(groups) for k in g}
    tp = fp = fn = 0
    for a, b in itertools.combinations(ids, 2):
        det = gid.get(a) == gid.get(b)
        hand = labels[a] == labels[b]
        tp += det and hand
        fp += det and not hand
        fn += hand and not det
    p = tp / (tp + fp) if tp + fp else 1.0
    r = tp / (tp + fn) if tp + fn else 1.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def main(repo, out):
    repo, out = Path(repo), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    figs, vecs = load(repo)
    keys, d = distances(vecs)
    labels, unmatched = hand_labels(repo / "audit-molecule-drug-figures.md", set(keys))

    sub = [keys.index(k) for k in labels]
    subkeys = [keys[i] for i in sub]
    subd = d[np.ix_(sub, sub)]
    calib = []
    for t in [0.5, 1, 1.5, 2, 3, 4, 5, 6, 8]:
        p, r, f = pair_scores(clusters(subkeys, subd, t), labels)
        calib.append((t, p, r, f))
    # F1 is flat from 2 to 5 (the hand audit merges distinct drawings, which caps it);
    # take the strictest threshold on that plateau. Every cluster at 2 was checked by eye.
    t = THRESHOLD

    groups = clusters(keys, d, t)
    gid = {k: n for n, g in enumerate(groups) for k in g}
    with open(out / "clusters.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["figure", "category", "batch", "cluster", "cluster_size", "hand_template"])
        for k in keys:
            w.writerow([k, figs[k].get("category"), figs[k].get("batch"), gid[k], len(groups[gid[k]]), labels.get(k, "")])

    cats = collections.defaultdict(lambda: [0, 0])
    for k in keys:
        cats[figs[k].get("category") or "unknown"][0] += 1
        cats[figs[k].get("category") or "unknown"][1] += len(groups[gid[k]]) > 1
    summary = dict(
        figures=len(keys), threshold=t, hand_labelled=len(labels), unmatched=unmatched, calibration=[dict(t=a, precision=round(p, 3), recall=round(r, 3), f1=round(f, 3)) for a, p, r, f in calib],
        clusters_2plus=[len(g) for g in groups if len(g) > 1],
        in_a_cluster=sum(len(g) for g in groups if len(g) > 1),
        by_category={c: dict(figures=n, in_cluster=m, rate=round(m / n, 3)) for c, (n, m) in sorted(cats.items(), key=lambda x: -x[1][0])},
        largest=[sorted(g)[:6] + (["…"] if len(g) > 6 else []) for g in groups[:5]],
    )
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:3])

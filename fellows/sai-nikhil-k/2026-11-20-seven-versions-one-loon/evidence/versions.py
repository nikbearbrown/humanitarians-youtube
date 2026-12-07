"""versions.py — measure what changed between Gavia releases, 0.1.0 to 0.6.0.

For each release: date, the macOS (Apple Silicon) download size, the models it
ships (path, bytes, git blob id) and whether the loon model is the same file.
Sizes come from the GitHub releases API (`gh api`), never from the README.
0.1.0 has no GitHub release: its DMG is the copy Sai supplied for the 09-18-1
reel (weekly_updates/09-18-1/data/), and its commit is 152e81d (last commit of
2026-09-15, the date CHANGELOG.md gives 0.1.0; package.json says 0.1.0).

usage: python3 versions.py <gavia clone> <0.1.0 dmg>
"""
import json, subprocess, sys
from pathlib import Path

repo, dmg010 = Path(sys.argv[1]), Path(sys.argv[2])
git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True).stdout
MiB = 1024 * 1024

rel = json.loads(subprocess.run(["gh", "api", "repos/nikhil-kunapareddy/gavia/releases", "--paginate"],
                                capture_output=True, text=True, check=True).stdout)
by_tag = {r["tag_name"]: r for r in rel}
rows = [("0.1.0", "152e81d", None)] + [(t[1:], t, by_tag[t]) for t in
        ["v0.2.0", "v0.3.0", "v0.3.1", "v0.4.0", "v0.5.0", "v0.6.0"]]
print(f"gavia HEAD {git('rev-parse', '--short', 'HEAD').strip()}; releases via gh api, {len(rel)} found")
print(f"{'version':8} {'commit':9} {'date':11} {'dmg bytes':>11} {'MiB':>6}  models (bytes, blob)")
loon_blobs = set()
for ver, ref, r in rows:
    commit = git("rev-parse", "--short", ref + "^{commit}").strip()
    date = git("log", "-1", "--format=%ad", "--date=short", commit).strip()
    if r:
        asset = next(a for a in r["assets"] if a["name"].endswith("_aarch64.dmg"))
        size, date = asset["size"], r["published_at"][:10]
    else:
        size = dmg010.stat().st_size
    models = []
    for line in git("ls-tree", "-r", "-l", commit).splitlines():
        meta, path = line.split("\t")
        if path.endswith(".onnx"):
            _, _, blob, nbytes = meta.split()
            models.append((path.split("/")[-1], int(nbytes), blob[:7]))
            if path.endswith("loon_v1.onnx"):
                loon_blobs.add(blob)
    print(f"{ver:8} {commit:9} {date:11} {size:>11,} {size / MiB:>6.1f}  " +
          "; ".join(f"{n} {b:,} {h}" for n, b, h in models))
print(f"loon_v1.onnx distinct blobs across all seven: {len(loon_blobs)} ({', '.join(b[:12] for b in loon_blobs)})")

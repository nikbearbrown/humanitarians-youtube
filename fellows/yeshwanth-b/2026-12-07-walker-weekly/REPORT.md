# Weekly Report — Week of December 7, 2026

**Name:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker)
**Project manager:** Nik Bear Brown
**Reported in:** week 13 (Dec 7–13) of [EVIDENCE.md](../EVIDENCE.md) · **Hours for that week:** 26
**Slides:** [slides.html](slides.html) · **Video:** [Drive folder](https://drive.google.com/drive/folders/138kAwhOLhUc0BtKCrIvhff46KC8HyHep?usp=drive_link) · **Video record:** [README.md](README.md)

**Independent check:** Not yet. I am the only contributor on this work. I built, tested and merged the Mac install fix (PR #2) myself, with Claude's help, and tested it again on `main` after the merge.

**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. Fixed the asset-gen install failure on macOS: Issue #1 opened, fix sent as PR #2, tested end to end on a Mac.
2. Proposed the next upgrade, an asset ledger that records the provenance and cost of every generated asset, as Issue #3 with a video walkthrough.

## 1. Fix: asset-gen requirements fail to install on macOS

`asset-gen/tools/requirements.txt` listed `onnxruntime-gpu` and `nvidia-cudnn-cu12`, which have no macOS builds, so `pip install -r` failed on every Mac. The fix gives both packages a `platform_system != "Darwin"` marker and installs CPU `onnxruntime` on macOS. It changes 2 files: 3 requirement lines plus a 1-line note in `setup.md`. Linux and Windows install the same packages as before.

| Item | Link | Status |
|---|---|---|
| Issue #1 | https://github.com/nikbearbrown/walker/issues/1 | open |
| PR #2 ("Fixes #1") | https://github.com/nikbearbrown/walker/pull/2 | open, not merged |
| PR diff | https://github.com/nikbearbrown/walker/pull/2/files | 2 files, +5 −2 |
| Commit | https://github.com/YeshwanthBalaji0412/walker/commit/687356cd22bb96718238e4161dbe98c77f161044 | on `fix/macos-requirements` |

**Test results.** Apple Silicon Mac, Python 3.14.4, fresh venv outside the repo. Recorded in [`evidence/mac-test.txt`](evidence/mac-test.txt) and [`evidence/main-install.txt`](evidence/main-install.txt).

- On main: `pip install -r` → exit 1 (`onnxruntime-gpu` not found).
- With the PR: `pip install -r` → exit 0, with only `onnxruntime` 1.32.0 installed and no NVIDIA packages.
- `import onnxruntime, rembg, pymatting, google.genai, xai_sdk` → OK. Providers include `CoreMLExecutionProvider`.
- End to end, `rembg_matting.py` on a generated test image → exit 0 and an RGBA cut-out (corner alpha 0, centre alpha 254): [`test-in.png`](evidence/test-in.png) → [`test-out.png`](evidence/test-out.png).
- Platform-marker check: Linux and Windows still resolve the GPU packages; Darwin resolves `onnxruntime` ([`evidence/fix.txt`](evidence/fix.txt)).
- Not tested: Linux and Windows installs. The marker check shows they still resolve the same GPU packages.

## 2. Proposal: an asset ledger for generated assets

The GDD skill (`/gdd w4`, `w5`, `g1`, `reverse`) requires a source, model, provider and license for every asset, but `asset_gen.py` records none of them, and paid-API spend is never totalled. The proposal: every `asset_gen.py` call appends a record to `design/asset-ledger.jsonl`, and a `ledger` command renders the sources table and the total spend.

| Item | Link | Status |
|---|---|---|
| Issue #3 | https://github.com/nikbearbrown/walker/issues/3 | open, waiting for approval |
| Video walkthrough | [Drive folder](https://drive.google.com/drive/folders/138kAwhOLhUc0BtKCrIvhff46KC8HyHep?usp=drive_link) | landscape and vertical cuts |

No code until it's approved (`CONTRIBUTING.md` requires an approved issue before a PR). Open question for the maintainer: record only, or record plus a spend cap?

## Presented

- [slides.html](slides.html): 17 slides. Open the file in a browser and move between slides with the arrow keys.
- The walkthrough video (4:35), in the Drive folder above. How it was built and checked is in [README.md](README.md).

## Next week

- PR #2: respond to review and get it merged.
- Issue #3: once approved, build the ledger, test it with real generations and open a PR.

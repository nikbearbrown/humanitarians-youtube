# SOURCES — Walker Update: Two Updates Live, a Third Proposed

## Walker on GitHub (`nikbearbrown/walker`)

| Item | URL | State (fetched 2026-12-18) |
|---|---|---|
| Issue #1: asset-gen requirements fail to install on macOS | https://github.com/nikbearbrown/walker/issues/1 | closed 2026-12-17 |
| PR #2: asset-gen: install CPU onnxruntime on macOS | https://github.com/nikbearbrown/walker/pull/2 | merged 2026-12-17 · `1f12c5c` |
| Issue #3: record each generated asset in a ledger the GDD can read | https://github.com/nikbearbrown/walker/issues/3 | closed 2026-12-18 |
| PR #4: record every generation in design/asset-ledger.jsonl | https://github.com/nikbearbrown/walker/pull/4 | merged 2026-12-18 · `1468f11` |
| Issue #5: optional spend budget for paid generation calls | https://github.com/nikbearbrown/walker/issues/5 | open (a proposal) |

## Evidence (this folder)

| File | Used in |
|---|---|
| `script.md` | narration, B00–B15 (verbatim) |
| `evidence/github_status.txt` | B04, B07, B09 |
| `evidence/main_log.txt` | B07 (merge order on main) |
| `evidence/post_merge_check.txt` (lines 2–3, 5, 7, 9–10, 12) | B04, B07 |
| `evidence/macfix_diff.txt` | B03 |
| `evidence/pr4_files.txt` (`git diff 1f12c5c 1468f11`) | B07 |
| `evidence/issue-5.md` (lines 9, 13–21, 23–30, 40) | B02, B09–B12 |
| `evidence/ledger-run/` (input ledger, output, `HOW.md`) | B05, B06 |
| `evidence/walker-1468f11/asset-gen/SKILL.md` (lines 13, 107, 113) | B02, B05, B06, B08, B09 |
| `evidence/walker-1468f11/asset-gen/tools/requirements.txt` (lines 8–10) | B03 |
| `evidence/walker-1468f11/asset-gen/tools/asset_gen.py` (lines 562–567) | B06 (the command's code) |
| `evidence/walker-1468f11/gdd/commands/w4.md` (lines 27–29, 31–34) | B05, B06, B08 |
| `evidence/walker-1468f11/setup.md` (line 85) | B03 |

## Marks

Company and tool marks from the toolkit's `icons/logos/`: GitHub, Gemini, Grok, Tripo3D, Apple, NVIDIA, ONNX Runtime.
Tripo3D (from developers.tripo3d.ai) and ONNX Runtime (from the microsoft/onnxruntime repository) were added to the
toolkit for this film. No other images.

## Production

Brutalist toolkit (`ai-explainer`, claude-hai channel): Kokoro TTS `am_onyx` at speed 0.9 (local, free), Remotion
4.0.550 4K renders, GATE T and Gate V checks. No paid API calls.

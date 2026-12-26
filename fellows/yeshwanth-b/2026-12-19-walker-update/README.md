# Walker Update: Two Updates Live, a Third Proposed

**Project:** Walker (github.com/nikbearbrown/walker) · **Reports to:** Nik Bear Brown
**Week:** December 14–20, 2026 · **Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

**Author:** Yeshwanth B. · **Channel:** @HumanitariansAI · **Built:** 2026-12-18
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth. It is not a recording of me.
**Subject:** my three Walker contributions as of 18 Dec 2026: the Mac install fix (PR #2, merged), the asset ledger
(PR #4, merged) and a spend budget (Issue #5, open). Walker files shown are `main` at `1468f11`.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/1HLJWkEFdX0suD5-XxCEiDx0ZEvXZ-reI?usp=drive_link

---

## What's here

| File | What it is |
|---|---|
| [REPORT.md](REPORT.md) | This week's report: the two live updates, the post-merge check, the budget proposal and links |
| [slides.html](slides.html) | 17-slide deck; open it in a browser and use the arrow keys |
| [script.md](script.md) | Video narration, beats B00–B15, with on-screen text |
| [evidence/](evidence/) | GitHub status of the PRs and issues, `main`'s merge log, the post-merge check, the Mac-fix diff and Issue #5's text |
| [evidence/walker-1468f11/](evidence/walker-1468f11/) | The Walker files the film quotes, exactly as on `main` `1468f11` (taken with `git show`) |
| [evidence/pr4_files.txt](evidence/pr4_files.txt) | PR #4's file list as merged (`git diff 1f12c5c 1468f11`) |
| [evidence/ledger-run/](evidence/ledger-run/) | `main`'s ledger code re-run on the saved test ledger; output and how it was run |
| [SHOTLIST.md](SHOTLIST.md) | Every beat: start, length, composition (16:9 / 9:16) and what is on screen |
| [FACTCHECK.md](FACTCHECK.md) | Every on-screen value mapped to its file and line |
| [SOURCES.md](SOURCES.md) | GitHub links and the files the film reads from |
| [PROMPTS.md](PROMPTS.md) | The Your Turn prompt (B14) and what to look for |
| [CHECKS-REPORT.md](CHECKS-REPORT.md) | Beat classes, the live-vs-proposed rule, gates and what was fixed |
| [TYPECHECK.md](TYPECHECK.md) · [TYPECHECK-vertical.md](TYPECHECK-vertical.md) | GATE T (type and layout) for both cuts |
| [qc/](qc/) | Gate V reports and render verification for both cuts |
| [beat_sheet.json](beat_sheet.json) · [beat_sheet_vertical.json](beat_sheet_vertical.json) | The two beat sheets |
| `make_sheet.py` · `make_vertical.py` · `make_docs.py` | Build the beat sheets from the evidence and write the docs above |
| [src/](src/) | The scene code (`WalkerReview.tsx`, with the LIVE chip) and the Tripo3D and ONNX Runtime logos added for this film |

## The update in one paragraph

Two updates are live in Walker's `main`. **PR #2** (merged 17 Dec, 2 files, +5 −2) makes the asset generator's
requirements choose by platform: macOS gets the standard `onnxruntime` (Core ML) instead of NVIDIA GPU packages it
cannot install. **PR #4** (merged 18 Dec, 7 files with 1 new, +186 −9, no new dependencies) makes every call that saves
a file or spends money append one line to `design/asset-ledger.jsonl`; `asset_gen.py ledger` turns it into the GDD
sources table and the total spend, and a license stays `UNKNOWN` until a person confirms it. After the merges, `main`
passed 19/19 edge cases, 6/6 publish targets and a fresh Mac install, with provider calls simulated offline.
**Issue #5** (opened 18 Dec, open) proposes an optional spend budget: before each paid call, the money already spent
plus the call's price is checked against the budget, and if it would go over, the call is refused and the agent stops
and asks the person. It is a proposal; nothing in it is built yet.

## Human and AI work

**My decisions:** the three contributions (the Mac fix, the ledger design and the budget proposal), the tests, and
`script.md`, the narration and on-screen text for every beat.

**Claude (Claude Code):** built the video from `script.md` in the brutalist.art toolkit, on the same format as the
asset-ledger film:

- `make_sheet.py` reads every on-screen line from `evidence/`, checks the Walker snapshot against `git show 1468f11`,
  and stops if a line is missing.
- Re-ran `main`'s own ledger code on the saved test ledger: the output is byte-identical to the 2026-12-11 test
  (`evidence/ledger-run/HOW.md`). No provider was called.
- `make_docs.py` re-checks all 242 on-screen code lines and table cells verbatim against their files.
- Made the `WalkerBoard` status chip draw LIVE solid, and added the Tripo3D and ONNX Runtime logos.
- Wrote `REPORT.md` and `slides.html` from the same evidence, in the same format as the 2026-12-11 report and deck.

**9:16 wording:** some portrait beats are worded or split differently from 16:9 to meet the type gates, from the same
sources (B01's three lines, B02 and B08 headings, B08 card text, B13's recap; `CHECKS-REPORT.md`).

**Not done:** the spend budget itself (Issue #5 is open). YouTube 4K processing has not been checked.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.550, with local uncommitted changes: `WalkerReview.tsx` (LIVE chip; + registration), `icons/logos/{tripo3d,onnxruntime}`, `ChannelTitleOutro` `gap` / `gapP` in `BackgroundAgents.tsx` |
| Build | `make_sheet.py author` → Kokoro `am_onyx` at speed 0.9 → `make_sheet.py finish` → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py`; `make_docs.py` writes the docs |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); frames from every beat of both masters read by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`walker-update_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1HLJWkEFdX0suD5-XxCEiDx0ZEvXZ-reI?usp=drive_link) | 3840×2160, 17 MB | 267.7 s | `94e2269c0f2f41da5a537115d94fe68f93e82856d539a366df28ff3d61295bef` |
| Vertical (`walker-update_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1HLJWkEFdX0suD5-XxCEiDx0ZEvXZ-reI?usp=drive_link) | 2160×3840, 19 MB | 267.7 s | `422359bdd8b6c6bebb8fbf2fb4c8dd004492dbfc6a0f61b45506ed53237d6309` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own page breaks,
and uses the toolkit's 916 compositions.

| Review step | Status |
|---|---|
| Professor review | pending |
| Mac fix (PR #2) | [merged](https://github.com/nikbearbrown/walker/pull/2) 2026-12-17 |
| Asset ledger (PR #4) | [merged](https://github.com/nikbearbrown/walker/pull/4) 2026-12-18 |
| Spend budget ([Issue #5](https://github.com/nikbearbrown/walker/issues/5)) | proposed; maintainer response pending |

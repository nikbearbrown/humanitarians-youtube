# Walker: The Asset Ledger, Built and Tested

**Project:** Walker (github.com/nikbearbrown/walker) · **Reports to:** Nik Bear Brown
**Week:** December 7–13, 2026 · **Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html) · **Record:** [RECORD.md](RECORD.md)

**Author:** Yeshwanth B. · **Channel:** @HumanitariansAI · **Built:** 2026-12-11
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth. It is not a recording of me.
**Subject:** Walker Issue #3: the asset ledger, on branch `feat/asset-ledger` (base `upstream/main` `a596b23`), tested with PR #2's Mac fix (`687356c`).

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/1Vdo0DjYjFp8l5egp1oh2kdwgkQV5vnf8?usp=drive_link

---

## What's here

| File | What it is |
|---|---|
| [REPORT.md](REPORT.md) | This week's report: what was built, test results and links |
| [RECORD.md](RECORD.md) | The full record: background, flow, every file changed, decisions, every test, and how to reproduce them |
| [slides.html](slides.html) | 16-slide deck; open it in a browser and use the arrow keys |
| [script.md](script.md) | Video narration, beats B00–B15, with on-screen text |
| [BRUTALIST-PROMPT.md](BRUTALIST-PROMPT.md) | The prompt that builds the video in the brutalist.art toolkit, beat by beat, from the evidence below |
| [evidence/asset-ledger.patch](evidence/asset-ledger.patch) | The complete code change; applies cleanly to `upstream/main` |
| [evidence/tests/](evidence/tests/) | Saved output for every test; scripts for the edge-case, basic-flow and rig-timeout tests (`RECORD.md` §6) |
| [evidence/e2e-gdd/](evidence/e2e-gdd/) | The end-to-end run: the ledger (filled by simulated generations), the `ledger` command output, and the GDD art section and decisions the agent wrote from it |
| [SHOTLIST.md](SHOTLIST.md) | Every beat: start, length, composition (16:9 / 9:16) and what is on screen |
| [FACTCHECK.md](FACTCHECK.md) | Every on-screen value mapped to its file and line |
| [SOURCES.md](SOURCES.md) | The files the film reads from |
| [PROMPTS.md](PROMPTS.md) | The Your Turn prompt (B14) and what to look for |
| [CHECKS-REPORT.md](CHECKS-REPORT.md) | Beat classes, teaching arc, gates and what was fixed |
| [TYPECHECK.md](TYPECHECK.md) · [TYPECHECK-vertical.md](TYPECHECK-vertical.md) | GATE T (type and layout) for both cuts |
| [qc/](qc/) | Gate V reports and render verification for both cuts |
| [beat_sheet.json](beat_sheet.json) · [beat_sheet_vertical.json](beat_sheet_vertical.json) | The two beat sheets |
| `make_sheet.py` · `make_vertical.py` · `make_docs.py` | Build the beat sheets from the evidence and write the docs above |
| [src/](src/) | The scene code: `WalkerReview.tsx`, its Root registration, the outro excerpt, and the Bevy and Babylon.js logos added for B08 |

## The update in one paragraph

Every `asset_gen.py` call that saves a file or spends money now appends one JSON line to `design/asset-ledger.jsonl`: time, file, provider, model, prompt, references, settings and cost. `asset_gen.py ledger` turns the ledger into the GDD sources table plus the total spend, and `/gdd w4`, `g1` and `reverse` read from it. The license stays `UNKNOWN` until a person confirms it. It is 1 new file and 6 edited files, with no new dependencies. Tested: 19/19 edge cases, 60/60 parallel writes, 6/6 publish targets, the Mac install, and an end-to-end `/gdd w4` run, with provider calls simulated offline so no paid credits were used.

## Human and AI work

**My decisions:** the ledger design and its open questions, the tests to run, the 16-slide brief, `script.md`,
and `BRUTALIST-PROMPT.md`, which sets the film's rules.

**Claude (Claude Code):** built the video from `BRUTALIST-PROMPT.md` in the brutalist.art toolkit:

- `make_sheet.py` reads every on-screen line from `evidence/` and the Walker branch, and stops if a line is missing.
- `make_docs.py` re-checks all 510 on-screen code lines and table cells verbatim against their files, and scans every
  beat sheet and doc for the prompt's rule-2 words and the surname.
- Extended the `WalkerBoard` scene (`src/WalkerReview.tsx`): timed line highlights, line-number gutters, scrolling
  code viewports, logo cells, wrapped paths, and a grid table kept on 9:16. Added `gap` / `gapP` to `ChannelTitleOutro`.
- Added the Bevy and Babylon.js logos (`src/logos/`).

**9:16 wording:** two portrait beats are worded differently from 16:9 to meet the type gates, from the same sources:
B01's three lines are shortened to 12 words, and B13's recap carries fuller sourced lines (`FACTCHECK.md`).

**Not done:** the 2¢ live check. The PR, a next step in the film, was opened as [PR #4](https://github.com/nikbearbrown/walker/pull/4) and merged into `main` on 2026-12-18 (`1468f11`); the Mac fix, PR #2, was merged on 2026-12-17. The merged `main` passed the same checks again ([post_merge_check.txt](evidence/tests/post_merge_check.txt)).
YouTube 4K processing has not been checked.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.549, with local uncommitted changes: `WalkerReview.tsx` (+ registration, `src/`), `ChannelTitleOutro` `gap` / `gapP` in `BackgroundAgents.tsx` |
| Build | `BRUTALIST-PROMPT.md`: `make_sheet.py` → Kokoro `am_onyx` at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py`; `make_docs.py` writes the docs |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); `CHECKS-REPORT.md`; frames from every beat of both masters read by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`claude-hai-walker-asset-ledger.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1Vdo0DjYjFp8l5egp1oh2kdwgkQV5vnf8?usp=drive_link) | 3840×2160, 23 MB | 303.1 s | `76e75819f431b15ab1f3fbb0de632a9bb01021da80106e5da58ab031c500d9d4` |
| Vertical (`claude-hai-walker-asset-ledger-vertical.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1Vdo0DjYjFp8l5egp1oh2kdwgkQV5vnf8?usp=drive_link) | 2160×3840, 26 MB | 303.1 s | `3c38e0eb77aba8904b0702b3fa78eef4773c28ea39f8f6db7e7d59c6a5f915f6` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own page breaks,
and uses the toolkit's 916 compositions.

| Review step | Status |
|---|---|
| Professor review | pending |
| Maintainer approval of Issue #3 (ledger) | pending |
| 2¢ live check | next |
| Ledger PR | [PR #4](https://github.com/nikbearbrown/walker/pull/4), merged 2026-12-18 |

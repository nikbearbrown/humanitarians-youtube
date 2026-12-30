# Walker: The Spend Budget, Built and Tested

**Project:** Walker (github.com/nikbearbrown/walker) · **Reports to:** Nik Bear Brown
**Week:** December 21–27, 2026 · **Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

**Author:** Yeshwanth B. · **Channel:** @HumanitariansAI · **Built:** 2026-12-26
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth. It is not a recording of me.
**Subject:** the optional spend budget for Walker's paid asset calls, proposed in Issue #5 and merged as PR #6 on 2026-12-30. The film was made on 26 Dec, when the PR was open.
Walker files shown are the PR's head commit, `dc249f1`.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/1CqscMDXCl_zivKrNVD9AW1Pur3nuGrRe?usp=drive_link

---

## What's here

| File | What it is |
|---|---|
| [REPORT.md](REPORT.md) | This week's report: what was built, the tests, the known limits and links |
| [slides.html](slides.html) | 15-slide deck; open it in a browser and use the arrow keys |
| [script.md](script.md) | Video narration, beats B00–B15, with on-screen text |
| [evidence/tests/](evidence/tests/) | Test output on `dc249f1`, and the budget and charge test scripts |
| [evidence/agent-run/](evidence/agent-run/) | The fresh-agent run: its task, reply, ledger and provider log |
| [evidence/demo/](evidence/demo/) | A short run showing the refusal message and a paused rig being resumed |
| [evidence/walker-dc249f1/](evidence/walker-dc249f1/) | The Walker files the film quotes, exactly as in PR #6 (taken with `git show`) |
| [evidence/github_status.txt](evidence/github_status.txt) · [evidence/issue-5.md](evidence/issue-5.md) | PR #6's status on 2026-12-26 and Issue #5's text |
| [SHOTLIST.md](SHOTLIST.md) | Every beat: start, length, composition (16:9 / 9:16) and what is on screen |
| [FACTCHECK.md](FACTCHECK.md) | On-screen facts mapped to their file and line, with notes on wording |
| [SOURCES.md](SOURCES.md) | GitHub links and the files the film reads from |
| [PROMPTS.md](PROMPTS.md) | The Your Turn prompt (B14) and what to look for |
| [CHECKS-REPORT.md](CHECKS-REPORT.md) | Beat classes, status rule and gates |
| [TYPECHECK.md](TYPECHECK.md) · [TYPECHECK-vertical.md](TYPECHECK-vertical.md) | GATE T (type and layout) for both cuts |
| [qc/](qc/) | Gate V reports and render verification for both cuts |
| [beat_sheet.json](beat_sheet.json) · [beat_sheet_vertical.json](beat_sheet_vertical.json) | The two beat sheets |
| `make_sheet.py` · `make_vertical.py` · `make_docs.py` | Build the beat sheets from the evidence and write the film's docs |
| [src/](src/) | The scene code (`WalkerReview.tsx`), unchanged for this film |

## The update in one paragraph

**PR #6** (opened 26 Dec, merged 30 Dec as `8318d70`, 5 files, +206 −93, no new dependencies) adds one optional setting,
`ASSET_GEN_BUDGET_CENTS`. Before each paid call, Walker adds the call's price to what the asset ledger says is already
spent. If the total would go over the budget, the call is refused before the provider is contacted, and the agent stops
and asks the user. With no budget set, no call is refused. The PR also makes the ledger more accurate, so that a paused
or interrupted 3D job is recorded once at its full cost when it is resumed. It passes 46/46 budget checks, 64/64 charge
checks, the 19 earlier ledger checks and 6/6 publish targets, all offline with simulated providers. It has not been
tested with a live paid call. The merged `main` passed the same checks again
([post_merge_check.txt](evidence/tests/post_merge_check.txt)).

## Human and AI work

**My decisions:** the budget proposal (Issue #5), PR #6, and `script.md`, the narration and on-screen text.

**Claude (Claude Code):** built the video from `script.md` in the brutalist.art toolkit, on the same format as the
2026-12-18 update film:

- Updated one line of the script (B12): PR #6 was opened after the draft was written, so the narration now says it is open.
- Re-ran the tests on `dc249f1`, offline. The budget and charge results match the first runs line for line.
- `make_sheet.py` reads the on-screen evidence from `evidence/` and stops if a line is missing; `make_docs.py`
  re-checks 90 on-screen code lines and table cells verbatim against their files.
- Wrote `REPORT.md` and `slides.html` from the same evidence, in the same format as last week's.

**9:16 wording:** some portrait beats are worded or split differently from 16:9 to fit the type gates.

**Not done:** the live check with a real key (about 2¢). The finished narration was not checked by ear by Claude.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.551, with local uncommitted changes: `WalkerReview.tsx` (+ registration), `icons/logos/tripo3d`, `ChannelTitleOutro` `gap` / `gapP` in `BackgroundAgents.tsx` |
| Build | `make_sheet.py author` → Kokoro `am_onyx` at speed 0.9 → `make_sheet.py finish` → `remotion_scenes.py` → `./art final --fps 30`; vertical via `./art vertical` + `make_vertical.py`, then `./art final <reel>/vertical --fps 30 --height 3840`; `make_docs.py` writes the docs |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); frames from every beat of both masters read by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`walker-spend-budget_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1CqscMDXCl_zivKrNVD9AW1Pur3nuGrRe?usp=drive_link) | 3840×2160, 13 MB | 213.2 s | `5edf89b4d61317ad178476a51a99dc508f73171eaa4fcd8bd6e64c83e70254b5` |
| Vertical (`walker-spend-budget_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1CqscMDXCl_zivKrNVD9AW1Pur3nuGrRe?usp=drive_link) | 2160×3840, 14 MB | 213.2 s | `19ffa87e5c8958c8b12bee96fb76f869e86d257f28892a938cea2cc36b8d2540` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own page breaks,
and uses the toolkit's 916 compositions.

| Review step | Status |
|---|---|
| Professor review | pending |
| Spend budget ([PR #6](https://github.com/nikbearbrown/walker/pull/6)) | merged 2026-12-30 (`8318d70`); Issue #5 closed |
| Live check with a real key | not done yet |

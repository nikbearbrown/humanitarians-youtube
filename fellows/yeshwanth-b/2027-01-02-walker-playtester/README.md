# Walker: The Playtester, Proposed

**Project:** Walker (github.com/nikbearbrown/walker) · **Reports to:** Nik Bear Brown
**Week:** December 28, 2026 – January 3, 2027 · **Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

**Author:** Yeshwanth B. · **Channel:** @HumanitariansAI · **Built:** 2027-01-02
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth. It is not a recording of me.
**Subject:** a proposal (Issue #7) for a Walker skill that plays a finished Godot game with real input and reports what to fix. It is not built yet.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/13rB188UIimvVGK3Pd09caHZunFEmldCS?usp=drive_link

---

## What's here

| File | What it is |
|---|---|
| [REPORT.md](REPORT.md) | This week's report: what is missing, the proposal, the test plan and the limits |
| [slides.html](slides.html) | 14-slide deck; open it in a browser and use the arrow keys |
| [script.md](script.md) | Video narration, beats B00–B15, with on-screen text |
| [FRICTIONAL.md](FRICTIONAL.md) | The process record |
| [evidence/issue-7.md](evidence/issue-7.md) · [evidence/github_status.txt](evidence/github_status.txt) | Issue #7's text and its status on 2027-01-02 |
| [evidence/driver_count.txt](evidence/driver_count.txt) · [evidence/count_drivers.py](evidence/count_drivers.py) | The count of my seven scripted players, and the script that makes it |
| [evidence/games/](evidence/games/) | Copies of the game records the film quotes. The originals are in this fellows folder |
| [evidence/walker-8318d70/](evidence/walker-8318d70/) | The Walker files the film quotes, from `main` |
| [SHOTLIST.md](SHOTLIST.md) · [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md) · [PROMPTS.md](PROMPTS.md) | Every beat, every on-screen fact with its source, links, and the Your Turn prompt |
| [CHECKS-REPORT.md](CHECKS-REPORT.md) · [TYPECHECK.md](TYPECHECK.md) · [TYPECHECK-vertical.md](TYPECHECK-vertical.md) · [qc/](qc/) | Quality checks for both cuts |
| [beat_sheet.json](beat_sheet.json) · [beat_sheet_vertical.json](beat_sheet_vertical.json) · `make_*.py` · [src/](src/) | Beat sheets, build scripts and scene code |

## Human and AI work

**My decisions:** the proposal (Issue #7) and `script.md`, the narration and on-screen text.

**Claude (Claude Code):** built the video from `script.md`, in the same format as the spend budget film:

- The narration is the script, word for word. Some on-screen text was shortened to fit.
- Checked the script's claims about my games against their records, and recounted the seven scripted players.
- Added three things on screen: the Tower Defense keyboard has since been fixed (B03), Delta's keyboard works but its mouse does not (B04, 16:9), and an example report (B08). The report's rows are made up to show the layout, and the screen says so.
- Wrote `REPORT.md` and `slides.html`, and drafted `FRICTIONAL.md`.

**Not done:** the playtester itself. Claude did not check the finished narration by ear.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.553, with local uncommitted changes (in `src/`): `WalkerReview.tsx`, the `ChannelTitleOutro` options, and `textScale` on the 9:16 recap |
| Build | `make_sheet.py author` → Kokoro `am_onyx` at speed 0.9 → `make_sheet.py finish` → `remotion_scenes.py` → `./art final --fps 30`; vertical via `./art vertical` + `make_vertical.py`, then `./art final <reel>/vertical --fps 30 --height 3840`; `make_docs.py` writes the docs |
| Checks | beat-lint clean, GATE T passed and Gate V found 0 BLOCKER / 0 MAJOR on both cuts; three frames of every beat viewed in both |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`walker-playtester_yeshwanth_16x9.mp4`) | [16:9](https://drive.google.com/file/d/1laJcfFSvaPfShM7ktYBiH0L2fmuwNPzk/view) | 3840×2160, 12 MB | 217.9 s | `dd70b5b28b83050f7a0fd6a8b11a266ca561a776f3ad91eb93f44a03190d0cb7` |
| Vertical (`walker-playtester_yeshwanth_9x16.mp4`) | [9:16](https://drive.google.com/file/d/1n29hb1maX7KM1_ZToYp6wYJdubkDEEZh/view) | 2160×3840, 13 MB | 217.9 s | `d41510906e470f72556dd6e34aac88d45efa26ba55cddef43d95008742d4ba13` |

The vertical is a native 9:16 cut, not a crop, with the same narration and timing.

| Review step | Status |
|---|---|
| Professor review | pending |
| Playtester ([Issue #7](https://github.com/nikbearbrown/walker/issues/7)) | open; not built yet |

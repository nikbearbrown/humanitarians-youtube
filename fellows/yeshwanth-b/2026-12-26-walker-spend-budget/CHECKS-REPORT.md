# CHECKS-REPORT — Walker: The Spend Budget, Built and Tested

Reel `claude-hai-walker-spend-budget` · built 2026-12-26 · 16 beats · 30 fps · 16:9 master + native 9:16 companion.

SHOW 16 · HOLD 0 · PUNT 0. No stock footage, screenshots or generated images.

| Gate | 16:9 | 9:16 |
|---|---|---|
| beat-lint | clean | clean |
| GATE T (`TYPECHECK.md`) | PASS | PASS |
| Gate V (`_qc/`) | 32 frames · 0 BLOCKER · 0 MAJOR | 32 frames · 0 BLOCKER · 0 MAJOR |
| Verbatim (`make_docs.py`) | 90 on-screen lines, both sheets, each found in its source file | |

Three frames from every beat of both masters were also read by eye. The checkers were not changed.

Status: BUILT and TESTED beats describe PR #6, which is open, not merged. Limits and wording notes are in `FACTCHECK.md`.

Build the vertical with `./art final <reel>/vertical --fps 30 --height 3840`; the default height makes a 1216×2160 file.

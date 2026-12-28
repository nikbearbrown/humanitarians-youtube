# CHECKS-REPORT — Walker Update: Two Updates Live, a Third Proposed

Reel `claude-hai-walker-update` · built 2026-12-18 · 16 beats · 267.7 s · 16:9 master + native 9:16 companion.

## Beat classes

| Beats | Class | What carries the beat |
|---|---|---|
| B00, B14 | composer | Claude composer: the cold-open question; the Your Turn prompt (script B14, verbatim) |
| B01 | writer | Hesitant writer, three status lines, no corrections |
| B02–B12 | evidence | `WalkerBoard` (claude skin): real file lines, the GitHub record, the post-merge check, a fresh run of `main`'s ledger code, and Issue #5's text; each with a status chip |
| B13 | recap | Verdict artifact: two live, one proposed |
| B15 | outro | Title restate with @HumanitariansAI in the Claude serif |

SHOW 16 · HOLD 0 · PUNT 0. No stock footage, screenshots or generated images.

## Live vs proposed (the honesty rule for this film)

- **LIVE** (solid chip): B03–B08. PR #2 and PR #4 are merged into `nikbearbrown/walker` `main` (`1f12c5c`, `1468f11`).
- **PROPOSED** (outlined chip): B09–B11. Issue #5 is open; every frame quotes the issue, and B10's footer says
  "a proposal: not built yet". The budget line in B11 is the issue's proposed output, not a run.
- **NEXT** (outlined chip): B12.

## Gates

| Gate | 16:9 | 9:16 |
|---|---|---|
| beat-lint | clean | clean |
| GATE T (`TYPECHECK.md`) | PASS | PASS |
| Gate F (docs) | pass | pass |
| Gate V (`qc/`) | 32 frames · 0 BLOCKER · 0 MAJOR | 32 frames · 0 BLOCKER · 0 MAJOR |
| Verbatim (`make_docs.py`) | 242 on-screen code lines and table cells, both sheets, each found in its source file |
| Snapshot | every file in `evidence/walker-1468f11/` equals `git show 1468f11:<path>` (asserted at build) |

Frames from every beat of both cuts were read by eye.

## Corrected during the build

**16:9, after reading frames:**
- B03: the new `requirements.txt` card sat empty until later cues; its lines now appear with the card.
- ONNX Runtime logo: the full wordmark was unreadable at list size; the logo is now the pinwheel mark alone.
- B06: the ledger table and total ran into the heading; the total moved to its own page and the table is set at 32 px
  with wider columns so every cell holds one line.
- B07: the post-merge page ran into the footer; it now shows line 2 of the check and three stat cards quoting
  `19 checks passed`, `6/6 published` and `exit 0`.
- B08: card source labels shortened so they no longer wrap.

**16:9, toolkit gates:**
- GATE T §8.2: the serif "A" and "W" starting the B02 and B08 headings overhung title-safe by 2 px; the headings now
  begin "The AI agent…" and "This is why it matters."
- GATE T §8.3: the terracotta outline of B12's highlighted flow box was read as accent text; the highlight was removed.
- Gate V underfill: the B15 outro filled 53% of the safe area; the title-to-handle gap was raised from 280 to 400.

**9:16, after reading frames and gates:**
- B02 and B07: blank moments between pages removed. B03: the empty-card delay removed. B12: the flow completes before
  the issue quote replaces it.
- B04: the post-merge card overflowed the frame; lines 5 and 7 now sit on separate pages. B05: the `w4.md` excerpt
  scrolls in a fixed window.
- B08: card text shortened, and its arrow and middot glyphs (50 px, under the 72 px portrait floor) replaced with
  a colon and a comma. B02 heading reworded (same overhang as 16:9).
- B15: the title wrapped as "Two Updates / Live,"; the portrait title has hand-set line breaks.
- Gate V underfill on B13: the portrait recap carries six fuller lines, each a fact shown elsewhere in the film.

The checkers were not changed.

## Toolkit changes (uncommitted)

- `runtime/remotion/src/scenes/WalkerReview.tsx`: the status chip draws **LIVE** solid, like OBSERVED (no earlier
  film uses LIVE).
- `icons/logos/tripo3d/` (from developers.tripo3d.ai) and `icons/logos/onnxruntime/` (from the
  microsoft/onnxruntime repository), each `-01.svg` + 1024 px `.png`.

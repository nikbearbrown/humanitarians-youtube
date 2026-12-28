# Process notes — Agreement Wins (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-12-17
**Drive:** https://drive.google.com/drive/folders/1DCEPyckXR0Xifu1cIT4qdHeZZn1zYrWx

Build log for `research-assistant-part-12` (16:9) and `research-assistant-part-12-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-12-17 — beat sheet → both cuts at true 4K

**Source.** The Stage 4 doc (Part 4B, Steps 6–10) and the 5 commits of Nov 30 and Dec 2
(`ddb54fd`..`9000af0`; Step 10's hash is missing from the doc, taken from the commits). Build-log
framing, first person; no course or reference mentioned; no credit line. Greeting "Hiya" (slug pick;
Part 1 used it in an earlier batch); outro `HaiTitleOutro`. The video is backfilled, and the week's docs
say so on the video lines.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code;
Claude helped with error handling, tests and logic checks. The seven new papers were judged by Claude
at his request to save time, and he rechecked the judgments. Spoken in B10.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×12),
`ClaudeCodeFile` (×2) and the bookends. No new components.

**Executable evidence.** Real files at the week's commits, trims labelled: `src/services/fusion.py`
@ddb54fd (one comment moved above, … = omitted), `src/routers/search.py` @b7e48a7 (comments moved
above, … = omitted).

**Math.** RRF spoken and shown as plain numbers (scores, ranks, P@5); the formula appears only inside
the real code (MATH-TYPESETTING: no formula strings on cards).

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card highlights inside the 10 s composition
(cues 2.0 s / 6.8 s). B01 trigger without punctuation; correction verified on frame.

**Visual QC (16:9).** Read every beat's frames: clean except B02's title, where the component's
terracotta period followed a question mark ("Run?."); retitled "Where Fusion Can Run".

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams, short portrait titles. S07's outro title
("Agreement" is one long word) touched the right edge at the adaptive size; `titleSize: 190` set.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 5:02 (301.9s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:05 (65.3s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–11):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

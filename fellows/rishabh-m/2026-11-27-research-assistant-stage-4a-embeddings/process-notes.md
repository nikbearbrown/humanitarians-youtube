# Process notes — Words Aren't Tokens (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-11-27
**Drive:** https://drive.google.com/drive/folders/10CHI6ptm1tL2Vmq3erSe10XdUY9swSkC

Build log for `research-assistant-part-11` (16:9) and `research-assistant-part-11-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-11-27 — beat sheet → both cuts at true 4K

**Source.** The Stage 4 doc (Goal, Where Stage 4 Starts, Proposed Decisions, Part 4A Steps 1–5) and the
5 Nov 23–27 commits (`233b7b2`..`c0e8dda`). Build-log framing, first person; no course or reference
mentioned; no credit line. The Step 5 rebuild duration is left out. Greeting "Heya" (slug pick); outro
`HaiTitleOutro`.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code;
Claude helped with error handling, tests and logic checks. The new papers surfaced by the model
comparison were judged by Claude at his request to save time, and he rechecked the judgments. Spoken
in B02 and B06.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×11),
`ClaudeCodeFile` (×4) and the bookends. No new components.

**Executable evidence.** Real files at the week's commits, trims labelled:
`src/services/chunking.py` @233b7b2 (one comment wrapped) and @c0e8dda (lines wrapped, … = omitted),
`src/services/embeddings.py` @5ca0610 (one line wrapped, … = omitted), `src/services/indexing.py`
@c0e8dda (comments moved above their fields).

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card highlights inside the 10 s composition
(cues 4.4 s / 4.0 s / 5.0 s / 2.1 s). B01 trigger written without punctuation (HOUSE-RULES gotcha 9);
the correction verified on frame.

**Visual QC (16:9).** Read every beat's frames: clean on first render except B07's file label, which
was cut off; shortened.

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams, short portrait titles.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 5:32 (332.0s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:06 (66.3s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–10):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

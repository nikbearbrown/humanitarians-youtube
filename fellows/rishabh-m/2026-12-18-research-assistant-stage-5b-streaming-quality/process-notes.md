# Process notes — One Citation Short (both cuts)

**Status:** built, awaiting Rishabh's review
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-12-18

Build log for `research-assistant-part-14` (16:9) and `research-assistant-part-14-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-12-18 — beat sheet → both cuts at true 4K

**Source.** The Stage 5 doc, Part 5B Steps 5–10 (now at `~/Documents/Projects/Documentation/`, moved out
of `personal/`), and the 6 commits of Dec 15–16 (`4a7cfb1`..`f5e2404`). Build-log framing, first person;
no course or reference mentioned; no credit line. Greeting "Howdy" (slug pick; used once in an earlier
part); outro `HaiTitleOutro`.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code;
the doc's "written by Claude" notes mark a later pass and are not used. Spoken in B04. Step 8: Rishabh
analysed the answers with Claude's help; the film says "judged" (first draft said "judged blind",
removed at his request) and names no judge.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×13),
`ClaudeCodeFile` (×2) and the bookends. No new components.

**Executable evidence.** Real files at the week's commits: `src/routers/ask.py` @98168fb (`events()`,
comment wrapped), `src/static/index.html` @9acc8ae (`renderAnswer`); `tests/test_ui.py` named in a note.

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card cues from word timings: B05 7.4 s ("It
becomes an error event"), B14 6.4 s ("as text"), both inside the card's 10 s window; checked on frame.

**Fixes during the build.**
- Gate V MAJOR: B01 `underfill` at 50% (typing mid-line at 14.0 s). Narration lengthened (15.9 s) and
  `hesitateBetween` 2 → 1; passes, correction verified on frame.
- B02 title "Can A Score Say No?" rendered "No?." with the component's period → "Scores Can't Tell".
- B12 last node wrapped to three lines → sub "wrong passage".
- GATE T FAIL: B04 note 15 words (> 12) → "Live: first word at 3.55 s, full answer at 5.8 s."
- Short S03 said "Close the page"; the doc tested Stop and a curl disconnect → "Press Stop".

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams; compiled `ART_QC=0`, Gate V on the
clean master. Frames clean on first render.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 5:58 (358.3s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 0:59 (58.8s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–13):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

# Process notes — Never Breaks A Request (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)

Build log for `research-assistant-part-15` (16:9) and `research-assistant-part-15-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-12-26 — beat sheet → both cuts at true 4K

**Source.** The Stage 6 doc, Part 6A Steps 1–5 (`AI-Research-Assistant/personal/Documentation/`), and the 6
commits of Dec 22–23 (`358c2d9`..`d263bfe`). Build-log framing, first person; no course mentioned. Greeting
"Greetings" (slug pick); outro `HaiTitleOutro`.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code; the doc's
"written by Claude (guided first)" notes are not used. Spoken in B04. Step 1: the 8B answers are "judged",
never "blind", judge not named (his rule from Part 14).

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×15), `ClaudeCodeFile` (×2)
and the bookends. No new components.

**LOGO LAW.** New marks in `brutalist.art/icons/logos/`: `langfuse-01` (Langfuse's own repo icon, cropped to
its drawing), `clickhouse-01`, `opentelemetry-01` (Simple Icons, ink). Copied with `ollama-01` and `meta-01`
into `runtime/remotion/public/logos/`. Untracked toolkit files (never committed; tell the team by email if
they should be kept).

**Executable evidence.** Real files at the week's commits: `src/middleware.py` @4e043f3 (summary line in
`finally`, fields omitted with "…", comment wrapped), `src/services/tracing.py` @d263bfe (`_guarded`, inner
block omitted with "…").

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card cues from word timings: B06 3.1 s ("finally
block"), B16 5.7 s ("no-op step"); both checked on frame.

**Fixes during the build.**
- B11 said "three ways: disabled, healthy, or degraded"; Langfuse's own status is unhealthy and the service
  is degraded → reworded, audio regenerated.
- B14 node "Finished · OK": the doc never says OK → "ended".
- Gate V MAJOR: B01 `underfill` at 50% (third line mid-type). Narration lengthened ("in four lines"),
  `hesitateBetween` 1 → 0; passes, correction verified on frame.
- B03 nodes wrapped to 3–4 lines → "as injection defence", "Graph Method · cited as RL". B12 LLM sub
  wrapped → "prompt · tokens".
- B16 `highlight` is a list of lines, not a range: [4, 7] lit two lines → [4, 5, 6, 7].
- Short ran 74.8 s → the client-leaves beat dropped and three beats tightened → 58.9 s.
- Short S01 title "Bigger Model, Same Score" wrapped onto its spark line in portrait (Gate V passed it; seen
  on frame) → "Bigger, Not Better".

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 6:59 (418.8s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 0:59 (59.0s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–14):** OUTRO LAW wants `ClaudeTitleOutro` — no, it hardcodes
@NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance.

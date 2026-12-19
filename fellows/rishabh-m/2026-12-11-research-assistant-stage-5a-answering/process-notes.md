# Process notes — Grounded Or Silent (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-12-17
**Drive:** https://drive.google.com/drive/folders/1_8jSMEF5M7gy1OiSOKuRQtgCFNd4sh3B

Build log for `research-assistant-part-13` (16:9) and `research-assistant-part-13-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-12-17 — beat sheet → both cuts at true 4K

**Source.** The Stage 5 doc (Goal, Decisions, Part 5A Steps 1–4 and the cold-load fix) and the 5
commits of Dec 7–8 (`7d0d56b`..`6ccae24`; Step 1 is measurement only). Build-log framing, first
person; no course or reference mentioned; no credit line. The CPU benchmark is quoted as the doc's
ranges only. Greeting "Yo" (slug pick; Part 2 used it in an earlier batch); outro `HaiTitleOutro`.
The video is backfilled, and the week's docs say so on the video lines.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code;
Claude helped with error handling, tests and logic checks. Spoken in B02.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×12),
`ClaudeCodeFile` (×2) and the bookends. No new components.

**Executable evidence.** Real files at the week's commits, trims labelled:
`src/services/ollama/client.py` @c2519eb (comment wrapped, … = omitted), `src/services/prompt.py`
@c039af3 (string pieces re-wrapped).

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. B06 and B11 first cued at ~10 s, past the code
card's window; narration reordered so the highlighted idea comes first, audio regenerated, cues 6.2 s /
6.0 s. B01 trigger without punctuation; correction verified on frame.

**Visual QC (16:9).** Read every beat's frames. Fixed: B08's last card wrapped "keep_alive + 30 s"
over three lines (relabelled "Keep Loaded / + 30 s timeout"); B12's search card tight under its logo (shortened,
then relabelled to one line: "Search / hybrid, top 5").

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams, short portrait titles; outro
`titleSize: 200` set up front. Frames clean on first render.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 5:24 (324.2s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:02 (62.5s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–12):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

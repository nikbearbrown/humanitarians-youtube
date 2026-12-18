# Process notes — Count What Landed (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-11-13
**Drive:** https://drive.google.com/drive/folders/1iL-FzEHufKBDzbFrftWNIgIHItVxWGQr

Build log for `research-assistant-part-9` (16:9) and `research-assistant-part-9-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-11-13 — beat sheet → both cuts at true 4K

**Source.** The Stage 3 doc (Guiding Principles, Part 3A Steps 1–6, 3A Wrap-Up) and the 7 Nov 9–13
commits (`0afe7ea`..`70ba895`). Build-log framing, first person; no course or reference mentioned; no
credit line. Greeting "Olá" (slug pick);
outro `HaiTitleOutro`.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×10),
`ClaudeCodeFile` (×3) and the bookends. No new components.

**LOGO LAW.** No OpenSearch logo existed. Added from Simple Icons' public mark (`opensearch.svg`, CC0),
inspected (single path, no scripts), filled with the brand blue `#005EB8`:
`icons/logos/opensearch/opensearch-01.{svg,png}` (PNG rasterized at 1024 px with the renderer's
headless shell) and `runtime/remotion/public/logos/opensearch-01.svg`. A new toolkit file — goes in
the toolkit email.

**Executable evidence.** Real files at the week's commits, trims labelled:
`src/services/opensearch/index.py` @8aa2c25 (one comment wrapped), `src/repositories/paper.py`
@0b64832 (one line wrapped), `src/services/indexing.py` @70ba895 (… = omitted).

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card highlights authored inside the 10 s
composition (cues 1.2 s / 6.6 s / 3.6 s).

**Fact check.** B14's note replaced with the doc's own point; an unsourced count of "steps for live
readers" removed.

**Visual QC (16:9).** Read every beat's frames. **B01 correction never fired**: the trigger
`"so the rebuild is safe."` carried its period, and the writer matches words without punctuation, so
the sentence stayed uncorrected. Fixed (trigger without the period); the same bug was then found and
fixed in Part 8 (HOUSE-RULES gotcha 9). B03 "OPENSEARCH__HOST" overflowed its pill — relabelled
("Renamed Var"), switched to a rectangle; the variable still overflowed a four-card row, so its name
moved to the footnote. Gates passed on both versions — only the frame review caught it.

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams, short portrait titles. Frames clean on
first render.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 4:47 (287.1s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 0:57 (57.4s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–8):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

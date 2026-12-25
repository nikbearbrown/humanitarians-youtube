# Process notes — A Cache Needs No Migrations (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-10-30
**Drive:** https://drive.google.com/drive/folders/17U8Ix1dKXu1yql94NNUSO13rnzT_dJ1e

Build log for `research-assistant-part-7` (16:9) and `research-assistant-part-7-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-10-30 — beat sheet → both cuts at true 4K

**Source.** The Stage 2 redo doc (Why Redo; Part 2A + 2B, Steps 0–10) and the 14 Oct 26–30 commits
(`f8ba3c7`..`707d8a1`). Build-log framing, first person; no course or reference mentioned; no credit
line. Only the redo week's work is cited; first-pass results (Parts 4–5) and Stage 2C are left out.
Opens on why the redo happened, then what the week rebuilt. Greeting "Ciao" (slug pick); outro
`HaiTitleOutro`.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×10),
`ClaudeCodeFile` (×3) and the bookends. No new components.

**Executable evidence.** Code on screen is the real file at the week's commits, trims labelled:
`scripts/ingest_papers.py` @45cd841, `tests/test_arxiv_client.py` @807c45a (one line wrapped),
`src/repositories/paper.py` @48209a6. The doc files the Content-Type fix under Step 2b; the code shows
it in 807c45a, same day — card labelled by date.

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat (`pad_beats.local.py`).

**Visual QC (16:9).** Read every beat's frames. Fixed: B08 test line clipped at the card's right edge
(wrapped, labelled); B08/B09 highlights were timed past the 10 s `ClaudeCodeFile` composition and never
fired — narration reordered so the highlighted idea is spoken in the first seconds, audio regenerated
(`--only B08 B09`), cues at 5.5 s / 6.0 s; B02 "arXiv" shown twice (logo + label); B10 sub-line crowding
the card edge. Re-renders needed the stale `media/` clips deleted — `./art run` skips filled slots even
when props change.

**Gates (16:9).** V: 0 blockers · 0 majors. T: three notes over the 12-word limit (B04, B11, B12),
trimmed; PASS.

**Short.** Purpose-authored 9:16 sheet (9 beats), all diagrams. Visual QC: two titles wrapped into
their spark lines (S04, S05) — retitled; S01 duplicate label. **GATE T failed on portrait type** (S02,
S04, S06, S07, S08): GATE T's floor is 1.9% of the physical height — 72 px at 3840 vs 41 px at 2160 —
measured on x-height letter clusters, and the portrait branches of `AgenticPatternDiagram` and
`HaiTitleOutro` were sized from the landscape design. Part 6's Short shipped without GATE T, so this
was the first time these components met it. **Fixed in the components (portrait branch only;
landscape values unchanged):**

| Component | Portrait value | Was → now |
|---|---|---|
| `AgenticPatternDiagram` | title / spark / label / sub / note | 92 / 42 / 40 / 34 / 40 → 100 / 90 / 70 / 70 / 90 |
| `AgenticPatternDiagram` | title area / note area / box | 250 / 190 / 560×200 → 330 / 280 / 900×380 (box ≤ 92% × 80% of the cell) |
| `HaiTitleOutro` | handle / subline / credit | 64 / 38 / 30 → 90 / 54 / 54 |

Gate V on the clean cut: 0/0. GATE T: PASS.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 4:50 (290.6s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:24 (84.3s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–6):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

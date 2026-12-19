# Process notes — Make The Checks Agree (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-11-06
**Drive:** https://drive.google.com/drive/folders/1dfBA1ilETqfPVpmvMEz6ao8sabDAeOmN

Build log for `research-assistant-part-8` (16:9) and `research-assistant-part-8-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-11-06 — beat sheet → both cuts at true 4K

**Source.** The Stage 2 redo doc (Part 2C, Steps 11–18; Wrap-Up) and the 8 Nov 2–6 commits
(`237659a`..`36fac5e`). Build-log framing, first person; no course or reference mentioned; no credit
line. Part 6 (the first-pass 2C) is referenced, not repeated: the film spends its time on what this
week rebuilt and caught. Claude's role stated as Rishabh confirmed it (brainstorming; he wrote the code);
the two unconfirmed week-2 credits are not in the narration. Greeting "Hallo" (slug pick); outro
`HaiTitleOutro`.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×8),
`ClaudeCodeFile` (×4) and the bookends. No new components.

**Executable evidence.** Real files at the week's commits, trims labelled:
`airflow/dags/arxiv_ingestion.py` @1c27abb, `tests/test_papers_api.py` @5053e8b,
`.pre-commit-config.yaml` @4c233d8, `README.md` @36fac5e. B08's claim about the old hooks was checked
against `git show 4c233d8^:.pre-commit-config.yaml` (ruff-pre-commit v0.16.9 with `--select=I`,
mirrors-mypy v2.3.1).

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Authored with the code-card highlight inside the
10 s composition (HOUSE-RULES gotcha 7): B11 reordered so "when Alembic comes back" is spoken first;
B01 lengthened to clear the hesitant-writer floor. B12 rewritten to drop an unsourced reason for the
corpus size (the same wording was corrected in the week-2 REPORT).

**Visual QC (16:9).** Read every beat's frames. Fixed: B03 and B06 code lines clipped at the card edge
(wrapped, labelled); B10 sub-lines overflowing their cards (shortened); B03's longer file label then
truncated (shortened).

**Gates (16:9).** V: 0 blockers · 0 majors. T: PASS first time.

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams, titles kept short so none wrap in
portrait. First render on the enlarged portrait components (Part 7): GATE T PASS first time. S06
sub-line shortened after frame review.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 4:23 (263.2s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:06 (65.8s) | 0 blockers · 0 majors (clean cut) | PASS |

**B01 correction never fired (found during Part 9's review).** The trigger was `"typing."`; the
writer matches words without punctuation, so the correction was silently skipped and the frame read
"The redo was typing." Trigger set to `"typing"` → `"checking"`, B01 re-rendered, master rebuilt
(GATE V 0/0, GATE T PASS); verified on frame.

**Non-blocking lint (accepted, as on Parts 1–7):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

# Process notes — Measure Before You Tune (both cuts)

**Status:** reviewed and signed off by Rishabh
**Channel:** claude-hai · **Resolution:** 3840×2160 (16:9) / 2160×3840 (9:16)
**Last updated:** 2026-11-20
**Drive:** https://drive.google.com/drive/folders/1lopNexZi4Dq6w49QvXoyxA_Vlbk94DHG

Build log for `research-assistant-part-10` (16:9) and `research-assistant-part-10-short` (9:16).
Chronological; append-only — add dated entries, don't rewrite history.

## 2026-11-20 — beat sheet → both cuts at true 4K

**Source.** The Stage 3 doc (Part 3B, Steps 7–12; Stage 3 Wrap-Up) and the 6 Nov 16–20 commits
(`57ef997`..`578d8cd`). Build-log framing, first person; no course or reference mentioned; no credit
line. Part 9 (3A) is referenced, not repeated. Greeting "Hello" (slug
pick; Parts 7–9 were Ciao, Hallo, Olá); outro `HaiTitleOutro`. Built in parallel with Part 9 (another
session); nothing of Part 9's or the shared components was touched.

**Claude's role.** As Rishabh stated it: he brainstormed each step with Claude and wrote the code;
Claude helped with error handling, tests and logic checks. The relevance judgments were Claude's, at
his request to save time, and he rechecked them; Claude also designed the variants. Spoken in B02 and
B10 (Short S03); B10 shows the file's `judged_by` line. Credit beats B02, B10, B14, S01 and S03 were
reworded to this and re-rendered.

**GATE L.** Every beat maps to an existing composition: `AgenticPatternDiagram` (×11),
`ClaudeCodeFile` (×4) and the bookends. `ReqBars` was considered for the results beat (B11) and
rejected: it renders every value as a rounded "%" (MRR 0.89 would read "89%") and colours the whole
second series in the accent. No new components. LOGO LAW: `claude-01.svg` copied from
`icons/logos/claude/` into `runtime/remotion/public/logos/` (new file; the OpenSearch mark was already
there).

**Executable evidence.** Real files at the week's commits, trims labelled:
`src/services/opensearch/query.py` @57ef997, `src/routers/search.py` @653b3d6,
`tests/test_search_api.py` @784559c, `eval/search_judgments.json` @3435e46.

**Audio.** Kokoro `af_sarah`; 1.0 s hold per beat. Code-card highlights cued from faster-whisper word
times, all inside the 10 s composition (gotcha 7): B03 1.6 s, B06 5.9 s, B08 3.5 s, B10 1.2 s.

**Visual QC (16:9).** Read every beat at 15/50/85%. Fixed: **B01's correction never fired** —
`triggerWords: "eye."` can't match because the writer strips punctuation before matching; now
`eye` → `numbers` and the 85% frame reads "Tune search by numbers." (now gotcha 9; Part 8's B01 has the
same defect). B03 and B10 code cards clipped at line 17 (trimmed to 16 lines, still marked with …);
B04 chip sub-line overflow and `lte` reading as "Ite" (now ≤ / <); B06 filename label truncated; B07,
B09, B12, B14 logo/sub-lines crowding card edges (cards instead of pills, shorter subs).

**Gates (16:9).** V: 0 blockers · 0 majors. T: first run failed §8.9 on B08's title "Lock The Contract
In" (read as truncated) — retitled "Lock The Contract"; PASS.

**Short.** Purpose-authored 9:16 sheet (8 beats), all diagrams. Visual QC: S03 bottom pill crowded
(card instead), S06 sub near the pill edge (shortened). GATE T failed §8.1 on S05 (a 48 px run < 72 px
floor — the thin "→" in "RAG 0.6 → 0.4"); reworded to "RAG fell to 0.4 / from 0.6"; PASS. Gate V on the
clean cut (gotcha 4) then found S02's title "Judged Queries" crossing the left safe edge (the serif
J's tail) — retitled "Queries, Judged"; 0 blockers · 0 majors.

**Final specs:**

| Cut | Resolution | Duration | Gate V | Gate T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 5:29 (329.4s) | 0 blockers · 0 majors | PASS |
| 9:16 | 2160×3840 | 1:13 (73.0s) | 0 blockers · 0 majors (clean cut) | PASS |

**Non-blocking lint (accepted, as on Parts 1–9):** OUTRO LAW wants `ClaudeTitleOutro` — no, it
hardcodes @NikBearBrown; `remotion` carries 100% of beats — the cap is archival guidance. Remotion
4.0.535 installed, 4.0.550 available — not upgraded (shared toolkit change).

# FACTCHECK — agentic-pipeline-week-5

Status: **GATE F OPEN — pending author sign-off (2026-10-26).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository**: `githubbss/runway-risk-scorer-Agentic-Pipeline`,
commit `5a6f4c3` "Sprint 5: embedding dedup + full pipeline to scorer (P2 gate holds)",
files `dedup/dedup_signals.py`, `run_pipeline.py`, `data/extracted/signals.json`,
`data/deduped/signals.json`.

**What was run.** `python run_pipeline.py data/deduped/signals.json` was executed
(stdlib only, no network). Its output reproduces B04 line for line.
**What was NOT run.** `dedup_signals.py` (needs sentence-transformers + model download).
Its effect was checked from the saved files instead: 3 signals in, 3 out, no `merged_from`.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, the repo source, or a local run. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta"; SPRINT 5 · DEDUP & SCORER | ✅ VERIFIED | `metadata.hello` = B00 `greeting`; commit `5a6f4c3` subject |
| 2 | B00 / B01 | "If five outlets report the same funding round, my system would count five events" / "three sources … counted as three" | ✅ VERIFIED (as hypothetical) | Reworded 2026-10-26 at the author's request: B00 now frames it as what *would* happen. The repo's data has no duplicates (3 in, 3 out, no `merged_from`), and B01 was already framed as "if". The code does count unmerged duplicates separately, so the risk is real |
| 3 | B02 / B03 | Dedup uses embeddings + cosine similarity | ✅ VERIFIED | `SentenceTransformer("all-MiniLM-L6-v2")`, `util.cos_sim` |
| 4 | B03 | Threshold `sim >= 0.80` AND same company → merge | ✅ VERIFIED | `SIM_THRESHOLD = 0.80`; `sim >= threshold and company_id == company_id` |
| 5 | B03 | Keep the highest-confidence one; record `merged_from` provenance | ✅ VERIFIED | `best = max(group, key=score)`; `rep["merged_from"] = [signal_id …]` |
| 6 | B03 | "That's what catches 'raised 2B' and 'closes 2 billion round' as the same thing" | 📝 NOTE | The method is designed to do this, but the pair was **never tested** in the repo, and its similarity score is unmeasured. Holds as an illustration, not as a result |
| 7 | B02 / B04 / BVDT | "Gather, extract, dedup, score — the whole pipeline running end to end, for the first time" | 📝 NOTE | `run_pipeline.py` starts from the already-deduped file ("signals already fetched/extracted/deduped"). The stages run as separate commands and are chained by files, not by one orchestrated run. Fair as "wired together"; "ran end to end" overstates slightly |
| 8 | B04 | Output: Total 3 · Validated 0 · HELD 3 · HALT-AWAITING-HUMAN | ✅ VERIFIED | **Reproduced by running** `run_pipeline.py data/deduped/signals.json` on 2026-10-26 |
| 9 | B05 | Only human-validated signals are scored; the rest are held | ✅ VERIFIED | `validated = [s … if s.get("validated_by")]`; returns before scoring when none validated |
| 10 | B05 | Code pane | ✅ VERIFIED | Faithful abridgement of `is_validated` split + HALT path |
| 11 | BOUT | "Next week: hardening it, and writing down honestly what it does and doesn't do" | ⚠️ AUTHOR-ATTESTED | Forward-looking plan |
| 12 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro` (hardcodes `@NikBearBrown`, ignores `handle`). Swapped to `HaiTitleOutro`, as in week 4 |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-10-26.
- BVDT `artifactLines`: rewritten as fuller sentences to clear Gate V `underfill` (45% < 55%)
  before the draft, per the author's instruction to fix underfill up front. **No narration changed;
  audio not regenerated. No claims added.** Line 1 ↔ row 2; line 2 ↔ rows 3–4; line 3 ↔ row 7
  ("wired" rather than "runs", which matches the code); line 4 ↔ rows 8–9.
- B00 narration + `command` + `output[1]`: "saw five events" → "would count five events" (hypothetical, matches the data).
  Author requested 2026-10-26. B00 audio regenerated (19.86 s) and the beat re-rendered.
  Pre-check result: all 9 beats 0 BLOCKER / 0 MAJOR on clean frames (40% + 80% of each beat).

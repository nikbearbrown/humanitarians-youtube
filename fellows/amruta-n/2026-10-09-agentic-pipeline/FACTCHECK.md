# FACTCHECK — agentic-pipeline-week-4

Status: **GATE F OPEN — pending author sign-off (2026-10-23).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository** — `githubbss/runway-risk-scorer-Agentic-Pipeline`,
commit `04b1122` "Sprint 4: local Llama extraction via Ollama + quality comparison vs Groq API",
files `extract/extract_signals_local.py`, `extract/SPRINT4_COMPARISON.md`, and the
Sprint 3 cloud output `data/extracted/signals.json`.

**What was NOT done.** Neither extractor was executed (no Ollama, no Groq key used). The
local llama3.2 results exist only as prose in `SPRINT4_COMPARISON.md` — no
`local_signals.json` was saved to `data/extracted/` — so B04's local-model numbers are
**author-attested**. The cloud numbers ARE reproduced from the saved file.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet or the repo source/data. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta"; SPRINT 4 · LOCAL MODEL | ✅ VERIFIED | `metadata.hello` = B00 `greeting`; commit `04b1122` subject |
| 2 | B00 / B01 / B02 | Last week's cloud AI "cost money" / "paid cloud model … costs money per call" | 📝 NOTE | `SPRINT4_COMPARISON.md` says "paid per call", but the Sprint 3 docstring says Groq was used on its **free tier — no cost**. Generically true of cloud APIs; for *this* project the Sprint 3 run may have cost $0. Author's call — narration left unchanged |
| 3 | B00 / B01 | Cloud sends data to someone else's servers; local keeps it on the laptop | ✅ VERIFIED | Comparison table: "data sent to provider" vs "nothing leaves the machine" |
| 4 | B02 | Free local Llama through Ollama; no internet, no API key, no cost | ✅ VERIFIED | `ChatOllama(model="llama3.2")`; docstring "no API, no key, no internet, no cost" |
| 5 | B02 / B03 | Same code, same headlines, swap only the model — "one line changes" | ✅ VERIFIED · 📝 NOTE | `SYSTEM` prompt and `ExtractedSignal` fields identical (descriptions slightly shortened); `extract_one` logic identical. 📝 It is a separate file, and `build_extractor` changes a few lines (import, key check removed, `ChatGroq`→`ChatOllama`) — "one line" is fair shorthand for the model call |
| 6 | B03 | Model extracts, never decides; every signal waits for a human (`validated_by = None`) | ✅ VERIFIED | `enriched["validated_by"] = None  # P2: still needs a human` |
| 7 | B04 | Cloud: "OpenAI safety employee resigns" → `executive_change`, conf 70 | ✅ VERIFIED | `data/extracted/signals.json`, `extraction_model: groq:openai/gpt-oss-20b` |
| 8 | B04 | Cloud: vague "super intelligence" headline → `news_mention`, conf 20 | ✅ VERIFIED | Same file |
| 9 | B04 | Local: resigns headline → `funding_layoff`, conf 0 — not a schema type | ⚠️ AUTHOR-ATTESTED · ✅ | Numbers from `SPRINT4_COMPARISON.md` only. That `funding_layoff` is not in the type list is ✅ verified against the schema description |
| 10 | B04 | Local: vague headline → `news_mention`, conf 0 | ⚠️ AUTHOR-ATTESTED | `SPRINT4_COMPARISON.md` |
| 11 | B05 | Did not tune the local model to win; finding written down plainly | ✅ VERIFIED | `SPRINT4_COMPARISON.md` "The honest trade-off" + decision section |
| 12 | B05 | "A bigger local model might close the gap, at the cost of more memory" | ✅ VERIFIED | "llama3.1:8b would likely close much of the gap at the cost of more RAM" — stated as a hypothesis, as in the reel |
| 13 | B05 pane | Decision: keep API as primary; local for cost/privacy runs | ✅ VERIFIED | Comparison doc "Decision for this project" |
| 14 | — | (not claimed) cloud model identity | 📝 NOTE | Cloud model is `openai/gpt-oss-20b` on Groq, not Llama. The reel says "free local Llama" (true) and never calls the cloud model Llama — nothing on screen is wrong |
| 15 | BOUT | "Next week, I start connecting these structured signals back into the scorer" | ⚠️ AUTHOR-ATTESTED | Forward-looking plan; not in the repo |
| 16 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline` (OUTRO-LOCK.md). Swapped to `HaiTitleOutro` (real props) so the card matches `metadata.channel` — same fix as weeks 2–3 |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-10-23.
- BVDT `artifactLines`: rewritten as fuller sentences to clear Gate V `underfill` (45% < 55%).
  Author approved 2026-10-26. **No narration changed; audio not regenerated. No claims added.**
  Line 1 ↔ rows 2–5; line 2 ↔ row 5; line 3 ↔ rows 3, 9–10 (no numbers); line 4 ↔ rows 11, 13.

# FACTCHECK — agentic-pipeline-week-3

Status: **GATE F OPEN — pending author sign-off (2026-10-04).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository** — `githubbss/runway-risk-scorer-Agentic-Pipeline`,
commit `fa32b3c` "Sprint 3: LangChain + Groq LLM extraction (raw -> typed signals,
human gate retained)", file `extract/extract_signals.py` (the only file in that commit).

**What was NOT done.** The extractor was not executed: it needs a live Groq API key
and network, and nothing was installed or called. Reading the repo's `data/` output
files was also not done in this session. So B04's real-run output (types and
confidence numbers) is **author-attested**, not reproduced.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet or the repo source. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta"; SPRINT 3 · LLM EXTRACTION | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim; commit `fa32b3c` subject + module docstring "Sprint 3: LLM extraction" |
| 2 | B00 / B01 | Gathered headlines arrive tagged generically as "news mention" | ✅ VERIFIED | Docstring: "The agent (Sprint 2) gathers RAW signals — a headline tagged 'news_mention'" |
| 3 | B02 | "I wired this with LangChain, which forces the model to return clean, typed fields" | ✅ VERIFIED | `ChatGroq(...).with_structured_output(ExtractedSignal)` — LangChain structured output bound to a pydantic model |
| 4 | B02 / B03 | Extracts type, amount, date, confidence, one line of reasoning | ✅ VERIFIED | `ExtractedSignal` fields: `signal_type`, `amount_usd`, `occurred_date`, `confidence`, `reasoning` — exact match to the B03 pane |
| 5 | B03 | Shown schema pane | 📝 NOTE | Faithful but abridged: the real fields carry `Field(description=...)`, and the type list is given in a description, not an enum. `signal_type` is a plain `str`, so the model *could* return an unlisted type. Pane does not claim otherwise |
| 6 | B03 | "a confidence score from zero to a hundred" | 📝 NOTE | Stated in the field description and prompt; **not enforced** (`confidence: int`, no `ge=0, le=100`). True as instructed, not as validated |
| 7 | B03 | Prompt rule: never invent an amount or date not in the headline; unsure → low confidence | ✅ VERIFIED | `SYSTEM`: "Never invent an amount or a date that isn't in the text"; vague → `news_mention` + "low confidence" |
| 8 | B02 / B05 | "The model does not score risk. It does not decide the signal is true" | ✅ VERIFIED · 📝 NOTE | No risk scoring or validation in the module. 📝 But `extract_one()` writes the model's confidence into the record's **`score`** field (`enriched["score"] = result.confidence`). It's a confidence, not a risk score — but a downstream reader of `score` could confuse the two. Not a reel error; a repo observation |
| 9 | B03 / B05 | Every output stays `validated_by = None` — UNVALIDATED | ✅ VERIFIED | `enriched["validated_by"] = None  # P2: STILL needs a human`; per-item print "still UNVALIDATED — a human must confirm, P2" |
| 10 | B04 | "OpenAI safety employee resigns" → `executive_change`, confidence 70 | ⚠️ AUTHOR-ATTESTED | Live Groq run; not reproduced (see header). The type is in the allowed list |
| 11 | B04 | "super intelligence" headline → `news_mention`, confidence 20 | ⚠️ AUTHOR-ATTESTED | Same. Consistent with the prompt's vague→`news_mention`+low-confidence rule |
| 12 | B04 | Shown output pane | 📝 NOTE | Formatted, not verbatim: the real print line is `-> type=… value=… date=… conf=…` followed by `reasoning:` and `validated_by:` lines. Nothing false |
| 13 | BOUT | "Next week, I run this on a model that lives entirely on my own machine" | ✅ VERIFIED | Docstring: "Sprint 4 ('local Llama via Ollama') then becomes a clean comparison" |
| 14 | — | (not claimed in reel) model identity | 📝 NOTE | Docstring says "Llama, served free by Groq", but the code calls `model="openai/gpt-oss-20b"` and tags `extraction_model="groq:openai/gpt-oss-20b"`. The reel never names the model, so nothing on screen is wrong — but Sprint 4's "same model family, API vs. local" framing won't hold unless this is reconciled |
| 15 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline` (OUTRO-LOCK.md). Swapped to `HaiTitleOutro` (real `handle`/`subline` props) so the card matches `metadata.channel` — same fix as week 2 |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Author approved 2026-10-05.

Two beats edited to clear Gate V MAJORs found on marker-free frames (the draft's
18 `edge-bleed` BLOCKERs are its own burned-in markers and masked these). Author
approved both on 2026-10-05. **No narration changed; audio not regenerated.**

| Beat | Defect measured | Change | Claims affected |
|---|---|---|---|
| B05 | `low-contrast` 0.29 < 0.30 | Every line began with `#`, so `ClaudeCodeBeat` greyed the whole pane. The two thesis lines had their `# ` removed — **wording character-identical** — so they render in ink | **None** |
| BVDT | `underfill` 45–46% < 55% | The same four claims rewritten as fuller sentences (140–145 chars) so each wraps to two lines. B04's attested 70/20 figures deliberately kept off the card | **None added.** Line 1 ↔ rows 3–4; line 2 ↔ rows 3, 7; line 3 ↔ rows 10–11 (no numbers); line 4 ↔ row 9 |

Verified after the edit: **0 BLOCKER / 0 MAJOR** on 18 marker-free frames
(2 per beat, at 40% and 80%) extracted from the `media/` renders.

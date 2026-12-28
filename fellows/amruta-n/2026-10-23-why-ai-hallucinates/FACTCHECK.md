# FACTCHECK — why-ai-hallucinates

Status: **GATE F OPEN — pending author sign-off (2026-11-03).**

Checked by Claude against `beat_sheet.json` (verbatim props + narration). The reel makes
**no numeric claims**. Its claims are conceptual: how language models generate text and why
that produces confident fabrications. Checked against well-established ML literature from
Claude's own knowledge (no sources were fetched; nothing was installed or executed).

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Standard, well-established ML fact or plainly true statement. |
| ⚠️ AUTHOR-ATTESTED | Illustrative analogy offered by the author; not a measured fact. |
| 📝 NOTE | Holds as a simplification, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta" | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim |
| 2 | B00 | Asked for a citation, an AI can produce a perfect-looking but non-existent paper | ✅ VERIFIED | Widely documented: fabricated references in LLM output, including court filings with invented case citations (*Mata v. Avianca*, S.D.N.Y. 2023) |
| 3 | B01 | A language model predicts the next likely word rather than looking facts up | ✅ VERIFIED | Definition of autoregressive LM pretraining (next-token prediction). 📝 Applies to a bare model; tool/RAG setups *can* look things up, but the reel is about the model itself |
| 4 | B01 | "trained to sound right, not to be right" | 📝 NOTE | Accurate for pretraining (likelihood of text, not truth). Post-training (RLHF, factuality tuning) does partly reward correctness. Kalai et al., *Why Language Models Hallucinate* (OpenAI, 2025) also argue that evaluations which reward guessing over "I don't know" encourage bluffing. Holds as a simplification |
| 5 | B02 | The improviser who must keep talking and is never allowed to say "I don't know" | ⚠️ AUTHOR-ATTESTED | Analogy. Consistent with row 4: training and grading rarely reward abstaining |
| 6 | B03 | The model has no separate fact-checker inside measuring "am I sure this is true?" | 📝 NOTE | True that there is no dedicated truth-checking module and that sampling does not consult one. 📝 Research finds models carry *some* internal signal of uncertainty that can be probed (Kadavath et al., *Language Models (Mostly) Know What They Know*, 2022). That signal is not used by default to stop generation, so the reel's practical claim holds; "no idea it's wrong" (B00) is a strong phrasing |
| 7 | B03 | The confident tone reflects fluency, not truth; fluent-true and fluent-false read the same | ✅ VERIFIED | Surface confidence of the wording is not calibrated to correctness; this is the core finding behind hallucination studies |
| 8 | B04 | Medical, legal and financial answers come in the same assured voice whether known or guessed | ✅ VERIFIED | Follows from row 7; documented in legal (row 2) and medical-QA evaluations |
| 9 | BVDT | Hallucination isn't a glitch that can be fully patched out; it's a side effect of how the models work | ✅ VERIFIED | Consistent with Kalai et al. 2025 (hallucinations arise statistically from pretraining) and with theoretical results that a calibrated LM must hallucinate at some rate (Kalai & Vempala, 2024). Rates can be *reduced* (retrieval, abstention); the reel says "fully" |
| 10 | BVDT / BHTF | Treat confident output as a draft; verify what matters against a real database, document or person | ✅ VERIFIED | Advice, not a factual claim; standard guidance |
| 11 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro`, as siblings `model-drift`, `data-leakage` and `accuracy-paradox` use |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-11-03.
- BVDT `artifactLines` lengthened to full sentences (125–144 chars) so the card clears the 55%
  fill check (short single-line items underfilled at 45% on earlier reels). Each line keeps its
  claim: line 1 ↔ rows 2–3, line 2 ↔ row 7, line 3 ↔ row 6, line 4 ↔ row 10.
  No narration changed; no claims added.
- B03 `code` prop: three comment lines turned into real pseudo-code (`next_word = most_likely(context)`,
  `is_true = None  # never computed`, `tone = fluency(text)  # NOT truth(text)`) so the pane passes
  the contrast check (an all-comment pane rendered grey and failed at 0.30 on agentic week 6).
  Same claims as rows 6–7. No narration changed.

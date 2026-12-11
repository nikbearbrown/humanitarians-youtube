# 2026-11-07 - How Does Token Pricing Work in AI APIs? (STEM/AI explainer)

**Week covered:** 2026-11-07 - 2026-11-13

**Video:** `HowDoesTokenPricingWork_AishwaryaPatil110726.mp4` (16:9). No short was made.

**YouTube:** Not yet published.

## What it explains

- **What a token is:** a chunk of text (a word, part of a word, a space or punctuation) from a fixed vocabulary, usually built by merging the most frequent character pairs. OpenAI's English rule of thumb is about 4 characters, or three quarters of a word.
- **How models count them:**
  - Input is everything you send: the system prompt, the conversation so far, and files.
  - Output is everything the model writes back, including its reasoning on models that reason first.
  - Counts depend on the tokenizer; Anthropic says its newer one can use up to 35% more tokens for the same text.
- **Why output costs more:** on Anthropic's current Claude models, an output token costs 5× an input token. The model reads a prompt in one parallel pass but writes one token at a time, with a pass for each. Providers don't publish their cost formulas.
- **Estimating the cost:**
  - In generic units (input 1, output 5), 2,000 input tokens plus 500 output tokens cost 2,000 + 2,500 units.
  - Output is a fifth of the tokens but more than half the cost.
  - Prompt caching and batch requests lower the bill.

---

## The built reel

| | |
|---|---|
| 16:9 master | 3840×2160, 24fps, 186.89s |
| beats | 8: 4 Remotion bookends (B00A, B00, B05, B06) and 4 Manim content beats (B01-B04) |
| voice | Kokoro `af_bella` |
| build | 8 of 8 beats filled |
| gates | GATE P: `PEDAGOGY.md` signed `VERDICT: PASS` (2026-12-10) · GATE F: `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` · GATE L: clean · GATE A/W/B: clean on all four Manim scenes · GATE V: 16 frames, 0 BLOCKER, 2 MAJOR |

---

## Figure → beat map

| Beat | Act | Scene | Duration | What it argues |
|---|---|---|---|---|
| B00A | Intro | `ClaudeComposerAsk` | 15.08s | Presenter summary: what an API charges for, why a reply costs more, how to estimate a bill |
| B00 | Intro | `ClaudeComposerAsk` | 21.33s | Cold open: the same sentence can take up to 15× the tokens in another language (2023 study) |
| B01 | Method | `B01_WhatIsAToken` | 26.56s | A sentence splits into tokens; frequent pairs merge; common versus rare words; rule of thumb |
| B02 | Method | `B02_InputAndOutput` | 33.64s | What counts as input and output; reasoning billed as output; tokenizers count differently |
| B03 | Method | `B03_WhyOutputCostsMore` | 29.99s | 1 : 5 per token; one parallel pass to read, one pass per token to write |
| B04 | Example | `B04_EstimatingCost` | 38.24s | Token bar to cost bar: output 20% of tokens, ~56% of cost; caching and batch |
| B05 | Handoff | `ClaudeComposerAsk` | 15.74s | Your turn: count one prompt, estimate a thousand runs, see which side dominates |
| B06 | Outro | `ClaudeTitleOutro` | 6.31s | Title restate: "you pay more for what comes back" |

The Manim scenes are in [scenes.py](./scenes.py).

## Things not to get wrong

1. **B04 uses generic units, not prices.** It doesn't name a model or show a dollar figure, so it can't go out of date or read as a price quote. This was changed at review.
2. **The 5× ratio is scoped to "Anthropic's current Claude models"** (pricing page, November 2026). The video doesn't claim every provider uses it.
3. **The reason output costs more is explained by how the model runs,** and the narration says providers don't publish cost formulas.
4. **The 15× figure is "up to",** from Petrov et al. (NeurIPS 2023), with no language singled out.
5. **OpenAI's 4-characters rule is attributed** and called a rule of thumb, for English only.
6. **Caching is "a fraction" of the input price,** not 10%, because cache-read multipliers differ by model.
7. **The token splits on screen are illustrative** and labelled that way. "100 vs up to 135" illustrates Anthropic's ~1–1.35× tokenizer range.
8. **The composer screens show the template's "Fable 5 · High" label.**

See [PEDAGOGY.md](./PEDAGOGY.md) for the evidence table and [FACTCHECK.md](./FACTCHECK.md) for the claim-by-claim check.

## Known defects

From the build's Gate V report (2 MAJOR, no BLOCKERs). Approved at review:

- **Underfill:** B06, twice (13%). This is the shared outro template.
- **Period tokens:** the "." at the end of B01's sentence and B03's answer shows as a small dot that can be confused with the "·" marking a space.
- **B03:** the "pass" labels sit close to the yellow card below them. The layout audit passed, so nothing overlaps.

## Files

- [README.md](./README.md): this page.
- [NARRATION.md](./NARRATION.md): the approved narration, one paragraph per beat.
- [beat_sheet.json](./beat_sheet.json): the edit: 8 beats, narration, scene per beat, measured audio durations.
- [scenes.py](./scenes.py): the four Manim content scenes (B01-B04).
- [PEDAGOGY.md](./PEDAGOGY.md): act structure, evidence table, friction protected, `VERDICT: PASS`.
- [FACTCHECK.md](./FACTCHECK.md), [SHOTLIST.md](./SHOTLIST.md), [PROMPTS.md](./PROMPTS.md): the Gate F paperwork.

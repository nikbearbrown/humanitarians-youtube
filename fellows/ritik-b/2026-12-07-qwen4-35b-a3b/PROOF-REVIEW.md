# Feedback: "Qwen4-35B-A3B, Is 35B Really 57B?" — Ritik B., film 15

PROOF-1 (before audio). Each beat's narration + on-screen props is treated as the frame; reveal timings are read
from the pattern code (`ReelFramework` heading p 0.02–0.12, rows p 0.14 + 0.11·i → 0.32 + 0.11·i, keepNote p 0.76–0.94;
`BlipLadder` heading p 0.02–0.10, bars p 0.11 + 0.095·i → 0.36 + 0.095·i, exception p 0.80–0.94; `Stage` spark p 0–0.06;
`ReelExecSummary` roadmap cards p ≈ 0.54 / 0.62 / 0.71; `ClaudeComposerAsk` types 0.6–2.1 s, output lines from ≈ 3.0 s).
Facts verified 2026-12-13 against downloaded primary sources: `config.json`, the model card (HF createdAt Dec 3, 2026)
and its benchmark chart, the 33 safetensors headers (read by HTTP range request: 1,466 tensors, 56,823,261,843
parameters), `modeling_qwen4_moe.py` in transformers, the Hugging Face launch post, and the Qwen3.8-Flash-Next card.
Cut v1 = `lead_week15_sheets.py` first draft (11 beats, 476 words, est 165.1 s).

## v1 — first pass

**Verdict:** unlisted-until-fixed. 12/12. Production gate FAIL.
This film attempts a files-first audit of a 35B-named MoE whose weight files hold 56.8B, and mostly delivers it, but
two numbers are voiced before the frame carries them (B05 "the card's three", B06 "two thousand forty-eight"), and
B02's first row is voiced right at the legibility threshold.

### Rubric
| Criterion | What it means | This cut |
|---|---|---|
| Explicit framework | Structure shown before examples | **2** — B01's three cards (Read the config · Compute the cost · Check the claim) land at ≈ 7–10 s, before the first example (B02); each step is voiced as its card lands. |
| Reusable rubric | Viewer can apply the axes to a new case | **2** — model-agnostic cards ("weights follow what's stored; compute and cache follow what runs"); every body beat's spark names its step. |
| Worked example | One case walked through live | **2** — B03: every tensor in 33 files summed → decoder 35.04B + n-gram 20.48B (128 × 1,250,028 × 128) + MTP 0.86B + vision 0.45B = 56.82B. B05: 8 of 256 experts × 40 layers + shared + router = 1.15B → + attention, gates, head = 3.32B → + input embedding = 3.83B. B06: cache bytes per token, both ways. |
| Falsifiability / edge | Stress-tested against a counterexample | **2** — B06 tests the card's "drastically reduced cache" against the code (sparse attention reads ≤ 2,048 tokens but `cache.update` stores every token; the cut is the 10-of-40 layer mix); B07 holds the launch post's "comparable to the much larger Flash-Next" beside all 12 panels (6 wins, 6 losses) and the dense 27B (10–1–1). |
| Active task | Structured CTA, not "ask Claude" | **2** — B09: copyable prompt (n-gram table on GPU vs in CPU memory, 8K and 128K, peak memory + tokens/s) with GOOD / FLAG outcomes on screen; tests the card's own "no extra compute or accelerator memory" sentence. |
| Friction | Viewer must resolve a tension | **2** — B04 puts two published numbers side by side (card 3B, launch post ≈3.8B) and asks "is one of them wrong?" before any count; B05 settles it from the weight files, with the answer ("both are right") voiced with the exception (p ≈ 0.89). |

### Production gate — FAIL
- **Legibility at the moment of assertion — FAIL (2 frames) + 1 borderline.**
  - B05: "That's the card's three" is voiced at p ≈ 0.66; the card's 3B is only in the exception (p 0.80).
  - B06: "each query reads two thousand forty-eight tokens" is voiced at p ≈ 0.62–0.72; 2,048 is only in the exception (p 0.80).
  - B02 (borderline): "Forty layers" voiced at p 0.26; row 0 is ≈ 67 % in.
- **Sources on screen — PASS.** Every beat carries `source` / the ask's running line; computed rows and bars say "computed"; B03/B05/B06 subs carry the arithmetic.
- **Side-by-side at comparisons — PASS.** B03 name vs decoder vs + table vs files (all four bars from p 0.65); B04 card vs launch post (both rows from p 0.43); B05 three cumulative bars against the 3B reference line; B06 all-40 vs 10 layers vs indexer; B07 rival, wins, losses, 27B co-visible from p 0.65.

### Do X next
1. [EDIT] B05 — heading "Card: 3B · launch post: 3.8B — count it", so both published numbers are on screen from p 0.10.
2. [EDIT] B06 — put "picks ≤ 2,048 tokens per query" in bar 3's sub (up from p 0.30), so 2,048 is on screen when voiced.
3. [EDIT] B02 — "First, forty layers": row 0 lands at p ≈ 0.28, ≥ 70 % in.

### What works
The parameter count comes from the files, not the card: 1,466 tensor shapes summed, split by name into decoder,
n-gram table, MTP and vision. The 3B-vs-3.8B tension is real (card vs launch post) and resolves cleanly by counting —
neither source is wrong. The cache beat reads the code (`cache.update` then indexer top-k) rather than the card's
adjective, and B07 reads the whole chart, not the sentence.

## v2 — after fixes (this is the cut that goes to audio)

**Verdict:** clear-for-public. **12/12.** Production gate **PASS**.
This film attempts a files-first audit of Qwen4-35B-A3B and delivers it: the rubric lands before the first example,
every body beat names the step it applies, and every number is on screen, with its source, when it is voiced.

### Rubric
Unchanged from v1 (2 / 2 / 2 / 2 / 2 / 2): the fixes touched timing, not structure.

### Production gate — PASS
- **Legibility — PASS.** B00: "thirty-five" and "fifty-six point eight" are in the typed command (≈ 0.6–2.1 s) as they are voiced. B01: each step voiced as its card lands (p 0.59 / 0.68 / 0.76). B02: rows voiced at p 0.28 / 0.44 / 0.70 / 0.93 (each ≥ 70 % in). B03: decoder voiced p 0.31 (bar 2's sub from 0.21), table p 0.56, MTP + vision p 0.69, "more than a third" with the exception (p 0.85). B04: rows at p 0.35 / 0.53 / 0.79, "guess first" with the keepNote. B05: both published numbers in the heading from p 0.10; bars voiced at p 0.38 / 0.57 / 0.78; "both are right" with the exception. B06: bars at p 0.30 / 0.40 / 0.49; 2,048 in bar 3's sub from p 0.30; "caches all of them" with the exception (p 0.82). B07: rows at p 0.31 / 0.51 / 0.55 / 0.76; "comparable holds" with the keepNote. B08 lines up within ≈ 1.5 s. Values print with one decimal (3.32 shows "3.3", 0.63 shows "0.6"); subs carry the exact figures.
- **Sources on screen — PASS.** As v1.
- **Side-by-side at comparisons — PASS.** As v1.

### The problem (residual)
- Unit nit: B06 narration says "gigabytes"; the screen says GiB. Accepted — the on-screen unit is the precise one.
- The card's "2B MTP" vs 0.86B in the MTP tensors: the files' figure is shown (B03 bar 4's sub); the film does not argue the card's rounding, since MTP can reuse the main embedding and output head.
- B07 rests on one benchmark run per model with no error bars; the verdict says lab-only. Four of the twelve panels are cited from Artificial Analysis and one from the Mercor leaderboard (card footnotes); Work360 is Qwen's own benchmark.

### Do X next
- After audio: confirm the measured runtime (est 2:45). Over 1:30 is fine for this series; no trimming for length.

**PROOF-1 result: 12/12 (gate FAIL) → 12/12 (gate PASS). Cleared for audio.**

### After audio (measured)
Measured **159.06 s (2:39.1), 11 beats** — am_onyx ran faster than the estimate (165.5 s); no trims (over 1:30 is fine for
this series). Reveal timings are proportional to each beat's length, so the v2 sync reads above still hold.

## PROOF-2 (rendered frames, both cuts)

**Verdict:** ship at 12/12. GATE V 0 BLOCKER / 0 MAJOR in both cuts (22 frames each), first pass. Clip lengths match the
audio in both cuts. Frames read against the narration (both contact sheets, plus B08–B10 pulled from each master):
- **Legibility — PASS.** 16:9: every ReelFramework label fits its column (longest DENSE 27B / EXPERTS / CONTEXT,
  all ≤ 9 characters) and none runs into its detail; BlipLadder subs wrap to ≤ 3 lines and stay readable; B03's bars end
  at 35.0 / 35.0 / 55.5 / 56.8 against the 35B reference line, B05's at 1.1 / 3.3 / 3.8 against 3B, B06's at 80.0 / 20.0
  / 0.6. 9:16: no clipping; rows stack label-over-detail; verdict, handoff and outro all inside the safe area.
- **Sources on screen — PASS.** Every frame carries its source footer; B03/B05 exceptions say "computed"; B06's bars carry their arithmetic in the subs.
- **Side-by-side — PASS.** B03 (name / decoder / + table / files), B04 (card vs launch post), B05 (three cumulative bars),
  B06 (40 vs 10 layers vs indexer), B07 (all four rows + keepNote) are co-visible in the end frames of both cuts.
- Note (accepted, no re-render): B06's axis note ("GiB at 1,048,576 tokens, BF16 (computed)") is cut off with an
  ellipsis in both cuts; every bar's sub carries its own arithmetic and unit, so the figures stay sourced.
- Note: B05's bars print one decimal ("3.3", "3.8"); the subs and exception carry 3.32B / 3.83B, matching the narration.

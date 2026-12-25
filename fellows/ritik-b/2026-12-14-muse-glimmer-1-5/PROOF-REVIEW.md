# Feedback: "Muse Glimmer 1.5, 1M Tokens on 24 GB?" — Ritik B., film 16

PROOF-1 (before audio). Each beat's narration + on-screen props is treated as the frame; reveal timings are read
from the pattern code (`ReelFramework` heading p 0.02–0.12, rows p 0.14 + 0.11·i → 0.32 + 0.11·i, keepNote p 0.76–0.94;
`BlipLadder` heading p 0.02–0.10, bars p 0.11 + 0.095·i → 0.36 + 0.095·i, exception p 0.80–0.94; `Stage` spark p 0–0.06;
`ReelExecSummary` roadmap cards p ≈ 0.54 / 0.62 / 0.71; `ClaudeComposerAsk` types 0.6–2.1 s, output lines from ≈ 3.0 s).
Facts verified 2026-12-20 against downloaded primary sources: `config.json`, the model card (HF createdAt Dec 10, 2026)
and its benchmark table, the 12 safetensors headers (read by HTTP range request: 1,436 tensors, 29,776,626,688
parameters), `GETTING_STARTED.md`, the NVFP4 repo's file sizes (17.401 GB, vision included), the NVFP4 drafter's
`config.json` and file size (1.870 GB), and the Hub's safetensors metadata for Muse Glimmer 1.0 (29,776,626,688).
Cut v1 = `lead_week16_sheets.py` first draft (12 beats, 540 words, est 187.1 s).

## v1 — first pass

**Verdict:** unlisted-until-fixed. 12/12. Production gate FAIL.
This film attempts a byte-level audit of a dense 30B sold for 24 GB hardware with a 1M context, and mostly delivers
it, but three beats voice numbers before the frame carries them (B04 row 0, B06 bars 0–1 and its caveat, B08 rows 0
and 2), and at est 3:07 it runs past the 3-minute Shorts cap for the 9:16 cut.

### Rubric
| Criterion | What it means | This cut |
|---|---|---|
| Explicit framework | Structure shown before examples | **2** — B01's three cards (Read the config · Compute the cost · Check the claim) land at ≈ 7–9 s, before the first example (B02); each step is voiced as its card lands. |
| Reusable rubric | Viewer can apply the axes to a new case | **2** — model-agnostic cards ("weights follow what's stored; the cache follows what each layer keeps"); every body beat's spark names its step. |
| Worked example | One case walked through live | **2** — B03: every tensor in 12 files summed → feed-forward 20.73B → + attention and gates 25.16B → + embeddings and head 27.85B → + vision 29.78B, equal to Glimmer 1.0 to the parameter. B05: cache bytes per token, 52 layers vs 13, 16-bit vs NVFP4 (4.5 bits). B06: weights + drafter + cache = 23.28 GB. |
| Falsifiability / edge | Stress-tested against a counterexample | **2** — B06 names what would break the 24 GB claim (activations and the runtime, untested on paper); B07 holds "shorter reasoning traces" against the card's own token counts (shorter than rivals, 2.5× longer than 1.0); B08 holds the 25-of-26 scoreboard against per-token and per-task compute (8×, ~2.6×). |
| Active task | Structured CTA, not "ask Claude" | **2** — B10: copyable prompt (4-bit + drafter on a 24 GB card, context at 128K / 512K / 1M, peak memory + tokens/s) with GOOD / FLAG outcomes on screen; tests the card's own 24/32 GB sentence. |
| Friction | Viewer must resolve a tension | **2** — B04 lays out the card's 24 GB claim, the 17.40 GB weights and the 1.87 GB drafter, then asks "add a million-token cache: still under 24?" before any count; B05–B06 settle it. |

### Production gate — FAIL
- **Legibility at the moment of assertion — FAIL (3 beats).**
  - B04: "optimized for twenty-four and thirty-two" voiced at p ≈ 0.24; row 0 is ≈ 60 % in.
  - B06: "seventeen point four" at p ≈ 0.10 and "nineteen point three" at p ≈ 0.31, before bars 0–1 land; "before activations" at p ≈ 0.64, before the exception (p 0.80).
  - B08: "twenty-five of twenty-six" at p ≈ 0.11 (row 0 lands p 0.27); "dense" at p ≈ 0.30 (row 2 lands p 0.49).
- **Sources on screen — PASS.** Every beat carries `source` / the ask's running line; computed bars and rows say "computed"; B03/B05/B06 subs carry the arithmetic.
- **Side-by-side at comparisons — PASS.** B03 four cumulative bars against the card's ~29.6B line; B05 all-52 vs 13 global (16-bit, 4-bit) vs local; B06 three cumulative bars against the 24 GB line; B07 four token counts against Glimmer 1.5's line; B08 wins, losses, per-token and per-task co-visible from p 0.65.

### Do X next
1. [EDIT] B04 — open with "in three published facts. First, …" so row 0 is voiced at p ≈ 0.32.
2. [EDIT] B06 — open with where the figures come from ("from the sizes of Meta's files and the cache we just counted"); move the caveat to the end ("…because all of that is before activations and the runtime itself").
3. [EDIT] B08 — open with "from the card's own table, both models at the same effort setting"; "Now the cost." before "dense".
4. [TRIM] Cut ≈ 10 words elsewhere (B02 RoPE clause, B03, B05, B07, B09, B10) so the cut stays under 3:00.

### What works
The size claim is checked to the parameter: 1,436 tensor shapes summed, split by name into feed-forward, attention,
gates, embeddings and vision, then matched against Glimmer 1.0's Hub count. The memory question is answered in bytes
from the config (13 global layers × 2 KV heads × 128) and the card's own KV-cache format, not from a marketing line,
and the drafter's config is read to confirm its cache stays bounded (5 sliding-window layers). B07 and B08 test the
card's adjectives against the card's own numbers.

## v2 — after fixes (this is the cut that goes to audio)

**Verdict:** clear-for-public. **12/12.** Production gate **PASS**.
This film attempts a byte-level audit of Muse Glimmer 1.5's 24 GB, 1M-token claim and delivers it: the rubric lands
before the first example, every body beat names the step it applies, and every number is on screen, with its source,
when it is voiced. 532 words, est 184.4 s.

### Rubric
Unchanged from v1 (2 / 2 / 2 / 2 / 2 / 2): the fixes touched timing and length, not structure.

### Production gate — PASS
- **Legibility — PASS.** B00: "thirty-billion", "four-bit", "twenty-four gigabyte" and "a million tokens" are in the typed command (≈ 0.6–2.1 s) as they are voiced. B01: each step voiced as its card lands (p 0.55 / 0.64 / 0.72). B02: rows voiced at p 0.32 / 0.48 / 0.63 / 0.83. B03: bars voiced at p 0.32 / 0.46 / 0.61 / 0.68; "same count" with the exception (p 0.92). B04: rows at p 0.32 / 0.54 / 0.74, "guess first" with the keepNote (p 0.83). B05: bars at p 0.37 / 0.58 / 0.67 / 0.89. B06: bars at p 0.33 / 0.44 / 0.56; caveat with the exception. B07: bars at p 0.30 / 0.41 / 0.51 / 0.70; "lower effort" with the exception. B08: rows at p 0.27 / 0.53 / 0.66 / 0.89. B09 lines up within ≈ 1.5 s. Values print with one decimal (0.08 shows "0.1", 23.28 shows "23.3"); subs carry the exact figures.
- **Sources on screen — PASS.** As v1.
- **Side-by-side at comparisons — PASS.** As v1.

## After audio

Kokoro `am_onyx` measured 179.58 s (2:59.6) for the 12 beats; the 9:16 sheet shares the same narration files. The
timing fractions above are word-proportional within each beat, so they hold at the measured durations.

## PROOF-2 — rendered frames (both cuts)

**Verdict:** clear-for-public. Both masters 179.58 s, audio mean −24.1 dB, all 12 clips match their beats, GATE V
24 frames each, 0 BLOCKER, 0 MAJOR. Read from both contact sheets plus end-of-beat stills for B08–B11.

- **16:9 — PASS.** Every ReelFramework label fits beside its detail (KV HEADS, PER TASK and DRAFTER included); every
  frame carries its source line; comparisons are co-visible (B03 four bars against the ~29.6B line, B05 four cache bars,
  B06 three bars against the 24 GB line, B07 four token counts, B08 all four rows with the keepNote). Bars print one
  decimal as planned (0.08 → "0.1", 23.28 → "23.3"). Verdict, handoff and outro read cleanly.
- **9:16 — PASS.** No clipping; stacked BlipLadder subs wrap inside their column; the verdict card, handoff box and
  outro title sit inside the safe area.
- **Nit, accepted:** the axis caption is cut with an ellipsis on B05 and B07 in both cuts and on B06 in 9:16 ("GB at
  1,048,576 tokens (c…", "K output tokens per task …", "line = 24…"). The same facts are in the heading, the bar subs
  and the source line of each frame, so nothing is lost. No fixes needed.

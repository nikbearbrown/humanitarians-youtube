# Feedback: "SenseNova-Loop-9B, Is 9B Really 14.6B?" — Ritik B., film 14

PROOF-1 (before audio). Each beat's narration + on-screen props is treated as the frame; reveal timings are read
from the pattern code (`ReelFramework` heading p 0.02–0.12, rows p 0.14 + 0.11·i → 0.32 + 0.11·i, keepNote p 0.76–0.94;
`BlipLadder` heading p 0.02–0.10, bars p 0.11 + 0.095·i → 0.36 + 0.095·i, exception p 0.80–0.94; `Stage` spark p 0–0.06;
`ReelExecSummary` roadmap cards p ≈ 0.54 / 0.62 / 0.71; `ClaudeComposerAsk` types 0.6–2.1 s, output lines from ≈ 3.0 s).
Facts verified 2026-12-06 against downloaded primary sources: `config.json`, the model card (released Nov 17, 2026) and its
two charts, `modeling_sensenova_loop.py`, and the 11 safetensors headers (read by HTTP range request: 857 tensors,
9,412,963,952 parameters; layers 4–27 = 5,192,817,408). Cut v1 = `lead_week14_sheets.py` first draft (11 beats, 397 words,
est 139.0 s).

## v1 — first pass

**Verdict:** unlisted-until-fixed. 12/12. Production gate FAIL.
This film attempts a config-first audit of a looped model and mostly delivers it, but B02 voices its first row before the
row is legible, and B06 checks the loop claim on the headline's own panel without showing whether the pattern holds on
the other three.

### Rubric
| Criterion | What it means | This cut |
|---|---|---|
| Explicit framework | Structure shown before examples | **2** — B01's three cards (Read the config · Compute the cost · Check the claim) land at ≈ 7–9 s, before the first example (B02); each step is voiced as its card lands (20 framing words first). |
| Reusable rubric | Viewer can apply the axes to a new case | **2** — model-agnostic cards; card 2 extends last week's ("weights follow what's stored; compute and cache follow what runs"), which a viewer can apply to any dense or MoE model. Every body beat's spark names its step. |
| Worked example | One case walked through live | **2** — B02: `start 4 · end 28 · eval_count 2` → layers 4–27 (from 0) → 4 + 24 × 2 + 4 = 56. B03: 9.41B summed from the weight files, + 5.19B for the second pass (24 × ≈216M) = 14.61B, landing on the card's ≈14.6B. B05: the cache bytes per token, both ways. |
| Falsifiability / edge | Stress-tested against a counterexample | **2** — B05 tests two predictions against the lab's memory table; B06 shows the lab's own chart turning down from 3 to 4 loops; B07 holds the "competitive with Qwen3.8-27B" sentence beside the full chart (2 wins, 1 tie, 2 losses, rival missing from 2 panels). |
| Active task | Structured CTA, not "ask Claude" | **2** — B09: copyable prompt (AWQ build beside a dense ~14B rival — match per-token compute, not the name — at 8K / 64K / 128K, memory + tokens/s + 20 coding tasks) with GOOD / FLAG outcomes on screen. |
| Friction | Viewer must resolve a tension | **2** — B04 ends on a question the viewer must answer before seeing evidence ("Does pass 2 reuse pass 1's KV cache — or keep its own? … Guess first", with the two options, 8 or 14, in the keepNote); B05 then gives the viewer the lab's table and both predictions to match themselves before the narration names the winner (p ≈ 0.8). |

### Production gate — FAIL
- **Legibility at the moment of assertion — FAIL (1 frame).** B02: "every fourth uses full attention" is voiced at p ≈ 0.18–0.26; row 0 (STORED, which carries it) fades in p 0.14 → 0.32 and is under ≈ 40 % opacity until p ≈ 0.22.
- **Sources on screen — PASS.** Every beat carries `source` / the ask's running line; every ReelFramework row stating a number has a receipt; computed rows say "computed"; B03/B05/B06 subs carry the arithmetic.
- **Side-by-side at comparisons — PASS.** B03 name vs stored vs per-token (all three bars from p 0.46); B05 lab table vs both predictions (from p 0.55, ≈ 7 s); B06 1–4 loops with the claim in the heading; B07 claim (heading) + quoted / wins / loses / missing rows co-visible from p 0.65 (≈ 5.5 s).

### The problem
B02's first row trails the voice by a fraction of a second — small, but the series' own rule is evidence before voice.
And B06, as written, invites the cherry-pick objection: it audits the Workbuddy-office panel (the source of the
headline +16.93 %) and says nothing about the other three.

### Do X next
1. [EDIT] B02 — open with a 5-word framing clause ("…, the file every open model ships") so "every fourth uses full attention" lands at p ≈ 0.27–0.35, when row 0 is ≈ 80 % in.
2. [EDIT] B06 — add the cross-panel figure computed from the chart's own labels: loop 2 brings 79.7 / 75.8 / 55.5 / 98.9 % of each task's best gain (LiveCodeBench V6 / AIDABench data-viz / AIDABench-QA / Workbuddy-office). Put "All 4 tasks: loop 2 brings 56–99 % of the best gain" in the exception and voice it last (p ≥ 0.8), so the beat's conclusion is not one-panel.
3. [EDIT] B06 — fold "That's relative" into the heading and the first sentence ("… sixteen point nine three percent, relative"); put "76.10 = +16.93 % relative" in bar 3's sub so the relative/points distinction is on screen as it is voiced.

### What works
Both worked steps come from files, not prose: the 56 from `config.json` + `execution_plan()`, and the 14.6B rebuilt from
the weight-file headers. The predict-then-check in B04 → B05 uses the lab's own memory table as the referee, and the
modeling code's docstring ("cache states are independent per visit") as the receipt. B07 reads the whole chart, not the
sentence.

## v2 — after fixes (this is the cut that goes to audio)

**Verdict:** clear-for-public. **12/12.** Production gate **PASS**.
This film attempts a config-first audit of a looped model and delivers it: the rubric lands before the first example,
every body beat names the step it applies, and every number is on screen, with its source, when it is voiced.

### Rubric
Unchanged from v1 (2 / 2 / 2 / 2 / 2 / 2): the fixes touched timing and evidence scope, not structure. B06 is now
stronger evidence for falsifiability: the beat's claim ("loop two brings most of the gain") holds across all four of the
lab's panels, and the lab's own chart still supplies the counterexample (two tasks fall from 3 to 4 loops).

### Production gate — PASS
- **Legibility — PASS.** B00: "stores 32 layers but runs 56" leads the typed command (on screen ≈ 0.9 s, voiced ≈ 1.2–3 s); "fourteen point six" with output line 2 (≈ 3.4 s). B01: each step voiced as its card lands. B02: rows 0–3 each ≥ 70 % in when voiced (p ≈ 0.27 / 0.37 / 0.75 / 0.88). B03: "nine point four one" voiced at p ≈ 0.40–0.52, in the heading from p 0.10 and bar 2's sub from p 0.21; "fourteen point six one" with the exception (p 0.80). B04: rows at p 0.14 / 0.25 / 0.36, voiced p ≈ 0.10–0.40 (row 0: number also in the heading's frame) / 0.40–0.64 / 0.64–1.0. B05: "+5 GiB" in the heading from p 0.10; the three bars voiced in order after each starts growing; the code quote with the exception. B06: claim + "relative" in the heading; loop 2 / 3 / 4 voiced as their bars grow; "all four tasks" with the exception. B07: each row voiced after it starts (p 0.14 / 0.25 / 0.36 / 0.47), the tally with the keepNote (p 0.76). B08 lines up within ≈ 1.5 s. Values print with one decimal (5.25 shows "5.3"; its sub says 5.25 GiB).
- **Sources on screen — PASS.** As v1; B06's 56–99 % figure is labelled as all four panels of the Loop Scaling chart in the beat's source line.
- **Side-by-side at comparisons — PASS.** As v1.

### The problem (residual)
- Unit nit: B04/B05 narration says "gigabytes"; the screen and the lab's table say GiB (B05) and GB (B04, the card's own unit for the weights). Accepted — the on-screen unit is the precise one.
- B05 shows the lab's table is *consistent* with one cache per visit; the table's figures are approximate ("~10", "~15"), so the beat says "fits", and the proof is the modeling code, which the exception quotes.
- B07's verdict ("competitive, on the lab's numbers") rests on one benchmark run per model, with no error bars; the verdict beat says lab-only.

### Do X next
- After audio: confirm the measured runtime (est 2:21). Over 1:30 is fine for this series; no trimming for length.

**PROOF-1 result: 12/12 (gate FAIL) → 12/12 (gate PASS). Cleared for audio.**

### After audio (measured)
Measured **134.88 s (2:14.9), 11 beats** — am_onyx ran faster than the estimate (141.4 s); no trims (over 1:30 is fine for
this series). Reveal timings are proportional to each beat's length, so the v2 sync reads above still hold.

## PROOF-2 (rendered frames, both cuts)

**Verdict:** ship at 12/12. GATE V 0 BLOCKER / 0 MAJOR in both cuts (22 frames each), first pass. Clip lengths match the
audio in both cuts. Frames read against the narration (both contact sheets, plus B08–B10 pulled from each master):
- **Legibility — PASS.** 16:9: every ReelFramework label fits its column (longest STREAMS / WEIGHTS / COMPUTE / MISSING,
  all ≤ 7 characters) and none runs into its detail; BlipLadder subs wrap to ≤ 3 lines and stay readable; B06's bars read
  65.1 / 76.0 / 76.1 / 74.2 with the reference line at the 1-loop baseline. 9:16: no clipping; the B05 sub with the cache
  arithmetic wraps cleanly; verdict, handoff and outro all inside the safe area.
- **Sources on screen — PASS.** Every frame carries its source footer; computed rows show "computed"; B05's code quote and
  B06's all-four-tasks figure are in the exceptions, up as they are voiced.
- **Side-by-side — PASS.** B03 (9.0 / 9.4 / 14.6), B05 (5.0 vs 3.0 vs 5.3), B06 (1–4 loops), B07 (all four rows + tally)
  are co-visible in the end frames of both cuts.
- Note: B05's bar prints "5.3" (one decimal); its sub says 5.25 GiB, matching the narration.

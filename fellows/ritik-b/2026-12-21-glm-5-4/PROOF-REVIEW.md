# Feedback: "GLM-5.4, Is the Second Loop Free?" — Ritik B., film 17

PROOF-1 (before audio). Each beat's narration + on-screen props is treated as the frame; reveal timings are read
from the pattern code (`ReelFramework` heading p 0.02–0.12, rows p 0.14 + 0.11·i → 0.32 + 0.11·i, keepNote p 0.76–0.94;
`BlipLadder` heading p 0.02–0.10, bars p 0.11 + 0.095·i → 0.36 + 0.095·i, exception p 0.80–0.94; `Stage` spark p 0–0.06;
`ReelExecSummary` roadmap cards p ≈ 0.54 / 0.62 / 0.71; `ClaudeComposerAsk` types 0.6–2.1 s, output lines from ≈ 3.0 s).
Facts verified 2026-12-26 against downloaded primary sources: `config.json`, the model card (HF createdAt Dec 1, 2026), the
142 GLM-5.4-FP8 safetensors headers (read by HTTP range request), the Hub's count for GLM-5.3, Z.ai's docs page and its two
result images, TokenSpeed's `glm_loop.py`, the SGLang cookbook, and the Kimi K3.1 Pro and DeepSeek-V4.1-Flash cards.
Cut v1 = `lead_week17_sheets.py` first draft (12 beats, 558 words, est 193.2 s).

## v1 — first pass

**Verdict:** unlisted-until-fixed. 12/12. Production gate FAIL.
This film counts a loop transformer's three bills (weights, compute, cache) and mostly delivers it, but four beats voice a
line before its row has landed (B02, B05, B07, B08), and at est 3:13 it runs past 3 minutes.

### Rubric
| Criterion | What it means | This cut |
|---|---|---|
| Explicit framework | Structure shown before examples | **2** — B01's three cards (Read the config · Compute the cost · Check the claim) land before the first example (B02); each step is voiced as its card lands. |
| Reusable rubric | Viewer can apply the axes to a new case | **2** — "a loop has three bills: weights, compute and cache" works for any loop model, and the handoff applies it to one. |
| Worked example | One case walked through live | **2** — B03: every tensor in 142 files summed, less vision and gates = GLM-5.3's count exactly. B04: 40.30B → 54.48B weights per token. B06: 78 × 1,152 bytes × 1,048,576 tokens, then + a full set vs + a 128-token window. |
| Falsifiability / edge | Stress-tested against a counterexample | **2** — B06 checks the cache claim against serving code; B07 says the gains are shown at 30B only; B08 sets "2T-3T" beside its one chart, where a model of GLM's own size nearly ties it. |
| Active task | Structured CTA, not "ask Claude" | **2** — B10: copyable prompt that counts the three bills for another loop model, asking for the config field or code line behind each answer, with GOOD / FLAG outcomes. |
| Friction | Viewer must resolve a tension | **2** — B05: the last loop model audited kept a full cache per pass; the viewer guesses what GLM's second pass adds before B06 counts it. |

### Production gate — FAIL
- **Legibility at the moment of assertion — FAIL (4 beats).** B02 "a prelude" at p ≈ 0.23 (row lands 0.27) and "the loop" at
  0.36 (0.38); B05 weights and compute recapped at 0.11 and 0.17, before their rows; B07 "all five" at 0.79 (exception
  0.80); B08 "Kimi" at 0.37 (0.38).
- **Sources on screen — PASS.** Every beat carries `source` / the ask's running line; computed figures say "computed".
- **Side-by-side at comparisons — PASS.** B03 GLM-5.3 vs GLM-5.4 vs 28 added layers; B04 one pass vs two vs SGLang's count;
  B06 one pass vs a full second set vs GLM-5.4; B07 both test pairs; B08 all four rows from p 0.65.

### Do X next
1. [EDIT] B02 — add "Count the layers." before the prelude.
2. [EDIT] B05 — open by saying what the cache is, then recap weights and compute.
3. [EDIT] B07, B08 — shorten B07's last line; "The only evidence given is one win-rate chart."
4. [TRIM] B00, B03, B04, B07, B08, B10 — bring the cut to about 3:00.

### What works
The weights claim is settled to the parameter: GLM-5.4's text model minus its two gates equals GLM-5.3. The cache claim is
checked in bytes and then in code, and it reverses what the series found in its last loop model, so the prediction beat is a
real one.

## v2 — after fixes (this is the cut that goes to audio)

**Verdict:** clear-for-public. **12/12.** Production gate **PASS**. 530 words, est 183.8 s.

### Rubric
Unchanged from v1 (2 / 2 / 2 / 2 / 2 / 2): the fixes touched timing and length, not structure.

### Production gate — PASS
- **Legibility — PASS.** Every row, bar and exception named in B02–B08 is voiced after it has landed (checked with
  `_authoring/cue.py`); B01's steps are voiced as their cards land (p 0.54 / 0.62 / 0.71). Bars print one decimal
  (753.33 → "753.3"); subs carry the exact figures.
- **Sources on screen — PASS.** As v1.
- **Side-by-side at comparisons — PASS.** As v1.

## PROOF-2 — rendered frames (both cuts)

**Verdict:** clear-for-public. Both masters 172.12 s (2:52.1), all 12 clips match their beats, GATE V 24 frames each,
0 BLOCKER, 0 MAJOR. Read from both contact sheets plus late-beat stills for B08–B11.

- **16:9 — PASS.** Every ReelFramework label fits beside its detail (EVIDENCE and DEEPSEEK included); every body frame
  carries its source line; B03, B04, B06 and B07 show all their bars together; verdict, handoff and outro read cleanly.
- **9:16 — PASS.** No clipping; bar subs wrap inside their column; the verdict card, handoff box and outro title sit inside
  the safe area.
- No fixes needed.

# Week of 2026-11-30

Two videos this week:

1. [SenseNova-Loop-9B, Is 9B Really 14.6B?](#sensenova-loop-9b-is-9b-really-146b)
2. [Week 14 Progress: SenseNova-Loop-9B and Jung AI](#week-14-progress-sensenova-loop-9b-and-jung-ai)

---

## SenseNova-Loop-9B, Is 9B Really 14.6B?

- **Status:** complete — both masters built, frame QC done in both orientations; GATE P signed off by Ritik B.
- **Video (16:9):** [sensenova-loop-9b-169.mp4](https://drive.google.com/file/d/1psroU_ridWtjQQPQdkhEbraFqSX0jqEm/view)
- **Video (9:16):** [sensenova-loop-9b-916.mp4](https://drive.google.com/file/d/18g1RXIc3yN2b3TqLX2HKiupuKlvL6bAY/view)
- **Playlist / chapter:** Fellows Research
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 2:14.9 (134.88s), 11 beats
- **Resolution:** 3840×2160 (16:9) **and** 2160×3840 (9:16) — two masters, same content, same audio
- **Beat sheets:** [`beat_sheet.json`](beat_sheet.json) · [`beat_sheet-916.json`](beat_sheet-916.json)

### What the video teaches

SenseNova-Loop-9B (SenseNova, released November 17, 2026) is an open multimodal model that reuses its middle layers:
32 decoder layers are stored, and layers 4–27 run twice for every token. The reel runs the series' three-step audit —
**read the config, compute the cost, check each claim against its evidence** — one step per beat:

- **Read the config.** `config.json` has 32 decoder layers, three linear-attention layers then one full-attention layer,
  repeated. `loop_settings` says `start 4`, `end 28`, `eval_count 2`; the model code's `execution_plan()` turns that into
  `range(4) + range(4, 28) × 2 + range(28, 32)`. Counting from 0, layers 4–27 run twice: 4 + 24 × 2 + 4 = **56 layer
  visits per token from 32 stored**. Inside the loop, `mhc` gives each layer two residual streams, mixed by a 2 × 2 matrix
  normalised with 20 Sinkhorn iterations.
- **Compute the cost.** Summing the tensor shapes in the 11 weight files gives **9.41B parameters stored**
  (9,412,963,952). Layers 4–27 hold 5.19B (about 216M each), and they run a second time: 9.41 + 5.19 = **14.61B per
  token**, which matches the card's "approximately 14.6B inference-equivalent parameters". The tension: the loop saves
  weights (about 4.9 GB at 4-bit) but not compute (56 layer visits instead of 32, 1.75× the decoder work). The reel then
  asks the viewer to predict whether it saves KV-cache memory.
- **Check the claim.** The lab's memory table grows about 5 GiB from 64K to 256K tokens with an 8-bit KV cache. With 4
  KV heads × 256 dimensions, one cache per full-attention layer (8) predicts 3.0 GiB; one per visit (14) predicts 5.25 GiB.
  The table fits 14, and the model code says so outright: "cache states are independent per visit". Looping saves
  weights, not cache. The lab's Loop Scaling chart (1–4 loops, trained to match) is up to +16.93% relative on
  Workbuddy-office, but on all four tasks the second loop brings most of the gain (56–99% of each task's best), and two of
  the four tasks get worse from 3 loops to 4. "Competitive with Qwen3.8-27B": the text quotes three benchmarks; the full
  chart adds a GAIA win (69.90 vs 66.99) and a τ³-Banking loss (30.93 vs 36.08), and leaves that rival out of the
  Terminal-Bench and BIRD panels — 2 wins, 1 tie, 2 losses where both appear.

The verdict scores the claims by evidence type: the loop is **verified** (config + code), 14.61B per token is
**computed** from the weight files, one cache per visit is **consistent** with the lab's table and stated in the code,
and the loop-scaling gains and the 27B comparison are **lab-only** (one chart each, no error bars). The handoff gives a
runnable test against a dense ~14B model — match per-token compute, not the 9B name — at three context lengths, with what
a good and a flagged result look like.

Three things need care, and the reel handles them on screen:

- **9B, 9.41B or 14.6B.** "9B" is the name; 9.41B is what the weight files hold (embeddings 1.02B, untied output head
  1.02B, vision encoder 0.46B, decoder 6.92B); 14.61B adds the second pass. The reel shows all three, each labelled.
- **Relative vs points.** The card's +16.93% is relative (65.08 → 76.10); the bars show points.
- **"Fits", not "proves".** The memory table's figures are approximate, so the reel says the table *fits* 14 caches; the
  proof is the modeling code.

### Sources

- SenseNova — *SenseNova-Loop-9B* model card (released Nov 17, 2026) ·
  [huggingface.co/sensenova/SenseNova-Loop-9B](https://huggingface.co/sensenova/SenseNova-Loop-9B) — 32 / 56 layer
  executions, approximately 9B / 14.6B inference-equivalent parameters, two-stream mHC with 20 Sinkhorn iterations,
  4.9 GB at 4-bit, the Low-Memory Deployment table, the Loop Scaling chart (LiveCodeBench V6 63.22 → 68.34,
  AIDABench-data-viz 65.15 → 70.72, AIDABench-QA 61.95 → 65.93 → 65.04, Workbuddy-office 65.08 → 75.98 → 76.10 →
  74.16) and the release benchmark chart (NL2Repo 41.36 vs 44.60, AIDABench 65.31 vs 65.01, AutomationBench 36.67 vs
  36.67, GAIA 69.90 vs 66.99, τ³-Banking 30.93 vs 36.08 against Qwen3.8-27B)
- SenseNova-Loop-9B `config.json` ·
  [config.json](https://huggingface.co/sensenova/SenseNova-Loop-9B/blob/main/config.json) — `num_hidden_layers 32`,
  `layer_types`, `loop_settings` (`start 4`, `end 28`, `eval_count 2`), `mhc` (`streams 2`, `iterations 20`),
  `num_key_value_heads 4`, `head_dim 256`
- SenseNova-Loop-9B modeling code ·
  [modeling_sensenova_loop.py](https://huggingface.co/sensenova/SenseNova-Loop-9B/blob/main/modeling_sensenova_loop.py)
  — `execution_plan()`, `MHCRouter` (Sinkhorn-normalised stream mixing), `_VisitCache` ("cache states are independent per
  visit")
- SenseNova-Loop-9B weight files ·
  [11 safetensors shards](https://huggingface.co/sensenova/SenseNova-Loop-9B/tree/main) — headers read for the parameter
  count: 857 tensors, 9,412,963,952 parameters; layers 4–27 5,192,817,408

### Quality gates

| Gate | 16:9 | 9:16 |
|---|---|---|
| GATE L — beat-sheet lint | ✅ clean | ✅ clean |
| PROOF self-review (before render) | 12/12 · production gate PASS (first pass 12/12, gate FAIL) | same |
| Clip lengths vs measured audio | ✅ all 11 clips match their beats | ✅ all 11 clips match their beats |
| GATE V — final frame check | ✅ clean — 22 frames, 0 BLOCKER, 0 MAJOR | ✅ clean — 22 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — labels fit, sources in every frame, comparisons co-visible; no fixes needed | ✅ PASS — no clipping; verdict, handoff and outro inside the safe area; no fixes needed |
| GATE P — narration | ✅ signed off — Ritik B. | ✅ same |

### Build

Toolkit-only: every beat uses an existing brutalist.art pattern that already has a registered 9:16 twin
(`ClaudeComposerAsk`, `ReelExecSummary`, `ReelFramework`, `BlipLadder`, `ClaudeVerdictArtifact`, `ClaudeTitleOutro`),
so the reel builds with **no new scene code**. It was self-reviewed against PROOF before any audio was generated. The
portrait sheet is the landscape sheet with `aspect_ratio: "9:16"` and a `916` suffix on every pattern, emitted from the
same beat list, and both cuts share one set of narration files, so they cannot drift. The `.mp4` masters are not in this
repo — they are linked at the top.

```bash
# in a brutalist.art clone, with each sheet copied into its own reel folder as beat_sheet.json
python3 runtime/scripts/generate_audio_kokoro.py <reel>          # Kokoro am_onyx — the clock
python3 runtime/scripts/remotion_scenes.py <reel>                # --scale=2 -> 4K
python3 runtime/scripts/compile.py <reel> --height 2160          # 9:16 twin: --height 3840
python3 runtime/qc/final_frame_check.py <reel>                   # GATE V
```

---

## Week 14 Progress: SenseNova-Loop-9B and Jung AI

- **Status:** complete — 16:9 master built, frame QC done; GATE P signed off by Ritik B.
- **Video (16:9):** [week14-progress-169.mp4](https://drive.google.com/file/d/12cq74jbgtTS9_f1HFnaIk7_ZXdWRktnM/view)
- **Playlist / chapter:** Weekly progress updates
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 0:54.1 (54.06s), 6 beats
- **Resolution:** 3840×2160 (16:9)
- **Beat sheet:** [`beat_sheet-week14-progress.json`](beat_sheet-week14-progress.json)

### What the video covers

The week's progress update, about a minute long: what shipped (the SenseNova-Loop-9B explainer as two 4K masters with
identical audio, 2:14.9, eleven beats on six toolkit patterns, no new scene code), how it was checked (the card, the
config, the modeling code and the 11 weight-file headers, which rebuilt the card's 14.6B as 14.61B; PROOF 12/12 with
the production gate passing before audio; GATE V clean in both cuts), and a review of the Jung AI repository before
working on it: what it does (scores brand copy against the 12 Jungian archetypes and labels it Single, Mixed or
Confused), what its own scale test measured (61 of 61 requests completed, but the top archetype held in 8 of 12 texts
over three runs and the label in only 5), and where to start, from the repo's own open items: repeatability, then
calibration against human brand strategists, then the v2 web interface, which is designed but not built.

### Sources

- This week's explainer: [`beat_sheet.json`](beat_sheet.json) and the SenseNova-Loop-9B section above — measured
  narration, PROOF self-review, clip-length check and frame-check results from its build, in both orientations
- Jung AI — repository README ("Where it stands", "Open questions") ·
  [github.com/nikbearbrown/jung-ai](https://github.com/nikbearbrown/jung-ai)
- Jung AI — scale test results (61 requests, 0 failed; top archetype stable in 8 of 12 texts, label in 5 of 12) ·
  [scale_test_results.md](https://github.com/nikbearbrown/jung-ai/blob/main/assignments/04-scale-and-intelligence/scale_test_results.md)

### Quality gates

| Gate | 16:9 |
|---|---|
| GATE L — beat-sheet lint | ✅ clean |
| PROOF self-review (before render) | production gate PASS (2 edits before audio) |
| Clip lengths vs measured audio | ✅ all 6 clips match their beats |
| GATE V — final frame check | ✅ clean — 12 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — contact sheet read; labels fit, sources in every frame |
| GATE P — narration | ✅ signed off — Ritik B. |

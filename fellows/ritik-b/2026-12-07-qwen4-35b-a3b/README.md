# Week of 2026-12-07

Two videos this week:

1. [Qwen4-35B-A3B, Is 35B Really 57B?](#qwen4-35b-a3b-is-35b-really-57b)
2. [Week 15 Progress: Qwen4-35B-A3B and Jung AI](#week-15-progress-qwen4-35b-a3b-and-jung-ai)

---

## Qwen4-35B-A3B, Is 35B Really 57B?

- **Status:** complete — both masters built, frame QC done in both orientations; GATE P signed off by Ritik B.
- **Video (16:9):** [qwen4-35b-a3b-169.mp4](https://drive.google.com/file/d/1l0x5U9qNAfBgJYg8xEMogORFb-VfbEIV/view)
- **Video (9:16):** [qwen4-35b-a3b-916.mp4](https://drive.google.com/file/d/1Af04jbYhasGhimMb8_z7AD5x0S421Pm7/view)
- **Playlist / chapter:** Fellows Research
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 2:39.1 (159.06s), 11 beats
- **Resolution:** 3840×2160 (16:9) **and** 2160×3840 (9:16) — two masters, same content, same audio
- **Beat sheets:** [`beat_sheet.json`](beat_sheet.json) · [`beat_sheet-916.json`](beat_sheet-916.json)

### What the video teaches

Qwen4-35B-A3B (Qwen, on Hugging Face from December 3, 2026) is an open multimodal mixture-of-experts model. Its name
says 35B parameters with 3B active; its weight files hold 56.8B. The reel runs the series' three-step audit — **read the
config, compute the cost, check each claim against its evidence** — one step per beat:

- **Read the config.** `config.json` has 40 decoder layers in a repeating block of four: three Gated DeltaNet
  (linear-attention) layers, then one Qwen Sparse Attention layer, ten times. Every layer has 256 experts, 512 wide; each
  token uses 8 routed experts plus 1 shared. In the second layer sits a hashed n-gram table (`ngram_size 3`,
  `heads_per_ngram 8`): each token looks up 16 rows of 128 numbers, 8 for the last two tokens and 8 for the last three.
  Context is 1,048,576 tokens, and the attention layers keep 2 KV heads × 256.
- **Compute the cost.** Summing the tensor shapes in the 33 weight files gives **56.82B parameters** (56,823,261,843 in
  1,466 tensors): the decoder holds **35.04B** (32.21B of it routed experts), the n-gram table **20.48B** (128 shards ×
  1,250,028 rows × 128), the multi-token-prediction module 0.86B and the vision encoder 0.45B. So the name counts the
  decoder, and more than a third of the files (36%) sits outside it. The tension: the card says "3B activated" and Hugging
  Face's launch post says "~3.8B active". The reel asks the viewer whether one of them is wrong.
- **Check the claim.** Counting what one token runs through: 8 of 256 experts in all 40 layers, plus the shared expert and
  the router, is 1.15B; adding the DeltaNet and sparse-attention projections, the gated residual and the output head gives
  **3.32B**, which rounds to the card's 3B. Counting the 0.51B input-embedding table as well (one row is read per token)
  gives **3.83B**, the launch post's figure: both are right, and they count different things. The card's "drastically
  reduced cache footprint": at 1,048,576 tokens in BF16, a KV cache in all 40 layers would take 80 GiB; Qwen4 keeps one in
  10 layers, so 20 GiB, plus 0.63 GiB of indexer keys (one 128-number key per group of four tokens). The sparse attention
  reads at most 2,048 tokens per query, but the modeling code stores every token's keys and values (`cache.update`, then
  the indexer's top-k), so the saving comes from the layer mix, not from the sparse reads. Hugging Face calls the model
  "comparable to the much larger Qwen 3.8 Flash Next" (125B with 6B activated): on the card's 12 benchmark panels it wins
  6 and loses 6, the biggest gap on FrontierCode-AA (16.1 vs 27.1); against the dense Qwen3.8-27B it wins 10, ties 1
  (Chartography) and loses 1 (GPQA, 86.9 vs 89.2).

The verdict scores the claims by evidence type: 56.82B in the files is **verified** (weight-file headers), 3.32B per token
(3.83B with the embedding) is **computed**, the cache cut coming from the layer mix is **consistent** with the config and
the code, and the benchmark comparisons are **lab-only** (one chart, one run per model). The handoff gives a runnable test
of the card's claim that the n-gram table adds no extra compute or accelerator memory: run the model with the table on the
GPU and then in CPU memory, at 8K and 128K context, with what a good and a flagged result look like.

Three things need care, and the reel handles them on screen:

- **35B, 35.04B or 56.82B.** "35B" is the name and matches the decoder (35.04B); 56.82B is everything in the files. The
  card itself lists "35B … plus 20B n-gram embedding and 2B MTP"; the MTP module's own tensors hold 0.86B (it can reuse
  the main embedding and output head), and the reel shows the files' figure.
- **3B or 3.8B.** Both are published; the difference is whether the input-embedding table counts as active.
- **Reads vs storage.** Sparse attention cuts what each query reads, not what the cache stores; the reel cites the code
  for this, not the card.

### Sources

- Qwen — *Qwen4-35B-A3B* model card (on Hugging Face from Dec 3, 2026) ·
  [huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) — "35B with 3B activated, plus 20B
  n-gram embedding and 2B MTP", the hidden layout, the efficiency claims, and the benchmark chart (12 panels against
  Qwen3.8-Flash-Next, Qwen3.8-27B and Inkling2 Mini; e.g. DeepSWE v1.1 61.8 / 58.7 / 42.2, FrontierCode-AA 2.0 16.1 /
  27.1 / 14.9, GPQA 86.9 / 91.7 / 89.2)
- Qwen4-35B-A3B `config.json` ·
  [config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json) — `layer_types`, `num_experts 256`,
  `num_experts_per_tok 8`, `moe_intermediate_size 512`, `ngram_size 3`, `heads_per_ngram 8`, `num_key_value_heads 2`,
  `head_dim 256`, `indexer_budget 2048`, `indexer_compress_ratio 4`, `max_position_embeddings 1048576`
- Qwen4-35B-A3B weight files ·
  [33 safetensors shards](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main) — headers read for the parameter count:
  1,466 tensors, 56,823,261,843 parameters (decoder 35,037,607,075; n-gram table 20,480,458,752; MTP 858,624,768;
  vision 446,571,248)
- transformers — *Qwen4-MoE* modeling code ·
  [modeling_qwen4_moe.py](https://github.com/huggingface/transformers/blob/main/src/transformers/models/qwen4_moe/modeling_qwen4_moe.py)
  — `Qwen4MoeTextAttention` (`cache.update`, then the indexer's top-k), `Qwen4MoeTextQSAIndexer` (one key per group of
  four tokens), `Qwen4MoeTextNGramEmbedding`, and the n-gram table kept out of `device_map` when it does not fit
- Hugging Face — *Qwen4-35B-A3B* launch post · [huggingface.co/blog/qwen4](https://huggingface.co/blog/qwen4) — "~3.8B
  active", the 16 PLE lookups per token, "comparable to the much larger Qwen 3.8 Flash Next"
- Qwen — *Qwen3.8-Flash-Next* model card · [huggingface.co/Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
  — "125B with 6B activated"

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

## Week 15 Progress: Qwen4-35B-A3B and Jung AI

- **Status:** complete — 16:9 master built, frame QC done; GATE P signed off by Ritik B.
- **Video (16:9):** [week15-progress-169.mp4](https://drive.google.com/file/d/1w9C-k80DzvOGvBsohRDsh_SkKkYDJFH_/view)
- **Playlist / chapter:** Weekly progress updates
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 0:59.1 (59.13s), 6 beats
- **Resolution:** 3840×2160 (16:9)
- **Beat sheet:** [`beat_sheet-week15-progress.json`](beat_sheet-week15-progress.json)

### What the video covers

The week's progress update, about a minute long: what shipped (the Qwen4-35B-A3B explainer as two 4K masters with
identical audio, 2:39.1, eleven beats on six toolkit patterns, no new scene code), how it was checked (the card, the
config, the transformers modeling code, the Hugging Face launch post and the 33 weight-file headers, which rebuilt
56.82B; PROOF 12/12 with the production gate passing before audio; GATE V in both cuts), what it found (the name counts
the 35.04B decoder, a 20.48B n-gram table sits outside it, and a token runs through 3.32B — 3.83B counting the input
embedding), and work on a plan proposal for Jung AI, building on last week's review of the repo: its scale test kept the
label in only 5 of 12 texts, and its open items are repeatability, calibration and the v2 web interface.

### Sources

- This week's explainer: [`beat_sheet.json`](beat_sheet.json) and the Qwen4-35B-A3B section above — measured
  narration, PROOF self-review, clip-length check and frame-check results from its build, in both orientations
- Jung AI — repository README ("Open questions": repeatability, calibration, the v2 web interface) ·
  [github.com/nikbearbrown/jung-ai](https://github.com/nikbearbrown/jung-ai)
- Jung AI — scale test results, from last week's review (label stable in 5 of 12 texts over three runs) ·
  [scale_test_results.md](https://github.com/nikbearbrown/jung-ai/blob/main/assignments/04-scale-and-intelligence/scale_test_results.md)

### Quality gates

| Gate | 16:9 |
|---|---|
| GATE L — beat-sheet lint | ✅ clean |
| PROOF self-review (before render) | production gate PASS (1 edit before audio) |
| Clip lengths vs measured audio | ✅ all 6 clips match their beats |
| GATE V — final frame check | ✅ clean — 12 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — contact sheet read; labels fit, sources in every frame |
| GATE P — narration | ✅ signed off — Ritik B. |

# Week of 2026-12-21

Two videos this week:

1. [GLM-5.4, Is the Second Loop Free?](#glm-54-is-the-second-loop-free)
2. [Week 17 Progress: GLM-5.4 and the Jung AI Quiz](#week-17-progress-glm-54-and-the-jung-ai-quiz)

---

## GLM-5.4, Is the Second Loop Free?

- **Status:** complete — both masters built, frame QC done in both orientations; GATE P signed off by Ritik B.
- **Video (16:9):** [glm-5-4-169.mp4](https://drive.google.com/file/d/169IGf49FVWsF3ayPb-v_sMS_eB8-4jNA/view)
- **Video (9:16):** [glm-5-4-916.mp4](https://drive.google.com/file/d/1Ind2AFcQ6s3eo8J6r488tkXAX9ysotGb/view)
- **Playlist / chapter:** Fellows Research
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 2:52.1 (172.12s), 12 beats
- **Resolution:** 3840×2160 (16:9) **and** 2160×3840 (9:16) — two masters, same content, same audio
- **Beat sheets:** [`beat_sheet.json`](beat_sheet.json) · [`beat_sheet-916.json`](beat_sheet-916.json)

### What the video teaches

GLM-5.4 (Z.ai, on Hugging Face from December 1, 2026) is Z.ai's first flagship built as a loop transformer: a group of
layers runs more than once on every token, with the same weights. Z.ai says the extra pass "only costs one sliding window
of KV cache" and calls the model "comparable to 2T-3T parameter models". The reel runs the series' three-step audit —
**read the config, compute the cost, check each claim against its evidence** — and counts the loop's three bills: weights,
compute and cache.

- **Read the config.** `config.json` stores 78 layers: a prelude of 26 (`loop_prelude_layers`), a loop of 28
  (`loop_layers`) run twice (`loop_cycles 2`), and a coda of 24 (`loop_coda_layers`). So 26 + 56 + 24 = 106 layer visits
  per token. The second pass gets its own cache for the last 128 tokens only (`loop_swa_window 128`).
- **Compute the cost: weights.** Summing the tensor shapes in the 142 FP8 weight files gives 753,985,860,610 parameters.
  Take away the new vision encoder (655,907,840) and the loop's two gates (12,290) and what is left is 753,329,940,480,
  exactly the Hub's count for GLM-5.3. So the loop adds **12,290 parameters**; storing 28 more layers would have added
  276.4B.
- **Compute the cost: compute.** One token runs through attention, 8 of 256 routed experts plus 1 shared expert, and the
  output head: 40.30B weights for one pass of all 78 layers. Running the 28 loop layers again adds 14.18B, for **54.48B —
  35% more work per token** (computed). SGLang's cookbook gives about 42B and about 56B.
- **Check the claim: cache.** The tension: SenseNova-Loop-9B, the loop model from the week of November 30, kept a full
  cache for every pass. Does GLM-5.4? Each layer stores 576 numbers a token (512 + 64), or 1,152 bytes in 16-bit. At
  1,048,576 tokens, 78 layers take 94.22 GB. A second full set for the 28 loop layers would make it 128.04 GB. A
  128-token window adds **4.1 MB** instead. TokenSpeed's serving code agrees: the second pass reads the first pass's cache
  at the positions the first pass picked, plus its own window.
- **Check the claim: quality.** Z.ai's with/without-loop test is on a 30B model with the same parameters and about 10% more
  training compute: GPQA-Diamond goes from 47.58 to 56.26, AIME25 from 19.17 to 30.42, and all five tests rise by 3.3 to
  11.3 points. Its page shows no such test at full size. "Comparable to 2T-3T" rests on one win-rate chart: against Kimi
  K3.1 Pro (2.8T) GLM-5.4 wins 41.8% and loses 31.3%; against DeepSeek-V4.1-Flash-1017 (a 552B backbone plus a 196B memory
  table, so about GLM's own size) it wins 36.6% and loses 33.2%. The chart names no tasks, no judge and no sample size.

The verdict scores the claims by evidence type: 12,290 extra parameters is **verified** (weight-file headers and the Hub's
count for GLM-5.3); 35% more compute is **computed**; about 4 MB of extra cache is **consistent** between the config, Z.ai's
description and the serving code; and the quality claims are **lab-only**. The second loop is cheap, not free. The handoff
gives a prompt that counts the same three bills for any loop model.

Three things need care, and the reel handles them on screen:

- **Which layers count as "active".** The 40.30B and 54.48B figures leave out the input embedding and the
  multi-token-prediction layer; SGLang's ~42B and ~56B are its own count, and the ratios are close (1.33× and 1.35×).
- **Cache figures are the attention cache only,** in 16-bit. The sparse-attention index keys are left out because they are
  the same with or without the loop. A served model can also store the cache in 8-bit, which halves every bar.
- **The 128-token window is per loop layer.** The first pass still keeps every token; only the second pass's own copy is
  short.

### Sources

- Z.ai — *GLM-5.4* model card (on Hugging Face from Dec 1, 2026) ·
  [huggingface.co/zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) — first Loop Transformer, "comparable to 2T-3T
  parameter models", and the architecture figure (prelude, two loop passes, coda, two-bank attention)
- GLM-5.4 `config.json` · [config.json](https://huggingface.co/zai-org/GLM-5.4/blob/main/config.json) —
  `num_hidden_layers 78`, `loop_prelude_layers 26`, `loop_layers 28`, `loop_cycles 2`, `loop_coda_layers 24`,
  `loop_swa_window 128`, `n_routed_experts 256`, `num_experts_per_tok 8`, `kv_lora_rank 512`, `qk_rope_head_dim 64`,
  `max_position_embeddings 1048576`
- GLM-5.4-FP8 weight files · [142 safetensors shards](https://huggingface.co/zai-org/GLM-5.4-FP8/tree/main) — headers read
  for the parameter count, leaving out quantization scales: 753,985,860,610 (decoder 743,377,019,904; prediction layer
  9,952,920,576; vision 655,907,840; loop gates 12,290)
- GLM-5.3 · [huggingface.co/zai-org/GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) — 753,329,940,480 parameters in the
  Hub's safetensors metadata
- Z.ai docs — *GLM-5.4* · [docs.z.ai/guides/llm/glm-5.4](https://docs.z.ai/guides/llm/glm-5.4) (same text as the
  [launch post](https://z.ai/blog/glm-5.4)) — the hybrid KV cache, the 30B with/without-loop table and the win-rate chart
- TokenSpeed — `glm_loop.py` ·
  [source](https://github.com/lightseekorg/tokenspeed/blob/main/python/tokenspeed/runtime/models/glm_loop.py) —
  `forward_repeat`: the second pass attends to the first pass's cache at its top-k positions plus its own window
- SGLang cookbook — *GLM-5.4* ·
  [GLM-5.4.mdx](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/GLM/GLM-5.4.mdx) — 106 layer
  slots, ~42B and ~56B active parameters, the 128-token window
- Moonshot AI — *Kimi K3.1 Pro* model card ·
  [huggingface.co/moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — 2.8T total parameters
- DeepSeek — *DeepSeek-V4.1-Flash* model card ·
  [huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) — 552B backbone,
  196B Engram memory

### Quality gates

| Gate | 16:9 | 9:16 |
|---|---|---|
| GATE L — beat-sheet lint | ✅ clean | ✅ clean |
| PROOF self-review (before render) | 12/12 · production gate PASS (first pass 12/12, gate FAIL) | same |
| Clip lengths vs measured audio | ✅ all 12 clips match their beats | ✅ all 12 clips match their beats |
| GATE V — final frame check | ✅ clean — 24 frames, 0 BLOCKER, 0 MAJOR | ✅ clean — 24 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — labels fit, sources in every frame, comparisons co-visible | ✅ PASS — no clipping; verdict, handoff and outro inside the safe area |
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

## Week 17 Progress: GLM-5.4 and the Jung AI Quiz

- **Status:** complete — 16:9 master built, frame QC done; GATE P signed off by Ritik B.
- **Video (16:9):** [week17-progress-169.mp4](https://drive.google.com/file/d/16TU5AHWCMZg92Z0UWSEbob6txz-S0YDe/view)
- **Playlist / chapter:** Weekly progress updates
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 0:58.1 (58.14s), 6 beats
- **Resolution:** 3840×2160 (16:9)
- **Beat sheet:** [`beat_sheet-week17-progress.json`](beat_sheet-week17-progress.json)

### What the video covers

The week's progress update, about a minute long: what shipped (the GLM-5.4 explainer as two 4K masters with identical
audio, 2:52.1, twelve beats on six toolkit patterns, no new scene code), how it was checked (the config, 142 weight-file
headers, Z.ai's docs and the TokenSpeed serving code; PROOF 12/12 with the production gate passing before audio), what it
found (the loop adds 12,290 parameters, 35% more compute per token and about 4 MB of cache at a million tokens), and the
week's work on Jung AI: fixes, and a quiz added to it.

### Sources

- This week's explainer: [`beat_sheet.json`](beat_sheet.json) and the GLM-5.4 section above — measured
  narration, PROOF self-review, clip-length check and frame-check results from its build, in both orientations
- Jung AI — repository · [github.com/nikbearbrown/jung-ai](https://github.com/nikbearbrown/jung-ai) — plan proposal work
  in week 15, tech spec work in week 16; fixes and an added quiz this week

### Quality gates

| Gate | 16:9 |
|---|---|
| GATE L — beat-sheet lint | ✅ clean |
| PROOF self-review (before render) | production gate PASS (1 edit before audio) |
| Clip lengths vs measured audio | ✅ all 6 clips match their beats |
| GATE V — final frame check | ✅ clean — 12 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — labels fit, sources in every frame |
| GATE P — narration | ✅ signed off — Ritik B. |

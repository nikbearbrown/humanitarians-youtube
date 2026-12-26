# Week of 2026-12-14

Two videos this week:

1. [Muse Glimmer 1.5, 1M Tokens on 24 GB?](#muse-glimmer-15-1m-tokens-on-24-gb)
2. [Week 16 Progress: Muse Glimmer 1.5 and Jung AI](#week-16-progress-muse-glimmer-15-and-jung-ai)

---

## Muse Glimmer 1.5, 1M Tokens on 24 GB?

- **Status:** complete — both masters built, frame QC done in both orientations; GATE P signed off by Ritik B.
- **Video (16:9):** [muse-glimmer-1-5-169.mp4](https://drive.google.com/file/d/18XK6GDUxYhjplOdevw-MI_pSNFbQL4Bn/view)
- **Video (9:16):** [muse-glimmer-1-5-916.mp4](https://drive.google.com/file/d/13lRQ5ZpkeQcDjtmDOUlYkGy3hhWyteJk/view)
- **Playlist / chapter:** Fellows Research
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 2:59.6 (179.58s), 12 beats
- **Resolution:** 3840×2160 (16:9) **and** 2160×3840 (9:16) — two masters, same content, same audio
- **Beat sheets:** [`beat_sheet.json`](beat_sheet.json) · [`beat_sheet-916.json`](beat_sheet-916.json)

### What the video teaches

Muse Glimmer 1.5 (Meta Superintelligence Labs, on Hugging Face from December 10, 2026) is an open, dense 30B
model with a vision encoder, built for local agents and coding. Its card says the 4-bit weights are optimized for
24/32 GB consumer hardware and that the context reaches 1M+ tokens. The reel runs the series' three-step audit —
**read the config, compute the cost, check each claim against its evidence** — one step per beat:

- **Read the config.** `config.json` has 52 decoder layers in a repeating block of four: three local (sliding-window)
  layers, then one global layer, thirteen times. It is dense — no experts — and 6,656 wide. 32 query heads share 2
  key-value heads of 128. The 39 local layers see the last 2,048 tokens and are the only ones with rotary positions
  (`layer_rope_theta` is 0 on the global layers); the 13 global layers see every token, up to 1,048,576.
- **Compute the cost.** Summing the tensor shapes in the 12 weight files gives **29.78B parameters** (29,776,626,688
  in 1,436 tensors): feed-forward 20.73B, attention 3.01B plus 1.42B of output gates, embeddings and output head 2.69B
  (27.85B language model), and a 1.85B ViT-G/14 vision encoder with a 0.07B adapter. The card rounds to "~29.6B";
  Muse Glimmer 1.0's files hold exactly the same 29,776,626,688, so "without increasing model size" holds to the
  parameter. The tension: the 4-bit NVFP4 files weigh 17.40 GB (vision included) and the DFlash-2 drafter adds 1.87 GB —
  does a million-token cache still fit under 24 GB? The reel asks the viewer to guess before counting.
- **Check the claim.** The cache, in bytes: each global layer stores 2 KV heads × 128 numbers for keys and values, so
  the 13 global layers take 13,312 bytes a token in 16-bit — 13.96 GB at 1,048,576 tokens. If all 52 layers kept every
  token it would be 55.83 GB. The card stores the global cache in NVFP4 (4 bits plus an 8-bit scale per 16, so 4.5
  bits): **3.93 GB**. The 39 local layers stay 16-bit but stop at 2,048 tokens: 0.08 GB at any length. The drafter's own
  layers are all sliding-window too. Total: 17.40 + 1.87 + 3.93 + 0.08 = **23.28 GB** — under 24 GB on paper, before
  activations and the runtime itself, which only a real run can measure. "Shorter reasoning traces": the card's own
  table counts output tokens per task — 66.2K for Glimmer 1.5 against 151.8K for Inkling 2 Mini and 205.1K for
  Qwen4-35B-A3B, but 26.1K for Glimmer 1.0 (run at high effort, not xhigh). The scoreboard: Glimmer 1.5 wins 25 of 26
  scored rows against Qwen4-35B-A3B (losing AA-Omniscience) and 23 of 25 against Inkling 2 Mini (losing both Screenspot
  Pro rows). But it is dense: each token runs about 26.5B weights (all but the input embedding), against 3.32B for
  Qwen4-35B-A3B — 8× per token, and about 2.6× the weight multiplies per task even with a third of the tokens.

The verdict scores the claims by evidence type: 29.78B, the same as 1.0, is **verified** (weight-file headers and the
Hub's count for 1.0); 1M tokens in 23.3 GB is **computed**, on paper; shorter traces is **mixed** (shorter than the
rivals, 2.5× longer than 1.0); and the scoreboard is **lab-only** (one table, one run per model), at more compute per
task. The handoff gives a runnable test of the 24 GB claim: load the 4-bit weights and the drafter on a 24 GB card,
fill the context to 128K, 512K and 1M tokens, and record peak memory and tokens/s, with what a good and a flagged
result look like.

Three things need care, and the reel handles them on screen:

- **~29.6B or 29.78B.** The card says "~29.6B"; the files hold 29,776,626,688. The reel shows both and uses the files.
- **GB.** File sizes are decimal gigabytes, as the Hub reports them; the 23.28 GB total stays under 24 even in decimal
  units, so the comparison does not depend on how a "24 GB" card is counted.
- **Per-task compute.** "About 2.6×" is weights touched per token × output tokens per task (26.51B × 66.2K vs 3.32B ×
  205.1K); it leaves out attention over the context, and the reel labels it computed.

### Sources

- Meta Superintelligence Labs — *Muse Glimmer 1.5* model card (on Hugging Face from Dec 10, 2026) ·
  [huggingface.co/meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) —
  "~29.6B", "without increasing model size", the local-deployment table (NVFP4 / INT4, hybrid KV cache: 13 global /
  39 local SWA-2048), "24/32 GB consumer hardware", and the benchmark table (e.g. Output Token per Task 66.2K / 26.1K /
  151.8K / 110.0K / 205.1K; DeepSWE v1.1 74.1 / 4.4 / 48.2 / 49.1 / 63.0)
- Muse Glimmer 1.5 `config.json` ·
  [config.json](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json) — `layer_types`,
  `layer_rope_theta`, `num_hidden_layers 52`, `hidden_size 6656`, `intermediate_size 19968`, `num_attention_heads 32`,
  `num_key_value_heads 2`, `head_dim 128`, `sliding_window 2048`, `max_position_embeddings 1048576`
- Muse Glimmer 1.5 weight files ·
  [12 safetensors shards](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/main) — headers read for the
  parameter count: 1,436 tensors, 29,776,626,688 parameters (language model 27,854,780,928; vision tower 1,852,639,744;
  adapter 69,206,016)
- Muse Glimmer 1.5 *Getting Started* ·
  [GETTING_STARTED.md](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md) — sizes
  per format (NVFP4 17.4 GB + 1.9 GB drafter) and the hybrid KV cache (only the 13 global layers quantized)
- Muse Glimmer 1.5 NVFP4 weights ·
  [Muse-Glimmer-1.5-30B-NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/main) — 5 shards,
  17.401 GB, vision encoder included
- Muse Glimmer 1.5 DFlash-2 drafter (NVFP4) ·
  [Muse-Glimmer-1.5-30B-NVFP4-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant) —
  1.870 GB; `config.json`: 5 layers, all `sliding_attention` with a 2,048-token window
- Meta — *Muse Glimmer 1.0* (Aug 2026) · [huggingface.co/meta-models/Muse-Glimmer-30B](https://huggingface.co/meta-models/Muse-Glimmer-30B)
  — 29,776,626,688 parameters in the Hub's safetensors metadata

### Quality gates

| Gate | 16:9 | 9:16 |
|---|---|---|
| GATE L — beat-sheet lint | ✅ clean | ✅ clean |
| PROOF self-review (before render) | 12/12 · production gate PASS (first pass 12/12, gate FAIL) | same |
| Clip lengths vs measured audio | ✅ all 12 clips match their beats | ✅ all 12 clips match their beats |
| GATE V — final frame check | ✅ clean — 24 frames, 0 BLOCKER, 0 MAJOR | ✅ clean — 24 frames, 0 BLOCKER, 0 MAJOR |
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

## Week 16 Progress: Muse Glimmer 1.5 and Jung AI

- **Status:** complete — 16:9 master built, frame QC done; GATE P signed off by Ritik B.
- **Video (16:9):** [week16-progress-169.mp4](https://drive.google.com/file/d/1rNj5A72r5D0v4nYjq7_pHBjwyKFzluED/view)
- **Playlist / chapter:** Weekly progress updates
- **Channel:** @HumanitariansAI
- **Fellow:** Ritik B. · Kokoro `am_onyx` (series voice)
- **Skill:** `ai-explainer` (brutalist.art)
- **Runtime:** 0:55.0 (54.95s), 6 beats
- **Resolution:** 3840×2160 (16:9)
- **Beat sheet:** [`beat_sheet-week16-progress.json`](beat_sheet-week16-progress.json)

### What the video covers

The week's progress update, about a minute long: what shipped (the Muse Glimmer 1.5 explainer as two 4K masters with
identical audio, 2:59.6, twelve beats on six toolkit patterns, no new scene code), how it was checked (the card, the
config, the getting-started guide, the NVFP4 and drafter repos and the 12 weight-file headers, which rebuilt 29.78B —
the same count as Glimmer 1.0; PROOF 12/12 with the production gate passing before audio; GATE V in both cuts), what it
found (4-bit weights take 17.40 GB, 19.27 GB with the drafter, and 23.28 GB with a million-token cache — under 24 GB on
paper), and work on creating a tech spec for Jung AI, after the repo review in week 14 and the plan proposal work in
week 15.

### Sources

- This week's explainer: [`beat_sheet.json`](beat_sheet.json) and the Muse Glimmer 1.5 section above — measured
  narration, PROOF self-review, clip-length check and frame-check results from its build, in both orientations
- Jung AI — repository · [github.com/nikbearbrown/jung-ai](https://github.com/nikbearbrown/jung-ai) — reviewed in
  week 14 (label stable in 5 of 12 texts over three runs); plan proposal work in week 15; tech spec work this week

### Quality gates

| Gate | 16:9 |
|---|---|
| GATE L — beat-sheet lint | ✅ clean |
| PROOF self-review (before render) | production gate PASS (1 edit before audio) |
| Clip lengths vs measured audio | ✅ all 6 clips match their beats |
| GATE V — final frame check | ✅ clean — 12 frames, 0 BLOCKER, 0 MAJOR |
| PROOF frame review (after render) | ✅ PASS — contact sheet read; labels fit, sources in every frame |
| GATE P — narration | ✅ signed off — Ritik B. |

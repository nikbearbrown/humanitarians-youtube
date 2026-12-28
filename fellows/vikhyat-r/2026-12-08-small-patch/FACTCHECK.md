# FACTCHECK — The Small Patch

Primary source: [Hu, Shen, Wallis, Allen-Zhu, Li, Wang, Wang & Chen, LoRA: Low-Rank Adaptation of Large Language Models, arXiv:2106.09685v2 (16 October 2021)](https://arxiv.org/pdf/2106.09685v2). Downloaded and read locally as pdftotext -layout on 2026-12-07. Pinned to the requested 2021 preprint; all page/table locators below refer to v2's printed pages. This is a description of the paper's experiments, not independent replication.

| Beat | Claim reaching narration/screen | Verdict | Source / locator |
|---|---|---|---|
| B00 | In 2021, LoRA proposed adapting large language models by training a small update. | Supported | p. 1, title/version/abstract; October 2021 version date. |
| B01 | Full fine-tuning updates pretrained parameters; gradients/optimizer state add training memory. | Supported | pp. 2–3 full fine-tuning; pp. 2, 5 optimizer-state explanation. Distinguish task adaptation from pretraining from scratch. |
| B02 | Freeze original W; train A and B instead. The original model is retained. | Supported | p. 4 §4.1: W0 frozen, A/B trainable; p. 5 footnote 4 still needs base model at deployment. |
| B03 | ΔW = BA; one large update represented by two thin matrices. | Supported, illustration | p. 4 §4.1 and Fig. 1 p. 1. A is r×k; B is d×r. The drawing is our schematic, not traced, not to empirical scale. |
| B04 | h = Wx + BAx; original and update outputs add. Only one MathTex equation, with delta definition as text. | Supported | p. 4 Eq. (3), with W used as simplified name for W0. Fixed α/r scale absorbed into B in the illustration; do not imply the implementation lacks scaling. A then B acts on x. |
| B05 | GPT-3 175B experiment: roughly 10,000× fewer trainable parameters with query/value low-rank updates. Hardware NVIDIA Tesla V100. | Supported approximate headline / arithmetic cross-check | p. 1 abstract says 10,000 times; p. 5 §4.2 rank 4 query/value and roughly 10,000× checkpoint reduction; p. 9 §7 explicitly says up to 10,000× trainable parameter reduction; p. 23 Table 15 gives 175B full vs 18.8M rank-4 query/value (about 9,309× using 175 billion, headline rounds broadly). Table 5 p. 10 uses rounded 18M budget; do not present 10,000 as exact division or confuse checkpoint storage with GPU memory. p. 5 §5 says V100 for all experiments. |
| B06 | GPT-3 175B, Adam-style adaptation: VRAM 1.2 TB → 350 GB, described as about 3× less training memory. | Supported report / approximate ratio | p. 5 §4.2 explicitly reports both values; abstract p. 1 says 3 times. Decimal arithmetic 1200/350 ≈ 3.43; do not show an exact 3.00 ratio. This memory figure is in prose, **not a table**. p. 5 V100 hardware; task-performance setups are WikiSQL, MNLI-m, SAMSum, Table 4 p. 8. Source does not break the VRAM figure out by each dataset; do not invent per-task memory measurements. |
| B07 | On GPT-3, comparable task quality in SQL generation, text entailment and dialogue summaries; no universal accuracy guarantee. | Supported qualitative summary | p. 8 Table 4: FT WikiSQL 73.8, MNLI-m 89.5, SAMSum 52.0/28.0/44.5; LoRA 37.7M row 74.0, 91.6, 53.4/29.2/45.1. These support qualitative comparison only; exact scores are not narrated/displayed. Smaller 4.7M LoRA WikiSQL 73.4 is slightly lower, so do not say every configuration wins. Hardware p. 5 V100. |
| B08 | Rank as small as one can work on specified GPT-3 WikiSQL/MultiNLI query-and-value experiments; not every task. | Supported, scoped | p. 10 Table 6 caption: rank one suffices for adapting Wq/Wv on these datasets; footnote 6 explicitly warns small r not expected for every task/dataset. No universal rank recommendation. |
| B09 | Merge BA into W before serving; then no additional inference latency by construction. | Supported mechanism | pp. 4–5 §4.1, “No Additional Inference Latency”. Table 1 p. 4 measures GPT-2 medium single forward pass on Quadro RTX8000 and combines FT/LoRA baseline; not a GPT-3 speed benchmark. No additional latency claim is conditional on merge, not every runtime/unmerged multi-adapter setup. |
| B10 | Small trainable update does not shrink the base model or prove home-PC training. | Supported limitation / takeaway | p. 5 §4.2 and footnote 4; big-model V100 setup p. 5. Only task-specific patch is small. No home-computer result claimed. |

## Every numerical/conceptual quantity used

- **2021**: p. 1 v2 date.
- **Two matrices** A/B and **one** update: p. 4 Eq. (3), schematic not a size comparison from data.
- **175B**: pp. 1, 5; GPT-3 identifier includes 3 (model name).
- **≈10,000× fewer trainable parameters**: abstract p. 1 and §7 p. 9, context and table cross-check above. Do not silently claim an exact 10,000× ratio for Table 4's 4.7M or 37.7M rows.
- **1.2 TB and 350 GB; ≈3×**: p. 5 §4.2 prose, abstract p. 1; not table values and not per-dataset estimates. Same GPT-3 adaptation context on V100. Memory bar is labelled reported values, illustrated shape, not a traced figure.
- These are the reported model-training VRAM footprints across the GPU setup, not capacities of one V100 card. The source gives no per-card breakdown for this claim; the graphic says total VRAM and V100 GPUs, without inventing a device count.
- **Rank 1**: p. 10 Table 6, GPT-3 query/value on WikiSQL and MultiNLI; not universal. Rank refers to the update, not a rank-one base model.
- **No extra inference delay**: merged mathematical construction pp. 4–5, not a numerical measured zero-millisecond claim. No latency timing numbers shown.

## Cuts and decisions

- No 25% training-speed number or raw benchmark accuracy values; they add setup/uncertainty overhead without explaining the mechanism.
- Keep approximate headline figures attributed to the paper and state the model/hardware. Explicitly identify the memory source as prose rather than inventing a table.
- No QLoRA or home-PC bridge: it would require a second paper and could blur original LoRA with quantized adaptation. End by distinguishing a small patch from a small base.
- Describe low rank as a narrow update channel, not pruning the pretrained network or making its original weights low rank. All matrices/paths drawn originally in Manim, labelled illustrative.

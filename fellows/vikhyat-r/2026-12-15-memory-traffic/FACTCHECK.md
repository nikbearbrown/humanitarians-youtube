# FACTCHECK — The Memory Traffic Jam

Verified 2026-12-15 from the complete extracted published main paper, including figures, tables, limitations and checklist, before generator, script or audio. Relevant benchmark page also rendered and inspected. Claims describe the paper, not an independent replication.

Primary: Dao, Fu, Ermon, Rudra & Ré, *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness*, NeurIPS 2022. [Published PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/67d57c32e20fd0a7a302cb81d36e40d5-Paper-Conference.pdf). Locators below use its printed/PDF pages (16 pages), not the earlier arXiv version. Archived sources/flashattention-neurips-2022.pdf and .txt. The supplied arXiv v2 is archived as secondary version context, not used for reported benchmark values.

| Beat | Claim reaching narration/screen | Verdict | Primary locator |
|---|---|---|---|
| B00 | In 2022 the authors proposed reorganizing attention to reduce memory traffic. | SUPPORTED | p. 1 abstract/introduction; NeurIPS 2022 footer. |
| B01 | Attention compares positions, forms weights and combines values. | SUPPORTED / plain-language gloss | pp. 3–4 §2.2: S=QK^T, P=softmax(S), O=PV. Text/tokens are an illustrative sequence, not a source sample. |
| B02 | The dense score grid has a row and column per position and grows quadratically with sequence length. | SUPPORTED / ILLUSTRATION | pp. 3–4 §2.2, N by N intermediate. Drawn grids are illustrative, no measured cells or axes. |
| B03 | Large GPU HBM is slower than small on-chip SRAM; fast memory cannot hold the full large grid. | SUPPORTED | p. 3 §2.1; p. 2 Fig. 1. No hardware capacity/bandwidth numbers used. |
| B04 | Standard attention writes/reads large score/probability intermediates in HBM. | SUPPORTED | p. 4 Algorithm 0 steps 1–3. Own schematic, not a copied figure. |
| B05 | FlashAttention splits inputs into tiles, computes on-chip and avoids materializing the full grid in HBM. | SUPPORTED | p. 4 §3.1; p. 5 Algorithm 1; p. 2 Fig. 1. All dense allowed interactions still computed; no sparse-approximation claim. |
| B06 | Running normalization statistics combine block results correctly; tiling is not dropping distant relationships. | SUPPORTED | p. 4 §3.1 softmax decomposition, p. 5 Algorithm 1/Theorem 1. Exact mathematical attention, not a guarantee of bit-identical floating-point results. |
| B07 | Backward recomputation trades more arithmetic for fewer HBM transfers and less saved intermediate data. | SUPPORTED | pp. 4–5 §3.1; p. 6 Fig. 2 and discussion. No speed/traffic numbers from that separate microbenchmark used. |
| B08 | BERT-large Wikipedia masked-language-model training: baseline 20.0 minutes vs FlashAttention 17.4 minutes, means over 10 runs, 8 NVIDIA A100 GPUs, sequence length 512, target accuracy 72.0%. Baseline is NVIDIA MLPerf 1.1; same provided initialization. | SUPPORTED | p. 7 §4.1/Table 1/caption; sequence length 512 in p. 1 abstract and p. 3 training-speed summary. Table values are 20.0 ±1.5 and 17.4 ±1.4; graph explicitly shows means only, not full distributions. 72.0% is the stopping criterion, not a claimed quality gain. No percentage speedup or universal rate inferred. |
| B09 | Dense attention arithmetic remains quadratic; performance depends on implementation/hardware. | SUPPORTED | p. 5 Theorem 1 O(N²d) FLOPs; p. 9 §4.3 quadratic runtime; pp. 9–10 §5 kernel engineering and portability limitations. |
| B10 | Count memory trips as well as arithmetic; rearranging computation can help without approximating dense attention. | AUTHOR'S FRAMING | Summary of pp. 1–6. No energy, price or current-product recommendation. |

Every number used: 2022 (publication), 512 tokens (p. 1/p. 3), 8 A100 GPUs, 10 runs, 20.0/17.4 minutes, 72.0% target, MLPerf 1.1 identifier (all p. 7 Table 1). The grid's illustrative dimensions are not empirical values. No numerical SRAM/HBM specs, GPT-2 gains, memory multipliers, sparse variants or energy savings are narrated/displayed. All original schematic drawings say **illustrative**; reported-value bars say **means** and retain the experiment context.

Cuts: broad 3× speedups; confusing attention-only timing with total training; treating linear additional memory as linear arithmetic; bit-identical output; universal hardware or energy claims; sparse FlashAttention and long-context quality detours.

Illustration note: row/column position dots in B02 identify positions being compared. Drawn grid cell counts are illustrative, not measurements or a paper sequence-length claim (pp.3–4 §2.2).

B02 real equation added: N is the number of sequence positions; N×N=N² counts dense pairwise comparison cells. Primary pp.3–4 §2.2, score matrix dimensions. This is an exact dimension/count identity, not a timing or memory benchmark. Both ratios use native MathTex.

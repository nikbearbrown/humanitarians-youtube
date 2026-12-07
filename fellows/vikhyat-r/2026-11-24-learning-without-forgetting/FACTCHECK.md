# FACTCHECK — Learning Something New, Forgetting Something Old

Primary source: James Kirkpatrick et al., *Overcoming catastrophic forgetting in neural networks*, PNAS 114(13), 3521–3526 (2017), https://doi.org/10.1073/pnas.1611835114 . Accessible author manuscript used: arXiv 1612.00796v2, 25 January 2017, https://arxiv.org/pdf/1612.00796v2 . Page references below are **manuscript pages**, not a claimed journal-page mapping.

Source text read locally on 2026-11-23. The user's earlier source-verification waiver remains in effect. This ledger records source support and version limits without claiming independent verification. Production gates remain unchanged.

| Beat | Claim reaching narration or screen | Source location / scope |
|---|---|---|
| B00 | In 2017 Kirkpatrick and colleagues studied protecting old skills during new learning. | manuscript p. 1, abstract/introduction. |
| B01 | Training on a new task can change weights important for an old task, causing forgetting. | p. 1, introduction. Illustrative network; no human-memory equivalence claimed. |
| B02 | Sequential training presents tasks in turn, unlike jointly optimizing on data from all tasks. | pp. 1, 3, §2.1. No claim that all modern systems always forget. |
| B03 | The experiment used MNIST handwritten digit recognition with a fixed random pixel permutation per task, applied to every image in that task. | p. 3, §2.1; Figure 2 p. 4. Original small pixel grid is illustrative, not an MNIST data sample. |
| B04 | In this setup, ordinary gradient training learned the new task while old-task performance deteriorated. | pp. 3–4, Figure 2A. Curves, if used, are schematic and explicitly labelled illustrative, not extracted data. |
| B05 | Elastic weight consolidation estimates importance and constrains important weights near their old values. | pp. 2–3, §2; equation (3). Fisher diagonal supplies importance estimate. |
| B06 | The paper compares the quadratic penalty to springs: stiffer for important weights; softer elsewhere. | p. 2, §2. Springs are an analogy, not literal network components. |
| B07 | Protecting all weights equally can retain old knowledge at the expense of new learning; selective penalties balance the two. | p. 3 Figure 1; p. 4 Figure 2A discussion of L2. Qualitative result, no reported percentage invented. |
| B08 | In the permuted-digit experiment EWC retained old tasks better while learning new ones, compared with ordinary gradient training. | pp. 3–4, Figure 2A/B. Restricted to this paper's setup. |
| B09 | Importance is an approximation, not a perfect detector; method has limitations and does not guarantee unlimited memory. | pp. 6–7, parameter uncertainty discussion and limitations of diagonal Fisher approximation. No statement of measured unlimited capacity. |
| B10 | Distinguish new-task learning from retaining old-task performance; selective protection is the central mechanism. | pp. 6–7, discussion; editorial takeaway. |

The only scientific number in narration is the publication year **2017**. A/B/C are task labels. The drawn digit **2** is an illustrative category label for the digit-recognition setup (manuscript p. 3), not an actual MNIST sample, measured count or experimental score. No exact empirical accuracy or speed values, no Atari game count, no hardware or energy claims. All illustrations drawn in Manim, labelled **illustrative**; no copied figures. The full mathematical penalty is omitted in favor of the paper's spring explanation for a general audience.

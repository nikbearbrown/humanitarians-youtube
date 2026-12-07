# FACTCHECK — The Winning Subnetwork

Primary source: Jonathan Frankle & Michael Carbin, *The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks*, ICLR 2019, camera-ready arXiv 1803.03635v5 (4 March 2019), https://arxiv.org/pdf/1803.03635v5 . Locations are the paper's printed page numbers.

Source text read locally on 2026-11-23. The user's earlier source-verification waiver remains in effect: this ledger records primary-source support and scope, not an independent replication or cross-source verification. Production gates remain unchanged.

| Beat | Claim reaching narration or screen | Source location / scope |
|---|---|---|
| B00 | In 2019 Frankle and Carbin studied whether a large network contains a smaller trainable subnetwork. | pp. 1–2, abstract and hypothesis. 2019 is the ICLR publication year; first preprint was 2018. |
| B01 | Connections carry weights; training adjusts them. Save original random values. | p. 2, identifying winning tickets, steps 1–2. Diagram is illustrative. |
| B02 | Train the full network, then prune weights with the smallest magnitudes. | pp. 2–3, pruning procedure; layer-wise heuristic. Small absolute value, not signed numerical order. |
| B03 | Keep surviving connections but reset them to original initial values, rather than trained values. | p. 2, step 4. This is reset to initialization, not later rewinding. |
| B04 | Train the resulting sparse network in isolation; winning tickets match original test accuracy in at most the same iterations. | p. 2, hypothesis. Iterations are not measured wall-clock seconds. |
| B05 | For Lenet-300-100 on MNIST, at 3.6% of weights remaining, test accuracy and early-stopping behavior return to the original network's level. | pp. 3–4, §2; Figure 3 and prose: "When Pm = 3.6%, a winning ticket regresses to the performance of the original network." Figure 4a discussion. Adam setup in Figure 2, p. 3. No precise accuracy percentage or hardware speed is asserted. |
| B06 | In that experiment, randomly reinitializing the same sparse structure generally hurt training/test performance; original initialization matters. | p. 4, random reinitialization; Figures 3–4. Not a universal claim that random reinitialization always fails. |
| B07 | Iterative train/prune/reset cycles find smaller matching subnetworks than one-shot pruning. | p. 2, iterative pruning; pp. 4–5. |
| B08 | A winning ticket is a combination of sparse structure and suitable initial weights, still requiring training. | pp. 2, 8–9; definition and discussion. No claim the initial weights already solve the task. |
| B09 | Finding tickets is computationally intensive; fewer parameters do not guarantee faster execution on ordinary hardware. | §6, p. 9: resulting sparse architectures are not optimized for modern libraries/hardware. No universal cost saving claimed. |
| B10 | The study tested smaller vision datasets, not every modern AI system. Ask about connections, initialization and training setup together. | §6, pp. 9–10. MNIST/CIFAR10 scope; editorial takeaway. |

All diagrams are original Manim drawings and labelled **illustrative**. The 3.6% panel uses an exact numeric label; its small schematic network does not count out that percentage. No copied paper figures. No accuracy values inferred from chart pixels, no energy claims, no guaranteed wall-clock savings, no claim that pruning can always be skipped before training.

The drawn digit **2** is an illustrative category icon for the MNIST digit-recognition task (p. 3), not a sampled data image or a measured count. The **300–100** in the model name identifies the architecture in Figure 2 (p. 3), not a new accuracy or speed result.

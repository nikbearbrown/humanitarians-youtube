# FACTCHECK.md — hai-shortcut-learner

## Source-check limitation

The user explicitly waived source verification on 2026-11-17 and asked production to proceed. This is a source ledger, **not a claim that every assertion was independently verified**. Production, layout, timing, transcription, and native-4K gates remain required at their original strictness. No verification result is inferred from the waiver.

Primary source / version: Geirhos et al., *Shortcut learning in deep neural networks*, Nature Machine Intelligence 2, 665–673 (2020), https://doi.org/10.1038/s42256-020-00257-z . Accessible text used: https://arxiv.org/pdf/2004.07780v5 (21 November 2023). Page numbers below are manuscript pages, NOT verified journal pages.

| Beat | Narration and screen claims | Status | Source location |
|---|---|---|---|
| B00 | A model can get the answer right for the wrong reason. In twenty twenty, researchers described this problem as shortcut learning. Screen: Composer: can a model be right for the wrong reason? | SOURCE-BASED; independent verification waived | manuscript p. 1, abstract |
| B01 | Imagine learning to tell stars from moons. Shape is the clue we want. But if the shapes always appear in particular places, position can also predict the label. Screen: Two ways to be right · star or moon · intended clue: shape · another clue: position | SOURCE-BASED; independent verification waived | manuscript pp. 4–6, §3 and Figure 2 |
| B02 | The paper includes a toy experiment. Stars and moons occupy different corners during training. A fully connected neural network learns the location pattern instead of the intended shape rule. Screen: The authors’ toy test · training: fixed corners · fully connected network · learned clue: location | SOURCE-BASED; independent verification waived | manuscript pp. 4–6, Figure 2 (the authors’ own experiment) |
| B03 | New pictures do not automatically make a strong test. With the same location pattern, the shortcut still works. A good score can hide what the network actually learned. Screen: A familiar test · unseen pictures · same location pattern · apparently successful | SOURCE-BASED; independent verification waived | manuscript pp. 5–6, §3 |
| B04 | Now move the objects into different corners. The old location rule no longer tells them apart. This changed test exposes the shortcut in the authors’ example. Screen: Change the conditions · move the objects · location rule breaks · shape still means shape | SOURCE-BASED; independent verification waived | manuscript pp. 4–6, Figure 2 |
| B05 | The researchers define shortcuts by this gap. A decision rule performs well under familiar benchmark conditions, then fails to transfer to more challenging conditions. Screen: What is a shortcut? · a learned decision rule · familiar conditions · changed conditions | SOURCE-BASED; independent verification waived | manuscript pp. 1, 6–7, abstract and §3 |
| B06 | This differs from memorizing training examples. A shortcut can work on new examples that preserve the misleading relationship. The problem appears when that relationship changes outside the familiar setting. Screen: Beyond memorizing · training examples · new examples: same pattern · new setting: pattern changes | SOURCE-BASED; independent verification waived | manuscript pp. 5–6, §3 |
| B07 | A useful new test still needs an intended answer. In the toy example, moving a star should not make it a moon. The test moves the object without changing its category. Screen: What the test asks · keep the task meaningful · same star: new position · category stays the same | SOURCE-BASED; independent verification waived | manuscript p. 13, §6.2 |
| B08 | Why does this happen? Training data, network architecture, the learning objective and optimization influence which rules are easier to learn. Together, they shape the model’s choices. Screen: Why shortcuts arise · data and architecture · objective and optimization · which rule is easier? | SOURCE-BASED; independent verification waived | manuscript pp. 14–15, §6.3 and Box II |
| B09 | Their recommendation: test on data systematically different from training. Familiar test data cannot distinguish intended solutions from shortcuts. Changing the test can reveal the difference. Screen: Test beyond the familiar · familiar conditions · which clue was learned? · systematically changed data | SOURCE-BASED; independent verification waived | manuscript pp. 12–13, §6.2; p. 17, recommendation (3) |
| B10 | So ask whether a model scored well, what evidence it used, and whether it still works when conditions change. Being right does not tell you why. Screen: Keep the question · a good score · what evidence did it use? · does the rule travel? | SOURCE-BASED; independent verification waived | manuscript pp. 11–13, §§6.1–6.2; editorial summary |

## Drawings, scope, and cuts

All graphics are original Manim drawings. Concept diagrams are labelled illustrative. The quantization benchmark values are a redraw from Table 4.4, not copied figures. No generative images/video or external paper figures are used. B11 contains only the title, channel handle and voice disclosure.

No cow-on-a-beach, clinical, or language example is used. The shortcut reel uses the review authors’ own toy experiment, rather than attributing another study’s result to the review. No experimental accuracy percentages are used there. No verbatim long quotations are used.

No energy or data-center claim is made. The storage ratio is explicitly arithmetic per value, not a measured whole-file ratio. Latency and accuracy claims use one matched Table 4.4 row pair and retain model/task/hardware scope. Do not describe these as universal speedups.

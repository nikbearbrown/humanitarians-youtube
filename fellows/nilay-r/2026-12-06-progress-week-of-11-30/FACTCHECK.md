# FACTCHECK — hai-progress-2026-11-30

Every factual claim in the narration, the evidence behind it, and its status.

Status key:
- **verified**: checked against a primary source.
- **my own finding**: comes from my own work or records, with no independent confirmation.
- **not yet checked**: my reading of a paper, not yet checked line by line against it.

Left out on purpose: test-split span counts (not yet linked to a committed script) and VeriGray specifics (not yet checked).

| Beat | Claim (narration) | Evidence | Status |
|---|---|---|---|
| B01 | RAGTruth is a dataset of hallucinations in RAG answers. | Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396). | verified |
| B01 | Every labeled span lines up with the text it points to. | Offset check in [research/ragtruth-notes.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md): every span's start/end slice of the response equals its stored text. | my own finding |
| B02 | About three in four subtle unsupported labels carry the true-but-not-in-source flag (on screen: 74%, 1,861 of 2,527). | "Subtle Baseless Info" spans with `implicit_true`, all splits, in [research/ragtruth-notes.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md). | my own finding |
| B03 | One paper showed that, in summaries, some hallucinations are actually factual. | Cao, Dong, Cheung, "Hallucinated but Factual!", [ACL 2022](https://aclanthology.org/2022.acl-long.236/) (XSum summaries). | verified (title and venue); details not yet checked |
| B03 | Another studied something similar, also on summaries. | VeriGray, [arXiv 2510.21118](https://arxiv.org/abs/2510.21118): faithfulness labels for summary sentences, including an Out-Dependent class. | not yet checked |
| B03 | RAGTruth doesn't have the cases the paraphrase plan needs (fabricated-premise prompts). | My reading of the RAGTruth task design; see the [2026-12-05 report](https://github.com/NilayRaut/humanitarians-youtube/blob/a8cc7111f4c3eb90e5983a5d74c98bc11481dabd/fellows/nilay-r/2026-12-05-prior-work-reading/README.md). | my own finding |
| B04, B05 | The research question, the strict/lenient rules and the ~100-span hand check. | Plans, not results. | n/a |

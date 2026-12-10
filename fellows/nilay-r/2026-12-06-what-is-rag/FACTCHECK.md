# FACTCHECK — hai-what-is-rag

Every factual claim in the narration, the evidence behind it, and its status.

Status key:
- **verified**: checked against a primary source.
- **my own finding**: comes from my own work or records.
- **illustrative**: a made-up example, not a factual claim.
- **general**: a plain description of how the method works, no number or result claimed.

| Beat | Claim (narration) | Evidence | Status |
|---|---|---|---|
| B01 | RAG stands for retrieval-augmented generation: the system retrieves passages related to the question and gives them to the model with the question. | Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", NeurIPS 2020, [arXiv 2005.11401](https://arxiv.org/abs/2005.11401): RAG models "combine pre-trained parametric and non-parametric memory", with a dense vector index "accessed with a pre-trained neural retriever". Checked 2026-12-06. | verified |
| B02 | A retriever finds the passages that look most relevant; the model reads the question and those passages and writes the answer. | Same paper (retriever plus seq2seq generator). The narration's wording is a simplification. | general |
| B03 | RAGTruth is a dataset of answers written by language models that were given source documents. | Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396). | verified |
| B03 | It has thousands of labeled spans where the answer adds something the source doesn't say, or contradicts it. | 14,289 labeled spans in my offset check, [research/ragtruth-notes.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md). | my own finding |
| B04 | Museum passage and answer. | Made up for the video and labeled "Illustrative example" on screen. | illustrative |
| B05 | Splitting an answer into claims and checking each against the passage (supported / contradicted / not in source). | Describes the check I'm studying; see my research plan. No result claimed. | general |
| B06 | RAG helps but doesn't guarantee the truth. | Follows from B03. | general |

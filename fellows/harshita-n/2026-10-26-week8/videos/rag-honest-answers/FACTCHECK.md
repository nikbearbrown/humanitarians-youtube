# FACTCHECK — rag-honest-answers

Status: **GATE F — PASS.** Like `temperature-and-ux` and `context-windows-design`,
this reel makes real technical claims about how retrieval-augmented
generation works — this gets a genuine accuracy pass, not just a "no real
product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "RAG stands for retrieval-augmented generation." | ✓ PASS | Correct, standard terminology. Introduced by Lewis et al. (2020), "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"; used identically across the field and every major vendor's documentation since | — |
| 2 | B01 | "Before the model answers, the system searches real documents or data... and pulls out whatever's actually relevant... fed into the model alongside the question." | ✓ PASS — accurate core mechanism | This is the standard RAG architecture: a retrieval step (commonly embedding/vector search, sometimes combined with keyword search) runs against an external corpus before generation; the retrieved passages are inserted into the model's context window alongside the user's query. Correctly generalized — doesn't claim one specific retrieval method (vector vs. keyword), which is accurate since both are used in practice | — |
| 3 | B01 | "Instead of answering purely from patterns it memorized... during training" | ✓ PASS | Accurate contrast: a model's weights encode "parametric knowledge" learned during training; without retrieval, generation draws only on that. This is the standard framing used in the RAG literature itself | — |
| 4 | B02 | "Without that step, a model is just recalling patterns from what it was trained on, whenever that training happened to end." | ✓ PASS | Accurate — a non-RAG model's knowledge is fixed at training time (subject to a real, well-known "knowledge cutoff" limitation); this is uncontroversial and well documented | — |
| 5 | B02 | "It can sound completely confident while stating something... outdated, slightly wrong, or flat-out invented... nothing it just said was actually checked against anything real." | ✓ PASS — accurate, matches the well-documented hallucination phenomenon | This is the standard, widely-documented failure mode of ungrounded generation (often called "hallucination" in the literature) — a model can produce fluent, confident-sounding text with no mechanism verifying it against ground truth, because none exists in a pure generation step | — |
| 6 | B02 | "It isn't lying on purpose. It's doing exactly what it was built to do: predict a plausible next word." | ✓ PASS | Accurate, standard characterization of autoregressive language model training (next-token prediction via a cross-entropy objective) — correctly frames hallucination as an architectural property, not intent | — |
| 7 | B03 | "Now the answer is grounded in something retrieved in real time... the product can actually show its work — a citation, a document snippet, a link straight back to the source." | ✓ PASS — matches real, common product practice | Showing retrieved-source citations is a standard, widely-shipped RAG product pattern (seen across many real search-augmented AI products); the script doesn't name any specific product, keeping this a general-mechanism claim rather than a vendor-specific one | — |
| 8 | B04 | "Whether to show the source... what to do when retrieval comes back empty... whether the product answers anyway... or says plainly, I don't know... every one of those is a choice somebody on the product team has to actually make." | ✓ PASS — sound product-design reasoning, not a claim needing an external citation | These are genuine, widely-discussed RAG product-design decisions (abstention on low-relevance retrieval is a well-known best practice to reduce hallucination risk); correctly framed as design choices rather than something the architecture decides on its own | — |
| 9 | B05 | "RAG doesn't eliminate wrong answers. It changes the kind... invented... vs. misretrieved — grounded in the wrong document, an outdated file, or a passage that technically matched the keywords but missed the actual point." | ✓ PASS — accurate, well-documented limitation | This is a real, well-known RAG failure mode: retrieval can surface irrelevant, outdated, or keyword-matched-but-semantically-wrong passages, and the model can still generate a confident answer grounded in that wrong material. Correctly avoids overclaiming that RAG "solves" hallucination — a known overclaim in casual RAG explainers that this script deliberately does not make | — |
| 10 | B06 | "RAG is what lets a product say, here's where I got this — instead of just, trust me." | ✓ PASS — the reel's thesis, directly supported by rows 1–9 | A fair, well-supported summary framing of the preceding technical claims; doesn't overstate RAG as eliminating error, only as changing what the product can show for its answer | — |
| 11 | B07 | "Why RAG Changes What an AI Product Can Honestly Answer." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of retrieval-augmented generation (the original Lewis et al.
2020 formulation and its now-universal use across the field and industry
documentation). No specific product, vendor, dataset, or numeric benchmark
is named anywhere in the script, so there's nothing that could go stale or
require per-vendor verification.

## Terminology note (not a correction, for reference)

"Hallucination" is the field's standard term for the failure mode described
in B02/B05, but the script never uses that word — it stays in plain
language ("invented," "outdated," "misretrieved") per the audience note
("accessible to a general AI-curious audience"). This is a deliberate,
accurate simplification, not an omission of a term the script needed.

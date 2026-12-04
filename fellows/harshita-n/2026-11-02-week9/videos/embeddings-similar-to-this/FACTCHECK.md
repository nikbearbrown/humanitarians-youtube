# FACTCHECK — embeddings-similar-to-this

Status: **GATE F — PASS.** Like `rag-honest-answers`, `temperature-and-ux`,
`tool-calling-interface`, and `token-limits-ux`, this reel makes real
technical claims about how embeddings and vector similarity work — this
gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "An embedding is a way of converting text, an image, or almost anything else into a list of numbers that captures its meaning... built so that things which mean similar things end up with similar numbers." | ✓ PASS — accurate core mechanism | Standard, well-established definition: an embedding is a dense numeric vector produced by a trained model such that semantically related inputs are mapped to nearby points in that vector space. This is the universal, textbook description used across the embeddings literature and every major provider's documentation | — |
| 2 | B01 | "'Dog' and 'puppy' land close together... 'Car' lands somewhere else entirely, even though none of these words share a single letter in common." | ✓ PASS — accurate, standard illustrative example | A completely standard teaching example in the embeddings literature: semantic closeness is independent of surface-level spelling or shared characters, which is precisely the property that distinguishes embedding-based similarity from string-matching. The specific words are a schematic illustration, not a claimed real measured result — no specific numeric values are asserted anywhere in the script | — |
| 3 | B02 | "Once everything is numbers, finding 'similar' stops being a language problem and becomes a math problem. You're measuring the distance between two points sitting in space." | ✓ PASS — accurate core mechanism | Correct: similarity search over embeddings is implemented as a geometric distance or angle calculation (cosine similarity, Euclidean/dot-product distance, etc.) between vectors — "distance between points" is an accurate, standard plain-language description of this | — |
| 4 | B02 (visual) | The diagram shows a 2D plot of points, described verbally only as "space," not "two-dimensional." | ✓ PASS — a disclosed, standard teaching simplification | Real embeddings are high-dimensional (commonly hundreds to low thousands of dimensions), not 2D. Visualizing embedding space as a 2D scatter of points is the standard, near-universal simplification used across the field's own teaching material (and is what dimensionality-reduction techniques like PCA/t-SNE/UMAP actually produce for visualization). The script's narration never claims the real space is 2-dimensional, so this is an accurate illustrative simplification, not a misleading claim | — |
| 5 | B03 | "Recommendation feeds use it... 'Find similar' buttons use it directly. Semantic search uses it... even RAG's retrieval step... is leaning on this exact same distance calculation." | ✓ PASS — accurate, well-established applications | All four are standard, well-documented real-world applications of embedding similarity search: recommendation systems, "more like this" features, semantic/vector search, and RAG retrieval (which typically embeds the query and retrieves the nearest document chunks by vector distance). No specific product is named — described as general application patterns, which is accurate | — |
| 6 | B04 | "The quality of every 'similar' result depends entirely on how well the embedding actually captures what matters to the user. A strong embedding places genuinely related things close together. A weak one will confidently recommend things that technically land nearby... but aren't actually similar." | ✓ PASS — accurate and well-supported | Accurate: embedding quality is determined by the training data, objective, and model used to produce it, and a poorly-suited embedding can place items near each other in vector space for reasons (e.g., superficial co-occurrence patterns) that don't track the similarity dimension a user actually cares about. This is a well-known, documented limitation discussed in embedding/retrieval evaluation literature, not an invented claim | — |
| 7 | B05 | "When recommendations start to feel off, the fix isn't always better copy, or a redesigned card... sometimes the actual problem is underneath all of that — the similarity measurement itself needs rethinking." | ✓ PASS — sound design reasoning, directly supported by row 6 | A fair design inference that follows from the preceding technical fact: if the underlying vector representation doesn't capture the relevant similarity dimension, no amount of surface-level UI/copy work fixes the output quality. Correctly framed as "the fix isn't always X" rather than "the fix is never X," avoiding overclaiming | — |
| 8 | B06 | "Every time a product tells you 'people who liked this also liked that,' there's a number doing the actual deciding." | ✓ PASS — the reel's thesis, directly supported by rows 1-7 | Fair summary framing. Doesn't claim embeddings are the ONLY mechanism behind every recommendation system (collaborative filtering and other non-embedding techniques also exist and are sometimes used instead or in combination) — the script's claim is scoped to describing what embeddings do when they ARE the underlying mechanism, which is extremely common in modern systems, not a universal claim about every recommender ever built | — |
| 9 | B07 | "Why Embeddings Are the Hidden Engine Behind 'Similar to This.'" | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. Every technical claim checked against standard, well-established
understanding of embeddings and vector similarity search (consistent across
the ML literature and every major provider's documentation). No specific
product, vendor, embedding dimensionality, or numeric similarity score is
named anywhere in the script, so there's nothing that could go stale or
require per-vendor verification.

## Terminology note (not a correction, for reference)

The script says "measuring the distance between two points" throughout,
without naming a specific distance metric. In practice, cosine similarity
is the most commonly used metric for embedding comparison (rather than raw
Euclidean distance), though both are used depending on the system. The
script's plain-language "distance"/"close and far" framing is accurate
regardless of which specific metric a given system uses, so no correction
is needed — naming a specific metric would add jargon without adding
accuracy for this audience.

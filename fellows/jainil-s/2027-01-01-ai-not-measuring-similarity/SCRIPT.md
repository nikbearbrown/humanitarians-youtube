# SCRIPT — Not Measuring Similarity

Week ending 2027-01-01 · `ai-` track · third of three explainers.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:59.2** across 8 beats. Master 16:9 3840×2160. The Short carries no
endcard and runs the same length.

---

### B00 — ASK · 19.61s

*ClaudeComposerAsk*

> Sannu. This is Jainil. Your retrieval keeps handing back the longest documents in the corpus. They are vaguely on topic, so nobody files a bug, and somebody suggests the embedding model is not very good. The model is almost certainly fine. Today: the one division that separates a similarity from a dot product, and why leaving it out fails in the most convincing way possible.

### B01 — BLUF · 14.19s (+0.8s lead silence)

*BrutalistHesitantWriter*

> Your search ranks documents by length. Cosine similarity is a dot product divided by the two vectors' lengths. Skip the division and you are ranking by direction times length — and direction is where the meaning is. Length is just how the document was built.

### B02 — SETUP · 28.71s

*ClaudeBarChart*

> Here is what it costs. Twenty thousand documents across forty topics. Rank by cosine and ninety-three percent of your top ten is genuinely on the query's topic, which is a retrieval system working. Rank by raw dot product on the same vectors, same query, same index, and that falls to thirty-five and a half. For scale, picking ten documents at random out of forty topics would get you two and a half. Fifty-seven points lost, and the only difference between the two runs is whether you divided by the vector lengths.

### B03 — BODY · 26.70s

*CardSet*

> And it is tempting to imagine that is a reordering — the same documents shuffled a bit, some relevance lost at the margin. It is not. The average overlap between the two top tens is zero point four documents out of ten. For sixty-five percent of queries the two rankings have nothing whatsoever in common, and they agree completely on zero percent of them. These are not two versions of one search engine. They are two different search engines that happen to share an index.

### B04 — BODY · 28.56s

*ClaudeBarChart*

> So which documents is it actually choosing? Cosine picks results sitting at the fiftieth percentile by length, which is exactly what you want — length-neutral, because length was divided out. The dot product picks results at the ninety-ninth point five. Every single document in its top ten, across four hundred queries, came from the longest tenth of the corpus. A hundred percent. In this corpus the long documents are about seven and a half times the short ones, and that ratio is doing the ranking, not the query.

### B05 — LAND · 30.18s

*StageRail*

> Three things. Normalise at index time, once, rather than dividing on every query — it is the same answer and you pay for it once. Second, actually check: print the norms of a hundred stored vectors and confirm they are one. Some encoders return unit vectors and some do not, and assuming is how this gets in. And third, re-check after you do any arithmetic on embeddings, because the moment you average two unit vectors or concatenate them, the result is not unit length any more. That is where this bug comes back after you have already fixed it once.

### B06 — HANDOFF · 26.70s

*ClaudeComposerAsk*

> Your turn. Paste this into Claude. Pull a hundred vectors out of your index and print their lengths — if they are not all one, you need to know which scorer you are using. Then take twenty real queries, score them both ways, and compare two things: how much the top tens overlap, and the median document length each method returns. If the overlap is high you were already normalising and you have lost nothing. If it is low, you have just found out that your search has been answering a different question than the one you asked.

### B07 — OUTRO · 3.78s

*HaiTitleOutro*

> Not measuring similarity. This is Jainil. Subscribe.

# FACTCHECK — bm25-search
| Beat | Claim | Source | Status |
|---|---|---|---|
| B02 | Inverted index: for each word, the passages containing it | standard IR; RESEARCH_PLAN §4.2 | ✅ |
| B03–B05 | BM25: rare words weigh more (IDF), term-frequency saturation, length normalization | Robertson & Zaragoza (2009) | ✅ |
| B05 | k1 = 1.5, b = 0.75 | RESEARCH_PLAN §4.2 (bm25s defaults) | ✅ |
| B06 | Stemming (directed → direct), numbers kept whole (5,830.5 → 5830.5), single letters kept (Vitamin D), possessives dropped (Blair's → blair) | RESEARCH_PLAN §4.2 | ✅ |
| B07 | Synonyms don't match; common words inside names ("The Who") are lost | RESEARCH_PLAN §4.2 "Known gaps" | ✅ |
| B08 | Top-5 recall of gold passages: whole question 42%; one query per step with earlier answers filled in 82% (gold decomposition, an upper bound) | RESEARCH_PLAN §4.2 retrieval check, 700 tuning questions, no model | ✅ (labelled upper bound) |
| B09 | 0.7 ms per search; build 4.3 s; collection 16,598 passages | RESEARCH_PLAN §4.2, §5.1 | ✅ (machine not stated; not claimed) |

# Frictional Log, Weekly Progress (ameya-d)

## 2026-12-17, ESCI GraphRAG (authored 2026-12-17)

- **Working on:** a measured study of whether a product knowledge graph improves e-commerce search, on Amazon's ESCI dataset, plus bringing the fellows folder up to date on main.
- **Tried / expected:** I expected the graph to clearly beat a strong hybrid retrieval baseline. I built the full pipeline (LLM extraction, entity resolution, a Neo4j graph, query linking, graph rerank and expand) and evaluated it with held-out test queries and paired-bootstrap confidence intervals.
- **Where it resisted / what I did next:** graph reranking did NOT significantly move nDCG overall (the CI includes 0). Instead of claiming a win, I reported that plainly, then sliced the result: the graph helps on the 80 queries with a linked brand (+0.027 nDCG), and type expansion gives a small but significant recall gain. Error analysis showed many misses are typos or vague queries, so I noted the next gain is spelling robustness, not more graph.
- **What Claude contributed / what I accepted or changed:** Claude helped assemble this report and deck from the project's own README and DECISIONS. I kept the honest negative result and the confidence intervals rather than rounding them into a positive headline.
- **Understand now / still open:** a knowledge graph is not a free win; it pays off where the query links cleanly and for recall. Still open: a larger brand-linked test set, and spelling-robustness on the query side.

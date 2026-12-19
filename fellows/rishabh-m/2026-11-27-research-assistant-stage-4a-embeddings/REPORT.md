# Stage 4A — chunks and embeddings: finding papers by meaning, not only by words

**Week:** 23–27 Nov 2026 · commit days Nov 23 · 25 · 27
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`c0e8dda`](https://github.com/RishabhHM/AI-Research-Assistant/commit/c0e8ddab0552a42a3dd539194a36e78b69d22f79)

- **Drive:** https://drive.google.com/drive/folders/10CHI6ptm1tL2Vmq3erSe10XdUY9swSkC
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-11.mp4` (16:9, 5:32) · `short/research-assistant-part-11-short.mp4` (9:16, 1:06)
- **Previous:** [Stage 3B](../2026-11-20-research-assistant-stage-3b-search/)

## What this stage was for

Keyword search can't connect "RAG" with "retrieval augmented generation", or find a concept phrased
differently. Stage 4 splits papers into chunks, embeds each chunk, and later combines BM25 with vector
similarity. 4A builds the chunks, the embeddings, the vector index and the indexer that keeps it in sync.
The bar: Stage 3's judged baseline, **P@5 0.62, MRR 0.89**.

Decisions: **local embeddings through Ollama** (no API key, no cost, no paper text leaving the machine);
**one document per chunk** with the paper's fields copied in, so filters apply inside the vector search;
**embeddings only in the index** until measurement says they are expensive to recreate.

## What was built (5 commits)

| Step | What it does |
|---|---|
| 1 · Chunker | A pure, tested function, with rules designed from the one parsed paper: one abstract chunk per paper (so unparsed papers are findable too); Docling's title block and duplicate abstract dropped; **stop at References**, which drops the appendices too; sections under 80 words merged, over 500 split into 400-word windows sharing 50. Sizes are settings |
| 2 · Model + client | Two local models measured on all 803 abstracts (below); `EmbeddingClient` with batching and prefixes inside the client; `truncate: false`, so oversized text is an error; vector count and dimension checked on every reply; `/health` checks the model |
| 3 · Chunk index | `arxiv-chunks` behind its own alias; `knn_vector` HNSW on the `lucene` engine, cosine (the course's `nmslib` is deprecated; `lucene` filters during the graph search); dimension from settings, model name in `_meta` |
| 4 · Chunk indexer | One `indexed_at` queue for both indices; a rejected batch is retried paper by paper; an unreachable model stops at once; new chunks written before leftovers are deleted; batches of 50; the DAG re-indexes after `process_pdfs` |
| 5 · Decision point | 40 PDFs parsed and timed; a table-rule bug fixed at its root; **rejected** (the model refused a paper's text) separated from **failed** (the search index refused a document) |

## Choosing the embedding model (CPU only, Docker on a Mac)

| | `nomic-embed-text` (chosen) | `mxbai-embed-large` |
|---|---|---|
| Parameters / dimensions | 137 M / 768 | 334 M / 1,024 |
| Context | 2,048 tokens | **512 tokens** — 6 of 19 chunks too long |
| 803 abstracts | **219 s** | 751 s |
| P@5 / MRR, vectors only | **0.64** / 0.78 | 0.54 / 0.86 |

Vectors fixed what BM25 couldn't ("RAG" 0.6 → 0.8, "multi-agent RL" 0.2 → 0.4) while BM25 kept exact
phrasing and the top-1 position: they fail on different queries, which is the case for hybrid search in 4B.

## Results

| Measure | Value |
|---|---|
| Chunker on the parsed paper | 56 sections → 19 chunks, as predicted |
| First full fill | 803 papers, 821 chunks in 3 min 48 s |
| Real vector search | "GNN" → graph neural networks; a section chunk in the top 5 for a RAG query |
| Decision-point run | 40 PDFs, ~37 s each, 37 parsed; ~20 section chunks per paper; 3.7 chunks/s |
| One day of papers | ~25 min of embedding vs ~2.6 h of parsing: **parsing is the bottleneck** |
| After the Step 5 fixes | rebuild: 803 papers, 1,579 chunks, 0 rejected; 93 tests |

## The table-rule bug

Docling writes tables as Markdown. A separator row (`|-------|`) is **one word** to a word-based chunker
but **hundreds of tokens** to the model, so one paper's chunk overflowed the context. Step 4's isolation
worked, but the paper then sat alone in the queue, and Stage 3's "papers waiting, none indexed → raise"
rule turned every run red and blocked every rebuild. Fixed twice: table-rule tokens are dropped before
counting, and a paper the model rejects is reported and left queued instead of failing the run.

## Decision: no Alembic yet

Each chunk's vector is already stored in the index's `_source`, so most index changes can copy vectors
without re-embedding. A full re-embed is ~80 min at worst. Revisit when it passes ~2 h (~1,200 parsed
papers). No extra week was needed: the bug cost hours.

## Deferred

Parse more PDFs (only 38 of 803) and re-measure · a `_reindex`-based rebuild that copies vectors · an
attempt limit for papers the model keeps rejecting (a schema change) · sentence-aware chunk edges.

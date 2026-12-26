# Frictional log — AI Research Assistant, Stage 4A (chunks and embeddings)

## 2026-11-27 — chunks, a measured embedding model, and one bad paper that can't block the rest

- **Drive:** https://drive.google.com/drive/folders/10CHI6ptm1tL2Vmq3erSe10XdUY9swSkC
- **Evidence of commit:** [`c0e8dda`](https://github.com/RishabhHM/AI-Research-Assistant/commit/c0e8ddab0552a42a3dd539194a36e78b69d22f79)

**What I was working on.** The first half of Stage 4: a chunker, choosing and wrapping a local embedding
model, a vector-capable chunk index, a chunk indexer on the existing `indexed_at` queue, and a run at the
decision point to time everything and decide whether embeddings need durable storage.

**What I tried, and what I expected.**
- I expected Docling's sections to be usable as chunks almost as they are.
- I expected the bigger embedding model to be the better one.
- I expected words to be a fair stand-in for tokens.
- I expected the indexer to take about 3 hours.

**Where it resisted, and what I did next.**
- **The parsed paper's sections weren't chunks.** The first "section" was the author list, an "Abstract"
  section duplicated the metadata, and ~40 appendix sections followed "References". I designed the rules
  from that paper: drop the duplicates, stop at References, merge small sections, split long ones.
- **The bigger model lost.** `mxbai-embed-large` was 3.4× slower, scored lower, and its 512-token
  context couldn't hold 6 of the 19 chunks. `nomic-embed-text` won on all three.
- **Words aren't tokens, twice.** A 480-word chunk was 923 tokens, so I set `truncate: false` to make an
  oversized chunk an error. Then on Friday a Markdown table separator, one "word" to the chunker, was
  hundreds of tokens to the model. The paper sat alone in the queue, a Stage 3 rule meant for systematic
  failures turned the run red, and no rebuild could have finished. I dropped table-rule tokens before
  counting, and separated *rejected* (the paper's data) from *failed* (the system).
- **The fallback threw away good work.** Retrying the whole batch paper by paper discarded vectors that
  had already succeeded; now only the rejected group is retried.
- **The indexer was bigger than its estimate:** one queue for two indices, isolation for bad papers,
  stopping at once when the model is unreachable, and writing new chunks before deleting old ones.
- **A scripted edit cut `index.py` at the wrong marker** and dropped the papers mapping; ruff's parse
  error caught it and I rebuilt the file. Lesson: cut by a unique marker.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  tests, and with checking the logic before each commit.
- **Relevance judgments:** the vector results surfaced 53 papers nobody had judged. Claude judged them at
  my request, to save time, by the same rules as Stage 3; I rechecked the judgments.
- Accepted:
  - **Local embeddings through Ollama** instead of the course's hosted API.
  - **`nomic-embed-text`**, on measured speed, context fit and P@5.
  - **HNSW on `lucene`, cosine,** over the deprecated `nmslib`.
  - **One queue for both indices** instead of a second column, which would need a schema change.
  - **No Alembic yet:** vectors stored in the index can be copied; a full re-embed is ~80 min.
- Reversed from my plan:
  - **"Delete old chunks first"** became **write first, then delete leftovers**, so a failed write
    leaves no gap.
- Deferred:
  - **Sentence-aware chunk edges.** A window can start mid-citation; the 50-word overlap loses nothing.

**What I understand now, and what I still do not.**
- Understood:
  - **How HNSW works here:** embedding happens in our code at index and query time; OpenSearch builds a
    graph per segment and rebuilds it on merges; queries walk the graph's layers to the nearest
    neighbours.
  - Vectors and BM25 fail on different queries — that is what hybrid fusion needs.
  - Parsing, not embedding, is the bottleneck.
- Not understood / not verified:
  - Only 38 of 803 papers are parsed, so section chunks are under-measured.
  - Embedding quality is measured on abstracts only; the relevance check for vectors on sections waits
    for more parsed papers.
  - A paper the model keeps rejecting is retried every run; it needs an attempt limit if they accumulate.

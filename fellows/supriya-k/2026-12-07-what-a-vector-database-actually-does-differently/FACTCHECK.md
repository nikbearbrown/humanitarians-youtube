# Sources & Fact-Check — what-a-vector-database-actually-does-differently

**Checked:** 2026-12-06. Every number and mechanism claim traces either to a primary source below (the model's own
card, the foundational paper, or the documentation of the tool used) or to the saved output of a script in `py/` /
query in `sql/` that was actually run. Nothing is approximated beyond the rounding stated in the narration.

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | `sentence-transformers/all-MiniLM-L6-v2` model card (README.md, snapshot c9745ed1d9f207416be6d2e6f8de32d1f16199bf) | the cached file, read locally | B05: what the numbers are, how the model learned |
| S2 | Reimers & Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks", EMNLP 2019 (arXiv 1908.10084) | arXiv abstract page | background: embeddings compared by cosine similarity |
| S3 | sentence-transformers docs, *Semantic Search* | GitHub source of the docs page (`UKPLab/sentence-transformers`, `examples/sentence_transformer/applications/semantic-search/README.md`); the rendered sbert.net page truncated on fetch | B07, B11: the mechanism; keyword contrast; exact vs approximate |
| S4 | sentence-transformers 6.3.0, `util.semantic_search` docstring | the installed library, read locally | B10: top few, with scores |
| S5 | SQLite docs, *SQL Language Expressions* (LIKE), sqlite.org/lang_expr.html | the page | B03, B04: what `LIKE '%pet%'` matches |
| S6 | sqlite-vec docs (alexgarcia.xyz/sqlite-vec: home, API reference, KNN) | the pages | B07, B11: cosine distance; brute-force search |
| S7 | pgvector README (github.com/pgvector/pgvector) | the page | B11: exact by default; an index trades some recall for speed |
| S8 | Malkov & Yashunin, HNSW (arXiv 1603.09320) | arXiv abstract page | B11 background only (not named in the narration) |
| S9 | Pinecone, *What is a Vector Database* (vendor explainer, secondary) | the page | B13 corroboration: similarity vs exact match |

### What the sources say (verbatim)

- **S1.** "It maps sentences & paragraphs to a 384 dimensional dense vector space and can be used for tasks like
  clustering or semantic search." · "We used the pretrained `nreimers/MiniLM-L6-H384-uncased` model and fine-tuned in
  on a 1B sentence pairs dataset. We use a contrastive learning objective: given a sentence from the pair, the model
  should predict which out of a set of randomly sampled other sentences, was actually paired with it in our dataset." ·
  "we compute the cosine similarity from each possible sentence pairs from the batch. We then apply the cross entropy
  loss by comparing with true pairs." · "Given an input text, it outputs a vector which captures the semantic
  information."
- **S2.** "derive semantically meaningful sentence embeddings that can be compared using cosine-similarity" ·
  "from 65 hours with BERT / RoBERTa to about 5 seconds with SBERT" (most similar pair among 10,000 sentences).
- **S3.** "The idea behind semantic search is to embed all entries in your corpus, whether they be sentences,
  paragraphs, or documents into a vector space." · "At search time, the query is embedded into the same vector space
  and the closest embeddings from your corpus are found." · "unlike keyword search engines that can only find
  documents based on lexical matches" · "Searching a large corpus with millions of embeddings can be time-consuming if
  exact nearest neighbor search is used" · "In that case, Approximate Nearest Neighbor (ANN) can be helpful."
- **S4.** "This function performs by default a cosine similarity search between a list of query embeddings and a
  list of corpus embeddings." · "top_k (int, optional): Retrieve top k matching entries. Defaults to 10." · results
  "sorted by decreasing cosine similarity scores".
- **S5.** "A percent symbol ("%") in the LIKE pattern matches any sequence of zero or more characters in the
  string." · "Any other character matches itself or its lower/upper case equivalent (i.e. case-insensitive
  matching)." · "SQLite only understands upper/lower case for ASCII characters by default."
- **S6.** "A vector search SQLite extension that runs anywhere!" · `vec_distance_cosine`: "Calculates the cosine
  distance between vectors `a` and `b`." · the scalar function with "an `ORDER BY` clause to perform a brute-force KNN
  query."
- **S7.** "By default, pgvector performs exact nearest neighbor search, which provides perfect recall." · "You can add
  an index to use approximate nearest neighbor search, which trades some recall for speed." (index types: HNSW,
  IVFFlat)
- **S8.** "approximate K-nearest neighbor search based on navigable small world graphs with controllable hierarchy" ·
  "allows a logarithmic complexity scaling". (The abstract does not itself state a speed-for-exactness trade; S7 does.)
- **S9.** "A vector database indexes and stores vector embeddings for fast retrieval and similarity search" · "In
  vector databases, we apply a similarity metric to find a vector that is the most similar to our query." ·
  traditional databases query "for rows in the database where the value usually exactly matches our query".

## Run provenance

| | |
|---|---|
| Software | Python 3.12.13 (Homebrew; the only local Python here that can load SQLite extensions); sentence-transformers 6.3.0, torch 2.15.0, transformers 5.26.0, numpy 2.5.5, sqlite-vec 0.1.9 (SQLite 3.53.3 inside Python). SQL beats: system `sqlite3` CLI 3.54.0. All free; installed in a scratch venv |
| Model | `sentence-transformers/all-MiniLM-L6-v2`, snapshot c9745ed1…, `model.safetensors` SHA-256 53aa51172d142c89…; loaded offline (`HF_HUB_OFFLINE=1`), CPU, `normalize_embeddings=True` |
| Data | nine made-up school notes (`py/pages.py`): notes 1–4 are the hamster pages from the RAG reels; 5–9 added; note 9 is the deliberate "pets" trap |
| Database | `py/build_db.py` → `py/pages.db`, one table `pages(id, text, embedding)`; embedding = 384 float32 numbers |
| Closeness | `1 - vec_distance_cosine(embedding, ?)` = cosine similarity. Cross-checked two ways: numpy picks the same top note (`vector_search.out`: "numpy agrees: True"); multiplying the two lists number by number and summing gives 0.486 (`peek.out`), the same as SQLite's score |
| Repeatability | every script and query run twice on 2026-12-06; outputs byte-identical (`cmp`). Re-run: `py/*.py` → compare with `py/*.out`; `sqlite3 -header -column py/pages.db < sql/X.sql` → compare with `sql/X.out` |
| Code on screen | `sql/q1_hamster.sql` (3 lines), `sql/q2_question.sql` lines 1–8; `py/vector_search.py` lines 13–19 and 27–32. All ≤ 35 characters per line |

## Claims

| # | Beat | Claim (spoken or on screen) | Evidence | Status |
|---|---|---|---|---|
| 1 | B01 | Nine notes in a database | `build_db.out`: "rows: 9" | ✓ |
| 2 | B01 | The question and note 3 share no words | `vector_search.out`: note 3 "shared words=0" (whole words, case-folded) | ✓ |
| 3 | B03 | WHERE keeps rows whose text contains these exact letters | S5 (`%` = any characters; otherwise each character matches itself, case-insensitive) | ✓, Flag A |
| 4 | B04 | "hamster" finds both hamster notes | `q1_hamster.out`: rows 1, 3 | ✓ |
| 5 | B04 | The question's words find one note: "No pets are allowed on the school bus." | `q2_question.out`: row 9 only | ✓ |
| 6 | B04 | The letters p-e-t sit inside "pets" | S5; note 9 is the only note containing "pet" | ✓, Flag B |
| 7 | B05 | An embedding is a list of 384 numbers made by a model | S1; `build_db.out` "numbers per note: 384"; `peek.out` | ✓ |
| 8 | B05 | The model learned from a billion sentence pairs that belong together to give them similar numbers | S1 ("1B sentence pairs"; contrastive objective on cosine similarity of true pairs) | ✓, Flag C |
| 9 | B05 | Stored in the same row as the text (on screen) | `build_db.py`: `pages(id, text, embedding)` | ✓ |
| 10 | B07 | No WHERE; compares numbers with every note, sorts closest first | `vector_search.py` lines 13–19; S6 | ✓ |
| 11 | B08 | Top: hamster food note at 0.49, zero words in common | `vector_search.out`: 0.486 [3], shared words=0 | ✓ |
| 12 | B08 | No-pets note 0.25; bus note about zero | `vector_search.out`: 0.246 [9]; −0.014 [2] | ✓ |
| 13 | B09 | Score = multiply number by number, add it up | `peek.out`: "question x note 3: 0.486" = SQLite's 0.486. Holds because the vectors are normalised (length 1), which makes cosine similarity equal to this sum | ✓, Flag D |
| 14 | B09 | A note against itself scores exactly one | `peek.out`: "note 3 x itself: 1.000" | ✓ |
| 15 | B09 | Unrelated notes *here* land near zero | `vector_search.out`: wash hands 0.008, bus −0.014, library 0.048 | ✓ (scoped by "here") |
| 16 | B10 | Field-trip question: SQL returns nothing; vector returns the school play at 0.29 | `no_match.out`: "SQL rows: 0"; 0.286 [8] | ✓ |
| 17 | B10 | That's why it returns the top few, with their scores | S4 (`top_k`, results sorted with scores); S3 | ✓, Flag E |
| 18 | B11 | With nine notes it checks every one | S6 ("brute-force KNN query" for the `ORDER BY` form used here) | ✓ |
| 19 | B11 | With millions, real vector databases add an index that checks a nearby neighborhood; faster, sometimes misses the very closest | S7 ("trades some recall for speed"); S3 (ANN for "millions of embeddings"); S8 (graph-based neighborhoods); S9 ("provides approximate results") | ✓, Flag F |
| 20 | B12 | This is the find-the-page step of RAG | the RAG reels' own definition (find the page → answer from it); S3 | ✓ |
| 21 | B12 | Counting shared words picked the bus page | `what-is-rag-eli5/py/rag_v1.out`: bus page score 4 (the most), → "I don't know." | ✓ |
| 22 | B12 | Searching by closeness picks the food page at 0.7 | `callback.out`: 0.697 [3] | ✓ |
| 23 | B13 | Regular database: rows where a condition is exactly true | S5; S9 ("exactly matches") | ✓ |
| 24 | B13 | Vector database: rows whose embeddings sit closest; always an answer, ranked, never a guarantee | S3, S9; `no_match.out` (an answer even when none is relevant) | ✓ |

## Flags

- **A (approved in plan, decision 3).** The SQL is `LIKE '%…%'` (pattern match on letters), not `=`. The narration
  says "contains these exact letters", which is exactly what `LIKE` with `%` does.
- **B.** Note 9 shares the whole word "the" with the question, not "pet": the SQL hit is a *substring* hit ("pet"
  inside "pets"). The narration says exactly that.
- **C.** "Give them similar numbers" paraphrases S1's contrastive objective (raise the cosine similarity of true pairs
  over random ones). The billion-pair figure is the model card's, not something I measured.
- **D.** "Multiply number by number and add it up" is cosine similarity *for length-1 vectors*. We store length-1
  vectors (`normalize_embeddings=True`), and `peek.out` shows the sum equals SQLite's score. Not said aloud: for
  un-normalised vectors you'd also divide by the lengths.
- **E.** Real systems choose how many to return (`top_k`, S4); some also set a score cut-off. I say only "the top few,
  with their scores", which S4 supports directly.
- **F.** pgvector is exact *by default*, and the index is optional (S7). The narration says "with millions, real
  vector databases add an index", the case S3 and S7 describe. I do not claim anything about sqlite-vec's `vec0`
  table, and I do not name HNSW aloud.

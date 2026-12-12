# PLAN — what-a-vector-database-actually-does-differently (cli-explainer)

**Status: APPROVED 2026-12-06** (decisions 1–6 as suggested). GATE P PASS 2026-12-06. Masters delivered 2026-12-06: 16:9 167.64s 1.55 Mbps; 9:16 172.14s 1.72 Mbps — bitrates ACCEPTED as-is by Supriya 2026-12-06.
Voice `af_bella` (Bella), persona none, narrator identity "Supriya". Title "What a Vector Database Actually Does
Differently". Same depth standard as the last reels: no unexplained jargon, no dumbed-down ideas.
Finals: `2026-12-07-what-a-vector-database-actually-does-differently.mp4` (16:9) and
`2026-12-07-what-a-vector-database-actually-does-differently-vertical.mp4` (9:16), both genuine 4K, full-length 9:16.

## What's feasible locally (investigated 2026-12-06)

| Option | Status | Verdict |
|---|---|---|
| `sentence-transformers/all-MiniLM-L6-v2` | **already in the HF cache** (snapshot c9745ed1…); loads with `HF_HUB_OFFLINE=1` | **use**: free, offline, the standard semantic-search starter model, with a primary model card |
| `sqlite-vec` v0.1.9 (SQLite vector-search extension) | pip-installed; loads in SQLite 3.53.3 | **use**: the vector search runs *inside the same SQLite table* as the SQL query |
| ollama embedding model (e.g. nomic-embed-text) | not pulled; only llama3.2 is local | not needed |
| Python | `/usr/local` 3.13 and Apple 3.9 can't load SQLite extensions; Homebrew 3.12 can | scratch venv on Homebrew 3.12: sentence-transformers 6.3.0, torch 2.15.0, transformers 5.26.0, numpy 2.5.5, sqlite-vec 0.1.9 |

All free, no keys. SQL queries run in the system `sqlite3` CLI, the same way as the earlier SQL reels (`sql/*.sql` → `sql/*.out`).

## The real demo (`py/`, `sql/`; every output run twice, byte-identical)

**The data:** nine made-up school notes in one SQLite table `pages(id, text, embedding)`: the four hamster pages from
the RAG reels, plus five more. One of them is a deliberate trap: note 9, "No pets are allowed on the school bus."
`build_db.py` stores each note's text **and** its embedding (384 numbers) in the same row.

**The question:** "What snacks does the furry pet enjoy?" The answer is note 3, "Our hamster likes to eat broccoli
and popcorn." **They share zero words.**

1. **SQL works when the words match** (`sql/q1_hamster.sql`: `WHERE text LIKE '%hamster%'`) → notes 1 and 3. Correct.
2. **SQL on the question's words** (`sql/q2_question.sql`: `LIKE '%snack%' OR '%furry%' OR '%pet%' OR '%enjoy%'`)
   → **one row, the wrong one:** note 9, "No pets are allowed on the school bus." The letters p-e-t sit inside "pets".
   SQL checks letters, not meaning.
3. **Vector search, same table, same question** (`py/vector_search.py`: `ORDER BY 1 - vec_distance_cosine(embedding, ?)`):

   | closeness | note | words shared with the question |
   |---|---|---|
   | **0.486** | 3 Our hamster likes to eat broccoli and popcorn. | **0** |
   | 0.367 | 1 Our class hamster is named Pickles. | 0 |
   | 0.246 | 9 No pets are allowed on the school bus. | 1 ("the") |
   | 0.238 | 6 Pickles sleeps all day and runs on his wheel at night. | 0 |
   | … | … | |
   | −0.014 | 2 The bus leaves the school at the end of the day. | 1 |

   An independent numpy computation picks the same top note.
4. **What an embedding really is** (`py/peek.py`): the question → `+0.027 +0.001 +0.061 +0.081 −0.080 +0.040 …`
   (384 numbers); note 3 → `+0.058 −0.025 +0.017 +0.009 −0.027 −0.021 …`. Real values, not illustrations.
5. **The honest limit** (`py/no_match.py`): "What time is the field trip?" No note answers it. SQL: **0 rows**.
   Vector search still returns a best match: the school play, **0.286**. It always returns the *closest* row, even
   when nothing is relevant.
6. **Callback to the RAG reel** (`py/callback.py`): "What does the hamster eat?" (the ELI5 reel's word-counting
   picked the bus page, which shared "the" 4 times) → vector search picks the food page, **0.697**.

## Sources (read at source)

| | Source | Verified wording | Used for |
|---|---|---|---|
| S1 | all-MiniLM-L6-v2 model card (cached locally, README.md of the snapshot) | "maps sentences & paragraphs to a 384 dimensional dense vector space and can be used for tasks like clustering or semantic search"; fine-tuned "on a 1B sentence pairs dataset" with a contrastive objective: "given a sentence from the pair, the model should predict which out of a set of randomly sampled other sentences, was actually paired with it"; "outputs a vector which captures the semantic information" | what an embedding is, where the numbers come from |
| S2 | Reimers & Gurevych, *Sentence-BERT* (EMNLP 2019, arXiv 1908.10084) | "semantically meaningful sentence embeddings that can be compared using cosine-similarity"; most-similar pair in 10,000 sentences "from 65 hours with BERT / RoBERTa to about 5 seconds with SBERT" | the foundational method; cosine comparison |
| S3 | SBERT docs, *Semantic Search* | corpus embedded "into a vector space"; query "embedded into the same vector space and the closest embeddings from your corpus are found"; "unlike keyword search engines that can only find documents based on lexical matches"; ANN for "millions of embeddings" *(fetched page was truncated; I will re-read these lines at source before they go into FACTCHECK)* | the mechanism; keyword contrast |
| S4 | SQLite docs, *lang_expr* (LIKE) | "%" "matches any sequence of zero or more characters"; case-insensitive for ASCII by default | why `%pet%` matched "pets" |
| S5 | sqlite-vec docs (alexgarcia.xyz/sqlite-vec) | "A vector search SQLite extension"; `vec_distance_cosine` "Calculates the cosine distance"; `ORDER BY` over the function = "a brute-force KNN query" | our search checks every row |
| S6 | pgvector README | "By default, pgvector performs exact nearest neighbor search, which provides perfect recall." "You can add an index to use approximate nearest neighbor search, which trades some recall for speed." (HNSW, IVFFlat) | how real vector DBs scale |
| S7 | Malkov & Yashunin, HNSW (arXiv 1603.09320) | "approximate K-nearest neighbor search based on navigable small world graphs"; "logarithmic complexity scaling" (the abstract does **not** state the speed/exactness trade; S6 does) | the index name, only if mentioned |
| S8 | Pinecone, *What is a vector database* | "A vector database indexes and stores vector embeddings for fast retrieval and similarity search"; traditional DBs query rows where the value "exactly matches our query" | vendor definition (secondary; corroborates S3/S6) |

## Beats (16, target ≈430 words so the 16:9 stays under ~175s and the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about what a vector database actually does differently from a regular database." |
| B01 PROBLEM | Manim | Nine school notes in one table. The question "What snacks does the furry pet enjoy?" The answer, note 3, is right there and shares no words with it. |
| B02 CLI | composer | `claude "put nine school notes in a SQLite table and search them for my question's words"` |
| B03 CODE | code | `sql/q2_question.sql` (and the one-line `q1_hamster.sql`) |
| B04 OUTPUT | Manim | `hamster` → notes 1 and 3: SQL is exact, and great at it. The question's words → note 9, the "No pets" note. `%pet%` matched letters inside "pets" (S4). `WHERE` keeps rows where the condition is literally true: letters, not meaning. |
| B05 EMBEDDING | Manim | A model turns each note into a list of 384 numbers: the real first six for the question and note 3. It learned from a billion sentence pairs to give texts that go together similar numbers (S1). Stored in the same row as the text. |
| B06 CLI (change) | composer | `claude "store each note's embedding in the same table and rank every note by how close it is to my question"` |
| B07 CODE | code | `py/vector_search.py` (the `ORDER BY 1 - vec_distance_cosine(...)` query) |
| B08 OUTPUT | Manim | The real ranking as bars: 0.486 note 3 (0 shared words) … the "No pets" note 0.246 … the bus note −0.014. |
| B09 CLOSENESS | Manim | What the score means, using only real numbers: compare the two lists number by number; 1 = pointing the same way, 0 = unrelated, below 0 = opposite leanings (S2, S5). No invented 2-D picture (decision 4). |
| B10 THE LIMIT | Manim | "What time is the field trip?" SQL: 0 rows, honest. Vector: the school play, 0.286. It always hands back the closest row, relevant or not; real systems keep the top few and/or set a cut-off. |
| B11 SCALE | Manim | Nine notes: it checks every one (S5). Millions: real vector databases add an index that checks only a neighbourhood, and trade a little accuracy for speed (S6). |
| B12 RAG | Manim | This is the "find the page" step of RAG. The ELI5 reel's word-counting picked the bus page for "What does the hamster eat?"; vector search picks the food page, 0.697. |
| B13 SUMMARY | Manim | A regular database returns rows where a condition is exactly true: perfect for IDs, dates, prices. A vector database returns the rows whose meaning-numbers are closest: always an answer, ranked, never a guarantee. |
| B14 NEXT STEPS | composer | `claude "embed my notes with a local model and show me the top three matches and their scores for a question"` |
| B15 OUTRO | outro | "What a vector database actually does differently. I am Supriya." |

Handle "Supriya" on every beat as in prior reels (composer folderLabel, code-beat chip, Manim corner, outro, endcard).

## Decisions for you

1. **Data.** The nine school notes (the four RAG-reel hamster pages + five, including the "No pets" trap). Continuity
   with the RAG trilogy, and the zero-overlap contrast is verified. **Approve?**
2. **Stack.** all-MiniLM-L6-v2 (local) + sqlite-vec, so text search and vector search run on **one SQLite table**.
   The demo venv lives in the scratchpad (toolkit `.venv` has no torch); exact versions get pinned in FACTCHECK so the
   `.out` files can be reproduced. **Approve?**
3. **How I describe the SQL side.** The query uses `LIKE '%pet%'`, which is pattern matching on letters, not
   strict `=`. Narration will say "matches the exact letters you typed" rather than claiming `=`. **OK?**
4. **No invented closeness diagram.** You asked for real scores, not an illustration, so B09 explains the score
   using only real numbers. (A 2-D projection of the real embeddings is possible but distorts distances, so I'd
   skip it.) **Agree?**
5. **Beats B10 (the limit), B11 (scale), B12 (RAG callback).** All three are real and sourced, but they cost
   ≈90 words. If the script runs long, I'd cut B12 first. **Keep all three for now?**
6. **Intro wording.** "Hi, I am Supriya and this video is about what a vector database actually does differently
   from a regular database." **OK?**

## Flags for FACTCHECK (to resolve at GATE P)

- A. "Closeness" on screen = cosine similarity (1 − sqlite-vec's cosine distance). Values computed on normalised
  vectors; numpy cross-check agrees on the top note.
- B. Note 9 shares the word "the" with the question, not "pet": the SQL hit is a *substring* hit inside "pets".
- C. The "billion sentence pairs" line comes from the model card (S1), not from my own measurement.
- D. "Real vector DBs use approximate indexes" is sourced to pgvector (S6). sqlite-vec's docs only say the
  `ORDER BY` form is brute force (S5); I won't claim anything about its `vec0` table.
- E. The S3 quotes came back from a truncated fetch; re-read at source before citing.
- F. Bitrate: flat frames have given ~1.2–1.8 Mbps in prior reels. If low, I'll flag it for your decision, not pad.

## Gates

1. PLAN approval ✓ 2026-12-06
2. NARRATION-SCRIPT + FACTCHECK + PEDAGOGY → GATE P ✓ 2026-12-06
3. Audio (Kokoro, af_bella) → beat_sheet → scenes → test renders checked by frame
4. 16:9 + 9:16 masters ✓ 2026-12-06 → bitrates accepted, listen OK 2026-12-06; committed + pushed c066135a

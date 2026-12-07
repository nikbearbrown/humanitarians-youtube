# NARRATION-SCRIPT — what-a-vector-database-actually-does-differently

**Format:** CLI-explainer, 16-beat spine (required 12 + four explain/output beats; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none: direct author attribution, visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism
stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16
is full-length.

**GATE P PASS — signed by Supriya 2026-12-06 (flag G: no change; flag H: "perfect for" → "right for").** Every number spoken or shown traces to the saved
output of a script in `py/` or a query in `sql/` (each run twice on 2026-12-06, byte-identical) or to a source quoted
in `FACTCHECK.md`.

**The through-line:** a regular database keeps the rows where a condition is literally true, so it can only find
the letters you typed. A vector database stores a list of numbers with each row, made by a model so that texts which
mean similar things get similar numbers, and returns the rows whose numbers are closest to the question's. It finds
meaning with no shared words, but it always returns *something*: closest is not the same as right.

**Approved (plan decisions 1–6, 2026-12-06):** the nine school notes (four RAG-reel hamster pages + five, including
the "No pets" trap); all-MiniLM-L6-v2 + sqlite-vec on one SQLite table; SQL described as matching "exact letters"
(it's `LIKE`, not `=`); no invented closeness diagram, only real numbers; beats B10, B11, B12 kept; the intro below.

**Plain words for the voice:** "regular database" for relational/SQL database; "embedding" is defined once (B05) as
"a list of numbers made by a model"; "closeness" for cosine similarity; "rows" and "notes" for records; "index …
checks only a nearby neighborhood" for approximate nearest-neighbor search. Never spoken: "vector space",
"dimension", "cosine", "semantic", "nearest neighbor", "ANN", "HNSW", "query", "transformer", "recall", "lexical".
"SQL" is said as letters (Kokoro: /ˌɛskjˌuːˈɛl/) and defined on first use. "rag" is written lowercase so Kokoro says
/ɹæɡ/, as in the RAG reels; on screen it stays "RAG".

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about what a vector database actually does differently from a regular database.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "what does a vector database do that a regular database can't?"`;
output lines "it searches by closeness, not exact match" / "rows come back ranked".

**B01 — PROBLEM**
> Nine school notes in a database. The question: what snacks does the furry pet enjoy? The answer is right there, in note three: our hamster likes to eat broccoli and popcorn. But they don't share a single word.

*On screen:* the nine notes as table rows (`py/pages.py`, ids 1–9). The question above them. Note 3 highlights; the
question's words and note 3's words side by side, "words in common: **0**" (`vector_search.out`, "shared words=0").

**B02 — CLI**
> The ask. Search the notes the regular way, with the question's words.

*On screen:* greeting "The ask,", `claude "put nine school notes in a SQLite table and search them for my question's words"`.

**B03 — CODE**
> This is SQL, the language of regular databases. WHERE keeps only the rows whose text contains these exact letters.

*On screen:* `sql/q2_question.sql` verbatim (lines 1–8: the four `LIKE '%…%'` conditions), with the three-line
`sql/q1_hamster.sql` above it.

**B04 — OUTPUT**
> Search for hamster, and SQL finds both hamster notes, exactly. Search the question's words, and it finds one note: no pets are allowed on the school bus. The letters P, E, T sit inside pets. SQL matches letters, not meaning.

*On screen:* `q1_hamster.out`: rows 1 and 3, ✓. Then `q2_question.out`: one row, 9 "No pets are allowed on the school
bus.", ✗. "p-e-t" highlighted inside "pets". Chip, SQLite docs: "%" "matches any sequence of zero or more characters".

**B05 — EMBEDDING**
> A vector database stores one more thing with each note: an embedding, a list of three hundred eighty-four numbers made by a model. The model learned, from a billion pairs of sentences that belong together, to give them similar numbers.

*On screen:* the question and note 3, each with its real first six numbers (`peek.out`): `+0.027 +0.001 +0.061 +0.081
−0.080 +0.040 …` and `+0.058 −0.025 +0.017 +0.009 −0.027 −0.021 …`, "384 numbers". Then the table gains an
`embedding` column next to `text` (`build_db.py`). Chip, model card: "maps sentences & paragraphs to a 384 dimensional
dense vector space" · "1B sentence pairs".

**B06 — CLI (the change)**
> The change. Store each note's embedding, and rank every note by how close it is to the question.

*On screen:* greeting "The change,", `claude "store each note's embedding in the same table and rank every note by how close it is to my question"`,
running "updating…".

**B07 — CODE (revised)**
> No WHERE at all. The database compares the question's numbers with each note's numbers, and sorts the closest first.

*On screen:* `py/vector_search.py` verbatim, lines 13–19 and 27–32 (the `SQL` string with `1 - vec_distance_cosine(embedding, ?)
AS closeness … ORDER BY closeness DESC`, and `search()`).

**B08 — OUTPUT**
> Top of the list, at zero point four nine: the hamster food note, with zero words in common. The no pets note: zero point two five. The bus note: about zero.

*On screen:* the real ranking as bars (`vector_search.out`), all nine: **0.486** note 3 ("words in common: 0") ·
0.367 note 1 · 0.246 note 9 · 0.238 · 0.096 · 0.083 · 0.048 · 0.008 · **−0.014** note 2 (the bus). Same table, same
question, same database file.

**B09 — CLOSENESS**
> What does the score mean? Multiply the two lists number by number, and add it all up. A note against itself scores exactly one; unrelated notes here land near zero.

*On screen:* the two real lists from B05 side by side, pairs multiplying, a running sum, landing on **0.486**
(`peek.out`: "question x note 3: 0.486"). Then "note 3 × itself: **1.000**". Then the bottom of B08's bars: "wash
your hands 0.008", "the bus −0.014". Real values only; no 2-D picture.

**B10 — THE LIMIT**
> But closest isn't the same as right. Ask: what time is the field trip? No note says. SQL returns nothing. The vector search still hands back the school play, at zero point two nine. That's why it returns the top few, with their scores.

*On screen:* `no_match.out`: "SQL rows: **0**" vs "vector: **0.286** The school play is on Friday evening." Then the
top three, scores shown. Chip, sentence-transformers docs: "top_k … Retrieve top k matching entries".

**B11 — SCALE**
> With nine notes, it checks every one. With millions, real vector databases add an index that checks only a nearby neighborhood: much faster, at the cost of sometimes missing the very closest match.

*On screen:* 9 rows, every row checked (chip, sqlite-vec docs: "a brute-force KNN query"). Then a field of many dots;
only a small neighborhood around the question lights up. Chip, pgvector README: "approximate nearest neighbor search,
which trades some recall for speed".

**B12 — RAG**
> This is the find-the-page step of rag. Remember our hamster question? Counting shared words picked the bus page. Searching by closeness picks the food page, at zero point seven.

*On screen:* "RAG = find the page → answer from it", with "find the page" highlighted. The ELI5 reel's question "What
does the hamster eat?": "counting shared words → the bus page (4 × 'the')" (`what-is-rag-eli5/py/rag_v1.out`) vs
"closeness → **0.697** Our hamster likes to eat broccoli and popcorn." (`callback.out`).

**B13 — SUMMARY**
> So: a regular database returns the rows where a condition is exactly true. Right for names, dates and prices. A vector database returns the rows whose embeddings sit closest to the question. Always an answer, ranked, never a guarantee.

*On screen:* two columns. "Regular database: rows where a condition is exactly true · names, dates, prices".
"Vector database: rows whose embeddings are closest · always an answer · ranked · never a guarantee".

**B14 — NEXT STEPS**
> Your turn. Paste this into Claude: embed my notes with a local model and show me the top three matches and their scores for a question. Then ask something they don't answer, and watch the scores.

*On screen:* greeting "Your turn.", `claude "embed my notes with a local model and show me the top three matches and their scores for a question"`,
running "paste this into Claude…".

**B15 — OUTRO**
> What a vector database actually does differently. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "What a Vector Database Actually Does Differently" with full-size "Supriya".

---

**Word count:** 458 spoken words (counted from the quoted narration only). The last reel ran 438 words
in 159.88s (about 2.74 words a second including beat gaps), so this should land near 167s. If measured audio passes
~172s, I tighten wording (not beats) and re-measure before rendering.

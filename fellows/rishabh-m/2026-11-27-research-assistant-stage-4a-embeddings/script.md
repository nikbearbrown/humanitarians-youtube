# Words Aren't Tokens — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 5:31 (331.6s) · 9:16 Short: 1:06 (66.2s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:15)
> Heya — this is Rishabh for Humanitarians AI. Part eleven. Keyword search can't tell that RAG means retrieval augmented generation. This week, papers get split into chunks and embedded, so they can be found by meaning.

### B01 · OPEN (0:15–0:29)
> Here's the whole video. I sized chunks in words, and four hundred words usually fit the model. Then a single table row, one word made of dashes, overflowed it, and one bad paper nearly blocked every rebuild.

### B02 · I — The Plan (0:29–0:47)
> Here's the plan. Every paper becomes chunks: its abstract, plus its parsed sections. Each chunk gets an embedding from a local model, and goes into a vector index. Stage three's baseline is the bar to beat. As always, I brainstormed each step with Claude and wrote the code myself.

### B03 · II — Chunks (0:47–1:07)
> I designed the chunker from the one paper that was parsed. Its fifty-six sections included the author list as a title, a duplicate abstract, and forty appendix sections after the references. The rules came from that: drop the duplicates, stop at References, merge tiny sections, split long ones. Nineteen chunks.

### B04 · II — Chunks (1:07–1:22)
> Here's that rule in the code. At a References heading, the loop stops, so one line drops the bibliography and every appendix after it. Docling's title block and its abstract are skipped, because the abstract already comes from arXiv.

### B05 · III — The Model (1:22–1:40)
> Then the model, measured, not assumed. I tried two local models on all eight hundred three abstracts. The bigger one was three times slower, and its context was too short for six of the nineteen chunks. The smaller one, nomic embed text, was faster, fit every chunk, and scored higher.

### B06 · III — The Model (1:40–2:01)
> Vectors alone fixed what keyword search couldn't: RAG went from point six to point eight. But they lost on exact phrasing, where BM25 still wins. They fail on different queries, which is the case for combining them. The new papers the vectors surfaced were judged by Claude, at my request, to save time; I rechecked them.

### B07 · III — The Model (2:01–2:16)
> The client is strict. Text longer than the model's context is an error, not silently cut off. And every reply is checked for the right number of vectors, at the right size, so switching models without updating the index fails loudly.

### B08 · IV — Index And Indexer (2:16–2:36)
> The chunk index stores one document per chunk, with its paper's title, authors, categories and date copied in, so filters apply inside the vector search. The vectors use HNSW on the Lucene engine, with cosine similarity. The model's name is stored in the index, so a different model can't mix in unnoticed.

### B09 · IV — Index And Indexer (2:36–2:55)
> The indexer was bigger than planned. One queue feeds both indices. If the model rejects a batch, it retries paper by paper, so one bad paper fails alone. If the model is unreachable, it stops at once. And new chunks are written before old ones are deleted, so a failed write never leaves a gap.

### B10 · IV — Index And Indexer (2:55–3:11)
> The first full fill: eight hundred three papers, eight hundred twenty-one chunks, in under four minutes. A search for GNN found graph neural networks without the acronym in the text. And a RAG question surfaced a section chunk in the top five.

### B11 · V — Words Aren't Tokens (3:11–3:29)
> Friday, the decision point: parse more PDFs and time everything. Forty PDFs took about thirty-seven seconds each. Embedding ran at under four chunks a second. For one day of papers, that's twenty-five minutes of embedding, and two and a half hours of parsing. Parsing is the bottleneck.

### B12 · V — Words Aren't Tokens (3:29–3:50)
> Then one paper turned the run red. Docling writes tables as markdown, and a separator row of dashes is one word to my chunker, but hundreds of tokens to the model. The chunk overflowed, the paper sat alone in the queue, and a rule meant for system failures raised. Every future run would have gone red, and no rebuild could finish.

### B13 · V — Words Aren't Tokens (3:50–4:02)
> The root-cause fix is in the chunker. Words made only of table-rule characters are dropped before counting. The cell values stay, and both keyword search and vectors lose the noise.

### B14 · V — Words Aren't Tokens (4:02–4:20)
> And rejected became its own outcome. Failed means the search index refused a document: a bug, and the run goes red. Rejected means the model refused a paper's text: that paper's data, so it's reported and stays queued. A rebuild leaves it out, instead of refusing to go live.

### B15 · V — Words Aren't Tokens (4:20–4:37)
> So, does the database need Alembic back for embeddings? No. The vectors are already stored in each chunk, so most index changes can copy them without re-embedding. A full re-embed is about eighty minutes at worst. I'll revisit when that passes two hours.

### B16 · VI — When Not To (4:37–4:49)
> When is this too much? If your documents are short, like abstracts alone, skip chunking and embed each one whole. Chunking earns its keep when a document is longer than the model can read at once.

### B17 · VII — Verdict (4:49–5:01)
> So that's stage four, part one: chunks, local embeddings and a vector index, with one bad paper unable to block the rest. Next, putting keyword and vector search together.

### B18 · VII — Verdict (5:01–5:26)
> Your turn. Paste this into Claude, with your chunking code and one real document underneath. Here is my chunking code and one real document, below. Don't change anything. Find the pieces of this document that count as few words but many tokens, like tables, code or equations, and tell me which chunks would overflow a two thousand token model. Then ask me what I want to do with them. You're looking for the gap between what you count and what the model reads.

### B19 · OUTRO (5:26–5:31)
> Count what the model reads. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:09)
> Heya — this is Rishabh for Humanitarians AI. I taught my research assistant to find papers by meaning, and learned that words aren't tokens.

### S01 (0:09–0:16)
> Every paper becomes chunks, each chunk gets an embedding from a local model, and they go into a vector index.

### S02 (0:16–0:23)
> I measured two models. The smaller one was three times faster, fit every chunk, and scored higher.

### S03 (0:23–0:32)
> Vectors fixed acronyms: RAG went from point six to point eight. Keyword search still wins exact phrases. They fail differently.

### S04 (0:32–0:40)
> Then a table row of dashes, one word to my chunker, was hundreds of tokens to the model. The chunk overflowed.

### S05 (0:40–0:49)
> Now table rules are dropped before counting, and a paper the model rejects is reported, not counted as a failed run.

### S06 (0:49–0:57)
> And timing everything showed the real bottleneck: for a day of papers, two and a half hours of parsing, twenty-five minutes of embedding.

### S07 (0:57–1:06)
> The full version has the real code and a prompt for your own chunker. Watch it next. Rishabh, for Humanitarians AI.

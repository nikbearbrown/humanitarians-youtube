# Measure Before You Tune — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 5:28 (328.9s) · 9:16 Short: 1:12 (72.9s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:15)
> Hello — this is Rishabh for Humanitarians AI. Part ten, the second half of stage three. Part nine filled the search index. This week makes it answer, and then asks a harder question: are its settings actually right? That answer had to be a number.

### B01 · OPEN (0:15–0:30)
> Here's the whole video. Search is easy to tune by eye: try a query, like the results, ship it. This week, sixteen real queries were judged first, every change was scored against them, and I kept only what the numbers supported.

### B02 · I — The Query (0:30–0:48)
> Here's the path a search takes. The request is validated once. A pure function builds OpenSearch's query, and another reads the reply into typed results, so both are tested without OpenSearch. As always, I brainstormed each step with Claude and wrote it myself.

### B03 · I — The Query (0:48–1:04)
> Title counts three times, abstract twice, authors once, and the comment admits these are starting guesses, to be measured. The words go in must, so they're scored. Category and date go in filter: they decide which papers count, not how well they match. And no fuzziness.

### B04 · I — The Query (1:04–1:23)
> One assumption was checked on the real index before any code relied on it. I expected an upper bound of September fourth to mean midnight, and miss most of that day. Three ways of writing it all counted a hundred ninety-eight papers. OpenSearch rounds a date-only upper bound to the end of the day.

### B05 · II — The Reply (1:23–1:41)
> The reply needed the same care. A field's highlight is simply missing when that field didn't match, so an author-only match has none. And the score survives date sorting only because it's the tie-breaker. The parser assumes neither, and a live search for an author's surname took the missing path.

### B06 · III — The Endpoint (1:41–1:58)
> Then the endpoint. It's a GET, because search only reads. Two errors mean search isn't available: no index yet, or OpenSearch down. Those become five oh threes, with a reason. Anything else stays a five hundred, so our own bug is never blamed on OpenSearch.

### B07 · III — The Endpoint (1:58–2:20)
> Each answer was then checked by hand on the live stack. Six kinds of bad input, including an offset past ten thousand and reversed dates: all four twenty-twos, not five hundreds, because the same model validates the request and feeds the builder. Alias removed: five oh three. OpenSearch stopped: five oh three, and two hundred again after it started.

### B08 · III — The Endpoint (2:20–2:40)
> Step ten locked that contract in. Bad requests must be four twenty-twos, and search must never even be called. Eleven tests, with a fake OpenSearch, in four hundredths of a second. To prove they guard something, the not-built-yet branch was switched to a five hundred: exactly one test failed. Then it was restored.

### B09 · IV — The Measurement (2:40–2:59)
> Then the measurement. Sixteen queries, each with a written need that defines relevant. Five variants, each changing the production query in exactly one way, so a difference has one cause. Every variant's top five were pooled, a hundred fifteen papers, and judged. Then precision at five, and mean reciprocal rank.

### B10 · IV — The Measurement (2:59–3:19)
> The judgments were made by Claude, at my request, to save time, and I rechecked them. The file says so. The catch: Claude also designed the variants. So each paper was judged against its written need, from title and abstract only, blind to which variant found it. Sixty-one of a hundred fifteen were relevant.

### B11 · IV — The Measurement (3:19–3:37)
> The numbers. Baseline: precision at five, point six two; reciprocal rank, point eight nine. Equal boosts led by point oh three: about one paper every two queries, with a lower reciprocal rank. On sixteen AI-judged queries, that's noise, not evidence. So the current settings stay.

### B12 · IV — The Measurement (3:37–3:56)
> And what the numbers rejected. Fuzzy matching helped no query and hurt two: RAG fell from point six to point four. A heavier title boost was worse on both metrics. Requiring every term helped some queries, but prompt injection jailbreak fell from one to point two, because papers say one or the other.

### B13 · V — Stage 3, Done (3:56–4:17)
> The judged set also shows what keyword search can't do. The acronym RAG scored point six; spelled out, point eight. Multi-agent reinforcement learning scored point two in every variant: many papers mention agents and reinforcement learning without being multi-agent. Those gaps are stage four's job.

### B14 · V — Stage 3, Done (4:17–4:34)
> Where stage three ends. Eight hundred three papers indexed behind one alias. Sixty-nine tests, plus mypy on forty-four files. Thirteen commits over two weeks. The README's commands were run as written before the commit. And a baseline that stage four has to beat.

### B15 · VI — When Not To (4:34–4:49)
> When is a judged set not enough? It can reject a change that clearly hurts. It can't crown a winner by point oh three, on sixteen queries judged by the same model that designed the variants. That needs more queries, and human judges.

### B16 · VII — Verdict (4:49–4:58)
> So that's stage three: a search that answers, tested, with a baseline in numbers. Next, stage four: chunks, vectors, and a number to beat.

### B17 · VII — Verdict (4:58–5:24)
> Your turn. Paste this into Claude, with your queries and their top five results underneath. Here are my search queries and the top five results for each, below. Don't change anything. First, write a one-line need for each query that says what counts as relevant. Then judge every result against its need, and give me precision at five per query. You're not asking whether the results look good. You're getting a number to beat. And if Claude does the judging, write that down.

### B18 · OUTRO (5:24–5:28)
> Measure before you tune. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:10)
> Hello — this is Rishabh for Humanitarians AI. My search worked. The real question was whether its settings were right, and that answer had to be a number.

### S01 (0:10–0:19)
> The search code is pure at both ends. One function builds the query, another reads the reply, and both are tested without OpenSearch.

### S02 (0:19–0:29)
> Sixteen queries, each with a written need. Five variants, each changing one thing. Their top fives, pooled and judged: a hundred fifteen papers.

### S03 (0:29–0:37)
> The judgments were Claude's, at my request, to save time, and blind to the variant. I rechecked them, and the file says who judged.

### S04 (0:37–0:47)
> Baseline: precision at five, point six two. Equal boosts led by point oh three. On sixteen queries, that's noise. The baseline stays.

### S05 (0:47–0:54)
> Fuzzy matching helped no query, and dropped RAG from point six to point four. Rejected, with numbers.

### S06 (0:54–1:04)
> And the limits: acronyms and concepts. Multi-agent reinforcement learning scored point two in every variant. That's stage four's job.

### S07 (1:04–1:12)
> The full version has the real code and a prompt to judge your own search. Watch it next. Rishabh, for Humanitarians AI.

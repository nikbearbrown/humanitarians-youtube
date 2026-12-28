# Agreement Wins — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 5:01 (301.4s) · 9:16 Short: 1:05 (65.1s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:13)
> Hiya — this is Rishabh for Humanitarians AI. Part twelve. Keyword search and vector search each win on different queries. This week I put them together, measured whether it helped, and let the numbers pick the default.

### B01 · OPEN (0:13–0:28)
> Here's the whole video. Keyword search and vectors fail on different queries, so don't pick one. Fuse them by rank, and a paper both searches found rises to the top. Hybrid became the default by a rule written before scoring.

### B02 · I — Where Fusion Runs (0:28–0:48)
> First, where should fusion run? I probed the real chunk index. Plain vector search gave ten hits but only five papers, because one parsed paper took three slots. Collapsing by paper fixed that. OpenSearch's own hybrid query works, but it fuses chunks, and with collapse it silently ignored the collapse.

### B03 · I — Where Fusion Runs (0:48–1:04)
> So fusion runs in the app, at the paper level. Keyword search stays on the papers index, unchanged and already measured. Vector search runs on chunks, collapsed to each paper's best chunk. The two ranked lists of papers are fused. So the papers index stays.

### B04 · I — Where Fusion Runs (1:04–1:19)
> Fusion uses ranks only. Each list adds a score based on where a paper sits, so second place in both lists beats first place in one. Keyword and cosine scores are never added together, because they don't share a scale.

### B05 · I — Where Fusion Runs (1:19–1:35)
> Here it is on a real query. For GNN, three papers appeared in both lists, and they're the fused top three, at about point zero three each. Papers found by only one search scored about half that. One vector hit was a section chunk, not an abstract.

### B06 · II — The Endpoint (1:35–1:53)
> The search endpoint gained a mode: keyword, vector or hybrid, with one response shape for all three. Vector and hybrid hits show the paper's best-matching chunk. Sorting by date stays keyword-only, because a vector search has no cut-off, so newest would depend on how many candidates were ranked.

### B07 · II — The Endpoint (1:53–2:09)
> Paging needed care. Vector and hybrid rank a fixed window of one hundred papers, then page through it. A window that grew with the offset would rank page two over a different set, with repeats or gaps. Checked: two pages of five equal one page of ten.

### B08 · II — The Endpoint (2:09–2:26)
> And when the model is down, keyword search must keep working. I stopped Ollama. Vector and hybrid returned a five-oh-three with a hint that keyword mode still works. Keyword search returned two hundred. No silent fallback, because it would hide the outage behind worse results.

### B09 · III — Tests (2:26–2:44)
> Wednesday, the rules became tests, through the HTTP layer with fake clients. Then I broke three rules on purpose: keyword mode calling the model, the hybrid window growing with the offset, and a query without the short timeout. Each time, exactly one test failed.

### B10 · IV — Let The Numbers Decide (2:44–3:05)
> Then the measurement. Same sixteen queries and rules as stage three, scored on what the endpoint really returns. And the decision rule came first: hybrid becomes the default only if it adds four relevant papers without losing the top spot. The seven new papers were judged by Claude, at my request, to save time; I rechecked them.

### B11 · IV — Let The Numbers Decide (3:05–3:18)
> The results. Keyword search alone: point six two five. Vectors alone: point six one three, no better on their own. Hybrid: point six seven five. A different fusion constant changed nothing here.

### B12 · IV — Let The Numbers Decide (3:18–3:36)
> Per query, the same split as before. Hybrid did better on RAG, multi-agent reinforcement learning, graph neural networks, chain of thought and time series. It did worse on fine-tuning, code generation and mixture of experts. Fusion keeps most of both.

### B13 · IV — Let The Numbers Decide (3:36–3:54)
> So hybrid became the default. Honestly, it cleared the bar with no margin, on sixteen queries. Two consequences came with it. Sorting by date without a mode now means keyword search. And if the model is down, a search without a mode falls back to keyword search, and says so.

### B14 · IV — Let The Numbers Decide (3:54–4:09)
> Here's that fallback. If the caller chose a vector mode, say plainly that it's unavailable. If the mode was just the default, degrade to keyword search, and the response says so. A caller who never chose hybrid shouldn't lose search because of it.

### B15 · V — When Not To (4:09–4:22)
> When is hybrid too much? If one search is clearly better on your queries, or you can't measure the difference, keep one. Fusion earns its place when the two fail on different queries, and you've shown that with judged results.

### B16 · VI — Verdict (4:22–4:33)
> So that's stage four: chunks, embeddings and hybrid search, measured against the baseline and chosen by a rule. Next, stage five: answering questions from the papers.

### B17 · VI — Verdict (4:33–4:56)
> Your turn. Paste this into Claude, with two of your search systems' results for the same queries underneath. Here are two rankings for the same queries, below. Don't merge them yet. For each query, tell me where they agree, where only one finds something relevant, and whether they fail on different queries. Then ask me how I'd judge relevance. You're checking whether fusion is worth it before you build it.

### B18 · OUTRO (4:56–5:01)
> When two searches agree, listen. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:10)
> Hiya — this is Rishabh for Humanitarians AI. Keyword search and vectors win on different queries. Here's how I fused them, and let the numbers pick the default.

### S01 (0:10–0:16)
> Two ranked lists of papers, one from keywords, one from meaning, fused by rank, not by score.

### S02 (0:16–0:24)
> Second place in both lists beats first place in one. Papers both searches found rise to the top.

### S03 (0:24–0:33)
> OpenSearch's own hybrid query fused chunks, not papers, and silently ignored my collapse. So fusion runs in the app.

### S04 (0:33–0:38)
> When the model is down, vector search fails plainly, and keyword search keeps working.

### S05 (0:38–0:46)
> I wrote the decision rule before scoring. Hybrid had to add four relevant papers, without losing the top spot.

### S06 (0:46–0:55)
> Hybrid scored point six seven five, against point six two five for keywords alone. Exactly at the bar. It became the default.

### S07 (0:55–1:05)
> The full version has the real code and a prompt to test fusion on your own search. Watch it next. Rishabh, for Humanitarians AI.

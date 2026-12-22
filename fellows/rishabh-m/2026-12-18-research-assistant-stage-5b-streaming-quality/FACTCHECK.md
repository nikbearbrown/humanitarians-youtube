# FACTCHECK — research-assistant-part-14

Status: checked 2026-12-18 by Claude against the Stage 5 doc (`Stage 5 - Question Answering.md`, Part 5B Steps 5–10) and the code at commits 4a7cfb1..f5e2404 (Dec 15–16); awaiting Rishabh's sign-off.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B02 | 24 questions scored; best-chunk score = OpenSearch (1 + cosine) / 2; off-topic 0.766–0.811 (lowest); AI-not-covered 0.803–0.865; answerable 0.864–0.920; AlphaFold 0.865 > lowest on-topic 0.864 | PASS | Step 5 "Measured" table + bullets | — |
| 2 | B03 | No threshold: ~3 s gain on rare off-topic questions; risk of false refusals of terse questions; a wrong refusal is worse than a slow right one; prompt refusal 11/12; the 12th answered from memory, flagged `uncited` | PASS | Step 5 "Decision: no threshold"; Measured table (Transformer question) | — |
| 3 | B04 | Events passages → tokens → done; done is exactly /ask's response; passages first because what's cited is known only after parsing; live: passages 0.7 s, 121 tokens, first token 3.55 s, streamed text == done.answer; worked out with Claude, written by Rishabh | PASS | Step 6 Decisions 2, Verify; Claude's role as Rishabh stated it | — |
| 4 | B05 | After the stream starts the 200 is sent, so failures become `error` events with the status they'd have had; search failures before the stream are plain 503s; one function (`llm_error_response`) maps both endpoints | PASS | Step 6 Decision 3; ask.py @98168fb, verbatim, comment wrapped | Labelled |
| 5 | B06 | curl --max-time 4.2: 137 tokens, no done; Ollama log `cancel task … n_tokens = 1768` (~1,630 prompt + ~137 written), before the 300-token cap | PASS | Step 6 Verify (disconnect) | — |
| 6 | B07 | Real AskService over fake search + fake LLM that fail on cue; mid-stream failure → error event, no done (partial text not final); +18 tests, 149 total | PASS | Step 7 Approach, table, Verify | — |
| 7 | B08 | Three deliberate breaks, each caught: BM25 fallback removed → its test fails; done after error → 4 tests fail (3 mid-stream + cut-prompt stream); model asked with nothing retrieved → its test fails; each reverted | PASS | Step 7 Verify "The tests catch what they claim" | — |
| 8 | B09 | 24 questions through the real system; answers saved with the full passages seen; judged sentence by sentence (cited sentence supported by its passage?), with Claude's help; pass bar set before scoring | PASS | Step 8 Method | Judge not named (Rishabh, 2026-12-18) |
| 9 | B10 | 5 vs 3 passages (top 3 of the same ranking); 3: 9/11 answered, right paper 7/11, refused two answerable; 5: 10/11, 9/11; median 4.5 s, max 8.0 s; bar ≤ 8 / ≤ 15 s; 3 faster (3.1 s median) | PASS | Step 8 Results table + bullets | — |
| 10 | B11 | Every bar passed except citation support: 21/24 = 88% vs 90%; one sentence = 4%; a 22nd = 92%; accepted and documented (Rishabh's call) because the UI shows the numbered passages; bigger model first next stage | PASS | Step 8 Results; "Decision: accept citation support at 88%" | — |
| 11 | B12 | Four failure kinds: premise-bent passage; two passages merged under [2]; false refusal (code benchmarks); outside-knowledge Transformer fact cited to a ViT attack paper, "looks verified" | PASS | Step 8 "The failures, by kind" 1–4 | — |
| 12 | B13 | One static file served by the API at /, no dependencies or build, reads /ask/stream; passages listed at once, text appended, done turns [n] into links; Stop aborts the fetch → disconnect → Ollama stops | PASS | Step 9 Decision + "What it does" | — |
| 13 | B14 | Model text, titles are untrusted (a title with `<img onerror=…>` would run); text in via textContent / createTextNode, [n] links built as nodes; a test fails on innerHTML / outerHTML / insertAdjacentHTML | PASS | Step 9 Security rule; index.html + test_ui.py @9acc8ae, verbatim | — |
| 14 | B15 | Browser: MoE cites [2], 4.5 s warm; first try 9.8 s (cold start after 30 idle minutes); banana bread refused; Stop mid-sentence, Ollama `cancel task` | PASS | Step 9 Verify "In a browser" | — |
| 15 | B16 | A threshold fits when off-topic questions are common and clearly separated; here overlap (±0.026 on 18 questions) means only the model can tell | PASS / EXEMPT | Step 5 bullets; the general rule is editorial judgment | — |
| 16 | B17 | Verdict lines restate B02–B14; next stage starts with a bigger model | PASS | as rows above; Wrap-Up "Deferred" | — |

Omitted by design: the Dec 17 GitHub push, the course reference, the eval's limits paragraph, the README wrap-up details (Step 10).

# One Citation Short — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 5:57 (357.8s) · 9:16 Short: 0:58 (58.7s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:18)
> Howdy — this is Rishabh for Humanitarians AI. Part fourteen, and stage five wraps up. Last week the assistant learned to answer from the papers. This week it streams its answers as they're written, gets graded against a bar I set in advance, and gets a page anyone can ask from.

### B01 · OPEN (0:18–0:33)
> Here's the whole video. I nearly filtered out questions the papers can't answer. The data said no, so every question now reaches the model, which may refuse. Then I graded every answer against a bar set first, and put every source on screen.

### B02 · I — No Threshold (0:33–0:55)
> First, a shortcut I nearly took. Search always returns something, so could a low score skip the model when the papers can't answer? I scored twenty-four questions. Off-topic ones, like banana bread, scored lowest. But AI questions my papers don't cover scored as high as real ones. AlphaFold beat the lowest answerable question.

### B03 · I — No Threshold (0:55–1:15)
> So, no threshold. It would save about three seconds on questions an AI-papers assistant rarely gets, and risk refusing a real question asked tersely. A wrong refusal is worse than a slow right one. The model's own refusal caught eleven of twelve, and the one it answered from memory came back flagged as uncited.

### B04 · II — The Stream (1:15–1:35)
> Next, watching the answer arrive. As always, I worked each step out with Claude and wrote it myself. The stream sends the numbered passages first, so you know what bracket two means, then the words as they're written, then a final event that is exactly the normal answer. Why not sources first? What's cited is only known at the end.

### B05 · II — The Stream (1:35–1:55)
> Here's the catch with streaming. Once it starts, the success status is already sent, so a failure can't be an error code anymore. It becomes an error event, carrying the status it would have had. Search failures happen before the stream, so they stay ordinary five-oh-threes, and one function maps errors for both endpoints, so they can't drift apart.

### B06 · II — The Stream (1:55–2:13)
> And when the reader leaves, the model stops. I cut a request off after four point two seconds. A hundred and thirty-seven tokens had arrived, no final event, and Ollama's own log showed the task cancelled, well before the answer's cap. Not ignored by the client. Stopped at the server.

### B07 · III — The Tests (2:13–2:32)
> Then tests, through the real answering service, over a fake search and a fake model, either of which can fail on cue: before the stream, or halfway through it. A failure mid-stream must send an error event, and no final answer, because the partial text isn't final. Eighteen new tests, a hundred and forty-nine in all.

### B08 · III — The Tests (2:32–2:48)
> But a passing test proves little until you've seen it fail. So I broke the code three ways: removed the keyword fallback, sent the final answer after an error, and asked the model when nothing was retrieved. Each time, the right tests failed. Then I put the code back.

### B09 · IV — The Grade (2:48–3:06)
> Then the real question: are the answers any good? Twenty-four questions ran through the real system, each answer saved with the passages the model saw. The answers were judged sentence by sentence: is each cited claim in its passage? And the pass bar was set before a single score.

### B10 · IV — The Grade (3:06–3:20)
> Five passages against three, from the same ranking. Three was faster, but refused two questions it could answer, and cited the right paper less often. So five stayed: a median of four and a half seconds, eight at most.

### B11 · IV — The Grade (3:20–3:39)
> Every bar passed but one. Citation support came out at eighty-eight percent, against a bar of ninety: one citation short, on a sample where one sentence is four percent. I accepted it and wrote it down, because the page shows every passage, so any citation can be checked. A bigger model is next.

### B12 · IV — The Grade (3:39–3:57)
> The misses fell into four kinds. A passage bent to fit the question. Two passages merged under one number. A refusal when the answer was there. And the worst: a true fact from the model's own memory, cited to an unrelated passage. It looks verified, and it isn't.

### B13 · V — The Page (3:57–4:15)
> Then a page anyone can ask from: one static file the API serves, no framework, reading the same stream. Passages appear first, then the text as it's written, and when it's done, every bracket number becomes a link to its passage. Stop cancels the request, and the model stops too.

### B14 · V — The Page (4:15–4:33)
> Here's the rule the page lives by. Model text and paper titles are untrusted, so text only ever goes in as text, and each citation link is built as a node. Otherwise a title with a script hidden in it would run. A test fails if the page ever inserts HTML.

### B15 · V — The Page (4:33–4:50)
> In the browser, the mixture-of-experts question cited passage two in four and a half seconds. The first try took nine point eight: a cold start, after thirty idle minutes. Banana bread got the refusal. And Stop cut an answer mid-sentence, with Ollama's log confirming it.

### B16 · VI — When Not To (4:50–5:07)
> So when is a score threshold the right call? When off-topic questions are common, and their scores sit clearly apart from real ones, a threshold saves a model call. Here, questions the papers don't cover scored like real ones, so only the model could tell.

### B17 · VII — Verdict (5:07–5:21)
> So that's stage five: the assistant answers from the papers, streams as it writes, is graded against a bar set first, and has a page to ask from. Next stage starts with a bigger model, for that last citation.

### B18 · VII — Verdict (5:21–5:52)
> Your turn. Paste this into Claude, with your own answers and their passages underneath. Here are my RAG system's answers, each with the passages it cited, below. Before you judge anything, tell me what pass bar I should set for citation support. Then check every cited sentence against its passage, and mark the ones it doesn't support, especially true facts cited to the wrong passage. Setting the bar first keeps you honest. And watch for the wrong-passage citations: they're the ones that look verified.

### B19 · OUTRO (5:52–5:57)
> Grade it before you trust it. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:09)
> Howdy — this is Rishabh for Humanitarians AI. My research assistant now streams its answers, and I graded them against a bar I set first.

### S01 (0:09–0:17)
> Questions my papers don't cover scored as high as real ones. So no filter: the model decides, and refuses.

### S02 (0:17–0:24)
> The stream sends the passages first, then the words, then the finished answer with its citations.

### S03 (0:24–0:29)
> Press Stop mid-answer, and the model stops writing. Ollama's own log shows it.

### S04 (0:29–0:35)
> I broke the code three ways on purpose. Each time, the right tests failed.

### S05 (0:35–0:43)
> Twenty-four questions, judged. Every bar passed but one: citation support, eighty-eight percent against ninety.

### S06 (0:43–0:50)
> The worst miss: a true fact from the model's memory, cited to the wrong passage. It looks verified.

### S07 (0:50–0:58)
> The full version has the real code and a prompt to grade your own answers. Watch it next. Rishabh, for Humanitarians AI.

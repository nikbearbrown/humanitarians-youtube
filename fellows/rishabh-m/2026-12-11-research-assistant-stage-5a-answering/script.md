# Grounded Or Silent — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 5:23 (323.8s) · 9:16 Short: 1:02 (62.3s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:16)
> Yo — this is Rishabh for Humanitarians AI. Part thirteen, and stage five begins. Search finds the right papers. This week a local model starts answering questions from them, citing every claim, or saying plainly that the papers don't cover it.

### B01 · OPEN (0:16–0:31)
> Here's the whole video. The fastest model invented answers, so I picked the one that cites its passages or refuses. On the laptop's CPU it was far too slow, so I moved the model onto the GPU, about fifty times faster.

### B02 · I — Measure First (0:31–0:53)
> Before any code, a trap. I hid a code word at the start of an eight-thousand-token prompt. With Ollama's default context, the model read only the last four thousand tokens, silently, and answered wrong. With the context set, it found the word. So the context size is always set, and as always, I worked each step out with Claude and wrote it myself.

### B03 · I — Measure First (0:53–1:15)
> Then three small models, on real passages from my search. The smallest was fast but not honest: once it output only citation numbers, and it refused questions its passages answered. Qwen named papers instead of citing them. Llama three point two, three billion, was correct, cited its passages, and refused banana bread exactly.

### B04 · I — Measure First (1:15–1:33)
> But on the CPU, the honest model took fifty to a hundred seconds per answer. The reason: Docker on a Mac can't use the GPU. So I ran Ollama natively on the Mac, and the containers call it on the host. The same benchmark: one to three seconds an answer, about fifty times faster.

### B05 · I — Measure First (1:33–1:50)
> So the measurements set every number. The three-billion model. Five passages per question, one more second than three. A context of eight thousand tokens, always sent. Answers capped at three hundred tokens, a low temperature, and a sixty-second timeout.

### B06 · II — The Client (1:50–2:08)
> Here's the generation client's safety net. If Ollama read about the whole context, the prompt was probably cut, and the answer is flagged. The client answers whole or streamed, and names its failures: unreachable, too slow, or rejected. Down and slow need different fixes, so they're different errors.

### B07 · II — The Client (2:08–2:22)
> Streaming has to stop when the reader leaves. I closed a stream after five pieces, and Ollama's own log showed the generation cancelled at the server, after forty-eight tokens, not just ignored by the client.

### B08 · III — The Cold Load (2:22–2:42)
> Tuesday, a bug the new runtime exposed. The embedding model's first load took nearly ten seconds, longer than my ten-second query timeout. My client gave up, and Ollama abandons a load when its client disconnects. So every retry would fail the same way. The fix: keep the model loaded, and give queries thirty seconds.

### B09 · IV — Prompt And Citations (2:42–3:00)
> Then the prompt, measured first. I counted the model's real tokens on forty-two real chunks: about five and a half characters a token, and three at the densest. So the budget assumes three, which never under-counts. Five passages fit easily inside the context.

### B10 · IV — Prompt And Citations (3:00–3:20)
> Then how to ask. Rules inline cited one sentence in three. The same rules as a system prompt cited every sentence in single-paper answers. And adding an example answer backfired: the model copied the example's content into an unrelated answer. Small models imitate content, not just format.

### B11 · IV — Prompt And Citations (3:20–3:37)
> Here are the rules the model gets. If the passages don't answer, it replies with one exact sentence and nothing else, so code can recognise a refusal. Otherwise it cites every factual sentence by passage number, never by title, and adds nothing from outside.

### B12 · V — The Real /ask (3:37–3:52)
> And then the real endpoint. A question runs the same hybrid search as before, takes five papers' best passages, builds the prompt, generates, reads the citations back, and returns the answer with only the papers it cited.

### B13 · V — The Real /ask (3:52–4:09)
> Live: unreliable-document RAG answered in under five seconds, citing one paper. Expert skipping, the same. Hallucination detection cited all five passages. And banana bread was refused in just over a second, with no sources.

### B14 · V — The Real /ask (4:09–4:26)
> Every failure has its own answer. Ollama stopped: five-oh-three in four hundredths of a second. A model that isn't pulled: five-oh-two, with Ollama's message. Too slow: five-oh-four. And a cut prompt is a five hundred, because it's my bug, and the answer might not be grounded.

### B15 · VI — When Not To (4:26–4:42)
> When is a local model the wrong call? If you need a large model's reasoning, or a machine without a usable GPU must answer in seconds, a hosted model may fit better. Local earns its place when the data stays private and the hardware keeps up.

### B16 · VII — Verdict (4:42–4:54)
> So that's stage five, part one: a local model answering from the papers, citing them, or saying they don't cover it. Next, streaming, measuring answer quality, and a page to ask from.

### B17 · VII — Verdict (4:54–5:18)
> Your turn. Paste this into Claude, with your question-answering prompt and three real answers underneath. Here is my answering prompt and three answers it produced, below. Don't rewrite the prompt. For each answer, mark every claim its passages don't support, and every claim with no citation. Then ask me whether I'd rather get a refusal or a guess. You're checking whether the model stays grounded, or stays silent.

### B18 · OUTRO (5:18–5:23)
> Cite it, or say you can't. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:10)
> Yo — this is Rishabh for Humanitarians AI. My research assistant now answers questions from the papers, citing every claim, or saying it can't.

### S01 (0:10–0:17)
> Ollama's default context silently cut the start of a long prompt. The model answered wrong, with no warning.

### S02 (0:17–0:25)
> The fastest model made things up. The three-billion model cited its passages, and refused what they didn't cover.

### S03 (0:25–0:32)
> On the CPU it took up to a hundred seconds. Moved to the Mac's GPU: one to three seconds.

### S04 (0:32–0:39)
> A timeout shorter than the model's cold start meant the load never finished. Keep it loaded, wait longer.

### S05 (0:39–0:46)
> Adding an example answer backfired. The small model copied its content into an unrelated answer.

### S06 (0:46–0:53)
> Now a question gets an answer citing its sources, in about five seconds. Banana bread gets a refusal.

### S07 (0:53–1:02)
> The full version has the real code and a prompt to check your own answers. Watch it next. Rishabh, for Humanitarians AI.

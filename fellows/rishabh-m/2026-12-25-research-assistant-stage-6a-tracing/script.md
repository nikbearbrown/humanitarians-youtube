# Never Breaks A Request — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 6:58 (418.4s) · 9:16 Short: 0:58 (58.9s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:18)
> Greetings — this is Rishabh for Humanitarians AI. Part fifteen, and stage six begins. Last week, the answers came in one citation short. This week, I test whether a bigger model fixes that, then make every answer explainable: why was it slow, or wrong, without running it again.

### B01 · OPEN (0:18–0:35)
> Here's the whole video, in four lines. I expected a bigger model to fix last week's citations. It didn't, so the small one stays. Then every request got one ID, tying its log lines to a trace of every step, and I made sure tracing itself can never break a request.

### B02 · I — The Bigger Model (0:35–0:58)
> First, last week's open question. Citation support was eighty-eight percent, against a ninety percent bar. Would a bigger model fix it? I ran the same twenty-four questions through an eight-billion-parameter model, and judged its answers sentence by sentence. Eighty-seven percent. With about thirty cited sentences, one sentence moves the score three points, so that's a tie.

### B03 · I — The Bigger Model (0:58–1:16)
> Its misses were all one kind: stretching a paper to fit the question. A jailbreak defence cited as a prompt-injection defence. A training-free graph method cited as multi-agent reinforcement learning. The bigger model wrote longer answers, but no more faithful ones.

### B04 · I — The Bigger Model (1:16–1:34)
> So the small model stays. As always, I worked each step out with Claude and wrote it myself. The bigger one was about twenty percent slower, used two and a half times the memory, and didn't fix this kind of miss. So a check that asks, does passage n really say this, gets its own section later.

### B05 · II — One ID Per Request (1:34–1:53)
> Now, observability. The goal: see why an answer was slow or wrong, without re-running anything. With requests running at once, plain log lines can't be tied to the request that wrote them. So every request now gets one ID: on every JSON log line, in a response header, and later as the seed of its trace.

### B06 · II — One ID Per Request (1:53–2:13)
> Every request ends with one summary line, written in a finally block, so even a crash or a client leaving mid-stream is logged, showing how far it got. It's plain ASGI middleware, because Starlette's base middleware returns once the headers are ready, and a streamed answer would have been logged as taking a tenth of a second.

### B07 · II — One ID Per Request (2:13–2:32)
> One surprise along the way. The endpoint knows whether search fell back to keywords, but the middleware writes the line. A context variable set in the endpoint never reaches it: the endpoint runs in a copy of the context. Request state is the one place both share, so the fallback flag travels there.

### B08 · III — Langfuse, Measured (2:32–2:53)
> Next, a place to see each answer's steps: Langfuse, self-hosted, because it understands LLM calls. Its official setup has seven services, and it recommends sixteen gigabytes. My Docker machine has thirteen point six. So before measuring, I set a bar: two and a half gigabytes. Idle, it used two point three five. Just under.

### B09 · III — Langfuse, Measured (2:53–3:15)
> And I didn't paste in the official compose file. It reads a database user and password from variables my own settings already define, so Langfuse's database would have received my credentials. It publishes Postgres on my app's port. And telemetry is on by default. So every variable is prefixed, only the UI is published, and telemetry is off.

### B10 · III — Langfuse, Measured (3:15–3:34)
> Then, with the whole stack running, Langfuse crept over the bar: two point eight seven gigabytes. ClickHouse, its database, had grown to one point eight with no traces at all. It was logging itself, every few seconds. I switched those logs off and capped it at one and a half. Langfuse dropped to two point one three.

### B11 · III — Langfuse, Measured (3:34–3:53)
> The health check now reports tracing as disabled, healthy, or unhealthy, and unhealthy marks the service degraded. It uses the real API keys, not Langfuse's public health endpoint. Wrong keys are the silent failure: Langfuse drops the traces, answers still work, and nobody notices.

### B12 · IV — The Trace (3:53–4:12)
> Now the trace itself. One ask becomes a tree: retrieve, with the search and the query embedding inside it; then the LLM call, holding the exact prompt, the answer and the token counts; then the citations. Its ID is derived from the request ID, so a log line leads straight to its trace.

### B13 · IV — The Trace (4:12–4:31)
> And the traces corrected an assumption. A cold answer took three and a half seconds. You might blame loading the model: that was point eight four seconds. Reading the prompt took one point nine eight. Warm, the same question's prompt read in fourteen milliseconds, because Ollama reuses the prompt it just read.

### B14 · IV — The Trace (4:31–4:52)
> Streams were harder. A step held open across a yield breaks the tracing library's context. So in the stream, steps are started and ended by hand, and one finally block ends the trace on every path: finished, failed, or abandoned. When a client left after five tokens, the LLM step read: client disconnected, generation stopped.

### B15 · V — Never Breaks (4:52–5:13)
> The first rule of this stage: observability never breaks a request. I'd been trusting the tracing library to catch its own errors. So I wrote the test first, with deliberately broken clients. All eleven tests failed. A tracing error went straight into the request: an answer would have become a five hundred, because of an observability bug.

### B16 · V — Never Breaks (5:13–5:33)
> Now every call into the tracing library is guarded. If starting a step fails, the code runs with a no-op step instead. If the code itself fails, the error is handed to the tracer so the step shows as an error, then re-raised unchanged. A real model error still reaches the user exactly as before.

### B17 · V — Never Breaks (5:33–5:53)
> The tests found a second gap. Outside a trace, the library logged a warning on every step, so every search run by a script or the pipeline would have filled the logs. Now I ask OpenTelemetry directly whether a step is current, and it logs nothing. A hundred and eighty-seven tests, and zero tracing errors in the live logs.

### B18 · V — Never Breaks (5:53–6:09)
> So when is a tool like Langfuse the wrong call? When it doesn't fit. My fallback, if it had blown the memory bar, was a traces table in Postgres: the same tree, queried with SQL. Six containers and two gigabytes have to earn their place, so measure first.

### B19 · VI — Verdict (6:09–6:22)
> So that's stage six, part one: the small model stays, every request has one ID, every step of an answer is traced, and tracing can never break a request. Next: metrics, a dashboard and alerts.

### B20 · VI — Verdict (6:22–6:52)
> Your turn. Paste this into Claude, with your own handler and tracing code underneath. Here is my API's request handler and the tracing code around it, below. List every way the tracing could raise an exception into the request. Then write one test per way, using a deliberately broken tracing client, and tell me which ones you expect to fail before I run them. Run the tests before you fix anything. A library's promise only becomes a property of your code once a test holds it.

### B21 · OUTRO (6:52–6:58)
> Test the promise before you trust it. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 · SHORT (0:00–0:10)
> Greetings — this is Rishabh for Humanitarians AI. When my research assistant gives a slow or wrong answer, I can now see why, without running it again.

### S01 · SHORT (0:10–0:18)
> Would a bigger model cite better? Eighty-seven percent supported, against eighty-eight: a tie, and slower. The small one stays.

### S02 · SHORT (0:18–0:25)
> Every request now gets one ID: on every log line, in a response header, and as the seed of its trace.

### S03 · SHORT (0:25–0:34)
> The tracing tool, Langfuse, went over my memory bar: its database was logging itself. Logs off and capped, it's back under.

### S04 · SHORT (0:34–0:41)
> Then the traces showed that a cold answer's three and a half seconds was mostly reading the prompt, not loading the model.

### S05 · SHORT (0:41–0:50)
> Tracing must never break a request. I wrote that test first: all eleven failed. Now every call is guarded, and they pass.

### S06 · SHORT (0:50–0:58)
> The full version has the real code and a prompt to test your own tracing. Watch it next. Rishabh, for Humanitarians AI.

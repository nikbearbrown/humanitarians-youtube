# Frictional log — AI Research Assistant, Stage 5A (generation and `/ask`)

## 2026-12-11 — a local model that answers from the papers, cited or refused

- **Drive:** https://drive.google.com/drive/folders/1_8jSMEF5M7gy1OiSOKuRQtgCFNd4sh3B
- **Evidence of commit:** [`6ccae24`](https://github.com/RishabhHM/AI-Research-Assistant/commit/6ccae245b970d7d13fe2f55cfa870cb1bf79529b)

**What I was working on.** Turning search into answers: choosing a local LLM by measurement, a generation
client, a prompt that makes a small model cite its passages, and a real `/ask` that returns only the
papers it cites — or refuses when they don't cover the question.

**What I tried, and what I expected.**
- I expected the model's advertised 131k context to be what Ollama used.
- I expected the smallest model to be good enough, and fast.
- I expected a 3B model on twelve CPU cores to answer in seconds.
- I expected an example answer in the prompt to help the model cite.

**Where it resisted, and what I did next.**
- **The context-window trap was real.** With Ollama's default, an 8,452-token prompt was silently cut to
  its last 4,096 tokens — the passages, not the question, would vanish. `num_ctx` is now always sent, and
  the prompt builder keeps a token budget below it.
- **The fastest model wasn't honest.** `llama3.2:1b` once output only citation numbers and refused
  questions its passages answered. `llama3.2:3b` cited correctly and refused banana bread exactly.
- **On the CPU, the honest model took 50–100 s per answer.** Docker on a Mac can't use the GPU. I ran
  Ollama natively on the Mac, with the containers calling it on the host: 1–3 s, about 50× faster.
- **The new runtime exposed a Stage 4 bug.** The embedding model's first load took 9.7 s, longer than my
  10 s query timeout; my client gave up, and Ollama abandons a load when its client disconnects, so every
  retry failed the same way. `keep_alive` and a 30 s timeout fixed it.
- **An example answer backfired.** The small model copied the example's content into an unrelated
  answer. No example with content; rules in the system prompt instead.
- **The model listed papers by title** in multi-paper answers. A rule now says: by number, never by title.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  tests, and with checking the logic before each commit.
- Accepted:
  - **`llama3.2:3b`,** on quality, over the faster 1B model.
  - **Native Ollama on the GPU** instead of the course's Docker setup; the container stays behind a
    profile for Linux/NVIDIA machines.
  - **Plain text with numbered citations, checked by code,** instead of a JSON answer format.
  - **Only cited papers as sources** (the course returns every retrieved paper).
  - **Uncited answers returned but flagged,** rather than hidden or presented as normal.
- Rejected:
  - **An example answer in the prompt:** it leaked content.
  - **A 5C week:** the GPU move cost about an hour inside 5A.

**What I understand now, and what I still do not.**
- Understood:
  - Defaults can cut silently; the giveaway is tokens read below tokens sent.
  - Measure where the model runs before blaming the model.
  - A timeout shorter than a dependency's cold start doesn't slow the first call — it can stop the start
    from ever finishing.
  - Small models imitate content, not just format.
- Not understood / not verified:
  - Citation coverage in single-paper answers is still partial; it needs measuring across many questions.
  - How well refusals hold up on questions close to, but outside, the papers.

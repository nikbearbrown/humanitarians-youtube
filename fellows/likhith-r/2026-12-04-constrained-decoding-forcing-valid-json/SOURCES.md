# SOURCES — claude-hai-constrained-decoding

Full claim-by-claim table: FACTCHECK.md.

- Willard & Louf 2023, arXiv:2307.09702 — https://arxiv.org/abs/2307.09702 (Outlines: https://github.com/dottxt-ai/outlines)
- OpenAI, "Introducing Structured Outputs in the API", 6 Aug 2024 — https://openai.com/index/introducing-structured-outputs-in-the-api/
- llama.cpp GBNF docs — https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md
- Tam et al. 2024, arXiv:2408.02442 — https://arxiv.org/abs/2408.02442
- Response to Tam et al. (.txt, Will Kurt) — https://blog.dottxt.ai/say-what-you-mean.html

Corrections applied while scripting (DOUBLE-CHECK LAW):
- OpenAI's comparison names exact models: gpt-4o-2024-08-06 with Structured Outputs (100%) vs gpt-4-0613 (< 40%), on OpenAI's own complex-JSON-schema eval. Shown on screen with the model ids; the 93% (training alone) figure is not used.
- Tam et al.'s finding is disputed and task-dependent, so it is framed as "a study found" / "in their tests".
- FSM vs grammar: a flat schema is regular (an FSM is exact); nested JSON needs a context-free grammar. The toy is flat.
- The "quote or a closing brace" step is shown as the two legal tokens our run actually had: `"` and `"}`.

Evidence run: evidence/cd_toy.py (numpy 2.5.3, seed 2023). Hesitant-writer seed: see evidence/build_sheets.py.

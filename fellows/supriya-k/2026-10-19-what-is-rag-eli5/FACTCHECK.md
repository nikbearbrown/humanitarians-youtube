# Sources & Fact-Check — what-is-rag-eli5

**Checked:** 2026-12-03. There are no outside sources in this reel: it makes no claims about real
products, people, papers or statistics. Every result spoken or shown comes from the saved output of
a script in `py/` that was actually run. The pages are **made up on purpose** (a toy example) and
are labeled so on screen.

## Run provenance

| | |
|---|---|
| Python | 3.13.1, standard library only (`json`, `urllib`) |
| Model | `llama3.2:latest` via local `ollama` 0.6.4 — 3.2B params, Q4_K_M, digest `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72`. Free, runs locally, no key |
| Settings | `temperature: 0`, `seed: 6`, `stream: false` (in `py/rag.py`) |
| Repeatability | Deterministic: `temperature: 0` and a fixed `seed` mean the same model gives the same answer every time. To verify, run each `py/*.py` yourself (needs local `ollama` with the `llama3.2` digest above) and compare its output to the saved `py/*.out` — they match byte for byte (re-checked 2026-12-04) |
| Code width | Every line of every `py/*.py` ≤ 35 characters, so the code cards show it verbatim |

## Claim-by-claim

| Beat | Claim (spoken or on screen) | Traces to | Status |
|---|---|---|---|
| B01 | The AI, with no pages, answered about hamsters in general | `memory_only.out`: "Hamsters are omnivores and typically eat a diet of commercial hamster food, fruits, vegetables, and occasional treats like nuts or seeds." | CONFIRMED (spoken text paraphrases: Flag A) |
| B01 | "running on my own computer" | local ollama, `localhost:11434` | CONFIRMED |
| B03 | Shelf has four pages; one says what the hamster eats | `rag.py` `PAGES` | CONFIRMED |
| B03 | Score = how many words of the page are question words; most wins | `rag_v1.py` `score`, `max(PAGES, key=score)` | CONFIRMED |
| B03 | The AI gets only that page, and the rule "if it doesn't say, say I don't know" | `rag.py` `RULE`, `ask(q, [best])` | CONFIRMED |
| B04 | Scores 1 / 4 / 2 / 1; the bus page wins with four | `rag_v1.out` | CONFIRMED |
| B04 | "It has the word 'the' four times" | "The bus leaves the school at the end of the day." — "the" ×4, and it's the only question word on that page | CONFIRMED (checked by hand) |
| B04 | Answer: "I don't know." | `rag_v1.out` | CONFIRMED |
| B05 | Little words like "the" and "what" show up in almost everything we write | General English. Note: "what" is on **none** of our four pages, so the script no longer says "on almost every page" (fixed during drafting) | GENERAL — Flag B |
| B06 | Only "hamster" and "eat" count now | `set(words(q)) - LITTLE` = {"hamster", "eat"} | CONFIRMED |
| B07 | Bus page drops to zero; hamster page wins with two | `rag_v2.out`: 1 / 0 / 2 / 0 | CONFIRMED |
| B07 | Answer: "Broccoli and popcorn." | `rag_v2.out` | CONFIRMED |
| B08 | Change page 3 to "peas"; same question; answer "Peas." | `swap.py`, `swap.out` | CONFIRMED |
| B08 | "The answer came from the page, not from memory" | B07 vs B08: only the page changed, and the answer followed it; B01 shows the memory answer is different from both | CONFIRMED for this demo (one question) |
| B09 | RAG stands for three words | Retrieval-Augmented Generation | CONFIRMED |
| B09 | Find → add → answer maps to Retrieval → Augmented → Generation | Simplified gloss of the term | SIMPLIFIED — Flag C |
| B09 | "Real ones search far more pages, and match smarter than counting words" | General knowledge: real systems search large collections and rank by meaning or weighted word matches rather than raw counts. No number is given | GENERAL — Flag C |
| B09 | "If a page is wrong, the answer will be too" | B08 demonstrates it (a changed page changed the answer) | CONFIRMED for this demo |

## Flags for Supriya

- **Flag A, B01.** The narration says "hamster food, fruits, vegetables". The real reply says
  "commercial hamster food, fruits, vegetables…". The full reply appears verbatim on screen. I
  suggest no change.
- **Flag B, B05.** "Show up in almost everything we write" is a general claim about English, not a
  claim about our four pages. I suggest no change.
- **Flag C, B09.** Two simplifications for a six-year-old: find/add/answer as the meaning of the
  three words, and "real ones match smarter than counting words". Both are accurate in spirit and
  give no numbers. I suggest no change.
- **Flag D, on-screen model name.** The real code shows `"model": "llama3.2"`, and that dates the
  video a little. The ACTUAL-CODE law requires showing it as is. I suggest keeping it (your choice
  in the plan).
- **Flag E, made-up pages.** The hamster, the bus and the library are fictional by design. Chip
  "TOY EXAMPLE" on the code cards. I suggest no change.

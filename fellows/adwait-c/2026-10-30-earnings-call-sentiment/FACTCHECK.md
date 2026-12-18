# FACTCHECK — "Scores You Can Point At"

Source of truth is the Earnings Call Sentiment Analyzer working tree
(`worker/app/text_processing.py`, `sample-data/sample-transcript.txt`) and one real run of
`parse_transcript` over that sample, captured in `SOURCES.md`. Nothing on screen was retyped.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "Twenty five chunks from 4885 characters" (B05) | **ACCURATE** | Live run: `transcript chars 4885`, `chunks produced 25`. |
| 2 | Section split 13 / 4 / 4 / 2 / 2 (B05) | **ACCURATE** | Live run: Q_AND_A 13, PREPARED_REMARKS 4, UNKNOWN 4, FINANCIAL_RESULTS 2, GUIDANCE 2. |
| 3 | Role split CEO 9, CFO 5, operator 5, analyst 4 (B06) | **ACCURATE** | Live run counter over `speaker_role`. UNKNOWN 2 is also in that run and is shown at B07, not hidden. |
| 4 | "Maya Chen and Daniel Ortiz, resolved by name" (B06) | **ACCURATE** | Live run `speakers detected`: Maya Chen 9, Daniel Ortiz 5. Both are fictional names inside the shipped sample transcript, not real people. |
| 5 | "Three sentences, or 1200 characters, whichever comes first" (B02, B04) | **ACCURATE** | `_chunk_paragraph`: `len(current) == 3 or current_length + len(sentence) > 1200`. Shown verbatim. |
| 6 | "Four chunks never landed in a section, two speakers never resolved" (B07) | **ACCURATE** | Same run. UNKNOWN section 4, UNKNOWN role 2, out of 25. |
| 7 | "chunk length min 21, median 149, max 299" (narration B05) | **ACCURATE** | Live run `chunk length min 21 median 149 max 299`. |
| 8 | "FinBERT scores the language of a sentence, not whether it is true" (B09) | **EDITORIAL, and correct** | A judgement about what a sentiment classifier can do, phrased as one. `ProsusAI/finbert` is a sentiment model; it has no factual grounding mechanism. |
| 9 | "Upload returns before the model runs" (B08) | **ACCURATE** | Architecture per the project README: the API stores the file, creates a job, publishes to RabbitMQ and returns; the worker consumes asynchronously. |
| 10 | "Scoring first would give one number for the entire call" (B02) | **EDITORIAL** | A design argument, phrased as one. The mechanism beneath it (chunk, then score) is rows 5 and 1. |

## What this video does not claim

- No accuracy figure for FinBERT is given, because none was measured here.
- The sample transcript is synthetic and ships with the project. No real earnings call,
  company or person is analysed or named.

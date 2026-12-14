# SHOTLIST — BERT: Reading a Sentence in Both Directions

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` at speed 1.25 · @HumanitariansAI · 60.000 s.
Every number from our run comes from `evidence/mlm_toy.py` via the generated `runtime/remotion/src/bertData.ts`. Every other number is cited in FACTCHECK.md.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · ask · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "BERT sees each word with half its context." → "all" |
| B02 | HOOK | BtSearch | Google logo · query typed as word tiles · "to" lights, then greys out ("to" was ignored) · old result "U.S. citizens traveling to Brazil" ✗ wrong direction |
| B03 | PROBLEM | BtOneWay | reading arrow → · tiles fill left to right up to "to"; the words after it are "?" (not read yet) |
| B04 | IDEA | BtBoth | paper card (Devlin, Chang, Lee, Toutanova · Google AI Language · 2018) · B-E-R-T acronym · arrows from both sides into "to" |
| B05 | MECHANISM | BtMask | sentence; 2 tiles flip to [MASK], then fill · "hide 15% of the words" · "guess each from both sides" · Sentence A → Sentence B? · RoBERTa (2019) pill |
| B06 | EVIDENCE | BtToy | our run: "the student left the keys [MASK] the shelf" · left only "in" ✗ · both sides "on" ✓ · bars 75.9 % vs 61.1 % of 855 held-out blanks |
| B07 | SCALE | BtScale | 3.3 billion words (Wikipedia 2.5 B + books 0.8 B bar) · 340 million parameters (Base 110 M) · 11 task tiles light up, incl. question answering |
| B08 | IMPACT | BtFixed | October 2019 · 10 search icons, 1 lit: "1 in 10" · visa query again, "to" understood · U.S. visa information for travelers from Brazil ✓ |
| B09 | CLOSE | BtBranches | Transformer → BERT (reads both ways · understands → search · classification) and GPT (reads left to right · writes → today's chatbots) |
| B10 | YOUR TURN | ClaudeComposerAsk | prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · title · Subscribe · "Narrated by an AI voice." |

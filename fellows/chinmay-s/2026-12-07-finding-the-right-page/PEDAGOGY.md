# PEDAGOGY.md — Finding the Right Page (GATE P)

**Reel:** `hai-finding-the-right-page` · 18 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch RAG notebook — 120 invented products, a 240-question golden
set with 30 unanswerable questions, NumPy only.

---

## 1. This reel teaches

Retrieval-augmented generation, built around the thing the notebook is unusual for
doing: it **measures retrieval and reading separately**, so each half's failure can be
seen on its own. Three traps carry the reel, and all three are measured rather than
asserted:

1. **Bare sentence chunks score zero.** Recall@5 is **0%**, because `it weighs 2.7 kg .`
   no longer says *what* weighs 2.7 kg, and all 120 products have a sentence like it.
   Writing the product name onto every chunk — nothing else — takes it to **71%**.
2. **Each searcher is blind exactly where the other can see.** Keyword search finds
   things by product code 79% of the time and by reworded question only 49%. The trained
   embedding model is the mirror image: 98% on rewording, 59% on codes. Fusing the two
   by rank gives **98% / 89%**, and recall@5 of **95%**.
3. **The eager reader invents prices for products that do not exist** — 97% of the 30
   made-up questions. One extra check ("is this page about the thing I was asked
   about?") takes that to **0%**.

And the result I did not expect, which is the reel's ending: **being careful costs
nothing**. The careful reader is also the most accurate on the board, 95% against 93%.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**11 assertions**, eight of which encode the argument rather than a value:

```python
assert SENT["r5"] <= 1                              # nameless chunks really do score zero
assert TITLE["r5"] - SENT["r5"] >= 60               # the title trick really is the big one
assert BM["code"] > BM["syn"]                       # keyword search: codes yes, synonyms no
assert DN["syn"] > DN["code"]                       # the embedding model is the exact opposite
assert HY["code"] >= BM["code"]                     # fusion keeps the keyword strength
assert HY["syn"]  >  BM["syn"]                      # and gains most of the meaning strength
assert HY["r5"]   >  max(BM["r5"], DN["r5"])        # and beats either one alone
assert E2E[("dense","naive")]["fake"] >= 90         # the eager reader answers made-up questions
assert E2E[("hybrid RRF","careful")]["fake"] == 0   # the careful one answers none
assert E2E[("hybrid RRF","careful")]["acc"] > E2E[("hybrid RRF","naive")]["acc"]
assert E2E[("BM25","naive")] == E2E[("BM25","careful")]
```

The last one is the one I am most pleased with. It asserts that BM25's apparent safety is
**identical whether the reader checks or not** — which is what makes it a blind spot
rather than judgement, and it is the claim B14 makes out loud. If a future run of the
notebook made those two rows differ, the build fails rather than shipping a sentence the
data no longer supports.

**Values on screen:** 120 products · 840 sentence chunks · 120 whole-document chunks ·
240 answerable + 30 unanswerable questions · 3,200 training pairs (products 0–79 only) ·
BM25 sentence R@5 **0%** → + title **71%** → whole document 100% ·
BM25 code 79% / reworded 49% · dense code 59% / reworded 98% ·
hybrid code 98% / reworded 89%, R@5 **95%**, MRR 0.80 ·
end-to-end: BM25 eager & careful both 71% / 0 fake · dense eager 70% with 30% wrong and
**100%** fake · dense careful 88% / 0 fake · hybrid eager 93% / **97%** fake ·
hybrid careful **95%** / **0%** fake.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| a model's frozen training data | it has never seen your school's rule book |
| hallucination | it does not go quiet, it answers anyway, just as confidently |
| retrieval-augmented generation | an open-book exam: find the page, then answer from it |
| chunking | cutting each page into small pieces before filing them |
| the lost-context problem | eight identical notes, none saying what they are about |
| contextual chunk headers | writing the product's name at the top of every piece |
| BM25 / lexical search | matching the letters — brilliant at rare exact names |
| dense retrieval | matching the meaning — knows *guaranteed* is *warranty* |
| reciprocal rank fusion | run both, add up how near the top each one put the page |
| grounding / the faithfulness check | is this page actually about the thing I was asked about? |
| abstention | an honest "I don't know" |
| an unanswerable-question eval | 30 questions about products nobody ever made |

## 4. Honesty notes

- **The whole-document row is left in, and left unused.** BM25 on whole documents scores
  a perfect 100%, which looks like it should win. It does not generalise: these documents
  are seven short sentences that each name their product. The reel does not put that row
  on screen as a recommendation, because quoting a 100% that depends on toy-sized
  documents would teach the wrong lesson. The notebook says the same thing about it.
- **"0%" is the printed figure, rounded.** The notebook prints whole percents, so the
  true value is somewhere under 0.5%. The assertion is written as `<= 1` for that reason.
  The reel says "zero", which is what the printed table says and what the MRR of 0.01
  independently supports.
- **The careful reader is a rule, not a model.** The notebook uses a deterministic
  stand-in reader rather than an LLM, precisely so the retrieval half can be measured
  without a model's variance on top. The reel describes what the checking *does*, and
  does not claim an LLM would do it unprompted — in a real system that behaviour comes
  from the prompt and from citations.
- **The product names and figures are invented.** They are a fictional catalogue built so
  that no model could already know the answers. Nothing on screen is a real product.
- **B14's trap is a correction of my own first read.** I had BM25's naive row down as the
  safe one. It is not safe; it is blind, and the same blindness is why it misses so many
  real questions. That reversal is now asserted, not just narrated.
- **The sticky-note animation is schematic.** The *mechanism* matches the notebook — many
  products share a sentence shape, and the name is what disambiguates — but the eight
  notes on screen are drawn, not a replay of its chunk array.

## 5. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.

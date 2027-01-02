# FACTCHECK — Not Measuring Similarity

Every claim that reaches the screen or the narration, with its verdict and
its source.

Primary source: `similarity_evidence.py`, seed `20270103`, numpy only — **no
model, no embeddings downloaded, no corpus fetched.** Re-running reproduces
`similarity_results.json` byte-for-byte.

---

## The construction

20,000 documents in 256 dimensions across 40 topics. Each document's
**direction** is its topic plus noise; its **length** is drawn from a
lognormal and is independent of the topic. 400 queries, each a topic
direction plus noise. k = 10.

| Fact | Value |
|---|---|
| length spread, p90/p10 | **7.66×** |
| corpus mean length percentile | 50 by construction |

**Length is an artifact by construction here.** The justification offered on
screen is that a longer document is a concatenation of more sentence vectors
and is therefore simply bigger — which is arithmetic, not an empirical claim
about any encoder.

## 1. Precision@10 against the true topic

| Scorer | Precision |
|---|---|
| cosine | **92.88%** |
| raw dot product | **35.50%** |
| difference | 57.38 points, a 61.8% relative drop |

| Claim | Verdict |
|---|---|
| 93% against 36% | **Measured** |
| The only difference is the division by length | **True by construction** — the same vectors, queries and index; `queries @ docs.T` against `queries @ unit.T` |

**The 92.88% baseline was tuned.** A first pass used higher noise and gave
cosine 7.17% against a 2.5% random baseline, which is a badly separated
corpus and made the comparison meaningless. Noise was reduced so the cosine
baseline represents a retrieval system that works. **The tuning was done to
make the baseline realistic, not to widen the gap** — and it is recorded
here because a tuned parameter that improves your headline number needs
saying out loud.

## 2. Top-10 overlap

| Quantity | Value |
|---|---|
| mean overlap | **0.43 of 10** |
| queries with zero documents in common | **64.8%** |
| queries where the rankings agree completely | **0.0%** |

| Claim | Verdict |
|---|---|
| "Two different search engines that happen to share an index" | **Opinion, grounded in the measurement above** |

## 3. What the bug promotes

| Scorer | Mean length percentile of results | Share from the longest decile |
|---|---|---|
| cosine | **50.7** | 9.7% |
| raw dot product | **99.5** | **100.0%** |

| Claim | Verdict |
|---|---|
| Every document in the dot product's top ten came from the longest tenth | **Measured — 100.0% across 400 queries** |
| Cosine is length-neutral | **Measured** — 50.7 against a corpus mean of 50, and 9.7% against an expected 10% |

## What was deliberately cut

- **Any claim about which encoders return unit vectors.** The reel says
  "some do, some do not, do not assume which you have" and names none,
  because none were tested.
- **Any named vector database or its default metric.**
- **Reranking, hybrid search, BM25.** Different arguments.
- **Whether this is common in practice.** Not measured, not claimed.
- **The performance cost of normalising**, beyond noting it is done once at
  index time rather than per query.

## Assumptions stated rather than hidden

- **Length is independent of relevance here.** In a real corpus a longer
  document might genuinely be more likely to contain an answer, which would
  make the dot product less wrong than measured. The reel does not model
  that, and the direction of that effect is against this reel's argument.
- **Synthetic topic structure.** Real embedding spaces are not 40 clean
  clusters.
- **One k, one dimension count, one length distribution.** The 7.66× spread
  drives the magnitude; a flatter corpus would show a smaller effect.

### The first of those deserves emphasis

If long documents really are more likely to be relevant, some of what the
dot product "promotes" would be legitimately promoted. **This construction
gives length zero relevance value, which is the strongest case against the
dot product.** A real corpus sits somewhere between. The mechanism — that an
unnormalised score is direction times length — is exact regardless.

## Scope

Synthetic throughout. The mechanism is arithmetic and general; every
percentage is this construction's.

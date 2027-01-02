# Not Measuring Similarity

**Track:** educational (STEM / AI) · **Week ending:** 2027-01-01 ·
**third of three explainers**

> Cosine similarity is the dot product divided by the two vectors' lengths.
> Drop the division and you rank by direction times length. Direction is where
> the meaning is. Length is how the document was built.

Two cuts: 16:9 master at 3840×2160 and 9:16 Short at 2160×3840, both 2:58.6.
**No video files are in this repo.**

## The argument

20,000 documents, 40 topics, 256 dimensions. Document length is lognormal and
independent of topic; the longest are **7.66×** the shortest.

**1. What it costs.**

| Scorer | Precision@10 |
|---|---|
| cosine | **92.88%** |
| raw dot product | **35.50%** |
| picking at random | 2.50% |

Fifty-seven points, and the only difference is whether you divided.

**2. It is not a reordering.**

| | |
|---|---|
| mean top-10 overlap | **0.43 of 10** |
| queries sharing *nothing* | **64.8%** |
| queries agreeing completely | **0.0%** |

Two different search engines that happen to share an index.

**3. What the bug promotes.**

| Scorer | Mean length percentile | From the longest tenth |
|---|---|---|
| cosine | **50.7** | 9.7% |
| raw dot product | **99.5** | **100.0%** |

Every document in the dot product's top ten, across 400 queries, came from
the longest tenth of the corpus.

## Reproduce it

```bash
python similarity_evidence.py
```

Seed `20270103`, numpy only, **no model and no downloads**. The whole argument
is two lines:

```python
dot_scores = queries @ docs.T    # direction times length
cos_scores = queries @ unit.T    # direction only
```

## Honesty notes

- **The corpus noise was tuned, and that is disclosed.** A first pass gave
  cosine 7.17% against a 2.5% random floor — a corpus too poorly separated for
  the comparison to mean anything. Noise was reduced to make the **baseline
  realistic**, not to widen the gap.
- **This is the strongest possible case against the dot product.** Length is
  given zero relevance value here. In a real corpus a longer document may
  genuinely be more likely to hold an answer, which would make the bug less
  costly than measured. The arithmetic holds regardless.
- **No encoder or vector database is named**, and no claim is made about which
  return unit vectors.
- **Reranking, hybrid search and BM25** are different arguments, out of scope.
- **Not** 2026-12-04 (how many dimensions the data occupies), **not** 2026-11-27
  (a stale index), **not** 2026-10-02 (position inside the context window).

Full ledger in `FACTCHECK.md`, method in `SOURCES.md`, build record in
`FRICTIONAL.md`.

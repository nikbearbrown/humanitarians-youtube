# SOURCES — Not Measuring Similarity

## Primary source: this reel's own measurement

`similarity_evidence.py` — seed `20270103`, **numpy only**. No model, no
downloads, no corpus.

```bash
python similarity_evidence.py
```

Writes `similarity_results.json`. Every number on screen is read from that
file by `build_sheet.py`. Re-running reproduces it byte-for-byte.

The whole argument is two lines:

```python
dot_scores = queries @ docs.T    # direction times length
cos_scores = queries @ unit.T    # direction only
```

Everything else in the file builds a corpus where direction carries the topic
and length does not, then measures what each scorer returns.

## Prior work this re-derives rather than cites

The reel cites nothing on screen.

- **Cosine similarity** as the dot product normalised by magnitudes is
  definitional, not a result.
- **Length normalisation in retrieval** predates embeddings entirely: the
  same problem is why term-frequency weighting in classical information
  retrieval normalises by document length. Salton's vector space model is
  the usual reference.
- That **averaging or concatenating unit vectors does not preserve unit
  length** is arithmetic.

Nothing above was consulted to produce a number.

## Not the other retrieval reels in this series

- **2026-12-04 `ai-ten-dimensions-in-a-thousand`** was about how many
  dimensions the data actually occupies. This reel does not vary dimension.
- **2026-11-27 `ai-confidently-out-of-date`** was about an index going stale.
  Nothing here is out of date.
- **2026-10-02 `ai-lost-in-the-middle`** was about position inside a context
  window, after retrieval. This is about the scoring function itself.

## Cost

$0.00. Kokoro `am_onyx` locally, Remotion locally, evidence in numpy.

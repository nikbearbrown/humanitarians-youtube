# ADR 0001: Retrieval stack (B3)

Status: accepted, 2026-12-14. Numbers: [docs/results.md, B3](../results.md#b3-retrieval-featureretrieval).

## Context

v1 retrieved with a hand-tuned score, `0.6 × cosine + 0.4 × word overlap`, after appending
synonyms from a 57-entry list written for the demo corpora. Its only benchmark was the
TechNova demo corpus: 24 chunks, of which the app returns 7, so recall@5 could not tell
methods apart. SAGE is meant to work on any rulebook a customer uploads, so retrieval has to
be chosen on a corpus it was not tuned on.

## Decisions

1. **Benchmark on two corpora.** TechNova (the cases the answer eval uses) and
   [ObliQA](https://huggingface.co/datasets/RegNLP/ObliQA) (RegNLP, Apache-2.0): 40 ADGM
   financial-regulation documents, 13,012 passages, questions labelled with the passages that
   answer them. A fixed, seeded sample of 500 test questions; the files are downloaded at a
   pinned revision and checked by SHA-256 (`evals/retrieval_bench.py`). A step ships only if it
   holds up on ObliQA, where 500 questions give usable confidence intervals; TechNova (50 cases)
   is a check that it doesn't hurt the corpus the answers are measured on.

2. **Every stage is a setting, measured in place.** `sage/retrieval.py` runs vector search,
   BM25, fusion, reranking and query rewriting as switches; presets name the ablation rows,
   and `SAGE_RETRIEVAL` picks one. The ablation runs the same `Retriever` and the same
   `build_chromadb_collection` the app uses, so the table describes the shipped code. The
   `v1` preset is the old scorer moved verbatim; it reproduces the published v1 numbers
   exactly (TechNova recall@5 / hit@5 / MRR 0.768 / 0.880 / 0.779).

3. **BM25 written in-house** (~40 lines, Okapi, k1 = 1.5, b = 0.75) instead of `rank_bm25`:
   the package is unmaintained, and the tokenizer is where compliance text needs care (codes
   such as `I-983`, `AES-256` and `4.2` stay whole).

4. **Reciprocal Rank Fusion** (k = 60) instead of a weighted sum. RRF combines ranks, so it
   needs no score calibration between cosine distances and BM25 scores and has no weight to
   tune per corpus, which is what made v1's 0.6 / 0.4 brittle.

5. **Rerankers run locally on onnxruntime**, from ONNX exports pinned by commit, with no
   torch: onnxruntime and tokenizers were already dependencies (via ChromaDB), so the image
   grows only by the model file. The Docker build downloads the production model and the
   container runs with `HF_HUB_OFFLINE=1`. A hosted reranker (Cohere) was not tried: it
   sends every candidate passage to a third party, which a compliance buyer has to approve.

6. **Contextual retrieval: the cheap form was measured and rejected.** Putting the
   document title and heading path in front of each chunk (a deterministic version of
   Anthropic's contextual retrieval) was within noise on TechNova and lowered ObliQA
   recall@10, so `SAGE_CONTEXT` defaults to `none`. The LLM-written variant (a 1–2 sentence
   summary per chunk) costs one model call per chunk at ingestion (about $1.50 for ObliQA
   with gpt-4o-mini) and was not run; it is the next thing to try if recall becomes the
   bottleneck.

7. **Chunking: whole sections, with the title preamble folded into the first section**
   (`SAGE_CHUNKING=section-merged`). Splitting every section into subsections showed the
   model less than half the text for the same k and lost evidence. Splitting only sections
   longer than the 450 characters the model sees (`adaptive`) didn't beat whole sections,
   and in the answer runs several pieces of one section crowded out another policy. The
   preamble merge came from error analysis of the answer A/B: BM25's length normalisation
   ranked title-only chunks first, and folding them in brought answer accuracy back to v1's
   level (56.1% vs 50.9%, mean of 3 runs). `adaptive` and `subsection` remain settings for
   corpora with long sections.

8. **Parsing: no Docling or Unstructured yet.** Both pull in torch and layout models (≥ 1 GB)
   and there is no labelled PDF set to show they help. Extraction gained what was cheap and
   testable: page numbers on PDF chunks, HTML (headings, lists and tables kept; scripts and page
   furniture dropped), and batched, truncated embedding requests (one oversized section used
   to fail the whole index silently). Revisit when real uploads show extraction errors.

9. **Vector store: ChromaDB stays.** pgvector would put vectors, logs and checkpoints in one
   Postgres, which matters once the hosted database exists (deploy time); Qdrant's built-in
   hybrid search duplicates what `Retriever` now does. Neither changes retrieval quality.

10. **Shipped default: RRF over vector + BM25, no reranker, no rewriting.** Chosen on ObliQA
    and checked with a same-session answer A/B against v1 on TechNova (no regression). The
    bge-m3 reranker is the only stage that improved ranking further (+0.03 MRR), but at
    1.8–5 s per search on CPU it is the opt-in `hybrid-rerank` preset; build the image with
    `--build-arg RERANKER=bge-m3` to bake it in. LLM query rewriting gave no gain on either
    corpus.

## Consequences

- Retrieval quality is a configuration choice backed by a table, and a new idea is one more
  preset plus one more row.
- The reranker is available but off: a GPU deployment, or a customer who values ranking over
  latency, turns it on with one setting.
- Answer accuracy on TechNova is now limited by verdict judgement rather than retrieval
  (both retrievers find the rule; the model hedges when a nearby prohibition appears),
  which is B4's job.
- The `v1` preset keeps the old behaviour one environment variable away.

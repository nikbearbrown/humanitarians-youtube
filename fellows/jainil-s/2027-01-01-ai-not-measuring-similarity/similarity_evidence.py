#!/usr/bin/env python3
"""similarity_evidence.py — a dot product is not a similarity.

Numpy only. No downloads, no model. Seed 20270103.

Cosine similarity is the dot product of two vectors DIVIDED BY THEIR
LENGTHS. Drop the division and you are no longer ranking by direction, which
is where the meaning lives. You are ranking by direction times length, and
length is usually an artifact of how the document was built.

The failure is quiet. Both rankings return real documents about roughly the
right subject. One of them is sorted by relevance; the other is sorted by
relevance multiplied by a number nobody intended to be in the query.

Measured here:

  1. PRECISION@10 against the true topic, cosine against raw dot product.
  2. HOW MUCH OF THE TOP TEN IS EVEN THE SAME between the two rankings.
  3. WHICH DOCUMENTS THE BUG PROMOTES — the length percentile of what each
     ranking returns.
  4. WHAT THE FIX COSTS — one division, applied once at index time.

Why vectors have different lengths at all: some encoders return unit
vectors, some do not, and either way the moment you average, sum or
concatenate embeddings the result is no longer unit length. That arithmetic
is the same for everybody.
"""
from __future__ import annotations
import json
import numpy as np

SEED = 20270103
DIM = 256
N_DOCS = 20_000
N_TOPICS = 40
N_QUERIES = 400
K = 10


def build_corpus(rng):
    """Documents whose DIRECTION is the topic and whose LENGTH is an artifact."""
    topics = rng.normal(size=(N_TOPICS, DIM))
    topics /= np.linalg.norm(topics, axis=1, keepdims=True)

    labels = rng.integers(0, N_TOPICS, size=N_DOCS)
    # direction: the topic, plus noise. This is the only part that means anything.
    vecs = topics[labels] + 0.22 * rng.normal(size=(N_DOCS, DIM))
    vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)

    # length: an artifact of document construction, independent of the topic.
    # Long documents are concatenations of more sentence vectors, so they are
    # simply bigger. Nothing about that is a relevance signal.
    lengths = np.exp(rng.normal(0.0, 0.8, size=N_DOCS))
    return topics, labels, vecs * lengths[:, None], lengths


def main() -> None:
    rng = np.random.default_rng(SEED)
    topics, labels, docs, lengths = build_corpus(rng)
    unit = docs / np.linalg.norm(docs, axis=1, keepdims=True)
    len_pct = (np.argsort(np.argsort(lengths)) / (N_DOCS - 1)) * 100

    q_topic = rng.integers(0, N_TOPICS, size=N_QUERIES)
    queries = topics[q_topic] + 0.12 * rng.normal(size=(N_QUERIES, DIM))
    queries /= np.linalg.norm(queries, axis=1, keepdims=True)

    dot_scores = queries @ docs.T          # the bug: raw dot product
    cos_scores = queries @ unit.T          # the fix: direction only

    dot_top = np.argsort(-dot_scores, axis=1)[:, :K]
    cos_top = np.argsort(-cos_scores, axis=1)[:, :K]

    def precision(top):
        return float((labels[top] == q_topic[:, None]).mean() * 100)

    overlap = np.array([len(set(a) & set(b)) for a, b in zip(dot_top, cos_top)])

    out = {
        "seed": SEED, "dim": DIM, "docs": N_DOCS, "topics": N_TOPICS,
        "queries": N_QUERIES, "k": K,
        "precision_at_k": {
            "cosine_pct": round(precision(cos_top), 2),
            "dot_pct": round(precision(dot_top), 2),
            "lost_pct_points": round(precision(cos_top) - precision(dot_top), 2),
            "relative_drop_pct": round(
                (precision(cos_top) - precision(dot_top)) / precision(cos_top) * 100, 1),
        },
        "top_k_overlap": {
            "mean_of_%d" % K: round(float(overlap.mean()), 2),
            "mean_pct": round(float(overlap.mean() / K * 100), 1),
            "share_with_zero_overlap_pct": round(float((overlap == 0).mean() * 100), 1),
            "share_identical_pct": round(float((overlap == K).mean() * 100), 1),
        },
        "what_gets_promoted": {
            "corpus_mean_length_percentile": 50.0,
            "cosine_mean_length_percentile": round(float(len_pct[cos_top].mean()), 1),
            "dot_mean_length_percentile": round(float(len_pct[dot_top].mean()), 1),
            "dot_share_from_top_decile_by_length_pct": round(
                float((len_pct[dot_top] >= 90).mean() * 100), 1),
            "cosine_share_from_top_decile_by_length_pct": round(
                float((len_pct[cos_top] >= 90).mean() * 100), 1),
        },
        "length_spread": {
            "p10": round(float(np.percentile(lengths, 10)), 3),
            "p50": round(float(np.percentile(lengths, 50)), 3),
            "p90": round(float(np.percentile(lengths, 90)), 3),
            "p90_over_p10": round(float(np.percentile(lengths, 90)
                                        / np.percentile(lengths, 10)), 2),
        },
    }

    with open("similarity_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    p, o, w, L = (out["precision_at_k"], out["top_k_overlap"],
                  out["what_gets_promoted"], out["length_spread"])
    print("CORPUS — %s docs, %d topics, %d dims. Lengths span %.2fx p10 to p90."
          % ("{:,}".format(N_DOCS), N_TOPICS, DIM, L["p90_over_p10"]))
    print()
    print("1. PRECISION@%d against the true topic" % K)
    print("   cosine (divide by length):  %.2f%%" % p["cosine_pct"])
    print("   raw dot product:            %.2f%%   (%.2f points lower, %.1f%% relative)"
          % (p["dot_pct"], p["lost_pct_points"], p["relative_drop_pct"]))
    print()
    print("2. IS IT EVEN THE SAME TOP %d?" % K)
    print("   mean overlap: %.2f of %d  (%.1f%%)" % (o["mean_of_%d" % K], K, o["mean_pct"]))
    print("   queries where the two rankings share NOTHING: %.1f%%"
          % o["share_with_zero_overlap_pct"])
    print("   queries where they agree completely:          %.1f%%" % o["share_identical_pct"])
    print()
    print("3. WHAT THE BUG PROMOTES (length percentile, corpus mean is 50)")
    print("   cosine picks documents at percentile %.1f" % w["cosine_mean_length_percentile"])
    print("   dot    picks documents at percentile %.1f" % w["dot_mean_length_percentile"])
    print("   share of dot's results from the LONGEST tenth: %.1f%%"
          % w["dot_share_from_top_decile_by_length_pct"])
    print("   same share for cosine:                         %.1f%%"
          % w["cosine_share_from_top_decile_by_length_pct"])


if __name__ == "__main__":
    main()

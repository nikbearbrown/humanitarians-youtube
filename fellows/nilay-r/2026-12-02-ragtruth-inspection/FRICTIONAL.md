# Frictional Log — 2026-12-02-ragtruth-inspection

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-02

(written 2026-12-03)

- **Work and expectation:** Week 1 of the research plan starts with RAGTruth. Before building a claim-level verifier (supported / contradicted / not in source), I need to know how RAGTruth's labels attach to text: what the label types and flags are, and whether span offsets index into the response.
- **What I try:** Located the paper (ACL 2024, arXiv 2401.00396) and the official release, and checked its license (MIT). Downloaded the data from pinned commit `c103204b` into a gitignored `data/raw/`. Added `scripts/inspect_ragtruth.py` (standard library only), which counts responses, label types and flags by task and split, and checks `response[start:end] == text` for every span. Read and ran it section by section. Recorded the release, license, file layout and counts in `research/ragtruth-notes.md`. All counts match the dataset's README, and all 14,289 span offsets index into the response text. 74% of Subtle Baseless Info spans are flagged `implicit_true`.
- **Where it resists:** Understanding the scope of this work compared with the RAGTruth paper, and the scale of the spans: how and why they matter.
- **What I do next:** Fill in the label-to-verdict mapping in `research/ragtruth-notes.md`, starting with the `implicit_true` spans. Then build a baseline claim-level verifier, with per-response outputs committed.
- **AI and other contributions:** I used Claude Code to refactor and fix `scripts/inspect_ragtruth.py` and `research/ragtruth-notes.md`. The label-to-verdict mapping in the notes is left for my own decision.
- **What I understand:** I need more literature reading to understand the concept behind the verifier I'm building, and why this method should give me plausible results.
- **Still unresolved:** How RAGTruth's labels map to supported / contradicted / not in source, starting with the `implicit_true` spans (correct, but not in the source). The notes also leave open: `due_to_null` spans, how spans line up with individual claims, overlapping spans, refusals, and the licensing of the source texts.
- **Evidence:** [commit 78b7d0e](https://github.com/NilayRaut/humanitarians-fellowship/commit/78b7d0e9b723c5c5142450740515de61385381ef) (ignore downloaded data), [commit 83fdfa0](https://github.com/NilayRaut/humanitarians-fellowship/commit/83fdfa09e134225cf044378414be3c9c1d6b2ef3) (inspection script), [commit 6272185](https://github.com/NilayRaut/humanitarians-fellowship/commit/6272185979ed7c859022825163823f0e0d49821e) (notes), on branch [`feat/ragtruth-inspect`](https://github.com/NilayRaut/humanitarians-fellowship/tree/feat/ragtruth-inspect).

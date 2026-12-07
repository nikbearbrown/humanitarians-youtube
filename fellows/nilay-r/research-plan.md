# Research Plan — When LLM Hallucination Checks Actually Work

> **Updated 2026-12-07 (direction changed 2026-12-06).** The original 2026-11-29 plan below is kept unchanged. See **Revision 1** at the end for what changed and why.

**Question:** Which kinds of hallucination does each check actually catch, and where does each one fail? The study compares source-grounded, claim-level verification against a paraphrase-consistency check on the same response-labeled data.

**Group:** Brutalist. **Role:** AI Research Engineer.

## Approach

- **Claim-level verification:** split each answer into individual claims, match each claim to the passage it cites, and label it supported, contradicted, or not in the source.
- **Paraphrase-consistency baseline:** ask the same question several ways and flag the answer when the versions disagree. A model that is consistently wrong passes this check.
- **Data:** public benchmarks with response-level annotations, starting with RAGTruth, so the labels describe the response rather than the prompt.
- **Goal:** not a new detector, but a table filled in with evidence: which check catches which kind of error, and where each one fails.

## Four-Week Plan

| Target | Deliverable | Acceptance evidence |
|---|---|---|
| TBD | Week 1: Inspect RAGTruth; build a claim-level verifier baseline | Dataset notes; verifier code and per-response outputs committed |
| TBD | Week 2: Rebuild the paraphrase-consistency baseline on RAGTruth | Baseline code and per-response outputs committed |
| TBD | Week 3: Run both checks on the same data; failure analysis | Both checks' outputs on the same responses; documented failure cases |
| TBD | Week 4: Results table, write-up, and an integration plan if a target project is confirmed | Table filled from committed outputs; write-up draft |

Weeks 5 to end of January 2027: research paper draft. Format and scope to be confirmed with my PM.

Every week: a repo update and a progress video.

## On Hold

- **Aegis pilot re-run:** on hold pending a question to my PM.

The order above is revised from the proposal video (B08), which put the Aegis re-run in week 1 and the claim-level verifier in week 2.

## Revision 1 (2026-12-07): direction change decided 2026-12-06

Written on 2026-12-07. It records the change I decided on 2026-12-06 during the week of 2026-11-30. The plan above is the original and is left as it was.

**What happened to the original Week 1**

- RAGTruth inspection: done. See [2026-12-02-ragtruth-inspection/](2026-12-02-ragtruth-inspection/README.md).
- Claim-level verifier baseline: not built. The inspection showed that 74% of "Subtle Baseless Info" spans (1,861 of 2,527) carry RAGTruth's `implicit_true` flag (correct, but not in the source). How that content is labeled has to be settled before a verifier's output can be scored.

**Dropped:** the paraphrase-consistency baseline and the comparison (original Weeks 2 and 3). The reasons are in [2026-12-05-prior-work-reading/](2026-12-05-prior-work-reading/README.md):

- RAGTruth has no fabricated-premise cases.
- The paraphrase check would need fresh answers from the original generator models, some of which are retired.
- Paraphrasing only applies to the QA task.

**Kept:** claim-level framing (supported / contradicted / not in source) and RAGTruth as the data.

**New question:** are RAGTruth's `implicit_true` spans actually correct, and does whether a detector flags them depend on its grounding rule rather than its skill?

**Decision:** the strict grounding rule is the primary label mapping. Content not in the source counts as unsupported, even when it's true. The lenient rule is a planned follow-up.

**Unchanged:** the Aegis pilot re-run is still on hold pending a question to my PM.

### Revised plan

Target dates are still to be set with my PM, Tanmay Sangam.

| Target | Deliverable | Acceptance evidence |
|---|---|---|
| TBD | Step 1: strict and lenient label-to-verdict mappings, an audit codebook (true / false / unverifiable / inferable from source), and written predictions, all before auditing | Mapping section filled in `research/ragtruth-notes.md` in the research repo; codebook and predictions committed before the first audit commit |
| TBD | Step 2: hand-audit the 101 test-split `implicit_true` spans, with a self-agreement re-check on a 30-span subset several days later. The 6 spans I've already seen are marked. | Audit labels committed. Whether source text can appear in the repo is still open (Open question 10 in `research/ragtruth-notes.md`). |

**Planned, not yet scheduled:**

- Test whether detectors trained on RAGTruth flag these spans as hallucinations.
- The lenient-rule follow-up.
- Research paper draft. Format and scope to be confirmed with my PM.

# Research Plan — When LLM Hallucination Checks Actually Work

**Question:** Which kinds of hallucination does each check actually catch, and where does each one fail? The study compares source-grounded, claim-level verification against a paraphrase-consistency check on the same response-labeled data.

**Group:** Brutalist (one-month trial). **Role:** AI Research Engineer (volunteer).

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

Weeks 5 to end of agreement (2027-01-31): research paper draft. Format and scope to be confirmed with my PM.

Every week: a repo update and a progress video.

## On Hold

- **Aegis pilot re-run:** on hold pending a question to my PM.

The order above is revised from the proposal video (B08), which put the Aegis re-run in week 1 and the claim-level verifier in week 2.

# FACTCHECK — hai-research-proposal

Every factual claim in the narration, the evidence behind it, and its status.

Status key:
- **verified** — checked against a primary source listed in SOURCES.md.
- **my own finding** — comes from my own work (the Aegis repo / PR #62) or my own record. No independent confirmation.
- **unverified** — not checked against a source.
- **illustrative** / **hypotheses** — not factual claims: a made-up example, or the study's untested design.

By design, this reel quotes no Aegis figures. Aegis claims are qualitative and point to PR #62. That PR states the pilot metrics can't be reproduced from the repo.

| Beat | Claim (narration) | Evidence | Status |
|---|---|---|---|
| B00 | I finished an M.S. in Information Systems at Northeastern in May (2026). | Self-reported academic record. | my own finding |
| B01 | Teams ship hallucination detectors and report a single accuracy number. | General characterization of practice. No survey cited. | unverified |
| B01 | A detector can do well on one kind of error and fail quietly on another. | Framing claim. B03/B04 (my own pilot) is the illustration. No external citation. | unverified |
| B02 | Aegis is an LLM gateway. | Repo description: routes prompts to an LLM and flags potential hallucinations (github.com/NilayRaut/aegis-llm-gateway). This is my own repo describing itself, not independent evidence. | my own finding |
| B02 | In Aegis I tested a paraphrase-consistency check: ask the same question several ways, flag when the versions disagree. | Aegis repo (Tier 3 check, `backend/eval_tier3.py`), audited in PR #62. | my own finding |
| B02 | It's close in spirit to SelfCheckGPT. | SelfCheckGPT (Manakul et al., EMNLP 2023) flags facts that diverge across several sampled responses to the same prompt. Aegis varies the prompt's phrasing instead. Both rest on consistency, so "close in spirit" fits and "the same method" would not. | verified |
| B03 | A small pilot suggested it catches fabricated-premise prompts; those answers drift between phrasings. | Pilot in the Aegis repo. PR #62 shows the pilot set mixes factual and fabricated-premise prompts. The result is not reproducible yet (see B05), hence "suggested". | my own finding |
| B04 | Early signs: it doesn't carry over to ordinary factual mistakes. | Same pilot, same reproducibility caveat. | my own finding |
| B04 | A model can be consistently wrong, and a consistency check can't see that. | Follows from how the check works (it measures disagreement, not correctness). Not tested separately. | my own finding |
| B05 | My labels described the prompt, not whether the response hallucinated. | PR #62 audit, "Labeling method": labels come from which list a prompt is in. | my own finding (documented in PR #62) |
| B05 | Some "misses" were the model correctly refusing a false premise. | PR #62, `docs/PILOT_SET_AUDIT.md`, labeling-method section: a model that correctly answers that a premise doesn't exist still carries the hallucination label, and the audit cites the Aegis paper's §6.4 as saying the pilot's misses are exactly these cases. (The PR description doesn't say this; the audit file does.) Caveat: per-prompt outputs were never committed, so it can't be re-checked from repo data. | my own finding (documented in PR #62) |
| B05 | The per-prompt results were never committed, so the numbers aren't reproducible yet. | PR #62 audit: the results file is gitignored and was never committed. PR #62 is still open (not merged). | my own finding (documented in PR #62) |
| B06 | Proposed method: split answers into claims, match each to its cited passage, judge supported / contradicted / not in source. | Proposal, not a factual claim. FActScore (Min et al., 2023) breaks a generation into atomic facts, a precedent for claim-level splitting. | verified (precedent only) |
| B06A | Passage: "The Eiffel Tower, in Paris, was completed in 1889." | A made-up example; the narration and card both say so. The passage statement is true in reality, but its only job here is to be the source. | illustrative |
| B06A | Answer: completed in 1889 (supported), in Lyon (contradicted), 500 meters tall (not in source). | **Illustrative, intentionally false claims.** "Lyon" and "500 meters tall" are deliberately wrong so each verdict has an example. Don't reuse them as facts. | illustrative, intentionally false claims |
| B06A | If the model says Lyon every time, a consistency check sees nothing wrong. | Follows from how the check works (it detects disagreement, not error). Same reasoning as B04. | my own finding |
| B07 | Public benchmarks with response-level annotations exist, such as RAGTruth. | RAGTruth abstract: responses "have undergone meticulous manual annotations at both the individual cases and word levels". ACL 2024 (long papers). | verified |
| B07A | Study table: paraphrase consistency vs. source-grounded × fabricated premise / contradicted by source / not in source. | **Hypotheses.** It's the study design, not a result. The card's footer says "Hypotheses, not results". | hypotheses |
| B07A | Only one cell has even a pilot signal (paraphrase consistency × fabricated premise). | The Aegis pilot (B03), which isn't reproducible yet (B05). "Pilot signal" is deliberately weaker than "result". Every other cell is untested, shown as "?". | my own finding (hypothesis-level) |
| B08 | Four-week plan: Wk1 re-run the Aegis pilot with every output committed; Wk2 a baseline claim-level verifier on a RAGTruth sample; Wk3 both checks on the same data plus failure analysis; Wk4 the B07A table filled in plus an integration plan. | Plan and commitments, not factual claims. RAGTruth as the data source is verified separately (B07, SOURCES.md #3). | n/a (plan) |
| B08 | Every week: a repo update and a (Brutalist) progress video. | Commitment, not a factual claim. | n/a (commitment) |
| B09 | Medhavy could be a place to test this. | Medhavy is a Humanitarians AI textbook platform (hub.medhavy.com) with an "Ask this textbook" AI tutor that shows sources. Source: brutalist.art `skills/make/medhavy-walkthrough/SKILL.md`, a toolkit doc rather than an official product page. I haven't studied it in depth, as the narration says. | unverified (toolkit doc only) |
| B09 | Popper, as a project a standalone check could serve. | No public or toolkit source found. | unverified |
| B10 | Everything will live in its own repo with sources, a fact-check, and limitations. | This folder holds SOURCES.md, FACTCHECK.md and FRICTIONAL.md. Limitations are written into this table. | my own finding |

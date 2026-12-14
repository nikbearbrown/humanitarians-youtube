# Direction review and WiCE pilot

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Week:** 2026-12-07 through 2026-12-13
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Weekly report:** [2026-12-13-weekly-report/](../2026-12-13-weekly-report/REPORT.md)

## Summary

Status: direction under review. Two pilots decide whether to keep it. The first pilot (E′ on WiCE) is built and partly judged. The second (a timed audit of 10 spans) hasn't started.

- **12-07:** decided the strict label mapping and the audit scope.
- **12-10 to 12-11:** stress-tested the current direction against eight alternatives. One alternative, E′, was shortlisted.
- **12-12:** built the E′ pilot on WiCE, committed the sample and rules before judging, and started the hand check.

Tags below: **mine** = I checked it myself; **mine, AI-assisted** = checked in full text or computed with Claude Code's help; **AI-reported, checked by me** = found by an AI agent, then checked by me; **reported, not yet verified** = found by an AI agent, not checked by me; **in progress** = not a result yet.

## 1. Label mapping (12-07)

- The strict rule ignores `implicit_true` for every label type: Baseless spans map to *Not in source*, Conflict spans to *Contradicted*. The original RAGTruth fields (`label_type`, `implicit_true`, `due_to_null`) stay as columns.
- The hand audit stays at the 101 test-split `implicit_true` spans.
- Still open: how the lenient rule treats `implicit_true` Baseless spans.
- Evidence: [`research/decisions.md`, 2026-12-07](https://github.com/NilayRaut/humanitarians-fellowship/blob/10191bac8a12c3c8e7da7a2363c271d43766525b/research/decisions.md).

| Finding | Tag |
|---|---|
| `implicit_true` spans by split: test 101 (99 Subtle Baseless, 1 Evident Baseless, 1 Evident Conflict); train 1,827 | mine, AI-assisted. *Not yet linked: the counting script isn't in the research repo.* |
| Test split: 49 of 943 hallucinated responses (5.2%) contain only `implicit_true` labels | mine, AI-assisted. *Not yet linked (same script).* |

## 2. Direction review (12-10 to 12-11)

I reviewed whether the current direction is worth the remaining fellowship time. AI reviewers in three roles (academic, industry, adversarial) critiqued the plan and the alternatives, and scored each against a written rubric. Key citations were opened and checked in full text. The decisions were mine.

- **Outcome:** the current plan needs revising. Detectors trained on RAGTruth learned these spans as hallucinations, so testing those detectors on the same spans answers itself. **E′** (delete a claim's supporting sentences, then compare the true claim with a copy that has one fact changed) was shortlisted. D′ (distractor passages) is the fallback.
- **Rubric:** revised on 12-11 to 7 criteria, adding "informative either way" and a pre-registration gate.
- Evidence: [direction review](https://github.com/NilayRaut/humanitarians-fellowship/blob/3be7e0611ea393f63374d8a6406fc702068397c1/research/direction-review-2026-12-11.md) (all candidates, reasons, prior work, rubric).

| Finding | Tag |
|---|---|
| Strict vs lenient mapping changes only 49 of 2,700 responses, so scores move at most 2.7 points | mine, AI-assisted |
| Only about 13 of the 57 QA and Summary `implicit_true` spans contain a fact that can be swapped | mine, AI-assisted |
| VeriGray never mentions `implicit_true`; its "labelled faithful" result covers zero-shot LLMs on summaries only | mine + AI-assisted |
| RAGTruth annotators came from a professional vendor ($25/hr, bachelor's degree required, 2 per response). VeriGray's Table 2 calls them "crowd source", which is wrong | AI-reported, checked by me |
| Gómez García (2026, Zenodo 21693377, preprint) already reports the `implicit_true` counts and a null detector result (p = 0.491). It assumes the labels are correct and doesn't audit them, so the truth audit is still open | mine, AI-assisted (my own full read is planned) |

Prior work checked this week: SAC3 (Zhang et al. 2023, [arXiv 2311.01740](https://arxiv.org/abs/2311.01740)) and Deng et al. 2026 ([arXiv 2609.08943](https://arxiv.org/abs/2609.08943)), AI-reported, checked by me. McKenna et al. 2023 (LLMs accept hypotheses seen in training): reported, not yet verified. The full list is in the direction review.

## 3. E′ pilot on WiCE (12-12)

**Question:** does WiCE give at least 200 clean claim pairs? A pair is clean when a deleted fact can be swapped for a same-type value and the remaining article no longer supports the claim.

- Pipeline: keep `supported` claims, drop claims that start with a pronoun, delete the union of all supporting sentences, keep claims with a fact (number or capitalised word) missing from what remains.
- **Pre-registration:** the sample (seed 0, 25 items) and the filter rules were committed ([1e9bd20](https://github.com/NilayRaut/humanitarians-fellowship/commit/1e9bd20db3ce89a3aca6e3c4cccd807462357db3)) before any judging, and the tight rule was fixed as the primary count ([b4362a7](https://github.com/NilayRaut/humanitarians-fellowship/commit/b4362a7c87c5f84467b80d25315a7c21d43d7fea)) also before judging.
- Evidence: [`scripts/wice_pilot.py`](https://github.com/NilayRaut/humanitarians-fellowship/blob/9877476dbff4b313fd07c6e8327239f56068188a/scripts/wice_pilot.py), [`scripts/wice_sample.py`](https://github.com/NilayRaut/humanitarians-fellowship/blob/9877476dbff4b313fd07c6e8327239f56068188a/scripts/wice_sample.py), [`research/wice-pilot-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/9877476dbff4b313fd07c6e8327239f56068188a/research/wice-pilot-notes.md) (rules, counts, limitations), [research PR #2](https://github.com/NilayRaut/humanitarians-fellowship/pull/2).

| Finding | Tag |
|---|---|
| WiCE supported claims: 460 train / 115 dev / 111 test. After the pronoun filter: 337 / 89 / 83. With a fact missing after deletion: 229 / 65 / 55 (284 train + test) | mine (own script; label counts cross-checked with `grep`) |
| 51 of the 284 have "missing" facts that were never in the article. The tight rule (a deleted fact was in the article before deletion) leaves 233 (train 186 + test 47) | mine, AI-assisted (reproduced by `wice_pilot.py`) |
| Clean-pair estimate: 18 of 21 tight items clean, so about 200 pairs (95% interval 152–221), right at the 200 bar | **in progress.** Claude Code drafted all 25 judgements; I've reviewed 16 (items 1–15 and 23). 9 are still Claude's only. [Hand-check sheet](https://github.com/NilayRaut/humanitarians-fellowship/blob/35481c5d87510dcc95c0e3f555cd9f2093cf031d/research/wice-handcheck.md) |

Known limits of the pilot (in the notes): the pronoun filter checks only the first word; the fact rule works word by word, so multi-word names are split; leftover support that's paraphrased can't be caught by string matching.

## Next steps

1. Review the remaining 9 hand-check items and commit the judgement sheet.
2. Audit pilot: hand-audit 10 of the 57 QA and Summary `implicit_true` spans, timed.
3. Read Gómez García 2026 myself (§1, §3.1, §6.4, §8).
4. Decide the direction from both pilots, and take it to Prof. Brown's office hours. My PM said on 12/10 that the direction decision rests with him.

## AI use

Claude Code assisted with the literature search, the critique of candidate directions, citation checks, code review, verification runs, and draft hand-check judgements. It also wrote `scripts/wice_sample.py` and the tight-count lines in `scripts/wice_pilot.py`. The decisions at each step were mine.

## Notes

- Disclosure: before pre-registering the audit, I saw 6 of the 101 test `implicit_true` spans (responses 15465, 15557, 214, 3608, 8907 and 8766).
- WiCE: [github.com/ryokamoi/wice](https://github.com/ryokamoi/wice), pinned at commit `ddeb6c1`. Built from Wikipedia (CC-BY-SA) and Common Crawl pages; the data isn't committed.

# Progress Week 4 (backfill)

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-11-20 to Thursday 2026-11-26
**Status:** BACKFILL. Written on 2026-12-07 from dated project files. It was not written during the week.
**Reviewer who merges pull requests:** Dhruv

## What I worked on

Part 3 planning and experiment S. Experiment S asks: when a checker is wrong at the same rate, does it matter whether its mistakes line up with the learner's own likelihood (a checker that is wrong where the learner is already wrong)? The work log has dated entries for 2026-11-21 and 2026-11-22.

- Pushed the Part 2 output and corrected a report sentence (2026-11-21).
- Wrote the Part 3 plan after five independent research reviews: a red team of Parts 1 and 2, feasibility, datasets, progress series, and prior work.
- Drafted a pre-registration for experiment W (weak versus strong test suites on public EvalPlus results) and audited it twice on synthetic data.
- Built the experiment S pilot: training loop, verifier arms, calibration and a judge gate. Then drafted the S pre-registration (METHOD_S.md), had it audited, and built the S runner, analysis and a pre-freeze simulation audit (2026-11-22).
- Built a self-contained demo page for the weekly meeting.

## What was completed

- One sentence in the Part 1 report stated the B3 interaction direction backwards. An independent review found it. I checked it against the analysis table and corrected it. No number or verdict changed, and the frozen method hash is unchanged.
- W audit result. Version 0.1 of the W primary test was biased negative when there was no real relation (mean correlation -0.13 to -0.35, rejecting the null 15 to 98 percent of the time), because one variable is a term of the other. Version 0.2 removed the bias: false "Supported" at most 0.5 percent. Power was low. A true association of 0.5 was called Supported in roughly 17 to 57 percent of settings, and the expected outcome on real data was "Inconclusive". Version 0.3 was written but not audited, and W was parked. No EvalPlus data had been opened.
- S pilot result. Settled domains: ADD n=2, SAT alpha 1.0, MODADD q=97. SUBSET was dropped after 18 budget cells (final accuracy 3 to 11 percent). NIM stayed dropped because 99.7 percent of its test problems overlapped training in Part 1. Seed variance was large (ADD gain 0.389, 0.080, 0.361 over three seeds).
- Judge gate: NO-GO for a learned-judge ladder. No learned judge reached 5 percent on both false-accept and false-reject rates. With about 4,200 training examples the judges were at chance. With about 42,000 examples the best were ADD FA 0.160 and FR 0.157, and MODADD FA 0.083 and FR 0.171. With ten times the data, SAT reached FA 0.072 and FR 0.077, still above the gate. A partial-checker ladder is the fallback.
- A defect was found before it affected any result. The two structured verifier arms were fitted to a 0.20 false-accept rate over all 8 samples per problem, but training stops at the first accepted sample, so the rate the learner actually saw was 0.05 to 0.10. Left alone, S would have shown "correlated mistakes hurt less" as an artifact of unmatched rates. After the fix, the round-1 stopped false-accept rate was 0.198 to 0.201 for the structured arms on all nine domain-seed cells.
- A residual left after matching: the learner-correlated arm still put a smaller wrong-answer share in the training buffer than the consistent arm (ADD seed 0: 0.359 against 0.407). That residual is what the primary contrast in S measures. It is pre-treatment evidence, not an outcome.
- Pre-freeze simulation audit on synthetic data found three bugs, all fixed before any real run: a resume would have read the wrong random stream; a zero exact-arm mean could have produced a falsely small p-value; the fits could land beside a better cutoff. The audit's check M1 (round-1 matching) failed as written (98.7 percent of synthetic sets within 0.005 of target against a 99.5 percent criterion). It needs a written loosening and a rerun, which happened the next week.
- The audit of METHOD_S v0.1 returned "pass with fixes" with three blocking findings, all addressed in v0.2. The primary contrast changed from the plan's to learner-correlated against consistent-verdict, because the plan's contrast confounded error structure with the false-accept rate. This change needed my confirmation and was confirmed the following week.

## Evidence

All items below are in the private team repository.

- Part 3 plan: `P3_PLAN.md`, commit ac9c104 (2026-11-21). (repository: Nenyax-AI/team-work, private; the project manager has access)
- W drafts and audits: commit fd60a8d (2026-11-21), files `METHOD_W.md`, `METHOD_W_v0.1_draft.md`, `METHOD_W_v0.2_draft.md`, `scripts/audit_w_sim*.py`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Part 3 domains and the disjoint train and test partition: commit 0b2935d (2026-11-21), `scripts/domains_p3.py`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- S pilot code and calibration results: commit 6337fe4 (2026-11-21), files `scripts/train_p3.py`, `scripts/verifiers_p3.py`, `scripts/pilot_p3.py`, `results/p3/`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Report correction: commit e83f9a1 (2026-11-21). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Weekly meeting demo page: commit 884f66e (2026-11-21), folder `demo/`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Matching fix for the structured verifier arms: commit d496980 (2026-11-21). (repository: Nenyax-AI/team-work, private; the project manager has access)
- S runner, analysis, simulation audit and judges: commits b4bd8af and a7d2277 (2026-11-22). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Log entries for each item: `WORK_PROGRESS.md`, entries dated 2026-11-21 and 2026-11-22. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Merged pull requests: #26 (Part 2 and Part 3 groundwork) and #28 (S pilot and audit), both merged on 2026-11-24. (repository: Nenyax-AI/team-work, private; the project manager has access)

## Hours

I have no dated hour record written down here yet. It will be added in a follow-up commit.

## Videos

Videos: the links will be added in a follow-up commit.

## Slides

Slides not recorded in the project files for this week. The commit log shows a demo page was prepared for the weekly meeting on 2026-11-21.

## What was not done

- METHOD_S.md was not frozen. Nothing in Part 3 was frozen this week.
- No S run on real data exists. No outcome contrast between verifier arms had been run or looked at. Only exact-arm calibration runs existed.
- The W v0.3 audit stayed parked.
- The learned-judge ladder was not possible (judge gate NO-GO).
- The audit criterion M1 was not yet loosened or rerun.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).

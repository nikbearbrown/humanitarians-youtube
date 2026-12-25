# Progress Week 5 (backfill)

**Project:** Verifier Frontier (vertical: Intelligence Measurement)
**Project Manager:** Shilpa V., under Dhruv and Dev supervision
**Week covered:** Friday 2026-11-27 to Thursday 2026-12-03
**Status:** BACKFILL. Written on 2026-12-07 from dated project files. It was not written during the week.
**Reviewer who merges pull requests:** Dhruv

## What I worked on

Finishing experiment S: revise the pre-registration, freeze and sign it, run all the runs, analyse once, and check the result independently. The work log has dated entries for 2026-11-27 and 2026-11-30.

- 2026-11-27: revised METHOD_S.md to version 0.3-draft, and re-ran the whole pre-freeze audit on the final text.
- 2026-11-30: built an offline progress dashboard from the project files. Froze and signed METHOD_S.md 1.0. Ran Phase A (the controls), had the controls checked by a separate agent, then ran phases B to D. Ran the primary analysis once. Ran an independent reimplementation, wrote the secondary analyses and S_REPORT.md, and updated the weekly findings page.

## What was completed

- Pre-registration 0.3-draft: the round-1 matching tolerance in audit check M1 was loosened to 0.025 times the target (reason written in the text, because the loosening came after an audit output existed). The headline templates were made exact. An independent read-only review of the analysis code found nine defects, where a missing or undefined input was handled silently. All nine were fixed, with eight new audit cases. All gating audit criteria passed on synthetic data on the final text (M1: 2000 sets, 99.8 percent within tolerance).
- Freeze and signature: METHOD_S.md 1.0, sha256 starting 37462340, frozen 2026-11-30 at 06:11:21 UTC. The freeze changed two lines (status and version). I confirmed the listed decisions (primary contrast, matching tolerance, minimum audit grid, 30 seeds and 990 runs, the 39.7 process-hour budget) and signed the hash before any verifier-arm run.
- Phase A controls (180 runs): all three domains passed. Mean gain of the exact verifier: ADD 0.2164, MODADD 0.2010, SAT 0.0922. The exact verifier beat the random verifier in 30 of 30, 29 of 30 and 28 of 30 seeds. None of the domains was near saturation. A separate agent recomputed every figure from the raw CSVs and logged the result before phases B to D started.
- All 990 runs finished (11 verifiers, 3 domains, 30 seeds). 0 integrity faults, no reruns, 18.6 process-hours (budget 39.7).
- Primary result: Refuted. There is no effect of error alignment as large as 0.20. The pooled delta is -0.040, 95 percent interval [-0.073, -0.011], sign-flip p = 0.0363, over 90 units. By domain: ADD -0.121, MODADD -0.084, SAT +0.083. A negative delta means the learner-correlated verifier did slightly better than the consistent one, the opposite of "aligned errors hurt more". It is not a directional claim.
- How solid it is: the "no effect near 0.20" part is solid. Every sensitivity check and every leave-one-unit-out and leave-one-seed-out check stays inside plus or minus 0.20. The small detected effect is fragile. It is gone under calibration-weighted pooling (delta +0.008, interval [-0.042, 0.049]), when ADD or MODADD is left out, and when 3 SAT seeds are removed. SAT has the opposite sign.
- Independent check: a reimplementation from the raw files, written without reading the analysis code, matched all 204 compared values and the headline text.
- Post-hoc secondary analyses, all labelled post-hoc: the learner-correlated arm had a slightly lower effective false-accept dose over training (0.166 against 0.176 for the consistent arm), so the small effect is at least partly a dose difference. Six real learned judges, none under the 5 percent gate, did better than an independent-error dose line predicts, but this is descriptive.

## Evidence

All items below are in the private team repository.

- Pre-registration 0.3-draft, headline code and re-audit: commit a4df58d (2026-11-27). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Offline progress dashboard: commit 3117ca9 (2026-11-30), folder `dashboard/`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Freeze and signed hash: commit 43f4810 (2026-11-30), `METHOD_S.md` and `WORK_PROGRESS.md` entry "S frozen and signed". (repository: Nenyax-AI/team-work, private; the project manager has access)
- 990 runs, controls check and primary analysis: commit ae70d65 (2026-11-30), `results/tables/s_headline.md`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Independent check, secondary analyses and report: commit 697cb45 (2026-11-30), files `S_REPORT.md`, `results/signoff_megatron_s.md`, `results/tables/s7_secondary.md`. (repository: Nenyax-AI/team-work, private; the project manager has access)
- Findings page and dashboard updates: commits a2c92bd and 1c1b84f (2026-11-30). (repository: Nenyax-AI/team-work, private; the project manager has access)
- Merged pull request #36 (experiment S method, runs and report), merged 2026-12-03. (repository: Nenyax-AI/team-work, private; the project manager has access)

## Hours

I have no dated hour record written down here yet. It will be added in a follow-up commit.

## Videos

Videos: the links will be added in a follow-up commit.

## Slides

Slides not recorded in the project files for this week. The program requires the weekly deck as `slides.html` from 2026-12-01. The commit log shows the findings page was updated with the S result on 2026-11-30.

## What was not done

- The S results were pushed and merged only after the week's main work (PR #36 on 2026-12-03). The log of 2026-11-30 lists the push as a pending decision.
- The code for most secondary tables was written after the primary result was seen. METHOD_S.md says it should be hashed first. So these tables are labelled post-hoc and cannot change the verdict. This is a disclosed deviation.
- S says nothing about same-model judges, cost, or large models. The learner-correlated verifier is the frozen warm-start learner's likelihood. It does not change as the learner trains.
- The choice of the next experiment was open at the end of 2026-11-30. W stayed parked.

## Frictional log

See [FRICTIONAL.md](FRICTIONAL.md).

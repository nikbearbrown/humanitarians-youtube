# Checking that the results hold up

2026-12-01 to 2026-12-07

## Summary

Checked how well the results hold up: error bars, reinstated papers, index-time against query-time filtering, and a topic-matched baseline.

## What was done

- Added 95% bootstrap intervals. At the top 32, 3.42% of questions (3.03% to 3.81%) get a retracted paper and 31.37% (30.34% to 32.40%) get a paper that cites one.
- Checked the 21 papers that were later reinstated. One is in the sample and none were retrieved. Treating them as ordinary papers moves the citing-paper figure at the top 32 from 31.37% to 31.28%.
- Compared an index-time retraction filter with a query-time check, assuming the index was built on 2024-02-29. Of the 189 retracted papers the search returned, 151 were retracted on or before that date, 11 after it and 27 have no date. At the top 32, an index-time filter leaves 15 to 48 questions with a retracted paper, down from 262. A query-time check leaves none and removes at most 2 results per question.
- Built a topic-matched baseline: the top 32 against ranks 33 to 1,000 for the same question. Retracted papers appear at 0.97 times the rate (95% interval 0.86 to 1.09). Papers citing them are at 1.04 (1.00 to 1.08), and that small extra goes away once the 23 most repeated papers are set aside.

## Evidence

- [Intervals and topic-matched baseline](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/baselines_ci.txt)
- [Baseline without the repeated papers](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/baselines_ci_norepeat.txt)
- [Reinstated-paper check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/reinstated_check.txt)
- [Index-time against query-time filter](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/filter_timing.txt)
- [Scripts: intervals and baseline](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/baselines_ci.py)
- [Scripts: reinstated check](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/reinstated_check.py)
- [Scripts: filter comparison](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/filter_timing.py)

## Not done, and limits

The index date (2024-02-29) is my assumption for when the search corpus was built, and 27 retracted papers have no date, so the index-time result is a range. The intervals treat questions as independent, although the same papers recur. The answer-change test is designed but has not been run.

## Records

- [Frictional log](FRICTIONAL.md)
- [Hours](../weekly-hours/2026-12-01-weekly-hours.md)

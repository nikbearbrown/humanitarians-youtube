# Frictional Log — 2026-12-07-direction-and-wice-pilot

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-12

Covers 2026-12-07 to 2026-12-12. "Work and expectation", "What I try", "What I do next", "AI and other contributions" and "Evidence" were drafted by Claude from my work log and commits, then reviewed by me. I chose "Where it resists", "What I understand" and "Still unresolved" from options Claude drafted from my notes.

- **Work and expectation:** Decide whether my `implicit_true` direction is worth the remaining fellowship time, and pilot the shortlisted alternative (E′) to see whether WiCE gives enough clean claim pairs (the bar is 200).
- **What I try:**
  - 12-07: decided the strict label mapping and the audit scope, and recorded them in the decisions log.
  - 12-10 to 12-11: ran a review of the current direction and eight alternatives against a written rubric, then revised the rubric (7 criteria, a pre-registration gate).
  - 12-12: built the WiCE pipeline step by step (load the supported claims, pronoun filter, delete the support, find missing facts), and cross-checked the counts.
  - 12-12: committed the sample and the rules before judging, and fixed the tight rule as the primary count before judging.
  - 12-12: started the hand check (16 of 25 items reviewed).
- **Where it resists:**
  - My preferred plan turned out to be circular. Detectors trained on RAGTruth learned these spans as hallucinations, so testing those detectors on the same spans tells me nothing.
  - A 2026 preprint (Gómez García) had already run half of my plan.
  - The WiCE filter works word by word, but facts are entities. "San Diego Zoo" showed up as three separate words.
  - 51 of the 284 "missing" facts were never in the article to begin with.
  - The estimate landed exactly on the bar: a clean rate of 0.857 against the 0.858 needed for 200 pairs.
- **What I do next:** Review the remaining 9 hand-check items, run the timed 10-span audit pilot, read Gómez García 2026 myself, and decide the direction from both pilots before the 12-16 report.
- **AI and other contributions:** Claude Code assisted with the literature search, the critique of candidate directions (AI reviewers in three roles), citation checks, code review, verification runs, and draft hand-check judgements for all 25 items. It wrote `scripts/wice_sample.py` and the tight-count lines in `scripts/wice_pilot.py`. I wrote the rest of `wice_pilot.py`, reviewed the missing-facts logic with Claude's help, and made each decision.
- **What I understand:**
  - Why a model trained on a set of labels can't be used to test those labels.
  - Why a random sample of 284, cut down to the tight items, is still a random sample of the 233.
  - What the 95% interval of 152–221 means: this sample can't tell whether the tight pool clears 200.
- **Still unresolved:**
  - Is about 200 pairs enough? It only detects gaps of about 8 points or more.
  - Leftover support that's paraphrased can't be caught by string matching.
- **Evidence:** [README](README.md), [decisions log](https://github.com/NilayRaut/humanitarians-fellowship/blob/10191bac8a12c3c8e7da7a2363c271d43766525b/research/decisions.md), [direction review](https://github.com/NilayRaut/humanitarians-fellowship/blob/3be7e0611ea393f63374d8a6406fc702068397c1/research/direction-review-2026-12-11.md), [WiCE pilot notes](https://github.com/NilayRaut/humanitarians-fellowship/blob/9877476dbff4b313fd07c6e8327239f56068188a/research/wice-pilot-notes.md), [research PR #2](https://github.com/NilayRaut/humanitarians-fellowship/pull/2).

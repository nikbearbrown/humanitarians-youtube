# Weekly presentation — 2026-12-30

**Project:** Mycroft  
**Project Manager:** Durga Sai Tanmay Sangam  
**Fellow:** Uday S. ([@Udaydsmls](https://github.com/Udaydsmls))  
**Reporting period:** 24 – 30 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Week of 24 – 30 Dec

- **Mycroft: built step 4 (transform and quality check) of the Retail Investor Anxiety Index.**
  Commit [`faa9a33`](https://github.com/Udaydsmls/mycroft/commit/faa9a33645b502b3051328164cd0b7f23129bdb5)
  on branch `feat/retail-anxiety-index-step4`, started from `main` after step 3 was merged. 4 of the
  recipe's 6 steps are now built.
  - **What it does.** It is a Python port of the original workflow's two cleaning nodes: 1A (merge the
    three subreddits, simplify the structure, remove duplicates) and 1B (drop very short titles,
    extract tickers, count words, detect questions).
  - **The port matches the original post for post.** I compared all nine of the original's output
    fields, in order: 24 of 24 posts match on the clean set and 10 of 10 on the defective set.
  - **The match can be proved again on demand.** A reference harness runs the original's code nodes
    unchanged over the fixtures and records the output, with the SHA-256 of the workflow and all six
    fixtures. I recomputed the seven hashes and they match. If the original is edited, the self-test
    fails.
  - **It reproduces the original's mistakes and reports them.** The original silently turns the score
    `1.2k` into null. The port does the same, then flags it. It reports eight issues, exactly the
    eight planted defects assigned to step 4: D05–D11 and D14.
  - **Testing.** The self-test runs 114 checks (34 new) and passes 114/114, and the repository is
    unchanged afterwards.
  - **Not reproduced by me in the recount.** The mutation run (8 of 8 planted bugs caught by a named
    check) and `npm run verify` passing are recorded in the commit.
  - Frictional log: [`../frictional-logs/2026-12-30-retail-anxiety-step4.md`](../frictional-logs/2026-12-30-retail-anxiety-step4.md)
- **Progress video, Mycroft episode 19: *Post For Post*.**
  [2026-12-30-mycroft-weekly-post-for-post/](../2026-12-30-mycroft-weekly-post-for-post/).
  12 beats, ~4:06 (246.09 s measured), voiced by Onyx. It is the fourth episode of the recipe arc.
- **STEM/AI video: *Two Baselines*** (AI and video encoding).
  [2026-12-30-two-baselines/](../2026-12-30-two-baselines/).
  12 beats, ~4:54 (294.13 s measured). All figures come from one benchmark paper,
  [arXiv:2310.15163](https://arxiv.org/abs/2310.15163).
  - **The same model is a gain or a loss, depending on the baseline.** Against a fixed bitrate ladder it
    gains 5.99% (YPSNR) and 5.58% (VMAF). Against exhaustive encoding it loses 1.77% and 2.54%.
  - **The machine learning optimises the search, not the compression.** It predicts the result of an
    exhaustive search that took 169,200 encoded shots to run for the benchmark.
- **Pull request for this work:** [nikbearbrown/humanitarians-youtube#712](https://github.com/nikbearbrown/humanitarians-youtube/pull/712)

## Open items

- Steps 5 and 6 are not built. Step 5 has to catch the last two planted defects: D12 (`YOLO` and `WSB`
  read as tickers) and D13 (an empty subreddit scored as 50).
- Step 5 also has to decide what to do with flagged posts, such as the duplicate pair with no id that
  the original scores twice.
- One known difference between JavaScript and Python is documented but not handled: `trim` also strips
  the U+FEFF character. No fixture exercises it.

## Video masters

- [Google Drive: this week's rendered videos](https://drive.google.com/drive/folders/124fZ2oF4P3vw2JGIpig-Q1K1TcBCZX6G)

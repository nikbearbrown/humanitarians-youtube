# Research evidence and limitations

Checked December 28, 2026. Reporting weeks remain December 14–20 and December 21–27. Production is not backdated. Public PR metadata and submitted result files were inspected; complete upstream research pipelines were not rerun for this video task.

| Claim | Evidence | Verification boundary |
|---|---|---|
| Earlier New Shape notes and clearance fix merged | [PR #4](https://github.com/nikbearbrown/a-new-shape-for-work/pull/4), [PR #7](https://github.com/nikbearbrown/a-new-shape-for-work/pull/7) | GitHub merge timestamps December 16 UTC correspond to December 15 Eastern time |
| Missing-score work integrated | [PR #10](https://github.com/nikbearbrown/a-new-shape-for-work/pull/10) | Merged; preserves Deepa’s #9 commits. Does not by itself rebuild generated dashboard data |
| Three Lexicon contributions merged | [#5](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/pull/5), [#7](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/pull/7), [#9](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/pull/9) | Verified merge state; December 15 Eastern time |
| 85 of 429 occupations affected; Interpreters 18.5%→0% | [New Shape PR #12](https://github.com/nikbearbrown/a-new-shape-for-work/pull/12), [pinned comparison CSV](https://github.com/nikbearbrown/a-new-shape-for-work/blob/ec6b1eef40227778f73df093851b783913dd213f/research-data/2026-12-27/clearance-before-after.csv) | CSV independently counted: 85 unique changed occupations. 429 is PR-reported chart denominator. Interpreter stored share 0.1845→0; 18.5% is the PR’s displayed figure, not a new rounding claim. Shares concern retained diagnostic mentions, not the fraction of all ads or real-world work time |
| Versioned dashboard, flagged ratings and education comparison | [New Shape PR #12](https://github.com/nikbearbrown/a-new-shape-for-work/pull/12) | OPEN. December 27 deposit preserves November 21. Per-posting file unchanged; O*NET required education and BLS attainment remain distinct |
| All 129 unknown tasks joined; unknown remains unknown | [New Shape PR #14](https://github.com/nikbearbrown/a-new-shape-for-work/pull/14) | OPEN. Result reported against Jobs MCP pin 4412bfb; full cross-project script not rerun here |
| 1,455→1,535 backed claims, 80 checks, 149 links | [Lexicon PR #11](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/pull/11) | OPEN. PR-reported recount and identifier continuity; not a matching-accuracy measurement or independently reviewed entries |
| 2,085 activities; pilot of 100; 85 agreements, κ≈0.80; 15 adjudications; 75 existing-label matches | Deepa’s supplied progress narrative | Aggregate user-reported pilot, credited to Deepa and Srijitha. Private reviewer sheets not accessed or reproduced. Real kappa cannot be independently recalculated without reviewer marginals |
| December 15 meeting, Explorer activation Dec 16, Dec 18/19 planning, Dec 24 research direction | Deepa’s supplied work account | User-reported events, not independent authentication/access evidence. No credentials shown |
| Rubric v2, 400-item audits, January 15 draft | Deepa’s next-step account | Planned, not completed |

## Method sources and synthetic examples

Jacob Cohen (1960), [A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104), Educational and Psychological Measurement 20:37–46. Supports the nominal-scale chance-adjusted agreement formulation. Expected agreement uses reviewer marginal category proportions; kappa is reliability evidence, not correctness or validity proof.

The Python demonstration uses six explicitly synthetic sentences with fixture reference labels. A narrow clearance-phrase exclusion is not a general semantic classifier. Its perfect fixture precision is not real-world accuracy. The kappa demonstration uses a separate four-category balanced synthetic matrix, not the six-phase pilot’s unavailable confusion matrix. Its Po=0.85, Pe=0.25, κ=0.80 are exactly verified using rational arithmetic. User-reported real pilot aggregates are stored separately.

No private reviewer material, passwords or cluster access details are displayed. Public screenshot captures are genuine GitHub pages from December 28; all other diagrams are authored explanatory illustrations, not authentic UI screenshots. No music was added; narration-only audio follows the established series.

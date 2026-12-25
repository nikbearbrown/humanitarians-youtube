# Week 12 — Nov 10, 2026 to Nov 14, 2026

**Reporting period:** Nov 10, 2026 – Nov 14, 2026  
**Entry status:** Backfilled — written Dec 17, 2026

## Previous week

Completed a ten-platform competitive review that confirmed the gap (all rule-based, account-level only), set up the repo, and integrated the Instagram scraper.

## Work that was done this week

Selected TwiBot-20 as the ground-truth benchmark. It contains 229,573 users, of which 11,826 are labeled: 5,273 bots and 6,589 humans. It comes with a standard 7:2:1 train/validation/test split, which means results can be compared against other published work.

Using an externally labeled benchmark instead of labeling accounts in-house was a deliberate choice. Self-labeled data would build the labeler's own assumptions into the training set, and the model would partly be learning to agree with those assumptions.

Started the Instagram/Madison video series this week, beginning with an episode on why this tool is worth building.

## Next steps

- Train and evaluate a first baseline classifier on TwiBot-20.
- Start designing the explainable results view.

## Placeholder for evidence

- TwiBot-20 data preparation notebook: [ADD LINK]
- Instagram series video (v1): [ADD LINK]

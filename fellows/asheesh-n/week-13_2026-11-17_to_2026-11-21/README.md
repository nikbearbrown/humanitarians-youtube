# Week 13 — Nov 17, 2026 to Nov 21, 2026

**Reporting period:** Nov 17, 2026 – Nov 21, 2026  
**Entry status:** Backfilled — written Dec 17, 2026

## Previous week

Selected TwiBot-20 (11,826 labeled accounts, 7:2:1 split) as the ground-truth benchmark and started the Instagram video series.

## Work that was done this week

Trained and evaluated a baseline classifier on TwiBot-20 using its train/validation/test split. This gave the project its first working model and a reference point to measure later versions against.

Working with the baseline made one limitation clear: TwiBot-20 is a Twitter dataset, and the features that will actually be available for Instagram accounts are profile-level ones (followers, following, posts, bio, profile picture, privacy). To make the model match the target platform, work began on training data from public Instagram fake/genuine account benchmarks built around those profile-level signals.

Continued the Instagram video series with an episode on the data and ground-truth choices.

## Next steps

- Finish the Instagram-focused training set and engineer the profile-level features.
- Train an explainable baseline and a stronger model and compare them with cross-validation.

## Placeholder for evidence

- Baseline model notebook (TwiBot-20): [ADD LINK]
- Instagram series video: [ADD LINK]

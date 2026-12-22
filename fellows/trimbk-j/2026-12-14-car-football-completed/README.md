# Week: Dec 14–20, 2026

**Project:** RL Environment
**Project Manager:** Shilpa Valmiki Govinda Rajulu
**Hours:** Not recorded yet.

## What I worked on

- Dec 17–18, 2026: Completed the remaining car football game changes before starting the new problem statement, in `projects/learning-environments/car-football/` only:
  - Coach learns only on Medium: Easy and Hard goals still show the replay and coach's note, ending with "Lesson shown, not learned — learning is Medium-only," but do not update the shared brain weights. Only Medium goals update the weights.
  - Easy / Medium / Hard evaluation table: ran all three difficulties on the same 100 seeds (9000–9099, never used for tuning), Blue playing Medium, and saved the results to `results/difficulty.json` and the README.
- Dec 18, 2026: Committed and pushed the changes to GitHub (see Evidence links). The first push was rejected because the remote had moved ahead; after `git pull --rebase`, the push succeeded.

## What I completed

- Car football game changes completed and pushed Dec 18, 2026.
- Verification: 26/26 tests pass; browser check 12/12 pass with 0 console errors; Medium plays bit-identical to before.
- Medium-only learning verified: one Easy goal and a full Easy match (Blue won 8–4) left the brain identical to the shipped brain; a full Medium game (Red won 8–5) updated the brain on all 13 goals.
- Evaluation table, same 100 seeds (9000–9099), Blue on Medium:
  - Easy: Blue wins 95%, goals 7.85–3.47, knockouts 29.0, rams that land 88% (Blue) / 84% (Red).
  - Medium: Blue wins 45%, goals 6.48–6.50, knockouts 24.7, rams that land 88% / 88%.
  - Hard: Blue wins 26%, goals 5.14–7.41, knockouts 25.1, rams that land 85% / 89%.

## Evidence links

- Car football folder: https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/car-football
- Dec 18 commit, pushed Dec 18, 2026: https://github.com/Nenyax-AI/team-work/commit/ab1c8da — "Coach learns only on Medium, add Easy/Medium/Hard evaluation table" (12 files; local commit 772b841, rebased onto 111b2e4)
- Previous add-on commit, Dec 11, 2026: https://github.com/Nenyax-AI/team-work/commit/842f1a2
- Weekly reports PR #593 (Dec 7–13 report, open — maintainers merge): https://github.com/nikbearbrown/humanitarians-youtube/pull/593

## Weekly meeting / presentation

- Slides: `slides.html` — not yet made for this week.
- Demo: not yet recorded for this week.

## Brutalist videos

- STEM/AI topic video: not yet made — link missing.
- Weekly progress video: not yet uploaded — link missing.

## Missing / to fill in only with actual records

- Hours worked this week.
- Weekly meeting date, slides, and demo.
- Brutalist video links.
- Next step: start the new problem statement once Dhruv approves it.

# Weekly report: November 27 to December 3, 2026

**Fellow:** Sai Varun Garimella Narasimha
**Project:** Ophthalmology AI
**Project manager:** Srinivas Sridhar

## Summary

This week covered two experiments testing whether Claude Opus 5.5 can screen for glaucoma from OCT scans of the retinal nerve fiber layer, on 300 held-out patients from the Harvard-GDP dataset. Both experiments ran through Claude Code on the Explorer cluster, with no API credits. Both landed at the same ceiling, about 0.82 AUROC and 76% to 77% accuracy, against 0.864 AUROC and 81.0% accuracy for our supervised CNN. That ceiling, reached by very different designs, is itself the main finding.

## Experiment 1: Claude reading cases in the desktop app

**What changed from the earlier API runs.** The work moved off API credits: Claude runs inside Claude Code, connected to the cluster. The test patients were exported as 300 anonymous case folders (thickness map, deviation map, profile chart and measurement table). A separate reader agent with read and write access only judged each case in a fresh context, so no case could influence another. The prompt asked Claude for its own structural estimate first, then showed it outcome rates measured on the 700 training patients and a vote from the 15 most similar training patients.

**Setup work.** Explorer switched to Research Computing SSH keys on November 6. I set up the key and an SSH configuration pinned to one login node, because the shared address alternates between two nodes and every switch killed the session. Claude Code also kept getting restarted on the login node, where each account gets 0.4 of a CPU. Running it inside tmux on a reserved compute node fixed this for all later runs.

**Results (300 test patients).**

| Measure | Claude, app run | Our CNN |
| --- | --- | --- |
| Accuracy | 76.7% | 81.0% |
| Glaucoma caught (sensitivity) | 66.2% | 66.9% |
| Healthy cleared (specificity) | 85.4% | 92.7% |
| False alarms | 24 | 12 |
| AUROC | 0.822 | 0.864 |

- Claude's structural estimate alone, before it saw the similar-patient vote, scored AUROC 0.828, essentially equal to the vote on its own (0.831).
- Combining the two did not help: the final answer (0.822) came out slightly below the structural estimate.
- The gap to our CNN was not statistically significant (AUROC difference -0.042, 95% CI -0.084 to +0.003).

## Experiment 2: Claude Trained V1, a helper model and example patients

**What changed.** Instead of only a vote, Claude got three kinds of help, all built from the 700 training patients:

- A helper model: logistic regression plus gradient boosting on 63 measurements per scan (ring thickness at 36 points, deviation-map colour in 12 clock sectors, and summary values), mirror-aware because left and right eyes are not labelled. In 5-fold cross-validation on the training patients it scored AUROC 0.804.
- Pictures of the 4 most similar training patients, each with its real diagnosis, visual-field severity and the helper's score.
- Lessons measured on the training patients, such as how the helper's probabilities turned out in practice and how often a normal-looking scan still had field loss.

Each patient was to be read 4 times by fresh agents and the answers averaged.

**Results (300 test patients, 2 reads averaged).**

| Measure | Claude Trained V1 | Helper model alone | Our CNN |
| --- | --- | --- | --- |
| Accuracy | 76.3% | 75.0% | 81.0% |
| Glaucoma caught (sensitivity) | 62.5% | not measured | 66.9% |
| Healthy cleared (specificity) | 87.8% | not measured | 92.7% |
| False alarms | 20 | not measured | 12 |
| AUROC | 0.825 | 0.820 | 0.864 |

- Claude's two reads gave nearly identical answers (AUROC 0.825 and 0.823), so I stopped at 2 of the planned 4 reads and report that change here.
- Claude improved on its helper model by only 0.004 AUROC, which is not significant.
- Against our CNN, the AUROC gap was just short of significant (-0.040, 95% CI -0.081 to +0.001), but our CNN's accuracy advantage was significant (McNemar p = 0.049).

## What this week showed

- Claude stays at about 0.82 AUROC whatever context it is given: a vote, outcome rates, a helper model or example patients.
- Claude reasons carefully and very consistently. Reading a case twice gives almost the same answer, so averaging more reads does not help.
- The helper model was the bottleneck. Built from a few measurements, it scored only 0.82, and Claude could not lift it much.
- I rejected an idea to feed hints derived from the test patients' visual fields into the prompt. The label is defined by the visual field, so that would have leaked the answer.

## Files in this folder

- [slides.html](slides.html): the slides for these two experiments
- [FRICTIONAL.md](FRICTIONAL.md): this week's log

## Next

Give Claude a much stronger helper model, built from the whole scan image rather than a few measurements.

# Frictional log

## 2026-12-03: Claude in the desktop app, and Claude Trained V1

**What I worked on.** Moving the Claude experiments from API credits to Claude Code on the cluster, then two experiments: Claude reading each case with outcome rates and a similar-patient vote, and Claude with a helper model and pictures of similar training patients.

**What I tried, and what I expected.**
- Expected that asking Claude for its own estimate first would stop it copying the similar-patient vote, which is what happened in the earlier API run.
- Expected the helper model and example patients to push Claude past 0.83 AUROC.
- Expected averaging 4 reads per patient to add about 0.01 AUROC.

**Where it resisted, and what I did next.**
- My own SSH keys were refused after November 6. Explorer now accepts only the key Research Computing generates, so I downloaded that key and set up an SSH configuration.
- The desktop app's SSH sessions kept dropping. The login address alternates between two nodes, so I pinned the configuration to one node's address.
- Claude Code was still being restarted. Claude found that my account gets 0.4 of a CPU on the login node. Running Claude Code inside tmux on a reserved compute node fixed it. Remote Control in the app is disabled by the organisation, so I worked in the terminal.
- The shared account hit its 5-hour usage limit several times. I learned not to cancel the automatic continue, and to check that the run actually resumed.
- A 24-hour node reservation expired mid-run. The short partition allows 2 days, so I now reserve 2 days.
- The second read gave almost the same answers as the first, so I stopped at 2 reads instead of 4.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- Claude wrote the export, reading and scoring scripts and the cluster commands, and did all the case reading through separate agents.
- Nik suggested running Claude Code against the cluster instead of using API credits.
- I rejected an idea of embedding hints derived from the test patients' visual fields in the prompt, because that would leak the label.
- I accepted stopping at 2 reads once the results showed averaging made no difference.

**What I understand now, and what I still do not.**
- Very different designs all land at about 0.82 AUROC, so the limit comes from what Claude is given, not from the wording of the prompt.
- Claude matched a conventional machine-learning model trained on the same patients, but did not clearly beat it.
- I do not yet know whether a stronger helper model, built from the whole image, would let Claude reach our CNN.

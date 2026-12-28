# Progress update, week of 2026-12-21 — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** project update (the week's second video is [2026-12-27-predictions-first/](../2026-12-27-predictions-first/README.md))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Question:** does it matter whether a benchmark counts "true but not in the source" sentences as hallucinations, and are those labels right?
- **Observed result (train):** changing the rule moves each checker's AUROC by at most 0.036, and none of the four checkers clearly separates these sentences from other unsupported ones (0.56–0.66).
- **Next experiment:** the 10-span timed pilot, then the rest of the 101-span hand audit.

## Human and AI work

- **My decisions:** the project direction, and approval of the script for recording, subject to a fact review.
- **AI tools/voices used and what they generated:** Claude Code drafted and fact-checked the script ([SCRIPT-DRAFT.md](SCRIPT-DRAFT.md)), wrote the card, sheet and caption scripts, and ran the renders and checks. It also ran the analysis shown. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What remains unverified:** the analysis results are marked on screen as not yet verified by me. Every number is sourced in [FACTCHECK.md](FACTCHECK.md).

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04).
- **Source used for this export:** [research repo, `videos/08-progress-2026-12-21/`](https://github.com/NilayRaut/humanitarians-fellowship/tree/chore/weekly-videos-2026-12-21/videos/08-progress-2026-12-21) (branch `chore/weekly-videos-2026-12-21`).
- **Commands:** as in [last week's progress update](../2026-12-20-progress-week-of-12-14/README.md#reproduce), run on this folder's files.
- **Checks:** GATE T pass and Gate V clean on both masters; GATE SRT pass, 17 cues ([hai-progress-2026-12-21.srt](hai-progress-2026-12-21.srt)). A speech-to-text transcript of the finished video matched the script. No PM or professor sign-off yet.

## Watch and review

- **Drive folder:** [week of 2026-12-21](https://drive.google.com/drive/folders/1PI3kt5d-WGOL5S8uiHjM-RvK0oyOubZc?usp=sharing) (landscape/ and vertical/), in my own Drive with "Anyone with the link: Viewer".
- **Landscape:** `ProjectUpdate_NilayR.mp4` — 3840×2160 — 61.2 s — SHA-256 `63f772462a7895aa17f6132b9415e2e1d932c4ed416431417001e45b9995c3da`
- **Vertical:** `ProjectUpdate_NilayR.mp4` — 2160×3840 — 61.2 s — SHA-256 `610c5cbd57c59f6c67732a5db2ef9cea96dd20f802b554627aef12cc19383328`
- **PM review status:** pending
- **Professors' publication decision:** pending

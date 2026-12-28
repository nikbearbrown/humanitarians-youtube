# How do you check a fact-checker? — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** STEM explainer (the week's second video is [2026-12-20-progress-week-of-12-14/](../2026-12-20-progress-week-of-12-14/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## What it explains

Misses and false alarms, the threshold on a support score, why false alarms depend on the data (MiniCheck flags 10.7% to 60.0% of clean sentences depending on the task), and AUROC as one number across every threshold, using this project's MiniCheck results (AUROC about 0.6).

## Human and AI work

- **My decisions:** the topic, chosen because this week's results needed it explained; reviewed the script and approved it for recording.
- **AI tools/voices used and what they generated:** Claude Code drafted the narration from the project's results ([SCRIPT-DRAFT.md](SCRIPT-DRAFT.md)), wrote the card, sheet and caption scripts, and ran the toolkit renders and checks; the analysis shown was run by Claude Code. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What remains unverified:** the AUROC values weren't part of my number re-check and are marked on screen as not yet verified by me. Every number is sourced in [FACTCHECK.md](FACTCHECK.md).

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04).
- **Source used for this export:** [research repo, `videos/07-checking-a-fact-checker/`](https://github.com/NilayRaut/humanitarians-fellowship/tree/chore/weekly-videos-2026-12-14/videos/07-checking-a-fact-checker) (branch `chore/weekly-videos-2026-12-14`, commit [ce84f60](https://github.com/NilayRaut/humanitarians-fellowship/commit/ce84f60ffa3e43a23ea26132bde58a32fc5664c1)).
- **Files and commands:** as in [the progress update](../2026-12-20-progress-week-of-12-14/README.md#reproduce), with [SCRIPT-DRAFT.md](SCRIPT-DRAFT.md), [build_sheet.py](build_sheet.py), [make_cards.py](make_cards.py), [make_captions.py](make_captions.py).
- **Checks:** GATE T pass and Gate V clean (0 blockers, 0 majors) on both masters; GATE SRT pass, 26 cues ([hai-checking-a-fact-checker.srt](hai-checking-a-fact-checker.srt)). No PM or professor sign-off yet.

## Watch and review

- **Drive folder:** [week of 2026-12-14](https://drive.google.com/drive/folders/1LhU2F3A0_9tCAUDVJkoBG585q1iudehB?usp=sharing) (landscape/ and vertical/), in my own Drive with "Anyone with the link: Viewer".
- **Landscape:** `CheckingAFactChecker_NilayR.mp4` — 3840×2160 — 83.9 s — SHA-256 `ca6863b65db190d1435fb7b7be885b321c043a3198bff885e017f308d7c672c2`
- **Vertical:** `CheckingAFactChecker_NilayR.mp4` — 2160×3840 — 83.9 s — SHA-256 `42177706941d583c749c985fd6b075710a67453543f037369f3731871afc95f6`
- **PM review status:** pending
- **Professors' publication decision:** pending

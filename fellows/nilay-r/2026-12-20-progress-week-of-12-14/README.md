# Progress update, week of 2026-12-14 — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** project update (the week's second video is [2026-12-20-checking-a-fact-checker/](../2026-12-20-checking-a-fact-checker/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Question:** do hallucination checkers let RAGTruth's "true but not in the source" sentences through, and are those labels right?
- **What was done:** a claim-check exploration on RAGTruth train only, with predictions committed before results, then verified by me ([2026-12-18-claimcheck-exploration/](../2026-12-18-claimcheck-exploration/README.md)).
- **Observed result:** two checkers not trained on RAGTruth flag these sentences 10–19 points less often in QA and summaries; RAGTruth can't tell "true" from "subtle"; an AI-judged check of 60 labels confirmed "true and not in the source" for 40%.
- **Next experiment:** a controlled true-vs-false swap on a dataset built for it, and the blind test audit.

## Human and AI work

- **My decisions and verification:** set the question, scope and train-only rule; ran verification steps 1–4 and 7 (tests, test-leak check, prediction timing, number re-check, demo); reviewed the script and approved it for recording.
- **AI tools/voices used and what they generated:** Claude Code built and ran the experiment, drafted the narration from the project's results ([SCRIPT-DRAFT.md](SCRIPT-DRAFT.md)), wrote the card, sheet and caption scripts, and ran the toolkit renders and checks; Claude agents did the label check. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What I rejected or corrected:** the first draft made AI-run work read as mine; the narration was rewritten to say an AI agent built and ran the experiment and which parts I verified.
- **What remains unverified:** the label-check verdicts (6 of 60 re-checked) and the swap-control pairs are marked on screen as not yet verified by me. Every number is sourced in [FACTCHECK.md](FACTCHECK.md).

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04).
- **Source used for this export:** [research repo, `videos/06-progress-2026-12-14/`](https://github.com/NilayRaut/humanitarians-fellowship/tree/chore/weekly-videos-2026-12-14/videos/06-progress-2026-12-14) (branch `chore/weekly-videos-2026-12-14`, commit [ce84f60](https://github.com/NilayRaut/humanitarians-fellowship/commit/ce84f60ffa3e43a23ea26132bde58a32fc5664c1)).
- **Files:** [SCRIPT-DRAFT.md](SCRIPT-DRAFT.md) (narration and card headlines), [build_sheet.py](build_sheet.py) (script → [beat_sheet.json](beat_sheet.json)), [make_cards.py](make_cards.py) (every card, natively at 3840×2160 and 2160×3840), [make_captions.py](make_captions.py).
- **Commands** (in the `brutalist` conda env):
  ```bash
  python3 build_sheet.py                                        # SCRIPT-DRAFT.md -> beat_sheet.json
  python3 make_cards.py && python3 make_cards.py --portrait     # media/<BID>.png, pantry/<BID>-916.png
  cd ~/Projects/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>      # narration (Kokoro am_onyx)
  ./art final <reel> --height 2160 --out <reel>                 # landscape master
  python3 <reel>/make_captions.py <reel>/hai-progress-2026-12-14.mp4
  ./art vertical <reel>                                         # 9:16 companion from pantry/ cards
  ./art final <reel>/vertical --height 3840 --out <reel>/vertical
  ```
- **Checks:** GATE T pass and Gate V clean (0 blockers, 0 majors) on both masters; GATE SRT pass, 25 cues ([hai-progress-2026-12-14.srt](hai-progress-2026-12-14.srt)). No PM or professor sign-off yet.

## Watch and review

- **Drive folder:** [week of 2026-12-14](https://drive.google.com/drive/folders/1LhU2F3A0_9tCAUDVJkoBG585q1iudehB?usp=sharing) (landscape/ and vertical/), in my own Drive with "Anyone with the link: Viewer".
- **Landscape:** `ProjectUpdate_NilayR.mp4` — 3840×2160 — 82.3 s — SHA-256 `6f4c4f91a428cb928d5f8c5e06de6e06fb95ed31c936d3ef0e6e6ed2b4e76fe8`
- **Vertical:** `ProjectUpdate_NilayR.mp4` — 2160×3840 — 82.3 s — SHA-256 `40e55d1b7b271c36c16eaaf8b06d66d1104f97c35ddadd07e74e5854dc002e91`
- **PM review status:** pending
- **Professors' publication decision:** pending

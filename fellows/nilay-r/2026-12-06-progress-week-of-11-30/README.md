# Progress update, week of 2026-11-30 — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** project update (the week's second video is [2026-12-06-what-is-rag/](../2026-12-06-what-is-rag/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Question:** are RAGTruth's "true but not in the source" spans really correct, and do detectors punish them anyway?
- **What I did:** inspected RAGTruth and checked that every labeled span lines up with its text ([2026-12-02-ragtruth-inspection/](../2026-12-02-ragtruth-inspection/)). Read two closely related papers and dropped the paraphrase plan ([2026-12-05-prior-work-reading/](../2026-12-05-prior-work-reading/)).
- **Observed result:** 74% of subtle unsupported labels (1,861 of 2,527) are marked true but not in the source ([notes](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md)).
- **Next experiment:** write the strict and lenient scoring rules, then hand-check about 100 of those spans.

## Human and AI work

- **My decisions, implementation and verification:** the three-part outline and every claim; reviewed the narration and cards and approved each fix; watched both renders before submitting.
- **AI tools/voices used and what they generated:** Claude Code drafted the narration from my outline and notes, wrote the card and caption scripts, and ran the toolkit renders and checks. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What I rejected or corrected:** "so the labels can be used as they are" (claimed more than I checked) became "so I know exactly what each label points to"; "the two closest papers" became "two closely related papers"; added "or the rule they follow" to the question; "before I look at any results" became "before I start the audit", since I have already seen 6 spans.
- **What remains unverified or failed:** the VeriGray line is my reading, not yet checked against the paper ([FACTCHECK.md](FACTCHECK.md)). The test-split span counts are left out until their script is committed. **The 9:16 vertical version is missing this week**; it follows next week.

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04), checked 2026-12-06.
- **Source commit used for this export:** [NilayRaut/humanitarians-fellowship@56630c8](https://github.com/NilayRaut/humanitarians-fellowship/commit/56630c8e5177d944fe237f97bddad24202527161) (research repo, `videos/02-progress-2026-11-30/`).
- **Beat sheet and custom scene files:** [beat_sheet.json](beat_sheet.json), [make_cards.py](make_cards.py) (draws every card natively at 3840×2160 with Pillow), [make_captions.py](make_captions.py).
- **Commands** (in the `brutalist` conda env):
  ```bash
  python3 make_cards.py                                         # cards -> media/<BID>.png
  cd ~/Projects/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>      # narration (Kokoro am_onyx)
  ./art run   <reel> --height 2160                              # draft
  ./art final <reel> --height 2160 --out <reel>                 # master
  python3 make_captions.py hai-progress-2026-11-30.mp4                               # sidecar captions
  ```
- **Approvals and checks:** GATE SRT pass ([hai-progress-2026-11-30.srt](hai-progress-2026-11-30.srt)). GATE T reported PASS, but it does not measure still-image cards (known toolkit limitation), so layout was checked instead on a contact sheet of mid-beat frames from the 4K master. Draft Gate V flags only the burned-in review clock, which is not in the master. No PM or professor sign-off yet.

## Watch and review

- **Landscape:** [Drive](https://drive.google.com/file/d/1VlpQ6QrPJq8WN77ksrU0NLb7AiVfbVSp/view?usp=sharing) — `ProjectUpdate_NilayR.mp4` — 3840×2160 — 65.2 s — SHA-256 `8ccf6f3d482e007865f59d2e9c36add6b84c15f62d8df8b8d596ccf0e7bad9b5`
- **Vertical (2160×3840):** missing this week; to follow next week.
- **Drive:** in my own Drive with "Anyone with the link: Viewer" until I have the shared fellowship folder; I'll move it then.
- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending

## Update 2026-12-13

The 9:16 vertical version that was missing above is done. The landscape file and its link are unchanged; it moved into a dated Drive folder.

- **Vertical:** [Drive](https://drive.google.com/file/d/1z4-W-tpHRMExkjBvjUU-yDGmjUeKCeKC/view) — `ProjectUpdate_NilayR.mp4` — 2160×3840 — same narration and timing as the landscape — SHA-256 `9bf27afa324bfa43de111d0f9206ef9db9920ea3ac351da80d4c955f99760007`
- **How:** [make_cards.py](make_cards.py) gained a `--portrait` mode that draws every card natively at 2160×3840; `./art vertical` uses those cards instead of cropping. Landscape cards are byte-identical. GATE T pass, Gate V clean.
- **Source commit:** [NilayRaut/humanitarians-fellowship@523c3f9](https://github.com/NilayRaut/humanitarians-fellowship/commit/523c3f91dff7efd00f8a8662288987676e8dc483) (branch `chore/weekly-videos-2026-11-30`).
- **Drive folder:** [2026-11-30](https://drive.google.com/drive/folders/1hraOqga51qFlZWpR6vhpNmFHAN-BvmAX) (landscape/ and vertical/).

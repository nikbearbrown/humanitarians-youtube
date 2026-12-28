# What is RAG, and why does it still make things up? — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** STEM/AI topic (the week's project update is [2026-12-06-progress-week-of-11-30/](../2026-12-06-progress-week-of-11-30/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Topic:** what retrieval-augmented generation (RAG) is, why RAG answers still contain hallucinations, and how checking each claim against the source catches them.
- **Takeaway for the viewer:** split an answer into claims and check each against the passage: supported, contradicted, or not in the source.
- **Sources:** Lewis et al., NeurIPS 2020 ([arXiv 2005.11401](https://arxiv.org/abs/2005.11401)) for RAG; RAGTruth (Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396)) for hallucinations in RAG answers. See [FACTCHECK.md](FACTCHECK.md).

## Human and AI work

- **My decisions, implementation and verification:** chose the topic; reviewed the narration and cards and approved each fix; watched the render before submitting.
- **AI tools/voices used and what they generated:** Claude Code drafted the narration from my outline, wrote the card and caption scripts (including the pipeline diagram and the illustrative example), checked the Lewis et al. citation, and ran the toolkit renders and checks. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What I rejected or corrected:** fixed the example so the answer says "nine, Tuesday to Sunday, and entry is free", matching the three graded claims; "the most relevant passages" became "the passages that look most relevant" (retrieval can miss); described RAGTruth's answers as written by language models given source documents; dropped the stated run time from the opening.
- **What remains unverified or failed:** the museum example is made up and labeled "Illustrative example" on screen. **The 9:16 vertical version is missing this week**; it follows next week.

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04), checked 2026-12-06.
- **Source commit used for this export:** [NilayRaut/humanitarians-fellowship@56630c8](https://github.com/NilayRaut/humanitarians-fellowship/commit/56630c8e5177d944fe237f97bddad24202527161) (research repo, `videos/03-what-is-rag/`).
- **Beat sheet and custom scene files:** [beat_sheet.json](beat_sheet.json), [make_cards.py](make_cards.py) (draws every card natively at 3840×2160 with Pillow), [make_captions.py](make_captions.py).
- **Commands** (in the `brutalist` conda env):
  ```bash
  python3 make_cards.py                                         # cards -> media/<BID>.png
  cd ~/Projects/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>      # narration (Kokoro am_onyx)
  ./art run   <reel> --height 2160                              # draft
  ./art final <reel> --height 2160 --out <reel>                 # master
  python3 make_captions.py hai-what-is-rag.mp4                               # sidecar captions
  ```
- **Approvals and checks:** GATE SRT pass ([hai-what-is-rag.srt](hai-what-is-rag.srt)). GATE T reported PASS, but it does not measure still-image cards (known toolkit limitation), so layout was checked instead on a contact sheet of mid-beat frames from the 4K master. Draft Gate V flags only the burned-in review clock, which is not in the master. No PM or professor sign-off yet.

## Watch and review

- **Landscape:** [Drive](https://drive.google.com/file/d/1aQXBVCko39BqfRNKIgex1cBU5qWoz7wZ/view?usp=sharing) — `WhatIsRAG_NilayR.mp4` — 3840×2160 — 79.5 s — SHA-256 `635fdc8bc0bf2d58ab263c2dd51fa4c34b88cefac821d6c3718b290a58fe8f0f`
- **Vertical (2160×3840):** missing this week; to follow next week.
- **Drive:** in my own Drive with "Anyone with the link: Viewer" until I have the shared fellowship folder; I'll move it then.
- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending

## Update 2026-12-13

The 9:16 vertical version that was missing above is done. The landscape file and its link are unchanged; it moved into a dated Drive folder.

- **Vertical:** [Drive](https://drive.google.com/file/d/1iigW-JB8qLYq-ndR55PgrO0CIfaAen-d/view) — `WhatIsRAG_NilayR.mp4` — 2160×3840 — same narration and timing as the landscape — SHA-256 `8f6e7b6eeb069124c527387c27d19eb1e3ff9e8424170b3c59a3c4c36f16067d`
- **How:** [make_cards.py](make_cards.py) gained a `--portrait` mode that draws every card natively at 2160×3840; `./art vertical` uses those cards instead of cropping. Landscape cards are byte-identical. GATE T pass, Gate V clean.
- **Source commit:** [NilayRaut/humanitarians-fellowship@523c3f9](https://github.com/NilayRaut/humanitarians-fellowship/commit/523c3f91dff7efd00f8a8662288987676e8dc483) (branch `chore/weekly-videos-2026-11-30`).
- **Drive folder:** [2026-11-30](https://drive.google.com/drive/folders/1hraOqga51qFlZWpR6vhpNmFHAN-BvmAX) (landscape/ and vertical/).

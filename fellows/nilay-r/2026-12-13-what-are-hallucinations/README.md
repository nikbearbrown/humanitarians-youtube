# What are hallucinations, and can one be true? — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** STEM/AI topic (the week's project update is [2026-12-13-progress-week-of-12-07/](../2026-12-13-progress-week-of-12-07/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Topic:** what a hallucination is in AI-written text, the intrinsic/extrinsic distinction, and why some hallucinations are true. It follows last week's [what is RAG](../2026-12-06-what-is-rag/README.md) video.
- **Takeaway for the viewer:** when checking an AI answer against its sources, ask two separate questions: does the source say it, and is it true?
- **Sources:** Maynez, Narayan, Bohnet, McDonald, "On Faithfulness and Factuality in Abstractive Summarization", ACL 2020 ([2020.acl-main.173](https://aclanthology.org/2020.acl-main.173/)), read in full text; RAGTruth (Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396)) response 16556 and my label counts. See [FACTCHECK.md](FACTCHECK.md).

## Human and AI work

- **My decisions, implementation and verification:** chose the topic as the follow-on to the RAG video; asked for charts, diagrams and good examples with enough context; asked for the names' pronunciations to be checked online; read the narration draft and approved it for recording without changes.
- **AI tools/voices used and what they generated:** Claude Code read the Maynez paper in full and checked each claim against it (page numbers in [FACTCHECK.md](FACTCHECK.md)), drafted the narration ([SCRIPT-DRAFT.md](SCRIPT-DRAFT.md)), wrote the card, sheet and caption scripts, and ran the toolkit renders and checks. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What I rejected or corrected:** none by me before recording. Before handing over the draft, Claude's own review fixed two examples that broke the paper's definition (an intrinsic error must reuse something that *is* in the source, so the made-up sources now contain the misused value), and changed "journalists add context on purpose" to "often add context", which is what the paper supports.
- **What remains unverified or failed:** no source gives a pronunciation for "Maynez", so the narration says "a 2020 Google Research study" (the authors' affiliation in the paper) and the card credits Maynez et al. The paper's numbers come from one-sentence BBC summaries (XSum) and 2020-era models; the narration ties them to "the study" rather than to today's LLMs.

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04), checked 2026-12-13 (no newer commit upstream).
- **Source commit used for this export:** [NilayRaut/humanitarians-fellowship@06d6c6f](https://github.com/NilayRaut/humanitarians-fellowship/commit/06d6c6fb0bfaf0f09a919a5f94677bdc8e615818) (research repo, `videos/05-what-are-hallucinations/`, branch `chore/weekly-videos-2026-12-07`).
- **Files:** [SCRIPT-DRAFT.md](SCRIPT-DRAFT.md), [build_sheet.py](build_sheet.py) (script → [beat_sheet.json](beat_sheet.json)), [make_cards.py](make_cards.py) (every card, natively at 3840×2160 and 2160×3840), [make_captions.py](make_captions.py).
- **Commands:** as in [the progress video's README](../2026-12-13-progress-week-of-12-07/README.md#reproduce), with `hai-what-are-hallucinations.mp4`.
- **Approvals and checks:** GATE T pass and Gate V clean (0 blockers) on both masters, after a first render failed Gate V on two cards that crossed the title-safe edge and were moved inside it; GATE SRT pass, 39 cues ([hai-what-are-hallucinations.srt](hai-what-are-hallucinations.srt)). No PM or professor sign-off yet.

## Watch and review

- **Landscape:** [Drive](https://drive.google.com/file/d/1RHszVFtzdwon1rL1g6SNOzxIRVgbSxyW/view) — `WhatAreHallucinations_NilayR.mp4` — 3840×2160 — 134.3 s — SHA-256 `b5e0b18c54b9ed10e27f99942b3c2b365cd0332640b8ba32cb037dd0f1564596`
- **Vertical:** [Drive](https://drive.google.com/file/d/1vxnUqVi0cNbeymyjnQXR0jYz5utxAuj6/view) — `WhatAreHallucinations_NilayR.mp4` — 2160×3840 — 134.3 s — SHA-256 `036b6f496ec6308b91205bc11eec9a1f52dc2a3e88fb9ac2c4f2205c43f9f76d`
- **Drive folder:** [2026-12-07](https://drive.google.com/drive/folders/1xC9U18aQ5BHN5kkTEeCksEstVqxsfB0i) (landscape/ and vertical/), in my own Drive with "Anyone with the link: Viewer" until I have the shared fellowship folder.
- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending

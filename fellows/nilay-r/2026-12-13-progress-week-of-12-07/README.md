# Progress update, week of 2026-12-07 — Nilay R.

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Video type:** project update (the week's second video is [2026-12-13-what-are-hallucinations/](../2026-12-13-what-are-hallucinations/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## This week's contribution

- **Question:** is my `implicit_true` direction worth the remaining fellowship time, and does the shortlisted alternative (E′) have enough material?
- **What I did:** fixed the strict label rule, reviewed the plan against eight alternatives, and piloted E′ on WiCE with the sample and rules committed before judging ([2026-12-07-direction-and-wice-pilot/](../2026-12-07-direction-and-wice-pilot/README.md)).
- **Observed result:** about 200 usable pairs (95% interval 152–221) against a bar of 200. **Preliminary:** 9 of the 25 hand-check judgements are AI drafts I haven't reviewed yet, and the video says so.
- **Next experiment:** review those 9, time a 10-span audit, then take both pilots to Prof. Brown.

## Human and AI work

- **My decisions, implementation and verification:** chose the video's content and asked for charts, diagrams and real examples with enough context; decided to state the pilot estimate as preliminary rather than leave it out; asked for native 9:16 versions; read the narration draft and approved it for recording without changes. Every number comes from my notes and commits ([FACTCHECK.md](FACTCHECK.md)).
- **AI tools/voices used and what they generated:** Claude Code drafted the narration from my report and work-folder README ([SCRIPT-DRAFT.md](SCRIPT-DRAFT.md)), wrote the card, sheet and caption scripts, picked the two real examples from my data (RAGTruth response 16556; WiCE item test00057, which I had reviewed), and ran the toolkit renders and checks. Narration voice: Kokoro `am_onyx` (AI voice, disclosed on the title card).
- **What I rejected or corrected:** none by me before recording. Before handing over the draft, Claude's own review added the AI reviewers' role to the direction-review beat ("the decisions were mine"), marked the preprint as not yet fully read by me, and changed "range" to "95% interval".
- **What remains unverified or failed:** the pilot estimate is preliminary (above). The lenient rule's handling of `implicit_true` Baseless spans is still open, so the card calls lenient a planned follow-up. The 49-of-2,700 count's script isn't in the research repo yet. "WiCE" is spelled out letter by letter in the narration because neither the paper nor the repo gives a spoken form.

## Reproduce

- **Brutalist version:** [nikbearbrown/brutalist.art@ecb6343](https://github.com/nikbearbrown/brutalist.art/commit/ecb6343) (2026-12-04), checked 2026-12-13 (no newer commit upstream).
- **Source commit used for this export:** [NilayRaut/humanitarians-fellowship@06d6c6f](https://github.com/NilayRaut/humanitarians-fellowship/commit/06d6c6fb0bfaf0f09a919a5f94677bdc8e615818) (research repo, `videos/04-progress-2026-12-07/`, branch `chore/weekly-videos-2026-12-07`).
- **Files:** [SCRIPT-DRAFT.md](SCRIPT-DRAFT.md) (narration and card headlines), [build_sheet.py](build_sheet.py) (script → [beat_sheet.json](beat_sheet.json)), [make_cards.py](make_cards.py) (every card, natively at 3840×2160 and 2160×3840), [make_captions.py](make_captions.py).
- **Commands** (in the `brutalist` conda env):
  ```bash
  python3 build_sheet.py                                        # SCRIPT-DRAFT.md -> beat_sheet.json
  python3 make_cards.py && python3 make_cards.py --portrait     # media/<BID>.png, pantry/<BID>-916.png
  cd ~/Projects/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>      # narration (Kokoro am_onyx)
  ./art final <reel> --height 2160 --out <reel>                 # landscape master
  python3 <reel>/make_captions.py <reel>/hai-progress-2026-12-07.mp4
  ./art vertical <reel>                                         # 9:16 companion from pantry/ cards
  ./art final <reel>/vertical --height 3840 --out <reel>/vertical
  ```
- **Approvals and checks:** GATE T pass and Gate V clean (0 blockers) on both masters; GATE SRT pass, 42 cues ([hai-progress-2026-12-07.srt](hai-progress-2026-12-07.srt)). Every card was also run through the toolkit's frame check before rendering. No PM or professor sign-off yet.

## Watch and review

- **Landscape:** [Drive](https://drive.google.com/file/d/1qwRT93vSzsThGhUd_VtaU2rirmS2iJ3K/view) — `ProjectUpdate_NilayR.mp4` — 3840×2160 — 157.8 s — SHA-256 `3a3b17a017b650a606f16df12123d020803bcf17ec5b236b3c38b9631f3ffc11`
- **Vertical:** [Drive](https://drive.google.com/file/d/1WdpgKBYk58A7tYghcxJtlAh27sGvkoQr/view) — `ProjectUpdate_NilayR.mp4` — 2160×3840 — 157.8 s — SHA-256 `5d5664f3ac932d70c34a95c253ec09c9f70110d3277f5234acd30372de2bd6c8`
- **Drive folder:** [2026-12-07](https://drive.google.com/drive/folders/1xC9U18aQ5BHN5kkTEeCksEstVqxsfB0i) (landscape/ and vertical/), in my own Drive with "Anyone with the link: Viewer" until I have the shared fellowship folder.
- **PM review status:** pending
- **YouTube 4K processing check:** pending upload
- **Professors' publication decision:** pending

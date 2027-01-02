# Weekly Report — Week of December 7, 2026

**Name:** Vikhyat R.
**Team / project:** YouTube team · Youtube
**Project manager:** Sanjana R.
**Hours:** 20 · [weekly-hours/2026-12-07-weekly-hours.md](../weekly-hours/2026-12-07-weekly-hours.md)
**Presentation:** My project manager stated that presentations are not required for this team.
**Blockers:** none
**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. **Pipeline fixes, Part 2 (upload to YouTube):** making uploaded videos editable by the channel owner so they can be made public, and adding an "Uploaded" subfolder that prevents duplicate uploads. Both in progress.
2. **Published the pipeline code as evidence:** Part 1 (the 4K check) with its tests, and a written overview of the full pipeline, its status and who built which part.
3. **Two explainer videos, finished December 8:** *What's Inside an AI PC* and *The Small Patch* (LoRA).

## 1. Pipeline fixes (in progress)

The pipeline takes a Fellow's video from the shared Google Drive folder to the HAI YouTube channel's private playlist: Part 1 checks the resolution and sorts each video into Pass or Fail; Part 2 uploads Pass videos to YouTube as Private and adds them to the playlist. Both parts work end to end. This week's fixes:

| Fix | Why | Status |
|---|---|---|
| Uploaded videos editable by the channel owner | The person who makes videos public must be able to change each upload's visibility from Private to Public in YouTube Studio | in progress |
| "Uploaded" subfolder beside Pass and Fail | After a video is uploaded, its shortcut moves from Pass to Uploaded. The script only reads Pass, so nothing is uploaded twice, and anyone can see at a glance what is already on YouTube | in progress |

| Item | Link |
|---|---|
| Pipeline overview, status and credits | [2026-12-07-drive-to-youtube-pipeline/README.md](../2026-12-07-drive-to-youtube-pipeline/README.md) |
| Part 1 code and tests | [part-1-4k-check/](../2026-12-07-drive-to-youtube-pipeline/part-1-4k-check/) |
| Part 1 test results | [evidence/test-output.txt](../2026-12-07-drive-to-youtube-pipeline/evidence/test-output.txt) |

## 2. Two explainer videos (finished December 8)

| Video | Source | Folder | Video |
|---|---|---|---|
| What's Inside an AI PC (1:43) | Intel's official PC build guide; NVIDIA's inference-optimization article and Ada GPU architecture whitepaper | [2026-12-08-ai-pc/](../2026-12-08-ai-pc/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |
| The Small Patch (1:54) | Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models*, arXiv 2106.09685v2, 2021 | [2026-12-08-small-patch/](../2026-12-08-small-patch/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |

Both are 12 beats, delivered at 3840×2160 and 2160×3840, built with the Brutalist toolkit (Codex for the build, Kokoro `am_onyx` narration). Each folder holds the beat sheet, fact-check with every source and page, Frictional log, shot list, prompts and Manim scenes for both ratios.

## Also this week

- Removed my surname from local file paths quoted in two earlier READMEs (`2026-11-17-fewer-bits`, `2026-11-17-shortcut-learner`), to follow the repository's privacy rule.

## Next week

- Finish and test both pipeline fixes.
- Two new explainer videos.

# Weekly Report — Week of December 14, 2026

**Name:** Vikhyat R.
**Role:** Project Manager, YouTube Agents · AI Engineer
**Project:** [YouTube Agents](https://github.com/nikbearbrown/youtube-seo) — video intake, quality checks and publishing automation
**Project manager:** Self (Vikhyat R.) for YouTube Agents
**Hours:** 20 · [weekly-hours/2026-12-14-weekly-hours.md](../weekly-hours/2026-12-14-weekly-hours.md)
**Presentation:** No slides this week; the project began its new phase this week, and the first demo is planned below.
**Blockers:** none. My new Humanitarians account, access to the video submissions folder and the YouTube Manager invite are all in place.
**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
**PM report:** [2026-12-14-pm-report/REPORT.md](../2026-12-14-pm-report/REPORT.md)

## Summary

1. **Took over the YouTube automation work as project manager** of the YouTube Agents project, after Sanjana's last day (December 11). I own video intake, quality checks and publishing, with Likhith R. working on the team, and coordinate with Heet K. and Varun on shared analytics.
2. **Ran the new preflight starter offline** from the YouTube SEO repository against real 4K masters and known-bad files. All 8 of its tests pass; it passes true 4K in both orientations and fails 1080p, DCI 4K (4096×2160) and wrong orientation.
3. **Compared the preflight plan with our existing pipeline** to decide what to keep, and drafted the plan to the first demo.
4. **Updated my local Brutalist toolkit** to the current version; every feature checks out as ready.
5. **Two explainer videos, finished December 15:** *The Memory Traffic Jam* (FlashAttention) and *The Shortcut That Helps* (residual networks).
6. **Refined the existing pipeline into the new plan:** the last two fixes to our Apps Script pipeline (the extra Drive folder and debugging the upload step) are cleared. The old playlist step is superseded, because the YouTube SEO plan redesigns the upload stage.

## 1. Preflight starter: offline run

| Item | Link | Result |
|---|---|---|
| Preflight branch | https://github.com/nikbearbrown/youtube-seo/tree/humanitarians-video-preflight | read, commit `82c88d9` |
| Implementation plan | https://github.com/nikbearbrown/youtube-seo/blob/humanitarians-video-preflight/docs/humanitarians-video-pipeline.md | read |
| Test run and five probes | [evidence/preflight-offline-run.txt](evidence/preflight-offline-run.txt) | 8/8 tests pass |

| File | Checked as | Gate | Why |
|---|---|---|---|
| 3840×2160 master | landscape | PASS | exact 4K, audio present |
| 2160×3840 master | portrait | PASS | exact 4K, audio present |
| 1920×1080 test file | landscape | FAIL | `wrong_raster` |
| 4096×2160 test file | landscape | FAIL | `wrong_raster` |
| 3840×2160 master | portrait | FAIL | `wrong_raster` (wrong orientation) |

As the plan says, a PASS here only means the frame size and audio stream are right; sharpness, audible audio, the transcript, rights and YouTube's 2160p processing are still unverified.

## 2. What we can reuse from the existing pipeline

| Plan stage | What already works | Gap to close |
|---|---|---|
| 1. Intake | Our Drive 4K check reads Drive's change list with a saved cursor, pagination and shared-drive support, keeps one log row per file ID, and never moves originals ([pipeline folder](../2026-12-07-drive-to-youtube-pipeline/README.md)) | ready marker, submission manifest, verified producer roster, content hash for replaced revisions |
| 2. Probe | Drive metadata as a quick screen; the preflight starter for ffprobe; our Brutalist checks for real (not upscaled) 4K detail and blank openings | audible-audio and clipping check |
| 3. Transcript | Whisper transcription compared with the script, already used on every Brutalist reel | timestamped private report; flags for names, numbers and placeholders |
| 4. Route | PASS and FAIL with reasons, and a wait state | HOLD state and draft correction emails |
| 5. Upload | Private upload to the playlist, with upload and playlist steps tracked separately so retries don't upload twice (built with Likhith R.) | resumable upload for large files, 2160p check, emergency off switch |

## 3. Two explainer videos (finished December 15)

| Video | Source | Folder | Video |
|---|---|---|---|
| The Memory Traffic Jam (1:47) | Dao et al., *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness*, NeurIPS 2022 | [2026-12-15-memory-traffic/](../2026-12-15-memory-traffic/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |
| The Shortcut That Helps (1:50) | He et al., *Deep Residual Learning for Image Recognition*, CVPR 2016 | [2026-12-15-residual-shortcut/](../2026-12-15-residual-shortcut/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |

Both are 12 beats, delivered at 3840×2160 and 2160×3840, built with the Brutalist toolkit (Codex for the build, Kokoro `am_onyx` narration). They are explainers of published research; every result shown is the authors', with the paper and page in each folder's `FACTCHECK.md`.

## Next steps (first demo by January 4)

- **Start work in the YouTube SEO repository** with the team: review the preflight branch and implementation plan (which we may refine as the work goes on), and list what our earlier pipeline already does that the new one can reuse.
- **Preflight checks:** run the starter on more submissions, then add the checks it doesn't do yet: audible audio and real (not upscaled) 4K detail.
- **Whisper transcript check:** transcribe a video, compare it with its script, and flag missing parts, wrong names or numbers, and unclear sections.
- **Dry run** of the whole loop on test videos, with no live uploads or emails, ready to show one pass, one failure with a draft correction email, and one uncertain video held for review by January 4.
- Agree the catalog and metrics format with Heet K. and Varun.

# Weekly Report — Backfill: November 30 – December 6, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done November 30 – December 6, 2026.

**Name:** Vikhyat R.
**Team / project:** YouTube team · Youtube
**Project manager:** Sanjana R.
**Hours:** 20 · [weekly-hours/2026-11-30-weekly-hours.md](../weekly-hours/2026-11-30-weekly-hours.md)
**Presentation:** My project manager stated that presentations are not required for this team.
**Blockers:** none
**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. **Drive-to-YouTube publishing pipeline.** Fixed issues found while running the Apps Script and checked that the pipeline runs end to end without mistakes. Part 1 (the 4K check) sorts every new Fellow video into Pass or Fail. Part 2, built with Likhith, now uploads videos from the Pass folder to the HAI YouTube channel's private playlist.
2. **Posted the source for 20 explainer reels** (September 27 – November 24) to my fellows folder: pull request #479, merged by my project manager on December 2.
3. **Two new explainer videos** (December 2): *When Bigger Gets Better Again* and *Two Views, One Identity*.

## 1. Drive-to-YouTube publishing pipeline

What I'm working on is the whole path a Fellow's video takes, from the shared Google Drive folder to the HAI YouTube channel's private playlist, with no manual checking or uploading:

1. A Fellow uploads a video to their folder in the shared Drive folder.
2. **Part 1 — 4K check.** Every 10 minutes an Apps Script finds new videos, reads each file's real resolution, and files a shortcut into **Pass** (exactly 3840×2160 or 2160×3840) or **Fail** (anything else, with the reason), in a subfolder per Fellow. Every result is a row in a log sheet. Originals are never moved or edited.
3. **Part 2 — upload.** A second script watches the Pass folder, checks each file's size, uploads it to YouTube as **Private**, saves the returned video ID, and adds it to the private playlist. Upload and playlist steps are tracked separately, so a failure between them never causes a second upload.

| Item | Link | Status |
|---|---|---|
| Pipeline overview, status and credits | [2026-12-07-drive-to-youtube-pipeline/README.md](../2026-12-07-drive-to-youtube-pipeline/README.md) | — |
| Part 1 code (Apps Script) and tests | [part-1-4k-check/](../2026-12-07-drive-to-youtube-pipeline/part-1-4k-check/) | deployed in the HAI YouTube Google account; validated by my project manager |
| Part 1 test results | [evidence/test-output.txt](../2026-12-07-drive-to-youtube-pipeline/evidence/test-output.txt) | 16 rule tests and a full simulation pass |
| Part 2 (upload to private playlist) | described in the [pipeline README](../2026-12-07-drive-to-youtube-pipeline/README.md#part-2--upload-to-the-private-playlist) | working end to end; built with Likhith |

## 2. Source for 20 explainer reels

| Item | Link | Status |
|---|---|---|
| Pull request #479 | https://github.com/nikbearbrown/humanitarians-youtube/pull/479 | merged December 2, 2026 |
| Files | https://github.com/nikbearbrown/humanitarians-youtube/pull/479/files | 201 files: 20 dated video folders plus my folder README |

Each folder holds the video's beat sheet, fact-check, Frictional log, shot list, prompts and Manim scenes for 16:9 and 9:16. No renders or audio, per the repository's `.gitignore`.

## 3. Two new explainer videos (December 2)

| Video | Source | Folder | Video |
|---|---|---|---|
| When Bigger Gets Better Again | Belkin et al., PNAS 2019 | [2026-12-02-bigger-gets-better-again/](../2026-12-02-bigger-gets-better-again/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |
| Two Views, One Identity | Chen et al., ICML 2020 | [2026-12-02-two-views-one-identity/](../2026-12-02-two-views-one-identity/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |

Both are 12 beats, about two minutes, delivered at 3840×2160 and 2160×3840, built with the Brutalist toolkit (Codex for the build, Kokoro `am_onyx` narration).

## Next week

- Make uploaded videos editable by the channel owner, so they can be made public.
- Add an "Uploaded" subfolder beside Pass and Fail, so the script never uploads the same video twice.
- Two explainer videos: *What's Inside an AI PC* and *The Small Patch* (LoRA).

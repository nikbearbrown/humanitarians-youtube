# Weekly Report — Week of December 14, 2026

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Vikhyat R.  
**Hours:** 22 · [weekly-hours/2026-12-14-weekly-hours.md](../../weekly-hours/2026-12-14-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (20 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *OpenAI Skydive: ChatGPT Takes the Mouse* and *ARTEX: Faster Attacks, Same Fixes*.
2. **Connected with Vikhyat, my new project manager** (1 h): we discussed the updated scope of the YouTube pipeline project, and the blockers we had with Drive and YouTube access are resolved.
3. **Read the preflight branch and implementation plan** for the updated pipeline (1 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| OpenAI Skydive: ChatGPT Takes the Mouse | 9 | [16:9](https://drive.google.com/file/d/1nOq0iwp31UnT6o7mTGJJUX_MZd1KaLF9/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1Lf6shgjMY0ikfsMZ0ZoRC1U4-skY8wZN/view?usp=sharing) | [2026-12-15-openai-skydive-chatgpt-takes-the-mouse/](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/) | [Fact-check](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/FACTCHECK.md) (signed off) · [Sources](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/SOURCES.md) · [Evidence](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/evidence/) · [Script](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/SCRIPT.md) · [Build log](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/BUILD-LOG.md) · [Frictional log](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/FRICTIONAL.md) |
| ARTEX: Faster Attacks, Same Fixes | 11 | [16:9](https://drive.google.com/file/d/1LCTHQqM1uNPbA81J1gAI-svlAbmWznSN/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1it1TGcRPo7QEEoen452417PcmBxSBoVb/view?usp=sharing) | [2026-12-18-artex-faster-attacks-same-fixes/](../../2026-12-18-artex-faster-attacks-same-fixes/) | [Fact-check](../../2026-12-18-artex-faster-attacks-same-fixes/FACTCHECK.md) (signed off) · [Sources](../../2026-12-18-artex-faster-attacks-same-fixes/SOURCES.md) · [Evidence](../../2026-12-18-artex-faster-attacks-same-fixes/evidence/) · [Script](../../2026-12-18-artex-faster-attacks-same-fixes/SCRIPT.md) · [Build log](../../2026-12-18-artex-faster-attacks-same-fixes/BUILD-LOG.md) · [Frictional log](../../2026-12-18-artex-faster-attacks-same-fixes/FRICTIONAL.md) |

- **OpenAI Skydive: ChatGPT Takes the Mouse.** A 60-second explainer on OpenAI Skydive, launched in the ChatGPT Mac app on December 14, 2026: how streaming live video of the desktop replaces the old screenshot loop, why 17× faster actions make whole tasks only about 5× faster, how it makes everyday computer work easier, and the controls and limits that come with it. Sources: OpenAI's "Meet Skydive" post (December 14, 2026) and the GPT-6.1 Terra system card, CNBC's launch coverage, the OSWorld benchmark (Xie et al., 2024) and Amdahl (1967).
- **ARTEX: Faster Attacks, Same Fixes.** A 60-second explainer on ARTEX, the open-source AI penetration-testing framework the FBI warned is being misused in attacks: what it is, why agents make old attacks faster rather than smarter, and the precautions from the FBI, CISA, Microsoft and Mandiant that keep systems safe. Calm and protective: about half the video is defence. Sources: the FBI's PSA I-120526-PSA and FLASH on ARTEX, CISA's alert and Known Exploited Vulnerabilities catalog, Microsoft, Mandiant and CrowdStrike reports, CISA's Secure Our World, and Endor Labs.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| Meeting with Vikhyat (new PM) on the updated YouTube pipeline scope | 1 | — |
| Reading and understanding the preflight branch and implementation plan (youtube-seo) | 1 | [Implementation plan](https://github.com/nikbearbrown/youtube-seo/blob/humanitarians-video-preflight/docs/humanitarians-video-pipeline.md) · [Branch](https://github.com/nikbearbrown/youtube-seo/tree/humanitarians-video-preflight) |

| Blocker or open item | Status |
|---|---|
| Drive access for the pipeline | resolved |
| YouTube access for the pipeline | resolved |
| Part 2 playlist issue from last week (uploaded videos couldn't be added to other playlists) | testing is obsolete now that the pipeline scope has changed; to be discussed with the updated scope next week |

The updated pipeline builds on the preflight branch and implementation plan in the YouTube SEO repository, keeping what already works from the 4K checker (Part 1) and the upload automation (Part 2):

| Item | Link |
|---|---|
| Implementation plan | [docs/humanitarians-video-pipeline.md](https://github.com/nikbearbrown/youtube-seo/blob/humanitarians-video-preflight/docs/humanitarians-video-pipeline.md) |
| Preflight branch | [humanitarians-video-preflight](https://github.com/nikbearbrown/youtube-seo/tree/humanitarians-video-preflight) |
| Part 2 Apps Script code (mine) | [evidence/apps-script/](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/) · [Project update](../../2026-11-29-fellows-youtube-publishing-script/README.md) |
| Pipeline overview and credits (Vikhyat R.) | [drive-to-youtube-pipeline/README.md](../../../vikhyat-r/2026-12-07-drive-to-youtube-pipeline/README.md) |

## Next week

- Go through and discuss the updated scope of the YouTube pipeline with Vikhyat.

## Records

- Hours: [weekly-hours/2026-12-14-weekly-hours.md](../../weekly-hours/2026-12-14-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [OpenAI Skydive: ChatGPT Takes the Mouse](../../2026-12-15-openai-skydive-chatgpt-takes-the-mouse/FRICTIONAL.md) · [ARTEX: Faster Attacks, Same Fixes](../../2026-12-18-artex-faster-attacks-same-fixes/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)

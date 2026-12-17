# Weekly Report — Backfill: November 30 – December 6, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done November 30 – December 6, 2026. Written from that week's [hours record](../../weekly-hours/2026-11-30-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 23 · [weekly-hours/2026-11-30-weekly-hours.md](../../weekly-hours/2026-11-30-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (21 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *Constrained Decoding: Forcing Valid JSON* and *How Google Flow Makes Realistic Video*.
2. **Setting up Part 2 (YouTube publishing script) with Sanjana** (1 h).
3. **Meeting about the review pipeline** (1 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| Constrained Decoding: Forcing Valid JSON | 10 | [16:9](https://drive.google.com/file/d/1uc6VPLn0YszZE7YqSPWHSrMPQUaH844I/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1yoGdaBDkH2N0tYaBmHCbudRKeGSB6rnP/view?usp=sharing) | [2026-12-04-constrained-decoding-forcing-valid-json/](../../2026-12-04-constrained-decoding-forcing-valid-json/) | [Fact-check](../../2026-12-04-constrained-decoding-forcing-valid-json/FACTCHECK.md) (signed off) · [Sources](../../2026-12-04-constrained-decoding-forcing-valid-json/SOURCES.md) · [Evidence](../../2026-12-04-constrained-decoding-forcing-valid-json/evidence/) · [Script](../../2026-12-04-constrained-decoding-forcing-valid-json/SCRIPT.md) · [Build log](../../2026-12-04-constrained-decoding-forcing-valid-json/BUILD-LOG.md) · [Frictional log](../../2026-12-04-constrained-decoding-forcing-valid-json/FRICTIONAL.md) |
| How Google Flow Makes Realistic Video | 11 | [16:9](https://drive.google.com/file/d/19_u5ehktY9fdIfRqKL0AYpC_PvJ1Jy8I/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1Bkk7hituVmsxxj_3t3ImbTzIhNeZZuFu/view?usp=sharing) | [2026-12-05-how-google-flow-makes-realistic-video/](../../2026-12-05-how-google-flow-makes-realistic-video/) | [Fact-check](../../2026-12-05-how-google-flow-makes-realistic-video/FACTCHECK.md) (signed off) · [Sources](../../2026-12-05-how-google-flow-makes-realistic-video/SOURCES.md) · [Evidence](../../2026-12-05-how-google-flow-makes-realistic-video/evidence/) · [Script](../../2026-12-05-how-google-flow-makes-realistic-video/SCRIPT.md) · [Build log](../../2026-12-05-how-google-flow-makes-realistic-video/BUILD-LOG.md) · [Frictional log](../../2026-12-05-how-google-flow-makes-realistic-video/FRICTIONAL.md) |

- **Constrained Decoding: Forcing Valid JSON.** A 60-second explainer on constrained decoding: how a language model is forced to produce valid JSON by turning the schema into a finite-state machine and masking every token that would break it, why that is fast, and why valid still doesn't mean correct. Sources: Willard & Louf (2023), OpenAI's Structured Outputs announcement (2024), the llama.cpp grammars docs and Tam et al. (2024), with .txt's response.
- **How Google Flow Makes Realistic Video.** A 60-second explainer on how Google Flow makes such realistic video: latent video diffusion as published for Google DeepMind's Veo 3, why denoising the whole clip at once keeps motion steady, what the model learned from captioned video, and the limits and watermarks that come with it. Sources: Ho et al. (DDPM, 2020), Rombach et al. (latent diffusion, 2022), Ho et al. (Video Diffusion Models, 2022), Google DeepMind's Veo 3 tech report and model card, Google's Flow and Gemini Omni posts, Flow's help pages and SynthID.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| Setting up Part 2 (YouTube publishing script) with Sanjana | 1 | [Project update](../../2026-11-29-fellows-youtube-publishing-script/README.md) |
| Meeting about the review pipeline | 1 | — |

### Pipeline evidence: Part 2 (YouTube publishing script)

Part 2 takes every video that passed the 4K check (Part 1) and publishes it to the HAI YouTube channel as Private, without double uploads.

| Item | Link |
|---|---|
| Part 2 Apps Script code (mine) | [Main.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Main.js) · [Rules.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Rules.js) · [Config.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Config.js) · [Folders.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Folders.js) · [Log.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Log.js) · [Debug.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Debug.js) · [appsscript.json](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/appsscript.json) · [READ-ME-FIRST.txt](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/READ-ME-FIRST.txt) |
| Runs of the code | [size rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/rules_run.out.txt) · [title rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/title_run.out.txt) · [full state-flow simulation](../../2026-11-29-fellows-youtube-publishing-script/evidence/sim.out.txt) · [all evidence](../../2026-11-29-fellows-youtube-publishing-script/evidence/) |
| Project update video | [Work report](../../2026-11-29-fellows-youtube-publishing-script/README.md) · [16:9](https://drive.google.com/file/d/1haiIA8Fwr1LvZzsOaxcXfbMfKTV9CldT/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1DxyU6gzyHL5j4kxNAVYCoACazWtVR75D/view?usp=sharing) |
| Pipeline overview and credits (Vikhyat R.; credits Part 2 to Likhith R. and Vikhyat R.) | [drive-to-youtube-pipeline/README.md](../../../vikhyat-r/2026-12-07-drive-to-youtube-pipeline/README.md) |

## Records

- Hours: [weekly-hours/2026-11-30-weekly-hours.md](../../weekly-hours/2026-11-30-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [Constrained Decoding: Forcing Valid JSON](../../2026-12-04-constrained-decoding-forcing-valid-json/FRICTIONAL.md) · [How Google Flow Makes Realistic Video](../../2026-12-05-how-google-flow-makes-realistic-video/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)

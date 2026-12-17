# Weekly Report — Backfill: November 23 – 29, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done November 23 – 29, 2026. Written from that week's [hours record](../../weekly-hours/2026-11-23-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 28 · [weekly-hours/2026-11-23-weekly-hours.md](../../weekly-hours/2026-11-23-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two videos: one explainer and one project update** (18 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *BERT: Reading a Sentence in Both Directions* and *Project update: The Fellows YouTube Publishing Script*.
2. **Project work on the pipeline: building and testing the Part 2 Apps Script (YouTube publishing) on the test folder** (8 h).
3. **Meetings with Vikhyat and Sanjana** (2 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| BERT: Reading a Sentence in Both Directions | 8 | [16:9](https://drive.google.com/file/d/1ZfWNmk5bcmZqn9l5XE52iQB8-2W2uwt9/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1n9F4EuTEQi-z9LTx6ll0R_GCLi83qG2z/view?usp=sharing) | [2026-11-26-bert-reading-a-sentence-in-both-directions/](../../2026-11-26-bert-reading-a-sentence-in-both-directions/) | [Fact-check](../../2026-11-26-bert-reading-a-sentence-in-both-directions/FACTCHECK.md) (signed off) · [Sources](../../2026-11-26-bert-reading-a-sentence-in-both-directions/SOURCES.md) · [Evidence](../../2026-11-26-bert-reading-a-sentence-in-both-directions/evidence/) · [Script](../../2026-11-26-bert-reading-a-sentence-in-both-directions/SCRIPT.md) · [Build log](../../2026-11-26-bert-reading-a-sentence-in-both-directions/BUILD-LOG.md) · [Frictional log](../../2026-11-26-bert-reading-a-sentence-in-both-directions/FRICTIONAL.md) |
| Project update: The Fellows YouTube Publishing Script | 10 | [16:9](https://drive.google.com/file/d/1haiIA8Fwr1LvZzsOaxcXfbMfKTV9CldT/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1DxyU6gzyHL5j4kxNAVYCoACazWtVR75D/view?usp=sharing) | [2026-11-29-fellows-youtube-publishing-script/](../../2026-11-29-fellows-youtube-publishing-script/) | [Fact-check](../../2026-11-29-fellows-youtube-publishing-script/FACTCHECK.md) (signed off) · [Sources](../../2026-11-29-fellows-youtube-publishing-script/SOURCES.md) · [Evidence](../../2026-11-29-fellows-youtube-publishing-script/evidence/) · [Script](../../2026-11-29-fellows-youtube-publishing-script/SCRIPT.md) · [Build log](../../2026-11-29-fellows-youtube-publishing-script/BUILD-LOG.md) · [Frictional log](../../2026-11-29-fellows-youtube-publishing-script/FRICTIONAL.md) |

- **BERT: Reading a Sentence in Both Directions.** A 60-second explainer on BERT: why reading a sentence in both directions at once fixed searches that older left-to-right models got wrong, how masked-word training works, and where BERT sits next to GPT today. Sources: Devlin et al. (2018), Google's Search blog (October 2019), Liu et al. (RoBERTa, 2019) and Radford et al. (GPT, 2018).
- **Project update: The Fellows YouTube Publishing Script.** A 60-second project update on Part 2 of the Fellows video pipeline, the part I built: a Google Apps Script that watches the Pass folder and publishes every video that passed the 4K check to YouTube on its own, without double uploads, and flags the cases a person needs to decide. Sources: my own Part 2 Apps Script code ([evidence/apps-script/](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/)).

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| Project work on the pipeline: building and testing the Part 2 Apps Script (YouTube publishing) on the test folder | 8 | [Project update](../../2026-11-29-fellows-youtube-publishing-script/README.md) · [Apps Script code](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/) · [Runs](../../2026-11-29-fellows-youtube-publishing-script/evidence/) |
| Meetings with Vikhyat and Sanjana | 2 | — |

### Pipeline evidence: Part 2 (YouTube publishing script)

Part 2 takes every video that passed the 4K check (Part 1) and publishes it to the HAI YouTube channel as Private, without double uploads.

| Item | Link |
|---|---|
| Part 2 Apps Script code (mine) | [Main.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Main.js) · [Rules.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Rules.js) · [Config.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Config.js) · [Folders.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Folders.js) · [Log.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Log.js) · [Debug.js](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/Debug.js) · [appsscript.json](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/appsscript.json) · [READ-ME-FIRST.txt](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/READ-ME-FIRST.txt) |
| Runs of the code | [size rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/rules_run.out.txt) · [title rule](../../2026-11-29-fellows-youtube-publishing-script/evidence/title_run.out.txt) · [full state-flow simulation](../../2026-11-29-fellows-youtube-publishing-script/evidence/sim.out.txt) · [all evidence](../../2026-11-29-fellows-youtube-publishing-script/evidence/) |
| Project update video | [Work report](../../2026-11-29-fellows-youtube-publishing-script/README.md) · [16:9](https://drive.google.com/file/d/1haiIA8Fwr1LvZzsOaxcXfbMfKTV9CldT/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1DxyU6gzyHL5j4kxNAVYCoACazWtVR75D/view?usp=sharing) |
| Pipeline overview and credits (Vikhyat R.; credits Part 2 to Likhith R. and Vikhyat R.) | [drive-to-youtube-pipeline/README.md](../../../vikhyat-r/2026-12-07-drive-to-youtube-pipeline/README.md) |

## Records

- Hours: [weekly-hours/2026-11-23-weekly-hours.md](../../weekly-hours/2026-11-23-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [BERT: Reading a Sentence in Both Directions](../../2026-11-26-bert-reading-a-sentence-in-both-directions/FRICTIONAL.md) · [Project update: The Fellows YouTube Publishing Script](../../2026-11-29-fellows-youtube-publishing-script/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)

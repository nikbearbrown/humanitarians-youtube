# The Fellows YouTube Publishing Script

**Fellow:** Likhith R. · **Week:** 2026-11-23 to 2026-11-29 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second project update on Part 2 of the Fellows video pipeline, the part I built: a Google Apps Script that watches the Pass folder and publishes every video that passed the 4K check to YouTube on its own, without double uploads, and flags the cases a person needs to decide.

## This week's contribution
- **Question:** Can every video that passes the 4K check reach YouTube without anyone uploading it by hand, and without ever uploading the same video twice?
- **Prediction:** I expected the upload itself to be the hard part. The real work was the failure cases: a playlist step failing after the upload, files that are too big for Apps Script, deleted shortcuts, and runs that hit the time limit.
- **What I built/tried:** The Part 2 Apps Script (my code): every 10 minutes it reads Drive's changes, logs new shortcuts under Pass/<Fellow> in a Sheet, flags anything over 45 MB as TOO_LARGE, uploads the rest as private with a title from the file name, saves the video id before the playlist step, retries up to 5 times, and stops each run at 4.5 minutes under a lock. This video explains it in 12 beats, and every state and message on screen comes from running my code: `evidence/` holds copies of my Apps Script files and node runs of the size rule, the title rule, and a simulation of the whole state flow with mocked Drive, Sheets and YouTube. Scenes in `scenes/YtPublish.tsx`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Point it at the real Fellows Pass folder and the channel's playlist under the shared HAI account.

## Human and AI work
**My decisions, implementation and verification:**
- Wrote the Part 2 Apps Script shown in the video (the full project is in [`evidence/apps-script/`](evidence/apps-script/)), tested it on a test folder built like the real Fellows folder, and wrote the content brief for this update.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against my code and the runs in `evidence/`, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the node runs and the simulation of my script, checked every claim against my code, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- The simulation showed that `titleFrom_` turns "MCPProtocol_LikhithR.mp4" into "MCPProtocol", not the "MCP Protocol" my code comment says, because a run of capitals isn't split. I chose to show a name that splits cleanly and leave the code as it is for now; the finding is in `FACTCHECK.md` and `BUILD-LOG.md`.
- The size limit is "over 45 MB": exactly 45 MB still uploads, and the screen says so.
- My own masters' sizes were measured instead of quoting "5 to 10 MB"; the screen shows the measured 5.3–10.3 MB.
- No Drive folder ids, playlist ids, sheet ids, video ids, emails or real Fellows' names appear on screen; Fellows are "Fellow A" and "Fellow B".
- Part 1 (the 4K check) isn't my work, so it appears only as the input.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- The end-to-end test on the test folder is from my own testing, not something the video's runs can prove.
- The lock path was read in the code but not simulated.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `YtPublish.tsx`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/YtPublish.tsx`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-youtube-publish/`):
  ```bash
  node <reel>/evidence/rules_run.js > <reel>/evidence/rules_run.out.txt   # also title_run.js and sim.js
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25   # speeds used: 1.25 (all beats)
  python3 runtime/scripts/remotion_scenes.py <reel>
  ./art run <reel>                                              # 16:9 review
  ./art vertical <reel>                                         # then restore vertical/beat_sheet.json from this folder
  python3 runtime/scripts/remotion_scenes.py <reel>/vertical
  ./art final <reel>                                            # 16:9 master (GATE T first)
  ./art final <reel>/vertical --height 3840                     # 9:16 master
  ```
- **Input/source links:** [SOURCES.md](SOURCES.md) · executable evidence in [`evidence/`](evidence/)
- **Approvals and checks:** [FACTCHECK.md](FACTCHECK.md) (signed off by Likhith), [TYPECHECK.md](TYPECHECK.md) and [vertical/TYPECHECK.md](vertical/TYPECHECK.md) (GATE T PASS), [CHECKS-REPORT.md](CHECKS-REPORT.md), [BUILD-LOG.md](BUILD-LOG.md).

## Watch and review
- **Landscape** — [Watch `landscape/H-FellowsYouTubePublishingScript_LikhithR.mp4`](https://drive.google.com/file/d/1haiIA8Fwr1LvZzsOaxcXfbMfKTV9CldT/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `db8b27bb98b63d7ef15d4c7c682fdac55120b1765bcdfd5a289e1bdce8a9d9aa` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/V-FellowsYouTubePublishingScript_LikhithR.mp4`](https://drive.google.com/file/d/1DxyU6gzyHL5j4kxNAVYCoACazWtVR75D/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `452a25649ea020f1b538360db51ada28809e3b7db3db625612e7fc4271401b15` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; every string on screen is copied from the outputs in `evidence/`)
- `evidence/apps-script/` — the complete Part 2 Apps Script project I wrote (`appsscript.json`, `Main.js`, `Rules.js`, `Config.js`, `Log.js`, `Folders.js`, `Debug.js`) and its setup guide `READ-ME-FIRST.txt`
- `evidence/` — the copies the video's runs load (`*.source.js`, `Rules.js`, `titleFrom.js`) and the node runs (size rule, title rule, state-flow simulation) whose output is shown on screen

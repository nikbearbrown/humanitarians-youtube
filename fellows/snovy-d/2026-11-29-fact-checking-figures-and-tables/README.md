# Medhavy figure and table fact-check: Snovy Dbritto

> **Late report.** This covers work done 2026-11-05 – 2026-11-29. I missed the weekly report deadlines; this README, the video and this folder's FRICTIONAL.md were written 2026-11-29 to 2026-11-30, after the work. Dates of the work itself come from the dated work folders and file timestamps.

## This week's contribution

**Question:** Can the figures and tables in an AI-assisted cancer biology textbook be trusted, and can a repeatable triage method catch the ones that can't?

**Prediction:** AI-generated images would contain errors (labels, numbers, details) that a normal caption-first review would miss.

**What I built/tried:**
- [Chapter 2 figure fact-check](../2026-11-05-ch2-figure-factcheck/) (11 figures), using the project's five-step method:
  - internal consistency
  - a blind image description written before reading captions
  - a claim-by-claim caption comparison
  - a fact-check against NCI, NCBI Gene, NCBI Bookshelf and PubMed reviews
  - a chapter report
- [Chapter 1 table fact-check](../2026-11-10-ch1-table-factcheck/) (2 tables). The method was adapted: each table was compared with its surrounding text in place of the blind description, and each cell was checked as one claim.
- [Review workbook redesign](../2026-11-29-review-workbook-layout/): one row per figure, after the project lead's feedback.

**Observed result:**
- Prediction partly confirmed. 2 figures have factual errors (wrong TNM lymph-node categories; "oncogene" used for "proto-oncogene"), and one image contained a leftover design instruction ("Arial minimum 11pt").
- Prediction partly wrong. 6 of the 11 Chapter 2 images were NCI artwork, not AI-generated.
- All 23 table-cell claims were supported, but one body-text sentence contradicts Table 1.7.1.

**Next experiment:** apply the same method and workbook layout to Chapter 3 onward, and measure how many review flags the reviewer confirms as true vs. false positives.

## Human and AI work

**My decisions, implementation and verification:**
- Set up the textbook repository and a separate working folder, so the live site was never edited.
- Extracted the images and chapter files, and supplied the images before the text so the descriptions stayed blind.
- Followed the project lead's verbal instruction to check the tables the same way, accepted the adapted method, and asked him to confirm it.
- Requested a full second verification pass of the table work.
- Applied the project lead's workbook feedback, then checked the rebuilt files.
- For the video:
  - approved the script;
  - chose and signed the narrator voice;
  - confirmed the pronunciations ("Snovy Dbritto", "Medhavy");
  - watched both review cuts and made the label and portrait-card decisions listed below.

**AI tools/voices used and what they generated:**
- Claude (claude.ai): blind image descriptions, source searches, verdicts and issue drafts, reports, JSON and workbooks.
- Claude Code with Brutalist: this video's beat sheet, stills, build and render. AI narration voice: Kokoro af_bella (approved and signed by me, 2026-11-29).

**What I rejected or corrected:**
- The second verification pass found 10 errors in the first table pass, including a claim wrongly marked "Not found" and passages that did not support their claims. All were corrected.
- Changes to the video after my review of the cuts:
  - F00 and F10: the composer model label changed from "Fable 5" to "Claude". I kept the "Fellows, Snovy" greeting.
  - F01, F05 and F06: each card item was split into a label and a one-line subtitle (needed by the type check). I dropped F06's "Small errors" item.
  - F05: "Body text → fix" became "Body text: fix". The checker read the arrow as undersized text.
  - F05: "Table vs. surrounding text" became "Table vs. body text", so the 9:16 card fits.
  - 9:16 F01 and F05 are native still cards with the same text. The animated portrait card couldn't fit them inside the safe area.
  - F06, F08, F09, F11 and F12 are declared sparse by design, each with a written reason. I confirmed F08 and F09 are readable in 9:16.
  - FACTCHECK.md cites only the top-level `../FRICTIONAL.md` and the reports. I removed the per-folder FRICTIONAL.md drafts as old drafts.

**What remains unverified or failed:**
- PubMed blocked automated access, so some reviews were read from PMC copies and abstracts.
- Open method questions for the project lead: full check for NCI images, editorial-only figures, reporting body-text problems.
- Weekly reports for the period were not submitted on time (see the note at the top).
- Two statements in the video are mine and aren't in the evidence files: "asked him to confirm it" (F08), and "22 cells, one split into two claims" (F05).
- A finished review file vanished once during the build, for an unknown reason (see `FRICTIONAL.md`).

## Reproduce

**Brutalist version/commit and date checked:**
- `3a6d3979dad53998659cf02385e7c9fefbe09d83`, checked 2026-11-29.
- One local, uncommitted fix to `runtime/scripts/remotion_scenes.py`: the render scale follows each composition's registered size, which avoids 8K renders of compositions already at 3840×2160.
- Not a code change: `runtime/.remotion/` holds Remotion's downloaded Chrome headless shell.

**Source commit used for this export:** the commit that adds this folder to branch snovy-d (see pull request #468: https://github.com/nikbearbrown/humanitarians-youtube/pull/468)

**Beat sheet and custom scene files:**
- `beat_sheet.json` (16:9, beats F00–F12) and `vertical/beat_sheet.json` (9:16).
- `scripts/compose_stills.py` and `STILLS-SOURCES.md`.
- `pantry/*-916.png` are the native portrait stills.
- No new Remotion compositions.

**Commands or browser steps, dependencies, input/source links:**
```bash
# from brutalist.art, with .venv active and Homebrew ffmpeg/node on PATH
python3 runtime/scripts/generate_audio_kokoro.py <reel>          # after the human voice approval
python3 scripts/compose_stills.py                                  # in the reel: F02–F04, F07, F12
python3 scripts/compose_stills.py portrait-cards                   # in the reel: F01, F05 portrait
(cd runtime && python3 scripts/remotion_scenes.py <reel> --only <beat>)   # one beat at a time
./art run <reel>                                                   # 16:9 review cut + Gate V
./art vertical <reel> --no-endcard --handle @HumanitariansAI       # writes <reel>/vertical
(cd runtime && python3 scripts/remotion_scenes.py <reel>/vertical --only <beat>)
(cd runtime && python3 scripts/compile.py <reel>/vertical --review --height 3840)
./art final <reel> --height 2160 --out weekly-submission/landscape  # GATE T + Gate V, clean master
./art final <reel>/vertical --height 3840 --out weekly-submission/vertical
```
- **Inputs:**
  - the three evidence folders linked above, plus `../FRICTIONAL.md`;
  - the figure images from the `medhavi-cancer` repository (`public/images/`);
  - the HAI mark from `brutalist.art/logos/humanitarians/`.
- **Dependencies:** ffmpeg, Node, Remotion 4.0.535, kokoro_onnx, Pillow, openpyxl, and Playwright Chromium.
- **Machine:** built on a MacBook Air, with Remotion at concurrency 1 and low priority.

**Approvals and checks:**
- **Voice:** Kokoro `af_bella`, approved and signed by me (Snovy Dbritto, human reviewer) on 2026-11-29T20:45:11-05:00. Fingerprint `d3486a7ac5d092a1899e7d5610728c96d03bf769ed2c423635e04dbd98e04bf4`; the record is in `beat_sheet.json` → `metadata.approvals.voice`.
- **Script:** approved by me on 2026-11-29.
- **Type check (GATE T):** passes for both masters (`TYPECHECK.md`, `vertical/TYPECHECK.md`).
- **Visual QC (Gate V):** 0 blockers, 0 major in both masters (`checks/gate-v-landscape-final.md`, `checks/gate-v-vertical-final.md`).
- **Facts:** `FACTCHECK.md`. Shot list: `SHOTLIST.md`. Prompts: `PROMPTS.md` (no generated imagery).
- **Toolkit verification records:** each master's SHA-256 was matched against the toolkit's `.verified.json` record, which is kept with the masters, not in GitHub.

## Watch and review

- **Landscape** (`weekly-submission/landscape/MedhavyUpdate_SnovyD.mp4`):
  - 3840×2160, 24 fps, 3:52 (232.5 s);
  - SHA-256 `2ab1d2ddfa9b16308068b87e44196cdab7d89d73a641e6e820875a8849f3860a`;
  - Drive folder: https://drive.google.com/drive/folders/1QFfIuqgseWQAKP6sPqIMziQmA119-HM8
- **Vertical** (`weekly-submission/vertical/MedhavyUpdate_SnovyD.mp4`):
  - 2160×3840, 24 fps, 3:52 (232.5 s);
  - SHA-256 `4e2344ef0ac1a93ad161304e38a32ec6b6a0494ea7cf07439980ec613bce4313`;
  - Drive folder: https://drive.google.com/drive/folders/1QFfIuqgseWQAKP6sPqIMziQmA119-HM8
- **Sources/large assets:** none; every source file is in this folder (all under 25 MB).
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

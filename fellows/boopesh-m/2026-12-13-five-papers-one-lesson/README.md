# Five Papers, One Lesson — Boopesh M.

- **Week covered:** 6–12 Dec 2026
- **Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Weekly Humanitarians AI progress video: a short literature review of the five original papers of my
AI-in-finance series (Oct 24 – Nov 22), in two native 4K formats: a 16:9 film (2:33) and its own
9:16 Short (0:56). Narration is an AI voice (Kokoro `am_onyx`) reading my script.

The folder was started on 7 Dec 2026 as `2026-12-07-five-papers-one-lesson/` and renamed to
`2026-12-13-five-papers-one-lesson/` when the renders were finished on 13 Dec 2026 (see BUILD-LOG.md).
The series now has seven STEM folders: these five plus two backfill explainers made on 7 Dec
(`2026-12-07-backfill-nov-22-28-catching-the-odd-trade/`, `2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime/`).
This film reviews only the five original papers, as scripted; one on-screen note in B20 (no narration)
says the two backfill explainers are not in this review. One clause of B60 was changed on 13 Dec ("…so
there are no results yet" became "…so its results are not shown here", since the 1/N code had results by
7 Dec) and only B60 was re-voiced.

## This week's contribution
- **Question.** Read together, what do the five AI-in-finance papers and our five small
  replications say, and do they share one lesson?
- **Prediction.** Five topics (hedging, fraud, backtests, credit reasons, trade execution) would
  give five separate lessons.
- **What I built.** `code/series_summary.py`: reads the five earlier folders' own
  `code/results.json` and writes `code/results.json` + `code/run.log` with one headline number per
  paper, each paper's read status (asserted against that folder's FACTCHECK.md, so nothing is
  upgraded) and a read-only git check of the PR #446 merge. Run twice, byte-identical.
- **Observed result.** One number each: learned hedge **42 %** less in fees than the Black–Scholes
  delta hedge (results spread wider); an "always legit" fraud model **99.8 %** accurate yet caught no
  fraud; best of 10,000 rules on pure noise: Sharpe **−0.37** on held-out years; two credit models
  that rank risk equally well share **2 of 3** top reasons; learned seller **18 %** lower bad-day cost
  than equal slices (higher average cost). Only **2 of 5** main sources were read directly
  (Regulation B via an eCFR mirror; Almgren & Chriss). One lesson: data are noisy and scarce, so hold
  data out, count your trials, judge by cost and risk, and explain each decision.
- **Next experiment.** This week's paper, DeMiguel, Garlappi & Uppal (2009) on 1/N portfolios, is
  being built (its code was first run on 7 Dec; it has its own video, *The 1/N Surprise*); none of its
  results is shown here.

My part this period: my fellows folder, with the source folders of all ten earlier videos, was
merged into main on 2026-11-24 (pull request #446, commit `798f0961`). My backfill reports and videos
for 22 Nov – 5 Dec were merged on 10 Dec 2026 in pull request #545 (GitHub: merged at 00:25 UTC on
10 Dec, which was 19:25 on 9 Dec in New York; this is in the paperwork only, not in the narration).

## Human and AI work
- **My decisions, implementation and verification:** the series and its five papers; this week's
  review angle; approving the `am_onyx` voice (in chat, 2026-12-07; recorded by the coordinator).
- **AI tools/voices used and what they generated:** Claude Code wrote `series_summary.py`, the
  beat-sheet generator, both Manim scene files, the narration script and this paperwork, and ran
  every gate; Kokoro `am_onyx` generated the narration; Remotion rendered the Claude-composer
  bookends and the hesitant-writer beat.
- **What I rejected or corrected:** see FRICTIONAL.md.
- **What remains unverified or failed:** Buehler et al., Dal Pozzolo et al. and Bailey et al. were
  not read directly (their claims come from the first author's code README, a dataset description
  and search summaries); Lundberg & Lee (2017) and Nevmyvaka, Feng & Kearns (2006) are cited only;
  the DeMiguel et al. citation was seen in search listings only. All five experiments used
  synthetic data. The narration was checked by phonemizer, not re-listened to by a person in this
  build. On 13 Dec the local clone was shallow, so `series_summary.py` could not re-check that the
  #446 merge commit is an ancestor of `origin/main`; GitHub's own PR record (`gh api`) was checked
  instead (merged, merge commit `798f0961`). See FACTCHECK.md.

## Reproduce
- **Brutalist version/commit:** `brutalist.art` @ `a99b5323` (2026-10-23), not upgraded.
- **Source commit used:** `humanitarians-youtube` `origin/main` @ `48909251` (2026-12-07) for the first
  run; re-run on 2026-12-13 at `origin/main` @ `e13c5551` (a shallow clone) with byte-identical output.
  Inputs are the five folders' `code/results.json` (identical to their blobs in merge `798f0961`).
- **Beat sheet and custom scene files:** `make_sheet.py` → `beat_sheet.json`, `short/beat_sheet.json`;
  `scenes.py`, `short/scenes.py`; data `code/series_summary.py` → `code/results.json`, `code/run.log`;
  logo `code/hai_logo_png.py` → `assets/hai-logo-1-ink.png`.
- **Commands:**
  ```bash
  export PATH=/opt/brut/bin:$PATH ART_CHROME=<headless shell> ART_CHROME_MODE=headless-shell
  python3 code/series_summary.py                # results.json + run.log (deterministic)
  python3 make_sheet.py                         # both beat sheets; keeps approvals + measured audio
  cd <brutalist.art>
  python3 runtime/scripts/generate_audio_kokoro.py <reel>        # and <reel>/short
  python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # B10, B80; <reel>/short --only B00
  ./art run <reel> ; ./art run <reel>/short
  python3 runtime/scripts/type_check.py <reel>                   # and <reel>/short
  ./art final <reel> --height 2160 --out <landscape dir>
  ./art final <reel>/short --height 3840 --out <vertical dir>
  # delivery copy: video stream copied, audio two-pass loudnorm I=-14 TP=-1 LRA=11, AAC 320k, faststart
  ```
- **Approvals and checks:** voice approval in `beat_sheet.json → metadata.approvals.voice` (and
  short/), fingerprint `9fbee75c…c85e`, from Boopesh's chat approval on 2026-12-07 ("Yes, approve
  am_onyx"), recorded by the coordinator; `make_sheet.py` only preserves it. Gate results in BUILD-LOG.md.

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/five-papers-one-lesson-master.mp4` (+ `.verified.json`), 3840×2160, 24 fps | not uploaded (the delivery file is on Drive) | 153.38 s | `4688ee319b031865bc4eea5f6cd0fdcb9f29627ebed2a67aa0017dff28e51526` |
| 16:9 delivery `landscape/FivePapersOneLesson_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/11uNTIk1KKBiw-IGqpryv9zaK5no-R2Lg?usp=drive_link) | 153.40 s | `40a4a15d626110e080cd89862875ff5da75bb67c5f5245e109e55f51955cd89f` |
| 9:16 master `vertical/five-papers-one-lesson-short-master.mp4` (+ `.verified.json`), 2160×3840, 24 fps | not uploaded (the delivery file is on Drive) | 56.13 s | `4898b08b9e8fa94a44779aa42a1157e50b7c06dc79691e71677bf44f7d6dbea2` |
| 9:16 delivery `vertical/FivePapersOneLesson_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/11uNTIk1KKBiw-IGqpryv9zaK5no-R2Lg?usp=drive_link) | 56.20 s | `535cf3e7817d56537be23b9b1704669730a57665c768db45f071a405beacb5c2` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy; video MD5 identical) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11), AAC 320k, faststart.
Sources/large assets Drive link: none (no large source assets)
PM review status: pending
YouTube 4K processing check: pending upload
Professors' publication decision: pending

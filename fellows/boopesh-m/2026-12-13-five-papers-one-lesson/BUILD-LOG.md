# BUILD-LOG — Five Papers, One Lesson (16:9 + Short)

- **Week covered:** 6–12 Dec 2026
- **Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Toolkit: `/home/user/nikbearbrown/brutalist.art` @ `a99b5323` (not modified, not updated; Remotion "BEHIND"
notices ignored). Env: `/opt/brut/bin` (Python 3.13, Manim 0.20.1, kokoro-onnx). The 4 CPUs were shared with
another builder (the 1/N film); 4K renders ran one at a time. No git command that changes
`humanitarians-youtube` was run. The README index row was not added (left to the requester).

## 7 Dec 2026 (first build session, paused before rendering)
`code/series_summary.py` written and run twice (byte-identical; `code/determinism.txt`); `make_sheet.py`, both
beat sheets, `scenes.py`, `short/scenes.py` and the paperwork written; fill pre-check on draft renders;
narration generated (Kokoro `am_onyx`, speed 0.94: 16:9 152.88 s, Short 56.02 s after one Short beat was
shortened); Remotion B00, B10, B80 rendered. The Short's B00 Remotion render was interrupted. Voice approval
recorded in both sheets by the coordinator from Boopesh's own chat approval (reviewed_at 2026-12-07T23:35:54Z;
subject_sha256 `9fbee75c…c85e`); not written by either build session.

## 13 Dec 2026 (finishing session)
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full, plus the reference folder's and the 7 Dec backfills' BUILD-LOGs.
2. **Rename.** `mv 2026-12-07-five-papers-one-lesson 2026-12-13-five-papers-one-lesson` (untracked folder; no
   git). The old absolute path was fixed in `scenes.py`, `short/scenes.py` and a comment in
   `code/series_summary.py`; no build outputs with the old path existed (no clips/, _qc/, build-state.json yet).
3. **Dates.** First set to "week covered 13–19 Dec"; then, on Boopesh's instruction relayed by the coordinator,
   to **6–12 Dec 2026** with the build line above, in README.md, FACTCHECK.md, BUILD-LOG.md, description.txt and
   short/README.md, short/description.txt; `make_sheet.py` metadata `week: "Dec 6-12, 2026"`, `date: 2026-12-13`,
   `built: …` (metadata only; the voice fingerprint covers engine + voice only).
4. **Evidence re-run.** The local clone had become shallow (`origin/main` @ `e13c5551`, 177 commits), so
   `series_summary.py` could not find the #446 merge on `origin/main` and stopped. Fix (read-only): search all
   local refs; report the ancestry check on stdout instead of asserting it when the clone is shallow (it printed
   "not checkable here"). GitHub's own records were read with `gh api`: `pulls/446` merged into `main`, merge
   commit `798f0961`, 2026-11-24T18:29:04Z; `pulls/545` merged 2026-12-10T00:25:31Z (9 Dec 19:25 New York).
   Run twice: `results.json` `346ea4e03275cc21571100008c7f563af3ca46ce56047e4fe71d7eb80d8a4e00`, `run.log`
   `92e53dc3b4f203308d582dde468bcbf07c722cc935ed84f7a2b2028cd9f8609e`, byte-identical to each other **and to the
   7 Dec outputs**. Every on-screen number was checked against it in the delivered frames: 42% · 99.8% · −0.37 ·
   2 of 3 · 18%; 2 of 5 read directly; PR #446, Nov 24, 2026; 10 earlier video folders.
5. **Narration check.** All 14 narration mp3s were regenerated in a scratch copy from the sheets and matched the
   reel's files byte for byte. Date claims checked against the week covered (6–12 Dec): "this week's paper …
   is being built this week" is true (the 1/N code was first run on 7 Dec); "so there are no results yet" was
   **false** for the week (the 1/N code had results by 7 Dec 23:50 UTC). Only that clause changed:
   "…so its results are not shown here.", chip "being built · not shown here". `./art approvals` exit 0 on
   both sheets after the change (record untouched). Only B60 was re-voiced: 19.70 → 19.97 s. 16:9 narration
   now 153.2 s. Nothing else in either script changed.
6. **On-screen note (no audio).** B20 gained one muted line, "Not in this review: 2 backfill explainers, made
   Dec 7"; `scenes.py` asserts "**Backfill.**" and "**Built:** 7 Dec 2026" in the READMEs of
   `2026-12-07-backfill-nov-22-28-catching-the-odd-trade/` and `2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime/`.
7. **Pre-checks.** fillcheck.sh (1920×1080) on all six 16:9 Manim scenes: Clean; again on B60 after the change
   (the first chip wording "results not shown here" shrank the right card; shortened): Clean.
8. **Remotion.** 16:9 B00, B10, B80 reused from 7 Dec (props unchanged; last frames looked at: composer
   answer lines correct; B10 shows "Five papers taught one lesson." fully landed). Short B00
   (`ClaudeComposerAsk916`) rendered (exit 0), last frame looked at.
9. **`./art run` 16:9** (`--height 1080`). First attempt: **Gate A failed** on B20: four width `assert`s in the
   scene files (B20, B60; Short B10 twice) fail under Gate A's stand-in text measurement. They became
   shrink-to-fit calls (no-op at render, since real widths were inside the limits). Gates A and W then clean on
   all 10 scenes. Second run: Gates L, A, W, B (strict) clean on all six scenes; Gate V 18/18 BLOCKERs, all
   `edge-bleed` from the burned-in review labels (known false positive). After the B60 change: B60 alone
   re-rendered (Gate B CLEAN), same Gate V result.
10. **`./art run` Short** (`--height 1920`): Gates L, A, W, B clean on all four Manim scenes; Gate V 10/10
    `edge-bleed` (review labels; contact sheet looked at, content inside the frame).
11. **GATE T** (`type_check.py`): 16:9 PASS, Short PASS (first time each).
12. **`./art final`** 16:9 (`--height 2160 --out /home/user/weekly-submission/landscape`), then the Short
    (`--height 3840 --out /home/user/weekly-submission/vertical`): both exit 0, `.verified.json` status `ready`
    (GATE T, then the final frame check inside compile.py). Skin-lint notes (informational): B90 is a Manim
    outro and the Short's B00 is `ClaudeComposerAsk916`, as the brief asks.
13. **Delivery** (video stream copied, two-pass loudnorm I −14 / TP −1 / LRA 11, linear requested; ffmpeg
    chose dynamic mode; AAC 320k; faststart):

    | | master in | delivery out (ebur128) | duration |
    |---|---|---|---|
    | 16:9 | −24.66 LUFS, TP −4.36 | **−14.1 LUFS**, TP −0.9 | 153.38 s master / 153.40 s delivery |
    | Short | −24.38 LUFS, TP −6.06 | **−14.1 LUFS**, TP −0.9 | 56.13 s master / 56.20 s delivery |

    Both inside −14 ± 0.5 LUFS and under 180 s; video-stream MD5 identical between master and delivery.
14. **Looked at** 8 evenly spaced frames of each delivery and the last frame of every beat (16:9: 9, Short: 5):
    no clipping, overlap or wrapped line; every number matches results.json.
15. `description.txt` copied to `/home/user/weekly-submission/FivePapersOneLesson-description.txt`.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | 346ea4e03275cc21571100008c7f563af3ca46ce56047e4fe71d7eb80d8a4e00 |
| code/run.log | 92e53dc3b4f203308d582dde468bcbf07c722cc935ed84f7a2b2028cd9f8609e |
| landscape/five-papers-one-lesson-master.mp4 | 4688ee319b031865bc4eea5f6cd0fdcb9f29627ebed2a67aa0017dff28e51526 |
| landscape/FivePapersOneLesson_BoopeshM.mp4 | 40a4a15d626110e080cd89862875ff5da75bb67c5f5245e109e55f51955cd89f |
| vertical/five-papers-one-lesson-short-master.mp4 | 4898b08b9e8fa94a44779aa42a1157e50b7c06dc79691e71677bf44f7d6dbea2 |
| vertical/FivePapersOneLesson_BoopeshM.mp4 | 535cf3e7817d56537be23b9b1704669730a57665c768db45f071a405beacb5c2 |

## Not verified
- No person has listened to the narration (pronunciation checked with Kokoro's phonemizer only).
- The #446 merge's ancestry to `origin/main` was not re-checked locally on 13 Dec (shallow clone); GitHub's
  PR record was used instead.
- Three of the five main sources and both companion papers remain unread (see FACTCHECK.md).

## 2026-12-18 — date note (New York time)

- Dates written as "13 Dec" in this folder are UTC dates. In New York time the renders and the commit were on
  Saturday 12 Dec (commits d303bb61 at 21:31 EST and 6b12acaf at 21:33 EST), inside the week of 6–12 Dec. The folder
  name keeps its UTC date. The work reached main on Thu 17 Dec, 15:47 EST (pull request #605).

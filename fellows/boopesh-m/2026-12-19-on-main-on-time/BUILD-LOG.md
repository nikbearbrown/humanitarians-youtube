# BUILD-LOG — On Main, On Time (16:9 + Short)

- **Week covered:** 13–19 Dec 2026
- **Built:** 18–19 Dec 2026 (session clock: about 02:20–03:40 UTC 19 Dec = 21:20–22:40 Fri 18 Dec, New York time)

Toolkit: `/home/user/nikbearbrown/brutalist.art` @ `a99b5323` (not modified, not updated; Remotion "BEHIND" notices
ignored). Env: `/opt/brut/bin` (Python 3.13, Manim 0.20.1, kokoro-onnx). The 4 CPUs were shared with another
builder (the STEM video); 4K renders ran one at a time. In `humanitarians-youtube` the only command beyond reads was
`git fetch --depth=400 origin main` (twice; afterwards not shallow). No commit, checkout, reset or stash. The README
index was not edited (left to the requester).

## Done, in order
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full, plus the BUILD-LOGs of `2026-12-13-five-papers-one-lesson`,
   `2026-12-07-backfill-nov-22-28-getting-on-the-record` and `2026-12-07-backfill-nov-29-dec-5-slides-became-required`.
2. **Evidence (read-only).** `gh api` pulls/605 and pulls/650, the merged-PR list (base main) and the main-activity
   record, saved in `code/`. Finding: main's first-parent line was rewired by a local merge on 16 Dec (it jumps
   from 16 Dec back to 7 Dec), so a first-parent walk would count 99 "merged PRs"; the start snapshot comes from
   GitHub's activity record instead (`3950913f`, main after Sat 12 Dec 22:46 EST). PR #650 (this week's report) had
   been merged at 21:22 EST while this build started; main was re-fetched (`ef1e7c91`) and the count runs to
   Fri 18 Dec 21:23 New York time.
3. **`code/week_stats.py`** → `code/results.json` + `code/run.log`. Run twice (here and in a scratch copy),
   byte-identical (`code/determinism.txt`). 47 merged PRs (45 merge commits, 2 one-parent: #496, #630; 41 `pr_merge`
   updates to main); 189 new folders, 183 dated work folders from 42 fellows (51 dated in the week, 132 earlier;
   4 mine); 96 week/report-named folders from 20 fellows; 20 new slides.html from 15 fellows. PR #605: opened
   2026-12-13 01:51 UTC, merged 2026-12-17 20:47:10 UTC = Thu 17 Dec 15:47 EST, 4.79 days, 13 commits, 119 files.
   PR #650: merged Fri 18 Dec 21:22:36 EST.
4. **Beat sheets** from `make_sheet.py` (every number and time asserted; approvals preserved, never written; no
   fellow first name in any narration, checked against every fellow folder on main — this is why the new PM, whose
   first name matches `tanmay-k`, is not named). 16:9: 9 beats, 404 words. Short: 5 beats, 126 words.
5. **Scenes** `scenes.py` (6 Manim) and `short/scenes.py` (4 Manim). Pre-checks: fillcheck.sh (1920×1080 and
   1080×1920) until Clean; Gate A (static), Gate B (layout audit, strict) standalone on every scene. Fixes: B20
   check label colliding with the merged label; footers moved after a shrink-to-fit (fit before positioning);
   B60 STEM card split into two lines (was shrunk to ~22 pt); Gate A "shapes never change" on B30 and Short B30
   (ghost and card share a signature; a growing underline added); Gate B "label on a line" on B20 (full-height
   day separators replaced by ticks on the main line); Short B10 "(backfill)" outside the safe area (moved to its
   own line).
6. **Paperwork** written before rendering (GATE F): FACTCHECK, SHOTLIST, PROMPTS (+ short/), PROOF, FRICTIONAL.
7. **Voice approval.** Not written by this builder. Recorded by the coordinator in both sheets from Boopesh's chat
   answer (reviewed_at 2026-12-19T02:27:26Z, subject `9fbee75c…c85e`); `./art approvals` exited 0 on both sheets
   before audio.
8. **Audio** (am_onyx, speed 1.0; Boopesh → bˈuːpɛʃ, Raman → ɹˈɑːmən): 16:9 B00 14.69 · B10 4.73 → lengthened
   (too short for the hesitant writer to land its correction) and re-voiced 6.07 · B20 18.12 · B30 14.06 · B40 14.02 ·
   B50 21.14 · B60 16.63 · B80 13.68 · B90 6.84 = 125.25 s. Short 8.16 · 10.18 · 10.85 · 8.04 · 5.59 = 42.82 s.
9. **Remotion** one beat per call: B00, B10, B80, Short B00 (all exit 0). Last frames looked at: B10 shows
   "A report counts once it is on main." fully landed; composer lines read cleanly.
10. **`./art run`** 16:9 and Short at 4K: Gates L, A, W, B clean; all slots filled (9/9, 5/5). Gate V review-cut
    BLOCKERs 18/18 and 10/10, all `edge-bleed` (known false positive).
11. **GATE T** first run: 16:9 FAIL on B60 (the INK outline of the "no PM meeting" card fused with its text into one
    blob → overlap) → that card is now filled with an accent stripe; Short FAIL on B90 (the teal pill's counters
    inside "E" read as a 34 px text run) → outlined pill with teal type. Re-rendered those two beats; both PASS.
12. **`./art final`** 16:9 (`--height 2160`), then the Short (`--height 3840`): both exit 0, status `ready`.
    Masters renamed `<slug>-master.mp4` with `.verified.json`.
13. **Delivery** (video stream copied, MD5 identical; two-pass loudnorm I −14 / TP −1 / LRA 11, linear requested;
    AAC 320k, 48 kHz; faststart):

    | | master in | delivery out (ebur128) | duration |
    |---|---|---|---|
    | 16:9 | −24.40 LUFS, TP −3.83 | **−14.2 LUFS**, peak −1.0 | 125.46 s master / 125.50 s delivery |
    | Short | −24.16 LUFS, TP −4.22 | **−14.1 LUFS**, peak −1.0 | 42.92 s master / 43.00 s delivery |
14. **Looked at** 8 evenly spaced frames of each delivery and the last frame of every beat (16:9: 9, Short: 5): no
    clipping, overlap or wrapped line; every number matches results.json.
15. `description.txt` copied to `/home/user/weekly-submission/OnMainOnTime-description.txt`.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | 97e7c82578be9edd0420cf54cd99127087f908fc83a9e91840d9dd48daddbab0 |
| code/run.log | dcf93bb19a421543ed147d28dd31bab0e7f4c1833d4ee6a718e8d2f07712799f |
| landscape/on-main-on-time-master.mp4 | 92058472540cde38bf0c838dce13f48f5574c54b4112355ff1cdaa9664b9e414 |
| landscape/OnMainOnTime_BoopeshM.mp4 | 30984fef46865829ce357284e35304c7c887618e9a94fe9ea72de4d1127a7976 |
| vertical/on-main-on-time-short-master.mp4 | 9addf5afb9b81f0f6e3a68fc2eb767e381276510f9368707e8b3b560500314e6 |
| vertical/OnMainOnTime_BoopeshM.mp4 | 6f8ddb308095e96fe5d42bce1c78397d4c1910a8707a9ed189a8f06cffb087d7 |

## Not verified
- No person has listened to the narration (pronunciation checked with Kokoro's phonemizer only).
- His own-account items (reviews, presentation, no PM meeting) have no file in a repository.
- Repository counts are "so far" (to Fri 18 Dec 21:23 New York); the week ends Sat 19 Dec 23:59.
- The 6–12 Dec report's "Written: 13 Dec" is the UTC date of its first commit (12 Dec 20:51 New York); not edited here.

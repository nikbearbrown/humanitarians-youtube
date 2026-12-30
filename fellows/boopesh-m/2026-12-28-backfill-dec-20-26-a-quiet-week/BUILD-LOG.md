# BUILD-LOG — A Quiet Week, On the Record (16:9 + Short)

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time (session clock about 22:30 UTC 28 Dec – 00:30 UTC 29 Dec = 17:30–19:30
  Mon 28 Dec, New York time)

Toolkit: `/home/user/nikbearbrown/brutalist.art` @ `a99b5323` (not modified, pulled or updated; Remotion "BEHIND"
notices ignored). Env: `/opt/brut/bin` (Python 3.13, Manim 0.20.1, kokoro-onnx), headless-shell Chrome. Three
builders shared 4 CPUs; every heavy step (audio, Remotion, `./art run`, GATE T, `./art final`, loudnorm) held the
shared render lock (`flock …/render.lock`). In `humanitarians-youtube` no git write command was run (no fetch,
commit, checkout, reset, stash or add); only read-only `git log`/`git cat-file`/`git ls-tree` and `gh api`. The
README index was not edited. The 11 modified files in `../2026-12-19-on-main-on-time/` belong to another builder
(the week 10 correction) and were not touched.

## Done, in order
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full, plus the template folder `../2026-12-19-on-main-on-time/`
   (README, BUILD-LOG, make_sheet.py, scenes).
2. **Evidence (read-only).** `gh api`: main's activity record, the merged-PR list (base main), pulls/650,
   pulls/699 and #699's files on main; saved in `code/` (read 28 Dec about 22:40 UTC). Main's first-parent line was
   rewired by a local merge (`7b88ef30`, 25 Dec), and the clone is shallow, so the week's snapshots come from
   GitHub's activity record, not from a first-parent walk. No `git fetch` was run: #699 (merged after the local
   ref `016ac45b`) was checked through `gh api` (its merge commit `c320f4f5`, its files and their blob ids).
3. **`code/week_stats.py`** → `code/results.json` + `code/run.log`. Run twice, byte-identical
   (`code/determinism.txt`). Window Sun 20 Dec 00:00 – Sat 26 Dec 23:59:59 New York. Main changed 43 times (25
   `pr_merge`, 18 `push`); start snapshot `af476cf5`, end `dbf3e390`; the `fellows/boopesh-m` tree id is the same at
   all 44 snapshots (0 changes); 0 PRs of mine merged (last before: #652, Fri 18 Dec 23:14 EST; first after: #698,
   Mon 28 Dec 17:31 EST). 25 merged PRs, all merge commits (per day Sun–Sat 1, 3, 2, 8, 6, 4, 1); 90 dated work
   folders from 30 fellows (38 dated in the week, 52 earlier; plus 1 undated); 19 week/report-named folders from
   14 fellows; 15 new `slides.html` from 12 fellows. #650 merged Fri 18 Dec 9:22 pm EST (inside week 10); #699
   merged Mon 28 Dec 5:34 pm EST (22:34:06 UTC), 2 calendar days after week 11 ended. Own-account values (review
   log rows 51–53: 4 + 2 + 2 = 8 videos; 20 hours; next-week items from the PM email) are in a `STATED` dict,
   marked "(stated by me)".
4. **Beat sheets** from `make_sheet.py`: every number asserted against results.json; B00 must say "backfill",
   "December twentieth to twenty-sixth" and "December twenty-eighth"; no fellow first name in any narration, shot or scene file (checked
   against every fellow folder on main; the PM is "my project manager"; the reviewed videos' makers are not
   named). Approvals preserved, never written. Pronunciations: Boopesh → bˈuːpɛʃ, Kokoro → kˈoʊkəɹoʊ, RAG → ɹˈæɡ.
   16:9: 10 beats, 474 words. Short: 5 beats, 139 words. `./art scenes` library search found no data-bound match
   (recorded in `metadata.library_check`).
5. **Scenes** `scenes.py` (8 Manim: B20–B90) and `short/scenes.py` (4 Manim). Pre-checks on isolated copies at
   1920×1080 / 1080×1920, 8 fps (fill check, Gate A static with `--class`, Gate W `--palette claude`, Gate B
   `--png --curve-strict` / `--portrait`) until clean. Fixes: B40 right-edge bleed (columns moved); B30 crowding
   (cards narrowed, tiles widened); B50 week 10 "after" cells removed (confusing), line markers replaced by ringed
   cells, caption moved inside the safe area, 22 px text raised to 24; B70 arrow touching its text; B80 chips
   replaced; B80 Gate A "shapes never change" (accent underline added); Short B10 overflow; Short B30 low contrast
   (accent card → dark panel with an accent stripe) and text overflow (fit); Short B30 Line coordinates; Short B90
   timing assertion (pulse 0.15 + 0.15 s).
6. **Paperwork** written before audio (GATE F): FACTCHECK (23 rows), short/FACTCHECK (8 rows), SHOTLIST, PROMPTS
   (+ short/), PROOF (9/12), FRICTIONAL, README, description.txt. `factcheck_check.py`: clean on both.
7. **Voice approval.** Not written by this builder. Recorded by the coordinator in both sheets from Boopesh's
   28 Dec chat answer "Yes, approve am_onyx" (reviewed_at 2026-12-28T23:04:37Z, subject `9fbee75c…c85e`);
   `./art approvals` exited 0 on both sheets before audio and again before `./art final`.
8. **Audio** (am_onyx, speed 1.0): 16:9 B00 15.86 · B10 7.42 · B20 14.23 · B30 18.10 · B40 15.31 · B50 16.75 ·
   B60 18.89 · B70 10.03 · B80 21.58 · B90 6.84 = **145.01 s**. Short B00 10.06 · B10 11.76 · B20 9.91 · B30 9.55 ·
   B90 5.59 = **46.87 s**. `make_sheet.py` re-run for measured durations; description chapters timed from them.
9. **Remotion**, one beat per call: B00 (ClaudeComposerAsk), B10 (BrutalistHesitantWriter, "A quiet week can skip
   its report." → "can skip" corrected to "still needs"), Short B00 (ClaudeComposerAsk916). All exit 0; last
   frames looked at (B10's correction fully landed).
10. **`./art run`** 16:9 and Short: Gate L clean; Gate A 8/8 and 4/4 clean; Gate W clean; Gate B 0 errors /
    0 warnings; slots 10/10 and 5/5. Gate V review-cut BLOCKERs 20/20 and 10/10, all `edge-bleed` (known false
    positive from the burned-in review labels); run exit 2 for that reason, as in the template.
11. **GATE T** first runs: 16:9 FAIL on B80 (39 px, then 37 px after a first fix, vs 41 px floor; the serif list
    sampled mid-clip was too small) → list set in SANS 30, standup card and this-week row enlarged; Short FAIL on
    B20 (69 px vs 72 px) → labels shortened to "rows 51–53" at 31 with fit 2.62. Each fixed beat's `manim/<B>.mp4`
    deleted and `./art run` re-run. Final: **PASS on both** (smallest runs: 16:9 45 px on B30 vs 41 px; Short
    82 px on B90 vs 72 px).
12. **`./art final`** 16:9 `--height 2160` → `/home/user/weekly-submission/landscape`, Short `--height 3840` →
    `/home/user/weekly-submission/vertical`: both exit 0, status `ready`, GATE T PASS inside final. Renamed
    `<slug>-master.mp4` with `.verified.json` (whose `output` field still names the pre-rename file). SKIN LINT
    notes (outro not `ClaudeTitleOutro`; Short cold open `ClaudeComposerAsk916`) are the same as the template's.
13. **Delivery** (video stream copied, MD5 identical to the master; two-pass loudnorm I −14 / **TP −1.5** / LRA 11,
    linear requested; AAC 320k requested (ffprobe average about 240k), 48 kHz; faststart, moov before mdat):

    | | master in (ebur128) | delivery out (ebur128) | duration |
    |---|---|---|---|
    | 16:9 3840×2160 | −24.5 LUFS, peak −3.8, LRA 5.7 | **−14.2 LUFS**, peak −1.5, LRA 3.6 | 145.21 s master / 145.30 s delivery |
    | Short 2160×3840 | −24.3 LUFS, peak −6.5, LRA 5.0 | **−14.2 LUFS**, peak −1.5, LRA 4.1 | 47.00 s master / 47.10 s delivery |
14. **Looked at** 8 evenly spaced frames of each delivery and the last frame of every beat (10 + 5): no clipping,
    overlap or wrapped line; every number matches results.json; "my own account" tag shown on the own-account cards.
15. `description.txt` copied to `/home/user/weekly-submission/AQuietWeek-description.txt`.
16. **Clean-up:** `__pycache__` and `layout_audit_frames` removed; renders stay in gitignored folders. Name check
    over every file in the folder: 0 fellow first names.

## Deviations from the brief / template
- B80 is "What's next" (the PM email's next steps), not a "Your turn" beat.
- Delivery true-peak target −1.5 instead of −1: with −1 the measured peak came out −0.9 dBTP; with −1.5 both
  deliveries measure −1.5.
- No `git fetch`; #699 verified via `gh api` (merge commit, file list, blob ids) instead of a local ref.
- Pre-check renders were 1920×1080 / 1080×1920 at 8 fps; only `./art run` / `./art final` rendered at 4K.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | 2cabbdcbd6162c43871fdfaf2a2c3700bdcddb5e18d120ad8db6a7f742bd8d2d |
| code/run.log | 4d84137b06f91c6d17ebb9e23cba2ccd0d70e4a0b685b6aae0adb0eaa9a01481 |
| landscape/a-quiet-week-master.mp4 (145.21 s) | 1fa199a209a379dc52cd78820de58f683a604c5cf58a8d14d86eee08105f28fd |
| landscape/AQuietWeek_BoopeshM.mp4 (145.30 s) | 52719b92b47c75effaf5b7a9ba6c9460500f09a02f6ed53aabbc5d71a6b82fdb |
| vertical/a-quiet-week-short-master.mp4 (47.00 s) | aad9c80757c46b527f992ece82f5a11bfeb88e965f16d669ba1578730d90dcc0 |
| vertical/AQuietWeek_BoopeshM.mp4 (47.10 s) | 081ccbbce823693902e2ecc3072c2a17e3879ff67fe855892474f9cd881ba138 |

## Not verified
- No person has listened to the narration (pronunciation checked with Kokoro's phonemizer only).
- Own-account items (review log rows 51–53 and their video counts and verdict; 20 hours; no PM meeting; slides
  not presented; Christmas week) — the review log Google Sheet was not read by this build.
- The PM email's next steps (Monday 11 AM Eastern standup from 4 Jan, 28 Dec postponed, under 200 words, four
  sections, intro call) come from Boopesh's account of that email, not from a file.
- Repository counts depend on GitHub's activity record for main; the local clone is shallow and its first-parent
  line is rewired, so they could not be cross-checked by a first-parent walk.
- The files are not uploaded to Drive; the README's Drive links are blank until Boopesh uploads them.

## 28 Dec 2026 (New York time) — re-render: the 28 Dec date removed from the video

re-render 28 Dec: the 28 Dec date removed from the video at Boopesh's request; recorded here and in README.
Session clock about 00:35–01:20 UTC 29 Dec = 19:35–20:20 Mon 28 Dec, New York time. Same toolkit (`a99b5323`,
untouched), same results.json (hash unchanged; no number changed), render lock held for every heavy step, no git
write command.

**What changed in the video (and only that):**
- Narration — 16:9 B00 drops "made on December twenty-eighth, after the week ended" (keeps "a backfill … for
  December twentieth to twenty-sixth"); B40 drops "These two videos were built on December twenty-eighth, after
  the build machine was reset…" (keeps "No video was made during the week."); B50 "reached main on Monday,
  December twenty-eighth, at five thirty-four in the afternoon, two days after the week ended" → "reached main
  after the week ended"; B80 "from my project manager's email of December twenty-eighth" → "from my project
  manager's email". Short B00 drops "made on December twenty-eighth"; Short B10 "on Monday, December
  twenty-eighth, two days after the week ended" → "after the week ended". ("two days after" was dropped with the
  date, since it pins the day.)
- On screen — B00/Short B00 composer line "week 11 report on main · Mon 28 Dec, 5:34 pm (#699)" → "· after the
  week (#699)"; B10 context card "Built: Mon 28 Dec 2026 (backfill)" → "Backfill: for week 11"; B40 teal "Built
  Mon 28 Dec 2026 …" card removed (three cards enlarged to fill); B50 week 11 strip: the two dated cells after
  the week → one undated "after" cell, ringed, label "#699 · after the week ended", subtitle "Inside the week,
  and after it"; B80 kicker drops ", 28 DEC" and the "(28 Dec postponed: holiday)" line; B90 credit → "Backfill ·
  week covered 20–26 Dec 2026"; Short B10 "Mon 28 Dec, 5:34 pm" → "after the week ended"; Short B90 "built Mon 28
  Dec 2026" line removed.
- description.txt / short/description.txt: "Built: 28 Dec" line, "made on 28 Dec", the B40 sentence, the #699
  date/time and "of 28 Dec" removed; chapters re-timed (0:00, 0:13, 0:20, 0:35, 0:53, 1:03, 1:16, 1:35, 1:45,
  2:05). Copied to `/home/user/weekly-submission/AQuietWeek-description.txt`.
- Records kept true: README/BUILD-LOG/FACTCHECK/PROOF/FRICTIONAL and beat-sheet metadata keep the real dates.
  FACTCHECK rows 1, 9, 10, 12, 20 (+ short rows 1, 4), SHOTLIST rows and PROOF row 13 reworded to describe what
  the video now says. `make_sheet.py`: B00 assert no longer requires "December twenty-eighth"; new `NO_28` assert
  over every narration, shot/props, visual_intent and the scene files' non-comment text.

**Rebuild:** `./art approvals` exit 0 on both before audio, before `./art final` (voice subject depends only on
engine + voice; approval preserved, not written). Audio regenerated (am_onyx, 1.0): 16:9 B00 13.54 · B40 9.91 ·
B50 13.06 · B80 20.64 → total **132.66 s**; Short B00 8.47 · B10 9.79 → total **43.31 s**. make_sheet.py re-run.
Pre-checks (isolated copies, 1920×1080 / 1080×1920): Gate A, W, B clean on B40/B50/B80/B90 and Short B10/B90
(B40 first had 2 safe-area warnings for the right-hand labels → cards narrowed/moved); fill check BLOCKER 0.
Remotion re-rendered (one per call, `--force`): B00, B10, Short B00; last frames looked at. Manim B40, B50, B80,
B90, Short B10, B90 deleted and re-rendered by `./art run`. `./art run`: Gate L clean, Gate A/W clean, Gate B
0 errors/0 warnings, slots 10/10 and 5/5; Gate V review cut 20/20 and 10/10 `edge-bleed` BLOCKERs (known
burned-label false positive; run exit 2 as before). GATE T **PASS** both (smallest runs 16:9 45 px B30 vs 41;
Short 82 px B90 vs 72). `./art final` both exit 0, status `ready`; masters renamed `-master`.
Delivery (video stream copied, video MD5 identical to master; two-pass loudnorm I −14 / TP −1.5 / LRA 11):

| | master (ebur128) | delivery (ebur128) | duration |
|---|---|---|---|
| 16:9 3840×2160 | −24.4 LUFS, peak −3.8, LRA 5.5 | **−14.2 LUFS**, peak −1.4, LRA 3.5 | 132.88 s master / 132.90 s delivery |
| Short 2160×3840 | −24.1 LUFS, peak −6.6, LRA 4.8 | **−14.2 LUFS**, peak −1.4, LRA 3.9 | 43.42 s master / 43.50 s delivery |

Looked at 8 evenly spaced frames of each delivery and the last frame of every beat: no clipping, overlap or
wrapped line; no 28 Dec anywhere; numbers match results.json.

| File (re-render) | SHA-256 |
|---|---|
| landscape/a-quiet-week-master.mp4 (132.88 s) | 32df59e0befb10472539a41ebe9022a4ef630daa9cd7bc5044e3a1681640bea6 |
| landscape/AQuietWeek_BoopeshM.mp4 (132.90 s) | 3c529a849f864d22cffe636411a79f7322634ad64344a7b19e2de0b10f0c52be |
| vertical/a-quiet-week-short-master.mp4 (43.42 s) | 7712620f8de3e5317f89ad0cb9019ce4349fe15668d116f8e9c2d19bdd46555a |
| vertical/AQuietWeek_BoopeshM.mp4 (43.50 s) | 6a3782f6de920e29ed62a7f2a5c155bc1a297382beff1c142133137f75fc7df7 |

The hashes table above (first build) is superseded by this one. Not verified: as before; additionally no person has
listened to the four re-voiced 16:9 beats or the two Short beats.

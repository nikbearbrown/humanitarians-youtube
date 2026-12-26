**Project:** Madison
**Project manager:** Komal

# Weekly Report: week of December 11, 2026

**Period covered:** December 5 – 11, 2026 (the hand test ran on December 14; both reels finished December 14)  
**Backfilled:** added to the Fellows folder on December 18, 2026. Written December 14, not submitted until now.

## Click Every Button

**Fellow:** Sai Nikhil Kunapareddy
**App:** [Gavia](https://github.com/nikhil-kunapareddy/gavia) 0.7.0, the free offline loon app ([release v0.7.0](https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.7.0)), at `aba90fa` (0.7.0 plus the serde_json 1.0.157 security bump)

| | |
|---|---|
| This week's reel | *Click Every Button*, 1:54, 4K 16:9 · [DESCRIPTION.md](DESCRIPTION.md) · [beat_sheet.json](beat_sheet.json) |
| Fact check | [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md) |
| Evidence | [evidence/](evidence/): the checklist, the scripts and their raw output |
| Slides | [click-every-button-2026-12-11-slides.html](click-every-button-2026-12-11-slides.html) |
| Also this week | [Replay Before You Switch](../2026-12-11-replay-before-you-switch/) (Netflix's replay testing) |
| Last week | [Test It Before Apple Does](../2026-12-04-test-it-before-apple-does/) (speed and App Store rules) |

---

## Summary

This week I tested every feature of Gavia 0.7.0 before people rely on it, in two halves: by hand in the
real app, and with every automated suite in the repository.

- **By hand:** 67 features in 8 areas, driven through the real app window (clicks, keys, the Mac's own
  file dialogs), with files, database rows and the log checked on disk after each step.
- **Result:** 56 passed, 3 worked with a caveat, 2 failed, and 6 need a person or a newer release.
- **Two failures:** Vegnet calls open water "common reed" (43% and 30%), and "Use default" puts the
  library one folder too deep when Finder has left a `.DS_Store` behind. I reproduced the second in code.
- **Automated:** all 15 suites pass, re-run on a fresh copy: 340 interface tests and 165 Rust tests,
  including parity with the Python pipeline the app replaced.
- **The reel:** a 1:54 explainer of all of this, built in brutalist.art with no paid services. Every screen
  in it is Gavia's own interface showing the real output of its own models.

---

## Work completed

### 1. The hand test

Checklist: [evidence/Gavia-test-checklist-2026-12-14.xlsx](evidence/Gavia-test-checklist-2026-12-14.xlsx)
(Summary, Checklist, Issues, Automated). Counted from its cells by [evidence/tally.py](evidence/tally.py) →
[tally.out](evidence/tally.out).

| Area | Features | Pass | Partial | Fail | Not tested |
|---|---|---|---|---|---|
| App shell | 8 | 6 | 1 | | 1 |
| Check an image | 13 | 12 | 1 | | |
| Invasive plants | 4 | 3 | | 1 | |
| Batch | 11 | 10 | | | 1 |
| Check an audio | 12 | 10 | 1 | | 1 |
| Previous checks | 6 | 5 | | | 1 |
| Settings | 11 | 9 | | 1 | 1 |
| Updates | 2 | 1 | | | 1 |
| **Total** | **67** | **56** | **3** | **2** | **6** |

The checklist's headline, "ticked off", is (56 + 3 + 2) / 67 ≈ 91%. It counts the failures as tested.
Passed alone is 56 / 67 ≈ 84%.

**Not tested (6):** drag and drop of photos and of recordings, the update banner (needs a release newer
than 0.7.0), the narrow-window menu (the 960 px minimum window never reaches its 680 px breakpoint), the
empty-state button, and the `GAVIA_DATA_DIR` lock. Each is covered by a unit test.

### 2. Issues found

| # | Severity | Problem | Suggested fix |
|---|---|---|---|
| 1 | Medium | "Use default" puts the library in `~/Library/Gavia/Gavia` and Settings still says it isn't the default | Treat a folder holding only `.DS_Store` / `.localized` / `Thumbs.db` / `desktop.ini` as empty (`is_empty`, `remove_library`), with a test |
| 2 | Medium (model) | Vegnet calls open water "Common reed" (43%, 30%) on the bundled drone photo | Add open-water negatives to Vegnet's training, or raise its 0.25 threshold after measuring with `evaluate` |
| 3 | Low | Model menu ignores arrow keys after a mouse click (WebKit doesn't focus clicked buttons) | Focus the button when the menu opens (`ModelPicker.tsx`) |
| 4 | Low | Audio player says "can't be played here" after the source file is deleted | Reword to "the file has moved", or keep small recordings in memory |
| 5 | Nit | A new page keeps the previous page's scroll position | `window.scrollTo(0, 0)` in `navigate()` |
| 6 | Nit | Broken-image icon in the preview of an unreadable photo | A neutral placeholder on `onError` |

**Issue #1, reproduced:** [evidence/storage_nest.rs](evidence/storage_nest.rs) →
[storage_nest.out](evidence/storage_nest.out). `storage::resolve_destination` on an empty default folder
returns that folder. With only a `.DS_Store` in it, it returns `<default>/Gavia`.

### 3. Re-measured for the reel

- **Automated suites:** [evidence/run_suites.sh](evidence/run_suites.sh) →
  [run_suites.out](evidence/run_suites.out). The checklist's 15 commands on a fresh clone: 15 / 15 pass, vitest
  340 / 340, cargo 165 passed and 0 failed. Both parity tests ran on the real loonet data.
- **Model output on every sample file:** [evidence/wire_json.rs](evidence/wire_json.rs) →
  [wire_json.out](evidence/wire_json.out), Gavia's own `Service` with default settings. It matches the
  checklist row for row: lily pads 1 loon (85%), the four-photo batch 1 · 75%, 2 · 84%, none, 1 · 85%,
  yellow flag iris 95% + 48%, loon calls at 0:00–0:06 (84%) and 0:12–0:18 (89%), drone photo + Vegnet
  "Common reed" 43% and 30%.

### 4. The reel

*Click Every Button*: 10 beats, 1:54, 3840 × 2160, narrated with Kokoro TTS (`am_onyx`, local and free).
It covers how the test was done, the count, what worked, "ticked off is not passed", the two failures,
the automated re-run, a verdict and a Your Turn prompt. Three image beats show Gavia 0.7.0's own screens
with real model output, the checklist's rows in its own colours, and a diagram of Issue #1. Every number
is read from the evidence files and asserted by the build script before rendering
([FACTCHECK.md](FACTCHECK.md)).

---

## Next steps

| Item | Why |
|---|---|
| Fix Issue #1 (`.DS_Store` makes the default folder "not empty") | Anyone who opens the folder in Finder and moves storage away and back gets a nested library |
| Measure Vegnet on open-water photos, then retrain with negatives or raise its threshold | Weak boxes over water pass the 0.25 cut-off |
| Small fixes: focus the model menu, reset scroll on page change | Issues #3 and #5, one line each |
| Try the six untested rows by hand (drag and drop, the update banner after 0.7.1) | Tools couldn't drive them |

---

## Links

- Gavia: https://github.com/nikhil-kunapareddy/gavia
- Gavia 0.7.0 release: https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.7.0
- serde_json advisories fix: https://github.com/nikhil-kunapareddy/gavia/pull/44

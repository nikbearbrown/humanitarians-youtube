# BUILD-LOG — Fixing the Agent's Mistakes and Testing It Again

AI Debt Tracker, week 9 · Om Mali · 2026-12-11
Toolkit: brutalist.art (branch `windows-setup`) · Remotion 4.0.535 · Kokoro `am_onyx` · **$0.00**

## Delivery

| | file | size |
|---|---|---|
| 16:9 | `Mycroft_OmMali_11_12_2026.mp4` | 3840 x 2160 · GATE T PASS · GATE V 0/0 |
| 9:16 | `vertical/Mycroft_OmMali_11_12_2026.mp4` | 2160 x 3840 · GATE T PASS · GATE V 0/0 |

Runtime 3:18.6 (narration 198.57 s + 0.00 s lead). Audio is the master clock:
Kokoro MP3s were measured with ffprobe and their durations written into each
shot's Remotion props. Timing was never set by hand.

## Figure -> beat map

The author's four figure pairs were NOT used as images. Every number in them was
typed once into `figdata.json` and drawn as a live Remotion scene, so the figure
and the frame cannot drift apart.

| beat | composition | from | carries |
|---|---|---|---|
| B00 | ClaudeComposerAsk | narration_script.md | the week's ask |
| B01 | W9Fixes | adt-w9-fixes | 5 causes, P73 accented |
| B02 | W9Dev | adt-w9-dev | 95 practice quarters, v2 96.2% |
| B03 | W9Freeze | report.md | 53 files, 400/400, 0 crashes |
| B04 | W9Test | adt-w9-test | the gain and the floor, one signed scale |
| B05 | W9Groups | report.md | AI-25 vs other-75 |
| B06 | W9Gains | adt-w9-gains | 7 companies, 195 bonds |
| B07 | W9Scope | report.md | the Hertz scope call |
| B08 | W9Limits | FRICTIONAL.md | gate CLEARED, what is still open |
| B09 | ClaudeVerdictArtifact | report.md | five findings |
| B10 | ClaudeComposerAsk | narration_script.md | your turn |
| B11 | ClaudeTitleOutro | toolkit | channel outro |

## What the gates caught that review had not

GATE T found three real defects after GATE V was already green:

1. **Terracotta body text on cream is 2.74:1** against a 4.5:1 floor. Six sites.
   Fixed by removing the accent from TYPE, not by exempting it: hot-row labels,
   bar value labels (the `Bar` component passed the bar's own fill through to its
   number), the B01 caveat line, and the B08 gate token. Emphasis is now carried
   by weight, plates and a 3 px rule -- all of which survive a colour-blind
   viewer, which the hue never did.
2. **B04 carried a 29-word paragraph** (SHOW-LESS 8.5 caps a card at 12). Its
   precision figures duplicated B07, which is the cost beat; only the population
   caveat belongs on B04. Now 11 words. B05's note likewise, 18 -> 9.
3. A silent one: re-running `build_beat_sheet.py` rewrites the sheet WITHOUT
   `durationInSeconds`, so every scene would have rendered against the 20 s
   `calculateMetadata` default instead of the measured narration. Caught before
   the render. **Always re-run `lock_durations.py` after `build_beat_sheet.py`.**

## Two changes made to the gate itself (approved by the author, 2026-12-11)

Both in `runtime/scripts/type_check.py`, both uncommitted.

1. **`effective_h = min(img.width, img.height)`** (was `fh`). `MIN_SIZE_PCT` was
   fitted against a 2160-tall 16:9 frame (41 px). Measuring a 3840-tall 9:16
   frame by its HEIGHT demanded 72 px of physically identical type. The evidence
   that this is calibration and not strictness: the toolkit's own locked
   `ClaudeTitleOutro` bookend fails it at 54 px. No-op for 16:9, where
   `min(w, h)` is already `h`.
2. **`W9Fixes` / `W9Groups` added to `STRUCTURAL_TERRACOTTA_PATTERNS`.** Measured
   on the rendered frames, the only terracotta blobs 8.3 classes as text runs are
   two bar FILLS (953x107, 775x107) on W9Groups and one 101x59 PILL on W9Fixes --
   a filled plate whose label is cream on terracotta and so passes WCAG outright.
   Same class as the finance 10-K and gauge entries already in that set. The
   accent-coloured TEXT in those scenes was removed rather than exempted.
   W9Scope was added on the same evidence (one 819x59 bar fill) after the 9:16 run.

## Not done, and why

- **Never published.** Masters stay in this folder. Nothing was uploaded.
- **Nothing committed** in either repo.
- **Remotion is behind**: 4.0.535 installed, 4.0.549 latest. Upgrading is a
  toolkit-wide change affecting every reel, so it was left for the author.
- **Weeks 3-8 are not currently re-renderable**: their `W8*`/`W3*` scenes are
  absent from `runtime/remotion/src`, and their sheets carry
  `voice_policy: persistent-fellow-selected`, which makes `validate_project`
  refuse B04 as a source report and demands a `professor_notes` approval.

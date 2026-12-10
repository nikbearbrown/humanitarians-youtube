# BUILD-LOG — freezing-v1-and-running-the-dev-window-unattended

AI Debt Tracker, week 7. Built with `brutalist.art`, skill `ai-explainer`, channel `claude-hai`.
Fellow Tier: Kokoro TTS local, Remotion, ffmpeg. **Total spend $0.00.**

| | |
|---|---|
| Master (16:9) | `Mycroft_OmMali_27_11_2026.mp4` — 3840×2160, 24fps, 229.34s (3:49.3) |
| Master (9:16) | `vertical/Mycroft_OmMali_27_11_2026.mp4` — 2160×3840, 24fps, 229.34s |
| Beats | 12 · all Remotion · zero slates |
| Script | 767 words · 8 body beats at 63–72 words (band 45–72) |
| Voice | Kokoro `am_onyx` — the fellow's persistent voice across the series |
| Gate P | `VERDICT: PASS` — signed Om Mali, 2026-11-27 |

Both cuts share the **same** mp3s, byte for byte. Audio was never regenerated for the
vertical cut, and was never regenerated after the first lock: every fix in this build was
display-only, and the duration table is identical before and after.

---

## Figure-to-beat map

The author's four figures live in `pantry/`. All 16 bars across them were recomputed as
ratios and had to agree with their printed fractions before any value was accepted.

| Author's figure | Beat | What the beat rebuilds it as |
|---|---|---|
| `adt-w7-opening.svg` | **B01** | Two before/after **pairs** on their own scales, each bar labelled by week, plus the three code fixes with their defect ids |
| `adt-w7-unattended.svg` | **B03** | Three **count tracks** that all but fill — the middle one visibly does not |
| `adt-w7-accuracy.svg` | **B05** | **Six bars**, three rows × two metrics, one scale per metric |
| `adt-w7-questions.svg` | **B07** | **One split track** divided settled / still open, plus two stat figures |
| — (derived, `docs/v1_run.md`) | **B06** | Three **ranges on a signed scale**, crossing a drawn zero |

REBUILD LAW: every figure is rebuilt natively in Remotion. No pantry PNG is used as media,
and none was copied into `images/`.

Beats with no figure behind them: B02 (the freeze manifest), B04 (the refused record),
B08 (limits + gate), and the four bookends B00 / B09 / B10 / B11.

---

## What the reel refuses to say

The framing assertion has **two halves and both are enforced**:

1. v1's recall really is lower than week 6's — 85.8% against 90.1%.
2. Every paired interval still contains zero — recall −20.6 to +10.0, precision −5.5 to
   +0.9, recall against B0 −19.1 to +5.9.

So the honest sentence is **"no difference shown"**, never "worse" and never "better". If
any interval ever stopped crossing zero, the build fails — because B05 and B06 would then
be entitled to a claim this reel does not make.

Five denominators run through the week (95 episodes · 94 reports read · 76 gradable on
total debt · 45 graded bond by bond · 79 graded on end-of-quarter total debt) and **two
measures share a name**. B01's *Opening* total debt within 2% (of 76) and B05's
*End-of-quarter* total debt within 2% (of 79) are different things. The build asserts their
denominators differ **and** their labels differ.

Week 6's oracle start is on **no frame**, per `narration_script.md`.

---

## Scene source

`runtime/remotion/src/FreezingV1.tsx` — eight reel-local components, registered twice in
`Root.tsx` (1920×1080 and 1080×1920 under the `916` name):

```
W7Reader  W7Freeze  W7Unattended  W7Refused  W7Compare  W7Interval  W7Questions  W7Limits
```

These ids deliberately avoid `W7Bluf / W7Checks / W7Crash / W7Evidence / W7Factor /
W7Panel / W7Tolerance / W7Verdicts` — the Private AI Valuation series already owns those,
and **a composition id collision is silent**. The file imports nothing from the weeks 0–6
reel files, by series convention, so every earlier signed master stays re-renderable.

Dual orientation is **re-layout, never a crop**: one component, two registrations, with a
`f(landscape, portrait)` helper and per-orientation column budgets.

---

## QC — seventeen defects found by reading frames

GATE V reported **0 BLOCKER**. Every defect below was found by looking at frames at ~0.95
of each beat's duration and comparing ink fraction across sibling beats — none of them is
a thing GATE V can see.

| # | Beat | Defect |
|---|---|---|
| 1 | B03 | Subtitle repeated the title's opening phrase verbatim |
| 2 | B06 | Spark, title and verdict said the same thing three times |
| 3 | **B04** | **The `=` asserted false arithmetic** — 72.3 − 183.5 is −111.2, not the recorded −111.16. Changed to `→`; the stack derives, it does not equate |
| 4 | B04 | Hyphen where the display figure needed a true minus |
| 5 | **B01** | **`beforeLabel` / `afterLabel` were accepted by the schema and never rendered** — two unlabelled bars per pair. Week legend column added |
| 6 | B01 | Subtitle said "the same 94 … the same ones as week 6" |
| 7 | B08 | Overflow: the footnote collided with the HUMANITARIANS AI wordmark |
| 8 | B08 | Row 4 ran on with no sentence boundary |
| 9 | B08 | Row 1 was redundant |
| 10 | B07 | "P65 A $2,000…" ran a defect id into its own sentence |
| 11 | **B08** | **Half-fix caught on re-render** — row 1 still doubled because the string was edited but the concatenation that re-appended the caveat was left |
| 12 | **B00/B06/B09** | **Two different characters for one operator** — B09 put a true minus (item 4) and ASCII hyphens (item 5) on the same frame. Fixed at the `pts()` formatter, which feeds only drawn text, never narration |
| 13 | B08 | A limit sentence began lowercase |
| 14 | B08 | One curly apostrophe among straight ones |
| 15 | B08 | One NEXT item carried a full stop its siblings did not |
| 16 | **B07** | **A figure stated beside its own complement** — "32% — most are not caught". 32% is the share that *was* caught. Now "32% flagged — most are not caught" |
| 17 | **B09 (9:16)** | **The minus broke away from its figure** — in the narrow portrait column the line wrapped after U+2212, leaving `total debt −` at a line end on the one frame whose argument is that the number is negative. Bound with U+2060 WORD JOINER |

Defect 3 is the one worth remembering: the beat was designed as a stack *precisely* to avoid
claiming exactness, the code comment said so, and an `=` was passed anyway.

### What GATE V could not see, this week

Added to the running list: **two correct strings that are wrong beside each other**, **a
derivation that asserts arithmetic false at the stated precision**, **a prop accepted by the
schema but never rendered by the component**, and **one operator drawn with two different
characters on a single frame**.

B06 was also reported `low-contrast 0.29 < 0.30`. The frame was read rather than waived: the
text is full-contrast ink, and the gate was averaging the large pale interval fills. The
fills were lifted from 0.22/0.34 to 0.30/0.42 — which clears the floor honestly and reads
better — while the end caps and point ticks stay full weight, so the hierarchy is unchanged.

---

## Reproduce

```bash
cd <brutalist.art>
export PATH="$PWD/.venv/Scripts:$PATH"
REEL=".../2026-11-27-Freezing-v1-and-running-the-dev-window-unattended"

python build_beat_sheet.py --check          # assertions only, writes nothing
python build_beat_sheet.py                  # regenerates beat_sheet.json
python runtime/scripts/generate_audio_kokoro.py "$REEL"
python lock_durations.py beat_sheet.json
python make_vertical.py

python runtime/scripts/remotion_scenes.py "$REEL" --force
python runtime/scripts/remotion_scenes.py "$REEL/vertical" --force

./art run "$REEL"
./art run "$REEL/vertical" --height 3840

python runtime/qc/final_frame_check.py "$REEL" --mp4 <the exact master>
python runtime/qc/final_frame_check.py "$REEL/vertical" --mp4 <the 916 master>
```

Two traps, both of which have cost a full cycle before:

- **`--force` after any scene edit.** Without it `remotion_scenes.py` prints
  `filled already (skip)` and GATE V re-grades the stale video and calls it clean.
- **Do not pass `--scale=2`.** It is hardcoded inside `remotion_scenes.py`; on the command
  line it is an argparse error. 4K is automatic. Beat intermediates render at 30fps and
  `./art run` normalises the master to 24.

`--only` takes a single beat id, not a list.

---

## Not touched

`README.md`, `FRICTIONAL.md` and `narration_script.md` are the author's, written before this
build. `description-source.txt` preserves the author's description as received;
`description.txt` adds exactly one build-provenance paragraph (11 lines, 0 removed, LF
throughout) and changes nothing else.

**Never published.** Both masters stay in this folder.

---

## Delivered

```
Mycroft_OmMali_27_11_2026.mp4                                  3840x2160  24fps  229.34s
freezing-v1-and-running-the-dev-window-unattended-slate.mp4    review cut, beat ids + timecode
vertical/Mycroft_OmMali_27_11_2026.mp4                         2160x3840  24fps  229.34s
vertical/freezing-...-916-slate.mp4                            review cut
mp4/                                                           mirror of all four
```

Both masters take the same Friday-dated filename, as every episode in this series does.
`_qc/REPORT.md` in both folders: **0 BLOCKER, 0 MAJOR**, graded with `--mp4` pointed at the
exact file being delivered.

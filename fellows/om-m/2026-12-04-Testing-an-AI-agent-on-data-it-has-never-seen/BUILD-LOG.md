# BUILD-LOG — testing-an-ai-agent-on-data-it-has-never-seen

AI Debt Tracker, week 8. Built with `brutalist.art`, skill `ai-explainer`, channel `claude-hai`.
Fellow Tier: Kokoro TTS local, Remotion, ffmpeg. **Total spend $0.00.**

| | |
|---|---|
| Master (16:9) | `Mycroft_OmMali_04_12_2026.mp4` — 3840×2160, 24fps |
| Master (9:16) | `vertical/Mycroft_OmMali_04_12_2026.mp4` — 2160×3840, 24fps |
| Beats | 12 · all Remotion · zero slates |
| Script | 655 words · 8 body beats at 52–60 words (band 45–72) |
| Voice | Kokoro `am_onyx` — the fellow's persistent voice across the series |
| Greeting | **Labas** (Lithuanian) — the last entry in the rotation weeks 0–7 had not used |
| Gate P | `VERDICT: PASS` — signed Om Mali, 2026-12-04 |

Both cuts share the **same** mp3s, byte for byte — verified by comparing all twelve after
the final render. Audio was generated once and never regenerated: every fix below was
display-only, and the duration table is identical before and after.

---

## The week this reel inverts

Weeks 2 to 7 all ended in the same place. The paired interval crossed zero, and the only
honest sentence was *"no difference shown"*. The house rule was that a point estimate must
never be reported without the interval that dissolves it.

**Week 8 is the first time the interval does not dissolve it.** v1 − B0 on recall is −17.8
points, −22.8 to −13.2, clear of zero. So the reel is entitled to say the tracker lost, and
B03 says it plainly. The rule has not changed; for once it points the other way.

The entitlement stops at one subgroup, and B06 is built around that. On the 25 AI companies
the paired difference is −6.3 (−18.5 to +5.2), which does contain zero, so there the
sentence goes back to "no difference shown". **B06 draws two verdict chips and they say
different things.** A reel that said the tracker fails everywhere would be overclaiming by
exactly those 25 companies.

Both halves are build assertions. `FL_LOSS["hi"] < 0` and `G_AI["lo"] < 0 < G_AI["hi"]`. If
either stopped holding, the build fails before a frame renders.

---

## Figure-to-beat map

The author's four figures live in `pantry/`. All 16 bars across them were recomputed as
ratios from their own SVG geometry and had to agree with their printed values before any
number was accepted.

| Author's figure | Beat | What the beat rebuilds it as |
|---|---|---|
| `adt-w8-once.svg` | **B01** | Three **count tracks**, plus the run drawn as a length of time split into three sessions by two stop markers |
| `adt-w8-results.svg` | **B02** | The **complete results table** — four systems, three columns, three different denominators |
| — (derived, `docs/test_results.md`) | **B03** | Two **ranges on a signed scale**, neither crossing a drawn zero |
| `adt-w8-where.svg` | **B04** | **Five cause bars on one scale**, set by the largest cause |
| — (derived, script notes) | **B05** | One **record card with an empty field**, and the two fates it produces |
| `adt-w8-groups.svg` | **B06** | **Four bars in two pairs**, each with its own interval and its own verdict |
| `adt-w8-groups.svg` (foot) | **B07** | The deficit drawn as the **scale**, and the two ablations as slivers against it |

REBUILD LAW: every figure is rebuilt natively in Remotion. No pantry PNG is used as media,
and none was copied into `images/`.

Beats with no figure behind them: B08 (limits + gate) and the four bookends B00 / B09 /
B10 / B11.

---

## What the reel refuses to say

- **That the tracker fails everywhere.** The AI-25 interval crosses zero.
- **That the oracle start is a result.** A4's starting ledger is borrowed from the answer
  key. It is not a system anyone could run, and the build asserts its note says so on every
  frame that shows it.
- **That 47 + 43 + 185 is 276.** It is 275. The three session lengths are rounded to the
  minute, so B01 draws them as proportional widths with the total on a separate line. An
  equals sign here would assert arithmetic the source does not support.
- **That 400, 329 and 358 are the same population.** The run is 400 quarters; 329 are
  graded bond by bond; 358 are gradable on total debt. Each column head on B02 carries its
  own, and the build asserts all three differ.
- **Anything about a specific Mastercard bond.** See defect 1.

Two numbers are deliberately on **no frame**: the v1 − B1 paired difference (the mirror of
the A4 gap to one decimal, see FACTCHECK row 19) and week 7's development recall (recorded
two different ways across two files, FACTCHECK row 37).

---

## Scene source

`runtime/remotion/src/TestingOnUnseenData.tsx` — eight reel-local components, registered
twice in `Root.tsx` (1920×1080 and 1080×1920 under the `916` name):

```
W8Once  W8Table  W8Floor  W8Causes  W8Pairing  W8Groups  W8NoHelp  W8Limits
```

These ids deliberately avoid `W8Bluf / W8Remark / W8ByCompany / W8Dispersion / W8Window /
W8Propagation / W8Caveat / W8Guards` — the Private AI Valuation series already owns those,
and **a composition id collision is silent**. The file imports nothing from the weeks 0–7
reel files, by series convention, so every earlier signed master stays re-renderable.

Dual orientation is **re-layout, never a crop**: one component, two registrations, with a
`f(landscape, portrait)` helper and per-orientation column budgets. B02 is the clearest
case — a four-column table in landscape, one card per system in portrait.

---

## The script's word target

`narration_script.md` sets a target of **312 spoken words over six sections**. This reel
runs **655 words over twelve beats**, and that is a deliberate departure worth stating.

The series format — COLD OPEN, eight body beats, verdict, handoff, outro — cannot carry
the week's evidence in 312 words; eight body beats at the band's floor is already 400. So
the reel keeps the structure the author has accepted for seven weeks and spends as few
words per beat as the evidence allows: every body beat sits at **52–60 words, the bottom
of the 45–72 band**, against week 7's 63–72. That is the closest this chassis gets to the
stated target without dropping a beat.

If the target is the firmer constraint, the structural change is to cut B07 and fold the
ablations into B08's limits — one beat, about 55 words. Say the word.

---

## QC — defects found by reading frames

GATE V reported **0 BLOCKER**. Every defect below was found by looking at frames at ~0.95
of each beat's duration and comparing ink fraction across sibling beats — none of them is
a thing GATE V can see.

| # | Beat | Defect |
|---|---|---|
| 1 | **B05** | **A FABRICATED FIGURE ON A FRAME.** The bond card quoted a coupon of 3.375% and a principal of $1,000 m. No source gives either: the author's files say only that all 24 Mastercard bonds were found with their coupons and amounts, and none with a year. The card now shows **which fields were filled**, never what was in them, and `figdata.json` carries a note saying why. |
| 2 | B04 | "1,529 of 4,700 bonds **of the bonds** in all 400 opening ledgers" — a duplicated clause from composing the line out of two data fields |
| 3 | **B09** | **A heading that its own next clause withdrew** — "IT HOLDS ON THE COMPANIES IT WAS BUILT ON", followed by "crosses zero, no difference shown". Nothing is shown to hold. Now "WHERE IT IS NOT SHOWN TO LOSE" |
| 4 | **B02** | **The title counted rows that are not there** — "v1 against three baselines" over a table showing two. B2 is a labelled foot line, not a row. Now "two baselines" |
| 5 | **B01** | **The frame named an element the viewer cannot find** — "2 × out of memory — the gaps above", pointing at 16px of ordinary spacing. The stops are now drawn as accent rules, and the caption names them |
| 6 | B01 | The headline and the strip label both read "276 minutes / 3 sessions" — the same fact twice in consecutive lines |
| 7 | B01 | The spark ("You only get to look once") restated the title ("opened once") |
| 8 | B02 | The spark restated the verdict verbatim — "last on every column", twice |
| 9 | B03 | The spark said "**This one** does not cross zero" over a frame showing **two** intervals, neither of which does |
| 10 | B07 | **One quantity drawn twice, with two different signs** — the label read "the gap to the floor — −17.8 points" and the value beside the same bar read "17.8 points". The bar is a magnitude, so the label now carries no number |
| 11 | B04 | The subtitle ran to two lines and left "year." alone on the second |
| 12 | B04 | The eyebrow case-folded `v1` to `V1` via `text-transform`. Reworded rather than fought |
| 13 | B08 | "the ablations" carried a fact about the causes (why 159 bonds are missed). Moved to the row about the causes |
| 14 | B08 | Seven claim/limit pairs left `space-between` no space and the title sat on the first row. Type and leading tightened |
| 15 | B07 | A5 and P71 — two unrelated facts — ran into one grey paragraph |
| 16 | **B02 (9:16)** | **A sentence assembled out of two that were never one.** The portrait card layout joined the two column-head notes with a `·`, giving "recall, of 329 · of the 358 quarters gradable on total debt — a different population from the 329". Portrait now has its own denominator line |
| 17 | B02 (9:16) | The verdict read "last on every **column**" — there are no columns in the portrait card layout. Now "every measure", which is true of both |
| 18 | **B04** | **A regression I introduced fixing defect 11.** Shortening the subtitle attached the 81-episode scope to all 801 bonds; only the 483 are in those 81 episodes. Caught on the next read of the same frame |

Defect 18 is worth keeping beside defect 1: a fix for one defect, applied without re-reading
the frame it changed, introduced a second. Every edit in this build was re-read at 0.95 of
its beat's duration afterwards, and that is why 18 was caught rather than shipped.

Defect 1 is the one worth remembering. It is the only defect in eight weeks of this series
that put a number on a frame which **no source contains**, and nothing in the pipeline
could have caught it: the build asserts relationships between figures in `figdata.json`,
and an invented figure is perfectly self-consistent. Only reading the frame against the
author's files finds it.

### Fill

Ink fraction measured per frame at 0.95 of each beat's duration, compared across siblings
rather than against a fixed threshold. Body beats: landscape **0.038–0.119**, portrait
**0.033–0.090** (week 7 shipped at 0.036–0.100 and 0.037–0.083). The thinnest frame in
both orientations is B03, as week 7's thinnest was its own interval beat — a signed scale
holds two thin ranges and little else. Portrait B03's ranges, caps and ticks were thickened
and B06's groups given more air after the first portrait read.

Two bars are honestly almost invisible and stay that way. B01's company-records track is
398 of 400, a 0.5% gap; the figure beside it and the row note carry the refusal, and the
beat's claim does not rest on the gap. B07's A1 sliver is 0.1 of 17.8 points; a mark that
size is the argument, and enlarging it to be comfortable would be a lie.

### What GATE V could not see, this week

Added to the running list: **a figure with no source at all**, **a heading withdrawn by its
own next clause**, **a title that counts rows the table does not have**, **a caption
pointing at a gap that reads as ordinary spacing**, and **one quantity drawn twice with two
different signs**.

---

## Reproduce

```bash
cd <brutalist.art>
export PATH="$PWD/.venv/Scripts:$PATH"
REEL=".../2026-12-04-Testing-an-AI-agent-on-data-it-has-never-seen"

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

Three traps, each of which has cost a full cycle before:

- **`--force` after any scene edit.** Without it `remotion_scenes.py` prints
  `filled already (skip)` and GATE V re-grades the stale video and calls it clean.
- **Do not pass `--scale=2`.** It is hardcoded inside `remotion_scenes.py`; on the command
  line it is an argparse error. 4K is automatic. Beat intermediates render at 30fps and
  `./art run` normalises the master to 24.
- **`compile.py --height` defaults to 720.** A 4K reel compiled without it ships at 720p,
  and GATE V graded there invents failures it would never raise at 4K.

`--only` takes a single beat id, not a list.

---

## Not touched

`README.md`, `FRICTIONAL.md` and `narration_script.md` are the author's, written before this
build. `description-source.txt` preserves the author's description as received;
`description.txt` adds exactly one build-provenance paragraph (10 lines, 0 removed) and
changes nothing else.

**Never published.** Both masters stay in this folder.

---

## STATUS — delivered 2026-12-05

Both masters are `Mycroft_OmMali_04_12_2026.mp4` — 3840×2160 in the reel root, 2160×3840 in
`vertical/`, both 24 fps, both **188.42s (3:08.4)**. `mp4/` holds the four-file mirror.

- `build_beat_sheet.py --check` passes every assertion.
- Audio locked at **188.42s**; **12 mp3s byte-identical across both cuts**, verified by hash.
- All 24 beats report `ok:`, none `skip`.
- Both cuts compiled at 4K and graded **24 frames · 0 BLOCKER · 0 MAJOR**, GATE V re-run with
  an explicit `--mp4` pointed at each delivered file.
- All 24 frames read at ~0.95 of their beat's duration; 18 defects found and fixed in source.

### The last pass, 2026-12-05

The author revised the week after the first compile: the gate record moved from DELEGATED to
**CLEARED**, which shortened B08's narration (15.83s → 14.42s). B08 was the only beat whose
narration changed; every other mp3 regenerated byte-stable, so only B08's timing moved.

Three beats were re-rendered in both orientations:

- **B04** — the defect-18 subtitle fix, which had never reached a frame.
- **B06** — portrait spacing only.
- **B08** — new narration, new duration, and two fixes to the gate box:
  - `gateState` had become the whole sentence *"CLEARED, by Om Mali, after manual review"*.
    That slot is one token in the large mono face; a sentence there wraps past the box and
    swamps its own label. It now reads **CLEARED**, and who cleared it stays in the note.
    Weeks 5, 6 and 7 were corrected the same way on the same day.
  - `figdata.json`'s `gate.where` carried its own parentheses, so the bracketed citation
    closed twice: *"… logs/RUN_LOG.md (2026-12-05 gate entry).)"*. The field is now
    `logs/RUN_LOG.md, 2026-12-05 gate entry`, and the comment at the `gateNote` f-string
    records that it must stay free of parentheses.

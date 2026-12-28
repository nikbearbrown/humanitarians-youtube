# VISUAL-QC — Ep. 21, *telemetry-anomalies*

A gate passing is not the frame being right. This build also ran into the
inverse of Ep. 20's lesson: compiling at the **right** resolution made GATE V
strict enough to catch three real underfills — and it still missed a caption
printed across a plate.

**Final state: 3840×2160 and 2160×3840 · GATE V 0 BLOCKER, 0 MAJOR on both
cuts · nothing passed with `--lenient`.**

---

## 1. Defects no gate could see, found by reading frames (5)

### 1a. `wall.png` drew the needle in colour

B03's claim is *"one of these is failing — go ahead and find it."* The plate
drew the failing channel in **terracotta**, so the eye goes straight to the
one coloured line and the beat's sentence is false on its own plate. Every
trace is now ink; the reveal is a ring drawn by `scenes.py` **after** the
narration asks, at a position derived from the generator's own grid
arithmetic.

### 1b. The detection clock scored a false alarm as a detection

At 3σ a pure-noise channel crosses every few minutes, so "time to detect"
came back as **0.3 h for a fault that starts at 4 h**. `first_detection_h`
now takes `after_h`, and the trap is written into its docstring rather than
into a comment nobody re-reads.

### 1c. B09 printed its captions across the plate

"A SLOW DRIFT" and "A STEP" sat at y −0.68 against a plate whose bottom edge
is −0.95 — **inside the figure**, over the traces and the drawn panel
borders. GATE B passed it twice: a plate's interior is invisible to it, and
those panel rectangles are pixels in the PNG, not Manim curves. Only the
rendered frame showed it.

### 1d. B06's equation was not one equation

`precision =` was placed 1.1 units **above** the fraction bar it introduces,
so the beat read as a stray phrase and an unrelated ratio. The label now
shares the first bar's y in landscape; in portrait, where there is no room
beside a fraction 3.3 units wide, it takes its own line directly above.

Same beat, its sibling: the **x-axis caption on B03's parent plate** named a
y-axis quantity. Fixed on Ep. 20; checked here and clean.

### 1e. The hesitant writer never reached its own correction

At the shipped `charMs 46` the writer was still typing the **trigger phrase**
at 85% of a 12.4 s beat — so the replacement, which is the entire reason
EXECUTIVE-SUMMARY LAW specifies this component, never landed before the cut.
Faster keystrokes and less hesitation; verified on the **final frame of both
cuts**, which now read "…you need an alarm that asks again."

---

## 2. Defects the gates did catch (6)

| gate | beat | defect |
|---|---|---|
| GATE B | B04 landscape | the onset caption lay **on** the plate's outline (y −0.70 against an edge at −0.69) |
| GATE B | B08 portrait | the top heading was measured from the card centre instead of its half's centre, landing at y 2.84 — above the card, on the hairline |
| GATE B | B13 portrait | the footer reached y −3.40, exactly the portrait safe inset |
| GATE A | B13 | "shapes never change" — an outro of Text plus one rule reads as a frozen beat |
| GATE V | B02, B11, B13 | **underfill** — 11%, 51% and 13% against a 55% floor |
| GATE V | B02 portrait | **edge-bleed** at fontSize 115, then again from the `banner` crossing the top inset |

The underfill chain is worth recording because it took four attempts:

1. `fontSize` up → portrait **bled past the side margins**, because the
   corrected line (`you need an alarm that asks again.`) is *longer* than the
   line it replaces.
2. `banner` added for vertical extent → **crossed the top inset** at 9:16.
3. `contextTitle` (8% from the top) + `brandLabel` (6.5% from the bottom) →
   both inside the inset in either aspect, and they give the tall frame the
   extent it needs **without touching the sentence**. Set in BOTH cuts, so no
   content differs per aspect.
4. B13's own fix was simpler and was my own rule: **give the scene its footer
   early.** It was arriving in the last play, so GATE V's 50% sample caught a
   frame holding only a title and a rule.

---

## 3. Two toolkit problems, not reel problems

**`python -I` disables `PYTHONUTF8`.** Isolated mode ignores every `PYTHON*`
variable, so the cp1252 crash in `pronunciation.py` that the `windows-setup`
branch already fixed came straight back on the first audio run. Use
`-X utf8`, and export `PYTHONUTF8=1` as well for the child processes that
`compile.py` spawns.

**GATE V could not print its own verdict.** `final_frame_check.py` printed
`→` and `—` to stdout; under cp1252 that raised `UnicodeEncodeError`, and
`compile.py`'s `sh()` only surfaces *stderr*, so the build reported "command
failed" with an empty reason and no report. Both characters are now ASCII in
that one print. Same family as the fixes already recorded on this branch.

---

## 4. A library gap, logged rather than worked around

`ClaudeTitleOutro` is now **locked to @NikBearBrown** (OUTRO-LOCK.md): the
handle is hardcoded and `handle`/`subline` are gone from its zod schema. An
unknown prop renders the component's default **silently**, so a
@HumanitariansAI reel pointed at that card would have shipped the wrong
channel's name — exactly the failure mode in
`remotion-props-must-match-the-zod-schema`.

`./art scenes` found no shipped outro taking a handle in **both** aspects
(`CodexTitleOutro` has one but no 916 composition). B13 is therefore authored
in Manim, which this reel already renders in both aspects, and OUTRO LAW is
met exactly. Logged to `TEMPLATE-MISSES.md` with the shape of the component
that would close the gap.

`compile.py`'s skin lint still warns that the outro is not `ClaudeTitleOutro`.
**That warning is correct and is left standing** — annotating the beat with a
pattern name it does not use would silence a true statement.

---

## 5. Verified NOT defects

- **Type contrast** on every plate beat: the plates are line art on cream,
  and GATE V's low-contrast check — which fired four times on Ep. 20's filled
  surfaces — did not fire once here.
- **B02's correction** is on screen before the cut in both cuts (checked on
  the final frame, not inferred from the duration).
- **`lead_silence_s`** is required by EXECUTIVE-SUMMARY LAW and **no script in
  `runtime/` reads it** (grepped). It is therefore baked into the audio: 0.8 s
  of silence prepended to `mp3/beat-B02.mp3`, so the writer starts before the
  voice does. Recorded on the beat.
- **Pacing parity** — play counts identical in both aspects; no `RT_PORTRAIT`.
- **Masters carry no slates.** 14/14 filled in both cuts.
- **Resolution** — probed on the dated deliverables, not on the compile log:
  3840×2160 and 2160×3840. `--height` was passed explicitly both times.

---

## 6. What was looked at

- 16:9: B02 (×3 incl. final frame), B03, B06 (×3), B08, B09 (×2), B10, B13
- 9:16: B02 (×3 incl. final frame), B11, B13
- All five plates before any scene was written; `wall.png`, `flood.png`,
  `persist.png`, `drift.png` and `latency.png` again after each redraw
- GATE B's annotated output for all 20 scene/aspect pairs
- B06's equation at its revealed states and at 50/85/98% in both aspects,
  per docs/MATH-TYPESETTING.md

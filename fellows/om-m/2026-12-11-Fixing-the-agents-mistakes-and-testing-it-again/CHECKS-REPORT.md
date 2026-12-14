# CHECKS-REPORT — fixing-the-agents-mistakes-and-testing-it-again

AI Debt Tracker, week 9. What was checked before the first compile, and what each check
can and cannot see.

---

## 1. The data layer

`python build_beat_sheet.py --check` — **passes.** Thirteen assertion groups, 26 distinct
checks, every one reading `figdata.json`. No number is typed into a scene or into the beat
sheet by hand; the whole reel is injected.

The groups, in the order they run:

1. five fixes, exactly one accented, and it is P73; 70 of 83 is a majority
2. v1's dev recall pinned at 85.8% — the number four planned fixes did not move
3. dev ordering v2 > B0 > v1; the dev gain clear of zero; 96.2% inside its own interval
4. the freeze: the same 400 quarters version 1 ran; 0 crashes; 0 refused against v1's 2
5. **the gain is shown** — `GAIN.lo > 0`, and it agrees with the two printed recalls
6. **and it is still below the floor** — `FLOOR.hi < 0`; opposite signs; both intervals
   fit inside the drawn scale
7. the AI-25 interval **crosses zero**; the other-75 clears it; opposite sides of baseline
8. the precision drop is clear of zero, so it is a shown cost
9. seven gain rows, all positive, ranked, four carrying ~all of it
10. the look-back is **not** most of the test gain
11. the dev gain strictly exceeds the test gain
12. 626 < 749
13. no invented defect id outside P66–P75

It also refuses the sheet outright if `better than copying`, `beats the baseline`, `beat
the baseline`, `ahead of copying`, `outperforms` or `beats carry forward` appears anywhere
in it, and requires that `no difference shown` and `level with` survive into it.

## 2. Structure

- 12 beats, 8 body, 0 slates.
- Body narration 51–71 words, inside the 45–72 band (total 681).
- Typing motion on exactly B00 and B10 (ILLUSTRATE LAW).
- Every body beat is a reel-local scene; no body beat borrows the Claude UI.
- All eight reel-local patterns distinct.

## 3. Toolkit gates

- `build_safety.validate_project` — **passes.**
- `build_safety.validate_approvals` — **passes.** The persistent Kokoro narrator (am_onyx,
  unchanged since week 0) carries a human approval record in `metadata.approvals.voice`.
- `npx tsc --noEmit` on `runtime/remotion` — **no errors in `FixingAndTestingAgain.tsx`.**
  Four errors exist elsewhere in the project and predate this week (`Root.tsx:1332`,
  `ChatReplyMock.tsx`, `SeisSongReadAlong.tsx` ×2).
- `make_vertical.py` — **passes**, all sixteen `<pattern>916` compositions registered. It
  refuses rather than centre-cutting a landscape render into a portrait frame.

## 4. Audio

Kokoro `am_onyx`, 12 beats, **$0.00**. Measured durations are the master clock; the two
cuts share the same mp3 files, copied rather than regenerated, so no number can differ
between orientations.

Narration 198.57s + 0.00s lead = **3:18.6**.

B06 was re-voiced once, after its narration was corrected (see FACTCHECK row 14). No other
beat's audio changed after the first generation.

## 5. Visual preflight — what reading the frames found

`remotion_scenes.py --stills` at 25/50/95%, both orientations, read by eye. Eight defects
found and fixed, none of which a gate would have raised:

| # | Where | Defect |
|---|---|---|
| 1 | all eight, both cuts | content crowded the top third with a dead band beneath — the body box never filled. Layout rewritten fill-first. |
| 2 | B04, both cuts | each band's name and value were anchored at the frame's left edge regardless of sign, so the **positive** band's label sat at the far left while its interval was at the far right |
| 3 | B04, both cuts | "0 · NO DIFFERENCE" collided with the first band's name. The zero caption now has a reserved strip. |
| 4 | B04, 9:16 | the gain band's range string **ran off the right edge** of the portrait frame |
| 5 | B06, 9:16 | both bracket labels **ran off the right edge**; the portrait cut now lists them under the chart |
| 6 | B09, both cuts | six artifact findings **overflowed the card** and the last was cut mid-sentence. Reduced to five, with the gain and the floor merged — neither is honest without the other. |
| 7 | B03, both cuts | "No fix was made on this data, and it ran once" appeared twice, as subtitle and as foot rule |
| 8 | B02, both cuts | a "bonds missed" kicker sat above a value that repeated the words "Bonds missed:" |

Also corrected at this stage: B05's verdict chips were stretching to full width inside a
flex column (a chip became a band); B06's title read "0 lost any", which is not a sentence;
and B07's provenance note said "not a measurement … Not measured … as a measurement".

## 6. What the gates cannot see

GATE V checks edge bleed, canvas fill and contrast on sampled frames. On this reel it
cannot tell:

- whether an interval that is **asserted to clear zero** is drawn touching the zero rule;
- whether the two verdict chips on B05 say **different** things;
- whether a bar on B06 is bracketed to the **fix that actually produced it** — the error in
  FACTCHECK row 14 would have passed every gate;
- whether B02's caveat is a band or a footnote;
- whether a frame is underfilled: a bbox can score 1.00 over the top third of a frame.

Those are read by eye, at 4K, in both orientations, and the readings are in BUILD-LOG.md.

---

## Stage 5 — GATE T, and delivery (2026-12-11)

GATE V was already green when GATE T was first run. GATE T then found three real
defects GATE V cannot see, and one process error of my own.

**Process error, recorded because it matters more than the defects.** The first
pair of masters was built by calling `compile.py` directly. `./art final` runs
GATE T first and blocks on FAILs; calling compile.py skipped that, so those files
were cut over 4 landscape and 9 portrait FAILs, and `--out` was not passed so they
landed in the toolkit's `renders/` instead of this folder, against "videos travel
with their book". Both files and their `.verified.json` records were deleted. The
delivered masters were built with `./art final ... --out <reel>`, gate first.

| finding | verdict |
|---|---|
| 8.3 terracotta TEXT on cream, 2.74:1 vs 4.5:1, six sites | REAL — fixed by removing accent from type |
| 8.5 B04 note 29 words, B05 18 (cap 12) | REAL — trimmed to 11 and 9 |
| 8.9 "ends truncated" on B02 title, B06 eyebrow | heuristic flags a trailing preposition; both were complete phrases, but both were also weaker for it — rewritten, not exempted |
| 8.1 min-size, 9 portrait beats | CALIBRATION — floor taken off frame HEIGHT, so 9:16 demanded 72px of type that needs 41px in 16:9. The toolkit's own locked ClaudeTitleOutro fails it at 54px |
| 8.3 on W9Fixes / W9Groups / W9Scope | FALSE POSITIVE — measured: bar FILLS (953x107, 775x107, 819x59) and one 101x59 PILL whose label is cream-on-terracotta and passes WCAG outright |

### Known and accepted: terracotta that remains

Three uses of #D97757 on cream survive at 2.74:1 and pass the gates:
B03's `400 of 400`, B02's `+5.3 points`, and the recurring italic serif caption.
The first two are single large display numerals -- the palette's documented "one
focal moment". The caption is reading text and is the weakest of the three; it was
kept only because it is the series' signature from week 0 onward. Darkening all
three to INK is a one-scene change if the author wants it.

### Delivered

| | file | checked |
|---|---|---|
| 16:9 | `Mycroft_OmMali_11_12_2026.mp4` 3840x2160, 198.875s | GATE T PASS · GATE V 0 BLOCKER / 0 MAJOR on the delivered file |
| 9:16 | `vertical/Mycroft_OmMali_11_12_2026.mp4` 2160x3840, 198.875s | GATE T PASS · GATE V 0 BLOCKER / 0 MAJOR on the delivered file |

The 24 portrait BLOCKERs seen earlier were the review slate's burn-in chrome -- a
timecode chip flush to the top edge and a beat band flush to the bottom, on every
frame including the four toolkit bookends. They are absent from the clean master,
which is why GATE V must be pointed at the delivered file with an explicit --mp4.

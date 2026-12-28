# PEDAGOGY — Click Every Button

**Reel** `weekly_updates/2026-12-11-click-every-button/` · **slug** `claude-sai-click-every-button`
**Subject** Sai's test of Gavia 0.7.0, from his checklist `Gavia-test-checklist-2026-12-14.xlsx` · **week of** 2026-12-11 (built 2026-12-14)
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx` · **Length** 1:54 (Sai asked for "a quick 2 min video")
**Chassis** Remotion + three image plates (Gavia's own screens, the checklist, one diagram), no Manim, nothing paid

## The ONE idea

**An app is tested in two halves: automated suites, and a person clicking every button in the real
app. Gavia 0.7.0 passed all of the first half. The second half still found two failures, so "ticked
off" is not "passed".**

Sai's brief (2026-12-14): "for the second video. I have extensively tested gavia app. [the xlsx] use the
above file to look at all the test, use images and less equations and in a quick 2 min video explain
what is done in terms of testing." His checklist is the content. Title and ONE idea are proposed here;
he can overrule.

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | How do you know every button of a new release still does what it says? |
| B01 | THE TEST | plate · pair | Gavia's Check page + the checklist's own rows: how it was tested, 67 features. |
| B02 | THE COUNT | `ExecutedData` (4 rows) | 56 passed, 3 with a caveat, 2 failed, 6 not tested (and why). |
| B03 | WHAT WORKED | plate · stack2+1 | Real screens: batch of 4 (loons in 3 of 4), 2 loon calls, Vegnet naming a yellow flag iris. |
| B04 | TICKED IS NOT PASSED | `TypesetMath` (2 rows, arithmetic) | The sheet's headline 61/67 ≈ 91% counts failures; passed is 56/67 ≈ 84%. |
| B05 | TWO FAILURES | plate · pair | Vegnet calls open water "Common reed"; "Use default" nests the library a folder deep. |
| B06 | THE MACHINE HALF | `ExecutedData` (4 rows) | Our re-run: 15 suites, 340 interface tests, 165 Rust tests, 0 failures. |
| B07 | VERDICT | `ClaudeVerdictArtifact` | One page. |
| B08 | HANDOFF | `ClaudeComposerAsk` | Give an assistant your feature list; ask which checks only a person can do. |
| B09 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## ILLUSTRATE LAW check

Claude UI at B00, B08 and the verdict only. Body: `plate → ExecutedData → plate → TypesetMath → plate →
ExecutedData`. No two adjacent body beats share a pattern. Gavia is shown as itself (its own screens),
which LOGO LAW lets win over a logo.

"Less equations": one `TypesetMath` beat of two arithmetic rows, the minimum the math rule allows (as in
the 11-09 reels, when he asked to "go easy on math").

## Evidence and honesty

- **The checklist is Sai's.** `evidence/Gavia-test-checklist-2026-12-14.xlsx` is a byte-for-byte copy
  (sha256 in `tally.out`). `tally.py` counts its Status cells itself rather than trusting the cached
  COUNTIF results: 67 rows in 8 areas, Pass 56, Partial 3, Fail 2, Not tested 6, Issues 6, 15 suites.
- **"We drove the real app window"** quotes the checklist's Method line ("Drove the real app window
  (clicks, keys, native dialogs) and checked files, database and logs on disk"). The narration says
  "we". The sheet's own wording ("Not possible with my tools", "left for you to try by hand") reads as
  if a tool-driving assistant ran the clicks for Sai. If he did them himself, "I" is the better word.
- **Re-measured, not quoted.** `run_suites.sh` re-ran all 15 suites, same commands, on a fresh clone at
  `aba90fa` (= 0.7.0 + the serde_json bump; the checklist says the installed app is that code):
  15/15 PASS, vitest 340/340, cargo 165 passed / 0 failed. Both parity tests ran on the real loonet data
  (no "skipping" line).
- **Every screen shows real output.** Gavia's browser preview normally makes results up. `patch_preview.py`
  swaps in the exact JSON Gavia's own `Service` returned for each sample file (`wire_json.rs` →
  `wire_json.out`), and `capture.py` shoots the 0.7.0 interface at 2x with the app's own CSP. The
  plates' credit lines say "browser preview build". These numbers match the checklist row for row:
  lily pads 85%, batch 1·75%, 2·84%, none, 1·85%, iris 95% + 48%, calls 0:00–0:06 84% and 0:12–0:18
  89% (4 of 8 stretches), drone + Vegnet "Common reed" 43% and 30%. `build_beats.py` asserts all of them.
- **Issue #1 reproduced in code.** `storage_nest.rs` calls `storage::resolve_destination` (the function
  `set_data_dir(None)` uses for "Use default") on throwaway folders: empty → `Gavia/`, with only a
  `.DS_Store` → `Gavia/Gavia`. The right panel of B05 is a diagram of that result, labelled as one.
- **"Not tested by a tool"**: of the six, drag and drop (2 rows) and the update banner (needs a
  release newer than 0.7.0) are named; the others are the narrow-window menu (unreachable above the
  960 px minimum), the empty-state button, and the GAVIA_DATA_DIR lock. All six have unit tests,
  per the sheet.
- Not covered (on purpose, for length): Issues #3–#6 (keyboard menu, audio player after the file
  moves, scroll position, broken-image icon), the 25 × 18 MB batch, stop and resume.

## 9:16

All Remotion patterns have `*916` siblings; the three plates have re-composed portrait plates in
`pantry/`. Expect the same GATE T §8.1 block as the 12-04 and Netflix verticals (stock 916 components
under the 72 px floor); export waits on Sai's call.

2026-12-14: confirmed. `./art final --height 3840` stops at GATE T: ExecutedData916 36 px (B02) and no
measurable run (B06), TypesetMath916 31 px (B04), LogoOutro916 29 px (B09). Slate built and reviewed.

## Review checklist

- [ ] "browser preview build" credit legible on every plate
- [ ] B04 rows read 91% and 84% in both aspects (FACTCHECK.md)
- [ ] "we" vs "I" in B00/B01/B06 is how Sai wants it
- [ ] Title "Click Every Button" OK with Sai

## Narration (spoken, with measured timings)

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 9.3s measured (32 words)

> Gavia zero point seven is out. Before anyone counts loons with it, how do you
> know every button still does what it says? This is Sai. This week, we clicked
> every one.

### B01 · THE TEST — `image plate · pair` · 15.7s measured (47 words)

> Gavia is our free, offline Mac app for loons, invasive plants and loon calls.
> To test version zero point seven, we drove the real app window: clicks, keys,
> the Mac's own file dialogs. After each step, we checked what landed on disk.
> Sixty-seven features, each one logged.

### B02 · THE COUNT — `ExecutedData` · 15.6s measured (56 words)

> Fifty-six passed. Three worked, with a caveat: arrow keys in the model menu, a
> page that kept the last page's scroll, an audio player that lost its file. Two
> failed. And six could not be tested by a tool: drag and drop, for one, and the
> update banner, which needs a release newer than this one.

### B03 · WHAT WORKED — `image plate · stack2+1` · 16.3s measured (55 words)

> Most of it simply worked. Four sample photos at once: loons in three of four,
> as the readme says. It turned away twenty-six photos, one over the limit, and
> a stopped batch picked up where it left off. Both loon calls in the sample
> recording. And every invasive plant, named, like this yellow flag iris.

### B04 · TICKED IS NOT PASSED — `TypesetMath` · 10.5s measured (27 words)

> The sheet's headline number is ticked off: sixty-one of sixty-seven, about
> ninety-one percent. But that counts the failures too. Passed alone is fifty-
> six of sixty-seven, about eighty-four.

### B05 · TWO FAILURES — `image plate · pair` · 16.3s measured (51 words)

> Two real failures. In this drone photo, Veg Net, the plant model, called open
> water common reed, at forty-three and thirty percent. And moving storage back
> to its default put the library one folder too deep. A hidden file Finder left
> made the folder look full. We reproduced it in code.

### B06 · THE MACHINE HALF — `ExecutedData` · 12.1s measured (34 words)

> Then the machine half. We re-ran all fifteen automated suites on a fresh copy:
> three hundred forty interface tests and one hundred sixty-five Rust tests,
> including parity with the Python it replaced. Zero failures.

### B07 · VERDICT — `ClaudeVerdictArtifact` · 9.5s measured (27 words)

> So: every suite passed, and a person clicking still found two failures. Tested
> is not passed. Next: two fixes, three caveats, and six checks for human hands.

### B08 · HANDOFF — `ClaudeComposerAsk` · 5.8s measured (19 words)

> Your turn. Give an assistant your app's feature list, and ask which checks
> only a person clicking can do.

### B09 · OUTRO — `LogoOutro` · 2.3s measured (4 words)

> Click every button. Sai.

**Total: 352 words** → 113.3s measured (1:53). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___

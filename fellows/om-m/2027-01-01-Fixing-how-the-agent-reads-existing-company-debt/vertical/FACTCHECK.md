# FACTCHECK — fixing-how-the-agent-reads-existing-company-debt

AI Debt Tracker, week 12 (2027-01-01). GATE F.

Every figure drawn or spoken in this reel, with the source it was read from. All numbers are
typed **once**, in `figdata.json`, and injected into the beat sheet by `build_beat_sheet.py`.
Nothing numeric is typed in the Remotion component, so a figure cannot drift between the spoken
line, the drawn frame and this document.

Sources are the author's own files in this folder — `README.md`, `report.md`,
`narration_script.md`, `FRICTIONAL.md` and the four `adt-w12-*.svg` figures — which in turn cite
`docs/v3_dev.md`, `manifests/v3_freeze.json`, `manifests/week12_gate.json` and `logs/RUN_LOG.md`
on the project's `feature/ai-debt-tracker` branch.

---

## The one arithmetic subtlety in this week's figures

**The paired estimates are not the differences of the drawn bars.**

| | drawn | drawn | raw difference | **paired estimate, drawn** |
|---|---|---|---|---|
| recall v3 − v2 | 87.2% | 77.2% | 10.0 | **+9.9** (+6.7 to +13.5) |
| recall v3 − B0 | 87.2% | 93.8% | −6.6 | **−6.7** (−10.3 to −3.5) |
| precision v3 − v2 | 92.7% | 92.3% | +0.4 | **+0.3** (−0.0 to +0.7) |

The paired figures are computed episode by episode on the same 249 cases in `docs/v3_dev.md`,
not by subtracting two rounded percentages. They are **read** from the author's report, never
recomputed here. `build_beat_sheet.py` asserts each paired value sits within 0.2 of its raw
difference — tight enough to catch a typo, loose enough to keep the author's arithmetic.

(Week 11 did recompute its gap from its two recalls and asserted exact equality. That was correct
for week 11's figures and would be wrong here.)

---

## Beat by beat

| Beat | Drawn / spoken | Value | Source |
|---|---|---|---|
| B00 | locked copy of v2 matches | 53 of 53 files, exit 0 | report.md §2–3 |
| B00 | fixes to the opening reader | 3 | README.md, week11_gate.json |
| B00 | starting reports re-read | 471, model asked again 0 | report.md §3 |
| B00 | bonds found, outside AI | 77.2% → 87.2% | report.md §4 |
| B00 | paired gain | +9.9 (+6.7 to +13.5) | report.md §4 |
| B00 | still behind copy-forward | −6.7 | report.md §1, §4 |
| B01 | three fixes, chosen | 2026-12-25 | README.md, week11_gate.json |
| B01 | fix 1, Devon's row | "5.25% due September 15, 2024", saved as "other" | narration notes, adt-w12-fixes.svg |
| B01 | fix 2, Hertz | car-financing notes are not bonds | adt-w12-fixes.svg |
| B01 | fix 3, due dates | own column, heading not lined up (HF Sinclair, Optimum) | narration notes |
| B01 | grey row | answer key and grading untouched | report.md §2 |
| B01 | locked copy, before any change | 53 of 53 | report.md §3, FRICTIONAL.md |
| B01 | note: scheduled run interrupted | 1 January, re-run by hand | report.md §3 |
| B02 | graded, practice set | 249 cases, 75 companies | report.md §4 |
| B02 | copy last quarter forward | 93.8% | report.md §4 |
| B02 | the fixed agent (v3) | 87.2% | report.md §4 |
| B02 | the agent before (v2) | 77.2% | report.md §4 |
| B02 | chip 1, FILLED | +9.9 pts vs v2 · clear of zero | report.md §4 |
| B02 | chip 2, OUTLINE | +0.3 pts precision · touches zero | report.md §4 |
| B02 | chip 3, FILLED | −6.7 pts vs copy-forward · clear | report.md §4 |
| B02 | note: re-read split | 471 = 112 dev + 359 practice | report.md §3 |
| B02 | note: AI-25 unchanged | 96.2% | report.md §5 |
| B03 | opening misses | 621 → 345 | report.md §4 |
| B03 | rows naming a bond, not kept | 240 → 77 | report.md §4 |
| B03 | Hertz cases | 4 → 0 | report.md §4 |
| B03 | biggest gains | Optimum, Devon, O'Reilly, Danaher, Graphic Packaging | report.md §4 |
| B03 | **the cost** | repaid bonds kept 62 → 69; principal 90.5% → 88.4% | report.md §4 |
| B03 | AI-25 control | 96.2% before and after; one extra wrong bond, Core Scientific | report.md §5 |
| B04 | try 1 | fixes 1 and 2 only, +6.8 (+4.2 to +9.8) | report.md §6 |
| B04 | try 2 | fix 3 added, **+9.9**, Core Scientific's loans read as bonds, ≈ −10 on dev | report.md §6 |
| B04 | try 3, FROZEN | fix 3 off rows named as loans etc., **+9.9**, Core Scientific −1 | report.md §6 |
| B05 | the week's five rows | see adt-w12-week.svg | report.md §1–7 |
| B05 | note: the freeze | 56 files and the model | v3_freeze.json, report.md §3 |
| B06 | gate state | CLEARED | week12_gate.json |
| B06 | gate note | Om Mali, 2027-01-01, after reviewing the report and approving the freeze | report.md §7, README.md |
| B06 | open defects | P74, P66, P67, P71 | report.md §9 |
| B06 | still unknown | 4 items | report.md §9, FRICTIONAL.md |
| B07 | all five findings | as above | report.md §1, §4–7 |
| B08 | try 2 vs try 3 | same +9.9, one broke a company | report.md §6 |

---

## Claims checked against their intervals

| Claim | Interval | Relation to zero | Chip | Wording allowed |
|---|---|---|---|---|
| v3 finds more bonds than v2 | +6.7 to +13.5 | **clear above** | FILLED | "up from", "almost ten points" |
| precision changed | −0.0 to +0.7 | **touches** | OUTLINE | "the same", "no difference is shown" |
| v3 still behind copy-forward | −10.3 to −3.5 | **clear below** | FILLED | "still behind" |
| AI-25 precision changed | −0.6 to +0.0 | **touches** | not drawn as a chip | "nothing changed"; the one extra bond is named |

Asserted in `build_beat_sheet.py`: `gain.lo > 0 and gain.hi > 0`;
`behind.lo < 0 and behind.hi < 0`; `prec.lo <= 0 <= prec.hi`; `v3.recall < b0.recall`;
`v3.recall > v2.recall`; AI-25 `v3.recall == v2.recall` **exactly**.

---

## Deliberately NOT drawn

| Not on any frame | Why |
|---|---|
| Any prediction of next week's test result | The author has none. The freeze exists to prevent one forming. |
| +9.9 described as 87.2 − 77.2 | It is not. See the arithmetic note above. |
| Per-company gain counts (Optimum +46, Devon +45, O'Reilly +35, Danaher +32, Graphic Packaging +27) | In `figdata.json`; five more figures would bury the 621 → 345 that B03 exists to show. The companies are named. |
| AI-25 precision as a headline (93.5% vs 93.7%) | Paired interval touches zero — shows nothing, and a frame would invite it to read as a cost. |
| 226 passing tests, 8 new | A test count is not evidence the thing tested is right. |
| 145 files copied for the locked copy | The load-bearing number is 53 of 53 matching, not the copy size. |
| 21.0 hours | Effort is not evidence. |

---

## Forbidden phrasings, enforced by assertion

Scanned over the whole finished sheet — narration, props and visual intents — because a phrase
that overclaims is as damaging drawn as spoken.

- **The test has not happened:** `on the test set`, `held-out result`, `final test result`,
  `test result`, `tested on new reports`, `confirmed on new`, `will hold`, `proves the fix`,
  `proven on`, `guaranteed`, `validated on new`.
- **Precision touches zero:** `more precise`, `better precision`, `improved precision`,
  `precision improved`, `precision is better`, `gain in precision`.
- **Still behind the baseline:** `beats copying forward`, `ahead of copying forward`,
  `overtakes copying`, `caught up with copying`, `closed the gap`, `closes the gap`,
  `matches copying`, `better than copying last quarter`.
- **The paired gain is not the bar difference:** `exactly ten points`.
- **The cost is recorded:** `no side effects`, `without any cost`, `no downside`.

`the gain holds` is **not** banned outright — the reel must be able to say it is still unknown.
Every occurrence is asserted to be governed by "whether".

Required to reach the sheet: `practice`, `not the test`, `still behind`, `touches zero`,
`frozen`, `it cost something`.

---

## Where the reel differs in presentation from the author's figures

| | The author's figure | This reel |
|---|---|---|
| `adt-w12-result.svg` | "Gain over v2: 9.9 points (95% interval 6.7 to 13.5)", unsigned | `+9.9`, `+6.7` to `+13.5`, signed and ascending, with a true minus (U+2212) where negative |
| `adt-w12-result.svg` | "As accurate as before in what it lists" | `+0.3 PTS PRECISION · TOUCHES ZERO · SAME` — the same claim, stated as what the interval does |
| `adt-w12-misses.svg` | side effect in bold at the foot | drawn in ink at the same size as the gain lines |
| `adt-w12-fixes.svg` | four boxes, the fourth grey | same, and the build asserts exactly three are hot |
| — | no figure for the three tries | B04 is a new scene; its content is report.md §6 |

The signed/ascending convention is the series' own, used in weeks 9, 10 and 11, so one operator
is drawn with one character across every reel.

---

## Provenance

- Numbers: `figdata.json` (typed once), verified against the author's sources by 52 assertions.
- Figures: reference only. Every body beat is a native Remotion scene (REBUILD LAW); no PNG or
  SVG in this folder is slotted as media.
- Narration: Kokoro `am_onyx`, local, **$0.00**. Durations are ground truth and drive every
  scene's length via `calculateMetadata`.
- Judgments: which filings matter and which table rows are instruments remain `qwen3:4b`'s,
  flagged on B04 and B06. The fixes, the grades and the sorting are code.

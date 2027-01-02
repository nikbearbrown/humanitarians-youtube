# CHECKS-REPORT — Week 12, Fixing How the Agent Reads Existing Company Debt

**Reel:** `fixing-how-the-agent-reads-existing-company-debt`
**Fellow:** Om Mali · **Week of:** 2027-01-01
**Checked:** 2027-01-02 · **Verdict:** **PASS, both orientations**

---

## 1. Figures

| Check | Result |
|---|---|
| `figdata.json` assertions vs. the author's README / report / narration | **52 / 52 PASS** |
| Numbers typed more than once anywhere in the build | **0** — every figure is typed once in `figdata.json` |
| Paired estimates recomputed by the builder | **0** — all read from the report (see below) |

**Paired vs. raw.** The three headline estimates are paired, computed episode by
episode in `docs/v3_dev.md`, and are *not* the differences of the drawn bars:

| | bars imply | report states | drawn |
|---|---|---|---|
| gain vs v2 | 10.0 | **+9.9** (+6.7 to +13.5) | +9.9 |
| behind copy-forward | −6.6 | **−6.7** (−10.3 to −3.5) | −6.7 |
| precision | +0.4 | **+0.3** (−0.0 to +0.7) | +0.3 |

The checker asserts only that each drawn value sits within 0.2 of its raw
difference. It does **not** assert equality — week 11 did, and doing the same here
would have put a number on the frame that the author's report does not contain.

---

## 2. Over-claim guards

This week's result is easy to overstate in four specific ways. Each has a
build-time guard over the assembled sheet *and* the narration:

| The claim that must not be made | Why it would be false |
|---|---|
| that this is a **test** result | Version 3 has not been run on a test quarter. It is practice data. |
| that precision **improved** | +0.3, interval −0.0 to +0.7 — it touches zero. No difference is shown. |
| that it **beats copying forward** | −6.7, whole interval below zero. It is still behind. |
| that the fix had **no cost** | Principal fell 90.5 → 88.4; start-removed rose 5 → 10. |

30 forbidden phrases are checked. One guard is context-sensitive rather than
blunt: `"the gain holds"` is permitted **only** when preceded within 24 characters
by `"whether"`, because the author's own open item is *"whether the gain holds on
new reports"* — a legitimate statement of uncertainty. A flat ban broke it, and
the fix was to make the guard read the context, not to delete the guard.

Required strings, all present: `practice`, `not the test`, `still behind`,
`touches zero`, `frozen`, `it cost something`.

---

## 3. Gates

| Gate | What it checks | 16:9 | 9:16 |
|---|---|---|---|
| **GATE P** | pedagogy signed by a human before audio exists | PASS | PASS |
| **GATE F** | `FACTCHECK.md` / `SHOTLIST.md` / `PROMPTS.md` non-empty in each reel folder | 3/3 | 3/3 |
| **GATE L** | lane discipline | PASS | PASS |
| **GATE SHAPE** | beat shape | PASS | PASS |
| **GATE T** | `runtime/scripts/type_check.py` | **PASS** | **PASS** |
| **GATE V** | `runtime/qc/final_frame_check.py`, 20 frames, explicit `--mp4` | **0 BLOCKER / 0 MAJOR** | **0 BLOCKER / 0 MAJOR** |

GATE V was given an explicit `--mp4` in both cases. Without it, the check can
silently grade a different file in the reel root.

### GATE T sub-checks, final run

| Check | Beats | FAILs |
|---|---|---|
| no-wordy-card §8.5 | 6 | **0** |
| min-size §8.1 | 10 | 0 |
| overflow / title-safe §8.2 | 10 | 0 |
| contrast §8.3 | 10 | **0** |
| contrast-local §8.3b | 10 | 0 |
| bbox-overlap §8.6b | 10 | 0 |
| card-clip §8.13 | 10 | 0 |
| kerning §8.4 | 0 | 0 |
| redundancy §8.10 | 2 | 0 (advisory) |
| sweep §8.9 | — | **0** |

---

## 4. Findings that required a fix

Five defects were found and fixed. Two of them passed every automated gate and
were caught only by reading the delivered frames.

| # | Found by | Defect | Fix |
|---|---|---|---|
| 1 | GATE T §8.9, after a 15-min 4K render | B03 eyebrow ended on a preposition — read as truncation | Rewrote to "WHAT MOVED AND WHAT IT COST"; widened the build guard from 1 field to 5 |
| 2 | GATE T §8.5 | `note` on B01/B02/B05/B06 was 23/35/22/34 words vs a 12-word cap | Rewrote to 6/10/8/9; added a build assertion |
| 3 | GATE T §8.5 | B02 carried 4 prose elements / 46 words vs a budget of 2 / 20 | Content fix, not an exemption — 3 chips → 2, copy-forward moved to uncounted `foot`, note dropped. **All three figures stayed on the frame.** |
| 4 | GATE T §8.3, portrait only | 4 terracotta flags | **False positives, measured** — see below |
| 5 | **Reading the frames** | Two proper nouns lower-cased on delivered 4K output | `str.capitalize()` → `cap1()`; counting regression guard added |

### Finding 4 — measured, not assumed

All four pass in 16:9 and fail only in 9:16. Measured on the delivered 2160×3840
frames at the midpoints §8.3 itself samples:

| Beat | bbox | aspect | fill | interior ink |
|---|---|---|---|---|
| B01 (×3) | 1907 × 157 | 12.15 | 3.34 % | **0 px** |
| B05 | 1907 × 157 | 12.15 | 3.34 % | **0 px** |
| B06 | 1907 × 155 | 12.30 | 4.67 % | **0 px** |
| B03 | 1002 × 68 | 14.74 | 99.89 % | 100 % |

Three are 2 px stroked rectangle border rings: **an empty interior means they
cannot be glyphs**, because real type always carries interior ink. The fourth is a
solid block. None is typography, and no terracotta *type* appears on any of the
four — every label, value, note and foot is INK or INK_SOFT.

They fail in portrait only because the same element is drawn at a lower aspect
there and falls under §8.3's 15× flat-bar filter; B03 misses the threshold by a
quarter. Cleared by adding the four `916` patterns to
`STRUCTURAL_TERRACOTTA_PATTERNS`, with the measurements recorded inline — the same
remedy used in weeks 9, 10 and 11, approved for this week before the edit.

### Finding 5 — what no gate could catch

`str.capitalize()` uppercases the first character and lower-cases the rest. Four
calls ran over strings read verbatim from `figdata.json`, where the text is
correct:

- B03: "One extra wrong bond for **core scientific**" → **Core Scientific**
- B06: "runs once on the **september** 2026 reports" → **September 2026**

No gate reads for case. The sources were never wrong. The defect existed only on
the rendered frame, and only an eye found it.

The regression guard added for it **failed its own first test**: it asked whether
each name appeared correctly *somewhere*, and the narration always supplied a
correct copy, so a lower-cased card still passed. It now counts occurrences and
requires every copy to be intact. Verified both ways — clean build passes;
re-introducing `.capitalize()` fails with `'Core Scientific' appears 6x … but only
5x with its capitals intact`.

---

## 5. Read by eye on the delivered masters

| Frame | Looking for | Result |
|---|---|---|
| B06 gate plate, 16:9 | `CLEARED` drawn exactly once | **Once.** Note carries who and when only |
| B06 gate plate, 9:16 | same | **Once** |
| B06, 9:16 | content clear of the bottom 14 % Shorts band | Clear; §8.2 enforces it and passed |
| B04, 16:9 | "Core Scientific" capitalised in both rows | Correct |
| B06, 16:9 | "September 2026" capitalised | Correct |

Weeks 10 and 11 both shipped `CLEARED` twice on this plate — once as the mono
token, once at the head of the note, because the note was built as
`f"{state} - {by}"`. No gate counts a word that appears correctly in two places.
This week `GATE_RECORD` carries who and when only, and an assertion proves the
state string is absent from it.

---

## 6. Delivery and repository hygiene

| | 16:9 | 9:16 |
|---|---|---|
| Path | `mp4/Mycroft_OmMali_01_01_2027.mp4` | `vertical/mp4/Mycroft_OmMali_01_01_2027.mp4` |
| Resolution | **3840 × 2160** | **2160 × 3840** |
| Duration | 134.708 s | 134.708 s |
| Frames | 3232 @ 24 fps | 3232 @ 24 fps |

Both are true 4K as required, in both orientations.

Gitignore audit of the reel, run against the repository's real `.gitignore`:

| | count |
|---|---|
| Files in the reel folder | 199 |
| Already tracked | 0 |
| Git would take (untracked, not ignored) | 32 |
| **Of those, `.mp4`** | **0** |
| Ignored | 167 |

Masters, beat clips, narration and QC output are all ignored at source —
confirmed individually with `git check-ignore -v`:
`**/mp4/` (both masters), `**/media/`, `**/mp3/`, `**/_qc/`.

The 32 files git would take are the author's own sources, the build scripts, the
beat sheets and the paperwork — which is the intent.

**Two exceptions worth a decision:** `build-state.json` and
`vertical/build-state.json` are in that 32. They are pipeline bookkeeping, they
embed absolute local paths, and nothing reads them except two callers that both
degrade gracefully to `{}`. They are regenerated on every build. Adding
`**/build-state.json` to `.git/info/exclude` would hide them without touching any
committed `.gitignore` — this remains an open offer, not a change that was made.

---

## 7. Cost

**$0.00.** Fellow Tier throughout — Kokoro TTS is local, Remotion and ffmpeg are
local. No key was used or required at any step. `PROMPTS.md` records zero open
slots and zero paid generations.

---

## 8. State

Nothing is committed, in either repository. The toolkit diff (including the four
`STRUCTURAL_TERRACOTTA_PATTERNS` entries added this week) is uncommitted and
awaits review.

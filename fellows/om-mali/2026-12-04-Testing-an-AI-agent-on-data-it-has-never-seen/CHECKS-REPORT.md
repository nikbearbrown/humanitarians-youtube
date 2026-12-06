# CHECKS-REPORT — testing-an-ai-agent-on-data-it-has-never-seen

PROOF GATE, written **before** the first cut compiled (ai-explainer SKILL.md §PROOF GATE).
Classification rules: `skills/make/nopunt/SKILL.md`.

```
12 beats:  8 SHOW  /  4 justified-HOLD  /  0 PUNT-flagged
```

## Per-beat classification

| Beat | Class | Why |
|---|---|---|
| B00 | HOLD (justified) | Bookend. The composer types the week's actual instruction — *run v1 as frozen on the split I have never opened, once, and tell me where it loses* — and lands three answer lines. COLD OPEN LAW: the ask lands ANSWERED, and the second line is the retraction: the run was flawless and the result is a defeat. The third gives the diagnosis away, because this reel has nothing to gain by holding it. |
| B01 | SHOW | Claim: four hundred quarters, opened once. **Three count tracks**, then the run drawn as a LENGTH OF TIME divided into three sessions by the two memory stops. The stops are the subject, not a footnote: a one-pass test run in three sittings is only legitimate if each quarter ran once. |
| B02 | SHOW | Claim: the complete results table is the week's check, so the frame **is a table** — four systems, three columns, three different denominators in the column heads. A bar inside each recall cell makes the ordering a length; precision and total debt stay plain figures, because a bar would invent a difference precision does not have. |
| B03 | SHOW | Claim: this loss is real. **Two paired intervals on a signed scale** and neither crosses the drawn zero — the loss to the left of it, what recovers it to the right. The point estimate is a tick inside its range, never a bar. |
| B04 | SHOW | Claim: most of it is one thing. **Five cause bars on ONE scale** set by the largest, so 483 against 159 is a length rather than a comparison the viewer performs. The accent is on the single cause that is most of the total. |
| B05 | SHOW | Claim: a yearless bond is a miss and never an extra. **One record with one empty field**, then the two fates that one empty field produces. No bars anywhere. This frame explains the SHAPE of every number above it. |
| B06 | SHOW | Claim: it does not fail everywhere. **Four bars in two pairs**, each pair carrying its own interval and its own verdict — and the two verdicts DIFFER. One crosses zero; the other does not. |
| B07 | SHOW | Claim: two parts of the agent add nothing measurable. The gap to be closed is drawn first and **IS the scale**; the two gains are slivers against it. |
| B08 | SHOW | Claim: seven claims and the limit that narrows each. The **gate record is the largest object on the frame**; the one-pass limit takes the accent, because it binds every number in the reel. |
| B09 | HOLD (justified) | Verdict recap. Five findings stagger in, one per spoken clause. Judgment beat — the artifact page is the point (ILLUSTRATE LAW carve-out). |
| B10 | HOLD (justified) | HANDOFF LAW. Typing is the motion and is legal here (one of exactly two typing beats). |
| B11 | HOLD (justified) | Outro. Title restate, poster-style. Nothing in the line can move. |

No beat is a bare CARD. No beat names an on-screen artifact it does not render.

## ILLUSTRATE LAW — no two consecutive body beats share a scheme

```
B01  three COUNT tracks + a time strip divided into three sessions by two stops
B02  a TABLE: four rows × three columns, a bar only inside the recall cells
B03  two RANGES on a signed scale, neither crossing a drawn zero — no bars from an origin
B04  five cause bars on ONE scale set by the largest
B05  one record card with an EMPTY FIELD + two outcome cards — no bars at all
B06  four bars in TWO PAIRS, each pair with its own interval line and verdict chip
B07  one full-width deficit bar that IS the scale + two slivers measured against it
B08  claim/limit pairs, a boxed gate record, then a next-steps list
```

**Four beats involve bars and no two are adjacent.** B02's bars live inside table cells and
are subordinate to the figures. B04's five share one scale set by their own largest member.
B06's four are two *pairs*, where the subject is the distance inside each pair. B07's three
are one reference length and two slivers, where the subject is the ratio between them.
B02→B04 are separated by B03; B04→B06 by B05; B06→B08 by B07.

**B03 is the only signed scale in the reel**, and the only object that is not a quantity
measured from an origin. That matters more this week than last: a range clear of zero is
what entitles the reel to say "lost", and a range crossing zero is what forbids it on the
AI-25. Both appear, and they must be drawn as the same kind of object to be compared.

**B05 is the only beat with no quantity drawn at all**, and it sits between the two
bar-heaviest body beats.

## The inversion from week 7, stated once

Weeks 2–7 all ended at "no difference shown", and the house rule was that a point estimate
must never be reported without the interval that dissolves it. That rule has not changed —
but this week the interval does **not** dissolve the estimate. B03 exists to show that,
and B06 exists to show that it is still not true everywhere. If a later edit ever let
B03's interval reach zero, the build fails at `assert FL_LOSS["hi"] < 0` before a frame is
rendered.

## Legibility contract (every SHOW/HOLD claim beat)

- Names its on-screen artifact in `shot.show` / `shot.visual_intent` ✓ (all 12)
- ~15–35% negative space — verified at QC, see `_qc/REPORT.md`
- Un-highlighted elements never below ~40% opacity ✓ — the deepest de-emphasis is B03's
  interval fills at 0.30–0.42, which carry full-weight end caps and a full-weight point
  tick. (Week 7 found that GATE V averages every non-background pixel, so large pale fills
  fail a contrast floor the text comfortably clears; 0.30 is the honest floor, not a waiver.)
- Every figure on a frame is a prop read from `figdata.json` ✓ — asserted by construction:
  `build_beat_sheet.py` imports no literals into a scene.

## What the gates cannot check here, and what is checked by hand

- That **A4 is not a runnable system**. Asserted in the build (its note must contain
  "answer key"), and read on every frame that shows it.
- That the **three session lengths are never drawn as a sum**. Structural: B01 draws them
  as proportional widths with the total on a separate line.
- That **329, 358 and 400 are never interchanged**. Asserted distinct; each column head on
  B02 carries its own.
- That the **two verdicts on B06 differ**. Read on the frame in both orientations.

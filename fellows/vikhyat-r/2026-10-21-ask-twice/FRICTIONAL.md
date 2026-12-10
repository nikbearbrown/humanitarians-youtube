# FRICTIONAL — Ask Twice, Get Two Answers

Append-only. Newest entry at the bottom.

Built 21 October 2026 alongside `hai-small-beats-big`; shared friction is in that reel's log.

---

## 2026-10-21 — An honest example instead of a fake measurement

**Choice.** Real next-word probabilities would mean downloading a model. Instead the reel uses
five example scores, says "in this example" aloud, labels them on screen, and computes every
percentage from them with the standard softmax-with-temperature formula (Hinton et al., 2015).
`FACTCHECK.md` has the snippet; anyone can reproduce 64 / 16 / 11 / 6 / 3, the 99% at T = 0.3 and
the 41% at T = 2.

---

## 2026-10-21 — The needle that wasn't there, then pointed the wrong way

**Where it resisted.** By eye, the spinner in "A weighted pick" had no needle. I had faded it in
and rotated it in the same animation step; the rotation started from the invisible state and
kept it invisible. Fixed: the needle appears, then spins.

**Then.** With the needle visible, its first stop was in the gray slice while the screen said
"blue", and its last stop in blue while the screen said "clear". No gate checks where a needle
points. Recomputed both turns from the slice boundaries (blue 0–0.64 of a turn, clear 0.64–0.80)
so it lands at 0.30 and then 0.72, and checked both frames.

---

## 2026-10-21 — Pre-check

Value labels sat on the grey reference bars (now a column to the right); the halfway frame of
two scenes was too sparse (empty chance tracks, and an "always pick: blue" marker, now appear on
their words); the grey reference values were drawn in GHOST, which is for shapes only (now SOFT).
A curved arrow cut across the bar chart; the repeated phrase is marked in red instead.

# FRICTIONAL — Your Unique Count Is A Guess

A dated record of the process behind this piece of work. Append; never
rewrite an earlier entry.

---

## 2027-01-01 — three reels in a week, because two workstreams ran dry

**What happened.** There were no videos left to review and the pipeline is
blocked, so the week went into three explainers instead of one. This is the
first of them.

**Topic selection, and a correction to how I do it.** I offered a shortlist
and Jainil pushed back: *"give me more and better options and before options
make sure that we dont repeat anything."* He was right on both counts. My
list had drifted into one flavour — roughly two thirds of the 32 shipped
reels are "your metric is lying to you" statistics traps, and I had offered
four more of the same. The replacement set was concrete engineering failures
instead, and I checked eleven candidates against every shipped row before
showing any of them. Two were withdrawn before he saw them (train/test
duplicate leakage is 09-25; offline-versus-online metrics is 11-20's
training-serving skew), and two more after reading the rows properly (float
summation order is literally in 10-16's registry entry; retry storms belong
to 12-11).

That check now runs *before* the offer, not after being asked.

---

## 2027-01-01 — the line I wrote that the measurement did not support

**What I wrote.** B04's narration ended *"your error bar on the change is
bigger than the change."*

**What I measured.** Standard deviation **0.87%** against a true move of
**1.00%**. The spread is the *same size as* the change, not bigger than it.

It was arguable on the full range — the observed spread is 4.6 percentage
points wide around a 1-point signal — but as spoken it invites "sd is greater
than signal", which is not what the script produced. I caught it while
writing `FACTCHECK.md`, which is the pass that exists for exactly this: the
numeric reconciliation compares props against the results file and is
structurally blind to numbers inside sentences.

Re-voiced, re-rendered, and recorded rather than quietly fixed. **It is the
second week running that the prose pass caught something the automated
checks could not.**

---

## 2027-01-01 — a component whose picture fit and whose purpose did not

**What I did.** GATE L returned `DigitDiff` for the exact-versus-estimate
beat, and it looked ideal: "two numbers that should be identical, with the
exact character where they stop agreeing picked out."

**What GATE V said.** `MAJOR underfill — content fills only 50% of the safe
area`.

**Why.** `DigitDiff` exists to show *where* two numbers diverge, which is
worth a frame when they share a long prefix — 10-16 used it on
`-48028.30078125` against `-48028.27343750` and passed without a waiver. Mine
were `250,000` and `246,669`, which diverge at the **second digit**. There is
no shared prefix to show, the strings are half the width, and the frame is
half empty.

The underfill was not a QC problem to waive. It was the gate telling me the
component's entire purpose did not apply to my content. Rebuilt as `CardSet`,
which also let the determinism fact ("five runs, five times the same") sit on
the card rather than in a caption.

**What is now understood.** I also declined `SettlingBar` on this reel —
right call, wrong confidence. I declined it by *reading its header* and
noticing it means "the same day re-read as it settles", which is the 09-18
revision argument and the opposite of my claim. I accepted `DigitDiff` by
reading its header too, and got it wrong, because the header described a
shape that matched and a purpose that did not. **Reading the doc comment is
necessary and not sufficient; the only thing that knows is a render.**

**What is still open.** The growth experiment uses independent user sets per
day, which makes it the pessimistic case — real consecutive days overlap and
their errors partly cancel. Stated in `FACTCHECK.md`, not on screen, and a
follow-up reel that measures the overlapping case is the obvious next step.

# FRICTIONAL — Your Split Isn't Fifty-Fifty

A dated record of the process behind this piece of work. Append; never
rewrite an earlier entry.

---

## 2027-01-01 — two-tenths of a second is not margin

**What happened.** The first audio pass came in at **2:59.8** against the
3:00 Shorts cap. Since this channel's Shorts carry no endcard, the Short is
the same length as the master, so that is 0.2 seconds of headroom on a
hard platform limit.

I trimmed B02 and B05 — the setup and the prescription — by about fifteen
seconds total and re-voiced. **Nothing was cut from the argument**; the same
claims are made in fewer words, which on reading them back is an improvement
rather than a compromise. Final: 2:42.3, with 17.7 seconds of margin.

The 12-18 weekly came in at 2:00.6 against the 2:00 *floor* and needed the
same treatment in the other direction. Twice now I have authored to an
estimate and landed within a second of a limit. The estimates in
`build_sheet.py` are guesses; the Kokoro measurement is the only thing that
knows, and I should be targeting the middle of the window rather than
discovering which edge I am near.

---

## 2027-01-01 — I predicted a layout failure and got the direction wrong

**What happened.** B03 was authored as `PairedBars` with **two** rows, a
count that component had never shipped at. I noticed the risk and wrote it
into `PROMPTS.md` before rendering — and then guessed wrong about which way
it would fail:

> "with fewer rows each one gets more vertical space rather than less, so the
> failure mode that has bitten this component family before runs the other
> way here"

It does not. `PairedBars` holds its row geometry fixed and leaves the rest of
the frame empty. Two rows filled **42%** against a 55% floor and GATE V
refused the compile.

Rebuilt as `ClaudeBarChart` with three bars — expected, salted, unsalted —
which carries the same comparison and puts the reference value on the chart
as a bar rather than as a second series.

**The prediction is still in `PROMPTS.md`**, corrected in place rather than
deleted, because a wrong guess that was written down before the evidence is
worth more to the next person than a tidy file.

**And then it happened again the same day.** The third reel of this week used
`PairedBars` at two rows as well, with longer labels and values spanning 9.7
to 100.0 — materially more ink. I predicted *that* would clear the floor. It
produced **exactly 42%**. Content does not move the number; the geometry is
fixed. Logged as **X20**: the schema says `.min(2)` and the component is
unusable below four.

**What is now understood.** Two guesses about layout in one week, both wrong,
both from reasoning about props and schemas instead of rendering. The gate is
not a formality standing between me and a finished reel — on this evidence it
is the only part of the pipeline that actually knows what a frame looks like.

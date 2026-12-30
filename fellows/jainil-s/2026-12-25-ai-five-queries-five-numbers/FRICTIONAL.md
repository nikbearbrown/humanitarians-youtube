# FRICTIONAL — Five Queries, Five Numbers

A dated record of the process behind this piece of work, kept beside the
evidence it describes. Append; never rewrite an earlier entry.

---

## 2026-12-25 — a second explainer, because the pipeline stopped

**What happened.** The notification pipeline is blocked, so Jainil made a
second explainer rather than lose the week. That is the whole reason this
reel exists, and the weekly report says so too.

Three vetted options were offered; he picked this one. Before offering them
I checked each against all thirty shipped registry rows rather than the
eighteen-line do-not-repeat summary — the rule that came out of last week,
when one of my refills turned out to duplicate a reel from October.

**Two candidates were withdrawn before he saw them.** *"You can't average
percentages"* is the same family as 11-13's aggregation reversal, and
*"duplicate delivery / at-least-once"* sits on top of 12-11's retries reel
and his own 11-20 pipeline work. The new rule caught both. It cost nothing
and it is the first week it has run before the offer rather than after a
question.

---

## 2026-12-25 — the beat I planned became the beat I got wrong

**What I expected.** Five queries, five numbers, a wide spread, and a tidy
lesson about writing definitions down. I expected every lever to move the
answer somewhat.

**What the measurement said.** The timezone lever moves it by **37 orders out
of 99,516** — four hundredths of one percent. The grain lever moves it by
**74%**.

That asymmetry is better than the reel I had planned, and it rearranged the
whole piece. The subject stopped being *"definitions matter"* and became
*"you are having the wrong argument"*. Timezones are the meeting everyone
holds. What a row means is the thing nobody raises and the thing that
actually decides the number.

**Where it resisted, and what I refused to do about it.** A 0.04% result on
one of five levers looks like a dead beat, and the fix was obvious: cluster
the orders near month-end boundaries and the cancellation breaks. I did not
do it. That would have been constructing data to produce a result, which is
the thing this whole library of reels exists to argue against.

So the null shipped, and the reel explains *why* it cancels: orders leaving
November at one boundary are replaced by orders arriving at the other.

**And then the honest part that cost me something.** The cancellation depends
on orders being uniform in time. A month-end spike would break it. I know
that is true from the mechanism, and **I did not measure it**, so the
narration says: *"you should measure it rather than take my word for it."*

That sentence is the least comfortable one in the reel. It sits in the middle
of four measured figures and admits the fifth claim is reasoning. Leaving it
unmarked would have been easier and nobody would have caught it.

---

## 2026-12-25 — two components were only ever built for percentages

**What I tried.** Render order counts in the tens of thousands through
`PairedBars`.

**What came back.** `99516.0` and `173091.0` — one decimal place, beside a
`ClaudeBarChart` two scenes earlier printing `99516` and `173091`. The
component hardcodes `toFixed(1)` because it was written for percentages, and
nothing let a caller say otherwise. GATE V cannot see this: the frames are
well composed and the digits are legible, they are simply wrong for the
quantity.

Added a `decimals` prop, **defaulting to 1 so every reel built before it
exists renders byte-identically** (X18).

**Then the preflight earned its keep again.** `PairedBars916` is a separate
file. Adding the prop to the landscape component alone made the Short's sheet
fail:

```
B03 (PairedBars916): unknown prop 'decimals' — not in the schema
```

That is a master that renders and a Short that does not, caught **before a
single portrait frame was spent**. A prop added to a landscape component must
be added to its `916` twin in the same change. Second time this week
`check_props.py` has paid for the afternoon it took to write.

**And one real bleed.** `StageRail` positions `activeNote` absolutely,
centred on the active card, with `whiteSpace: 'nowrap'`. Centred on the
**last** of four stages, a 48-character note ran straight off the right edge
and refused the compile with `edge-bleed`. 2026-12-11 survived the same
component with a 29-character note on stage 3 of 3, which is why it had never
surfaced. The note now wraps against a width clamp (X19), and I shortened
mine to four words because it reads better anyway.

**What is now understood.** Three of this week's four build failures were
components doing exactly what they were written to do for a different reel.
That is the cost of a shared library, and it is still much cheaper than the
alternative — but it means **GATE L finding a component is the start of the
check, not the end of it.** Read what the props actually do before assuming
they do the obvious thing.

**What is still open.** `PairedBars` prints no thousands separators, so the
bars read `173091` rather than `173,091`. `ClaudeBarChart` has the same
limitation, so at least the two are consistent within the reel. A
`groupThousands` prop is the obvious next addition and I did not make it,
because nothing this week needed it badly enough to justify touching two more
components mid-build.

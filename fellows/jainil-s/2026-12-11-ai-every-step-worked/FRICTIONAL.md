# FRICTIONAL — Every Step Worked

A dated record of the process behind this piece of work, kept beside the
evidence it describes. Append; never rewrite an earlier entry.

---

## 2026-12-11 — three options rejected, and what that taught me

**What I tried and expected.** Under the standing instruction I offered three
candidates: survivorship bias in benchmark reporting, regression to the mean
in model-comparison runs, and the clustering illusion in embedding space.
Jainil's reply was short — *"didnt like any of 3 give me better understandable
ideas"*.

**Where it resisted.** I had to work out what was actually wrong with them,
because "didn't like" is not a defect report. All three were the same shape:
a **named statistical fallacy** as the subject, with the AI engineering as the
example. The title named a concept the viewer has to already care about before
the reel can start. *Survivorship bias in benchmarks* tells you nothing about
what breaks.

The second set inverted that. Every title stated **the problem**, not the
name of the thing that causes it. "99% right, 100 times" is a sentence an
engineer has already said out loud about their own system. The fallacy is
still the content — it just is not the headline.

Jainil picked from that set immediately. One round trip, and I think the
lesson is not about these three topics but about where the concept belongs in
the sentence.

**What Claude contributed and what I accepted.** Claude proposed both sets of
candidates with their evidence; Jainil rejected the first set wholesale and
picked from the second. The experiment, the beat structure and the reel are
Claude's.

**What is now understood.** For this track, **the title states the symptom the
viewer has already met; the body supplies the name**. Not the other way round.
This is now the rule I will generate options under.

**What is still open.** Whether the first three topics are bad topics or just
badly framed ones. Survivorship bias in benchmark reporting is a real and
measurable thing; it might ship fine under a title like *"The models that
didn't finish"*. They are still on the candidate list in `videos/REGISTRY.md`
and I have not struck them.

---

## 2026-12-11 — the week nothing died

**What I tried and expected.** After three consecutive reels where a planned
beat died to its own measurement, I expected the same here, and built the
evidence script accordingly — generously, with more sweeps than the reel could
possibly use.

**Every beat survived.** All five sweeps in `reliability_results.json` are on
screen or in the README. That has not happened since October.

**Why, I think.** This topic is **arithmetic, not an experiment**. There is no
sampling, no data-dependent effect that might simply not be there. *p<sup>n</sup>*
is 36.6% at p=0.99, n=100 whether or not I want it to be. The previous three
reels all hinged on an empirical effect — quantisation recall, query
perturbation, stale-vector drift — and an empirical effect is allowed to be
absent.

That is worth writing down because it cuts both ways: a reel that cannot fail
to find its result also cannot discover anything. The 200,000-run Monte Carlo
is not evidence of the claim — the claim is a closed form. It is evidence that
**I did not fumble the algebra**, which is a different and much smaller thing,
and the README says so.

**Where it resisted.** One place, and it was mine.

The first draft of B03's cards and the narration said **"one in 400"** and
**"one in 2,000"**. The exact figures are **1-in-390** and **1-in-1,950**.
Rounding up by 2.5% in a reel whose entire argument is *the demand is harsher
than you think* makes the argument look better than the arithmetic supports.
Caught before audio generation; both now read "about", with the exact figures
in the README and `FACTCHECK.md`.

Small, but it is exactly the failure mode the reel is about. A 2.5% overstate
per claim, compounded over a run of reels, is the same exponent.

**What is still open.** Independence. The whole piece rests on failures being
independent across steps, and in a real agent pipeline they plainly are not —
one malformed upstream record can take out a dozen downstream steps at once.
I state the assumption and move on, because I had no correlated-failure model
I could defend in twenty seconds of narration. A follow-up that measures what
correlation does to the **tail** rather than the mean is a real reel, and it
is the one I would build next on this thread.

---

## 2026-12-11 — a workaround that had been hiding a bug for weeks

**What I tried and expected.** Compile the 9:16 Short. Routine; it has worked
every week.

**Where it resisted.** `compile.py` refused:

```
Frames sampled: 18  ·  BLOCKER: 0  ·  MAJOR: 2
### END_50.png  — MAJOR empty-frame
### END_85.png  — MAJOR empty-frame
```

Both failures were the silent endcard `shorts.py` appends. The toolkit already
has the answer to this — **X13**, logged weeks ago, extended `qc.sparse` to
waive `empty-frame` precisely so the endcard would stop blocking the compile.
The waiver shipped. **Nothing ever set the flag.** `shorts.py` emits the END
beat with `card`, `shot` and `audio_file` and no `qc` block at all.

**The part worth writing down is why nobody noticed.** Deleting the END beat
from the short's beat sheet also makes the compile pass, and the Short that
ships is simply one beat shorter — no warning, no diff, nothing in the QC
report. I checked last week's delivered Short: **`2026-12-04` has no END beat
and no `media/END.png`.** That is the workaround, left in place, invisible in
the output. The endcard has been *absent* from delivered Shorts rather than
*present and waived*, and the delivered file cannot tell you which.

A workaround that produces a plausible artifact is worse than a crash. The
crash would have been fixed in October.

**What I did.** Fixed `shorts.py` to stamp the waiver on the beat it
generates, with the reason inline (**X16**). While in there, fixed a second
thing the compiler had been *warning* about rather than refusing: the endcard
was drawn at 1080×1920 and bicubic-upscaled into a 2160×3840 delivery. Every
length in `endcard_png()` was an absolute pixel count, so it is now a fraction
of the canvas and the card renders at delivery size (**X17**). The
1080×1920 rendering is byte-for-byte unchanged.

**What is now understood.** A `WARNING` that nothing ever acts on is a defect
with a longer fuse than a `REFUSED`. This one had been printing on every
Short since the endcard was added.

**What is still open.** `2026-12-04`'s Short is missing its endcard. It is
**staged but not yet uploaded**, so unlike a published reel it could be
re-rendered — about fifteen minutes of portrait renders and one compile. That
is Jainil's call, not mine; it is flagged for him rather than quietly redone.
`2026-11-20` and `2026-11-27` are in the same position and should be checked
the same way.

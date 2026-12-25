# FRICTIONAL — Your Model Can't Beat Your Labels

A dated record of the process behind this piece of work, kept beside the
evidence it describes. Append; never rewrite an earlier entry.

---

## 2026-12-18 — two cuts passed every gate with text missing from them

**What I tried and expected.** Ordinary build. Evidence script, beat sheet,
audio, render, compile, GATE V, ship.

**What happened.** The 9:16 compile was refused on a portrait overflow, which
is routine. Investigating it, I wrote a small preflight that reads each
Remotion component's zod schema and checks the beat sheet's props against it
before a render is spent — something that did not exist, despite the standing
rule that props must match the schema.

I ran it on the week's two reels, which had **already rendered and already
passed GATE V at 0 BLOCKER / 0 MAJOR**, and it reported five errors each. My
first assumption was that I had written a bad checker.

I had not. Three prop keys were wrong:

| I wrote | The schema wants |
|---|---|
| `cards[].heading` / `body` | `cards[].title` / `lines[]` |
| `stages[].detail` | `stages[].sub` |
| `outputLines` | `output` |

Only the first crashed, because `CardSet` maps over `lines`. **The other two
rendered beautifully.** A zod object is non-strict by default: it strips the
unknown key and falls back to the default. So `StageRail` drew three stages
with no sub-text and the composer drew an empty output block, and both 4K
masters compiled clean and were queued for delivery, missing about a third of
the writing in those beats.

**GATE V measures ink coverage and edge-bleed. It cannot know a sentence is
absent.** That is not a flaw in the gate; it is a gap nothing was covering.

**Then it got worse, and better.** While looking at the Short's contact sheet
to diagnose the overflow, I read the composer footer. It said
**`@NikBearBrown`**. `ClaudeComposerAsk` defaults `folderLabel` to that handle
and every prior reel overrides it; I had not. Two finished `@HumanitariansAI`
masters, both passed by every gate, both carrying another channel's name in a
perfectly legible, perfectly placed line of type.

That is the third time a wrong handle has reached a finished cut. X11 records
`@nikbearbrown` on a Short, and `@Musinique` before that.

**What I did.** `runtime/scripts/check_props.py`:

- validates every beat's props against the component's zod schema — required
  keys, unknown keys, array `.min`/`.max`, element objects
- **errors when a prop is unset and its schema default starts with `@`**,
  because inheriting somebody else's handle is never what was meant
- reports zod forms it cannot parse as "not checked" rather than guessing

It reproduces all five errors on the broken sheets and is clean on 11-27,
12-04 and 12-11. Logged as A29 and A30.

**What is now understood.** The thing I keep relearning is that **a silent
success is more dangerous than a crash.** Last week it was an endcard that
vanished from Shorts because deleting the beat also made the compile pass
(X16). This week it is prop keys that vanish because zod strips them politely.
Both produced plausible artifacts. Both survived every gate. Both were found
by accident, while looking for something else.

The gates check what they can measure. They cannot check that what is on
screen is what I meant to put there, and I should stop expecting them to. The
contact sheet is not a formality — it is the only step in this pipeline where
a human-equivalent reads the frame.

**What is still open.** `check_props.py` is a text-level reader of the zod
schema, not an evaluator. Unions, refinements and computed defaults are
reported as unchecked. The honest version of this tool would run the schema
through node and parse the props properly. That is a better job than the one
I did, and it is not done.

---

## 2026-12-18 — the week nothing in the experiment fought back

**What I tried and expected.** After three reels where a planned beat died to
its own measurement, and one (12-11) where nothing did because the subject was
arithmetic, I expected this one to be a coin-flip: it is an empirical effect,
so it was allowed to be absent.

**It was not absent. It was bigger than the plan.** The design was "wrong
labels cap you, and the cap is lower than people think". The measurement
produced something better: at step 100 the model sits at **93.84%** on clean
labels, **fourteen points above the 80% ceiling its own test set could report**,
and then throws 17.7 of those points away fitting 815 individual mistakes.

That reframed the title. "Your model can't beat your labels" is false about
the model and true about the *measurement* — and training to convergence
makes the model come down to meet the measurement. The reel is better for the
experiment disagreeing with the pitch.

**Where it resisted.** The original epoch budget was 4,000 for the sweep,
chosen without thinking. That turns out to be deep into memorisation, which
is why the sweep in §2 of the README reads as "the model lands at its label
quality". It is a true result at that budget and the reel frames it as such —
*"which sounds like a law of nature, and is not"* — but had I picked 500
epochs the whole piece would have had a different and weaker shape. I got a
good reel partly by not thinking carefully about a hyperparameter, which is
worth writing down.

**What is still open.** Correlated label noise. Real mislabelling clusters on
hard examples near the boundary, and both the ceiling and the memorisation
curve would behave differently. Stated as an assumption, not modelled, and the
obvious follow-up.

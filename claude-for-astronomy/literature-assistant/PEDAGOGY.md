# PEDAGOGY — Ep. 23, *Ask for the List.*

Reel: `literature-assistant` · playlist **AI in Astronomy & Space Science** ·
channel **@HumanitariansAI** · register **Plain** · audience **STUDENTS**.

Source topic: `weekly_stem_videos/ideas.md`, Astronomy #23 — *AI research
assistants for astronomers.*

---

## 1. What a viewer should be able to do afterwards

Not "know that language models can search papers". The skill is a habit:

> **Ask for the ranked list, then choose how far down it to read — from what
> being wrong would cost you.**

The episode makes that choice numerical. `C(k) = (1-g)^k·D + k·c` has a
minimum, and the minimum moves by a factor of twenty between two questions a
student might ask the same tool on the same afternoon. Nothing about the
model changes; only `D` does.

## 2. Where the spine question lands — when to use AI, and when not

This is the clearest *crutch versus scaffold* case I have built, because here
the crutch has a price tag.

- **Use it.** A thirty-year career publishes 1.29 million papers and one
  person reads about 3,000 — 0.23%. Nobody is "keeping up". A ranked list is
  the only way a student can reach work they did not know existed.
- **Do not lean on it.** The summary is the crutch, and B08 prices it: one
  paragraph instead of a list is **k = 1, chosen for you**, which on the
  question "has anyone already done this?" is 1,700 expected hours against
  23. The convenient output is the expensive one.
- **And know when to stop.** B09: if the paper is not in the index, `C(k)` is
  monotone increasing — there is no best k, and more searching is pure cost.
  The right move is to stop and ask a person who was there.

For students specifically: this is the honest answer to "is using AI for my
literature review cheating?" The useful framing is not permission, it is
**what the tool is for.** It finds candidates. It does not do the reading,
and it cannot tell you how much reading your question deserves.

## 3. Honesty checks I made myself

- **The headline is falsifiable and the falsification ships** as B09, and it
  is produced by the code rather than written in: `best_k()` is solved by an
  integer scan precisely so that it returns **0** at `g = 0`, where the
  closed form is undefined.
- **B08 is kept honest by C8.** On the small question a summary really is the
  right call (3.90 h against the optimum's 3.89 h) and the reel says so. A
  version that only showed the 74× would be a scare, not a lesson.
- **The retriever model is stated, not measured.** One parameter, `g`, with a
  geometric rank distribution. `SOURCES.md` and `FACTCHECK.md` F3 both say
  this plainly. What it buys is a closed form to check the scan against; what
  matters is the *shape* — that k* moves with D and collapses with g — and
  that does not depend on the particular curve.
- **No real system is named or graded.** The film does not claim a figure for
  any product, tool or service, and does not say how good any particular
  retriever is.

## 4. Fence against the rest of the playlist

Checked against the `ideas.md` Notes and all 22 built episodes. This is about
the **published record**: it does not classify or triage observational data
(Eps. 02, 03, 10, 14), does not plan observations (Ep. 17), and does not
digitise historical plates or logbooks (Ep. 27 recovers *measurements from
images*; this searches text that is already indexed — and B09 is explicit
that un-indexed material is exactly where this method fails). Ep. 21 set a
decision rule on a stream; Ep. 22 converted model capability into altitude;
this one prices a single stopping decision.

## 5. Voice

Kokoro `af_bella`, as Eps. 06–22 were, against the channels table's current
`am_onyx`. A deliberate, recorded deviation for series continuity.

## 6. Cost

Fellow Tier throughout — Kokoro, Manim, Remotion, all local. **$0.00.**
Nothing published.

---

**VERDICT: PASS.** Clear to generate audio and build.

**Om Mali**
25 / 12 / 2026

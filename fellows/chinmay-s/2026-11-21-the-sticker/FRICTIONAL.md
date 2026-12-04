# Frictional log — The Sticker

## 2026-11-21 — 5:17, 17 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidLoRA.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch LoRA notebook —
a 109,751-parameter character model, NumPy only, adapted to a new writing style.

**What I tried, and what I expected.** I expected the usual LoRA pitch: freeze the big
model, train a tiny adapter, get the same result for 2% of the numbers, and — this is
the part everyone adds — the original is protected because you never touched it.

**Where it resisted, and what I did next.**
* The notebook measures the old job after adaptation, and the answer is the opposite of
  the pitch. **Every rank forgot more than full fine-tuning did.** Full fine-tune left
  the old job at 3.258; rank 1 at 3.751, rank 2 at 4.28, rank 8 at 4.793. I sat with
  that for a while, because the easy move is to mention it once and move on.
* Instead I made it the spine. Beats 8 through 11 are the turn: ask the question, give
  the honest no, explain why it still happens, and then land on the claim that *is*
  true — the forgetting is reversible. One of these you can undo by deleting a 33.9 KB
  file; the other you cannot. That is a smaller claim than "it protects the model" and
  it is the one the data supports.
* Wrote the surprise into the build as an assertion:
  `assert all(v["a"] > FULL_A for v in RANKS.values())`. If a future run of the notebook
  flipped the result, the build fails rather than quietly shipping a reel whose argument
  no longer matches its own evidence. That felt like the right place to put a claim I
  care about.
* Five cartoon scenes came in under the 13-second dense-scene floor on the first pass.
  Lengthened all five with real content — what the sticker starts as, why zero
  initialisation matters, what "size" means — rather than padding the narration out.

**What Claude contributed, and what I did with it.** Mine: the decision to lead with the
forgetting result instead of burying it, and the reframing from "protects" to
"reversible". Claude's: five cartoon scenes, the notebook parsing, and the eight
assertions including the one that pins the surprise.

**What I understand now, and what I still do not.**
* Understood: the interesting result in a notebook is usually the one that contradicts
  the technique's own marketing. Those are worth building a video around, not a footnote.
* Understood: "reversible" and "protective" sound similar and are not the same claim.
  Being precise about which one you are making is most of the honesty.
* Not resolved: rank 4's old-job loss (8.073) is worse than rank 8's (4.793), which is
  not a clean monotone story. I show the row as measured and do not draw a trend line
  through it. At 109,751 parameters with short training this is plausibly just noise —
  but I cannot prove that from the notebook's outputs, so the reel does not claim it.
* Not resolved: this is four orders of magnitude below a real LLM. The mechanism
  transfers. Whether the *direction* of the forgetting result transfers, I do not know.

# Frictional log — The Team of Specialists

## 2026-11-28 — 4:33, 16 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidMoE.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch Mixture-of-Experts
notebook — eight small experts, a gating network, four kinds of question, NumPy only.

**What I tried, and what I expected.** I expected the lead to be "many small brains are
better than one big one", which is how MoE is usually sold.

**Where it resisted, and what I did next.**
* That lead is not true here. The MoE gets 68.1%; the big dense model gets 70.8%. If I
  had led with "better", the reel would have had to hide its own comparison table. So
  the claim became the honest one: **parameters held and parameters used are different
  numbers.** 13,456 held, 1,664 doing work on any one question. That is the reason the
  architecture exists, and it is a thing a child can see on a diagram of desks.
* Then the notebook hands you the failure for free. Run the router without a balancing
  term and look at who actually gets the work: the load shares came out
  `[0.5, 0, 0.5, 0, 0, 0, 0, 0]`. Two specialists doing everything, six idle, and you
  are still paying to store all eight. I gave that its own cartoon beat, because "go and
  look at who is actually busy" is a transferable instinct and not just an ML fact.
* I wrote the thesis into the build as a pair of assertions rather than prose:
  `MOE_F < 1.2 × SMALL_F` and `MOE_P > 5 × SMALL_P`. Cheap to run, and if a future run
  of the notebook lost the sparsity the build fails instead of shipping a saving the
  data no longer shows.
* The fix beat was the one I rewrote most. The temptation is to narrate it as the
  router getting smarter. It does not get smarter — it gets a new rule and is scored on
  it. That distinction is the same one that showed up in the GAN reel a fortnight ago
  (variety disappears because variety is never scored), and I wanted the two reels to
  agree with each other rather than each inventing its own vocabulary.

**What Claude contributed, and what I did with it.** Mine: dropping the "better than one
big brain" lead once the table contradicted it, and the insistence that the fix is a rule
change and not an intelligence change. Claude's: five cartoon scenes, the notebook
parsing, the eight assertions.

**What I understand now, and what I still do not.**
* Understood: when the headline claim and the comparison table disagree, change the
  claim. The reel is better for it — "cheaper, not better" is a more interesting thing
  to tell a child than another superlative.
* Understood: two reels built a fortnight apart should use the same words for the same
  mechanism. "It is scored on it, so it does it" now carries across both.
* Not resolved: the gains are small — 65.7% to 68.1% across both fixes. I say so on
  screen. I do not know how much of that is the fix and how much is a tiny model on a
  toy task having a good day, and the notebook's outputs cannot tell me.
* Not resolved: the eight desks are schematic. Which desks light up matches the recorded
  load shares; the individual questions do not replay the notebook's inputs.

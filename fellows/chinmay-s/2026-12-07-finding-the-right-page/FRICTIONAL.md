# Frictional log — Finding the Right Page

## 2026-12-07 — 6:16, 19 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidRAG.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch RAG notebook —
120 invented products, a 240-question golden set, and an evaluation harness that grades
retrieval and reading separately.

**What I tried, and what I expected.** I expected the usual RAG explainer: here is the
open-book exam, here is the vector search, look how well it answers. The demo.

**Where it resisted, and what I did next.**
* The notebook is not built around the demo, it is built around three places the thing
  falls over, and all three are measured. Bare sentence chunks score **0%** — not low,
  zero — because "it weighs 2.7 kg" does not say what weighs 2.7 kg and all 120 products
  have a sentence like it. Writing the product name onto every chunk, nothing else,
  takes it to 71%. That is the cheapest fix in the whole notebook and it is the one
  people skip, so it became the first cartoon scene.
* I had one row of the final table badly wrong. The keyword searcher never answers a
  made-up question, and its eager and careful rows are *identical*, which I first read as
  "BM25 is the safe one". It is not safe, it is blind: the questions say *cost* and the
  pages say *costs*, so for a product that does not exist it never retrieves a price to
  misuse in the first place. The same blindness is why it misses half the real questions.
  I wrote that reversal into the build as `assert E2E[("BM25","naive")] == E2E[("BM25","careful")]`
  — the identical rows *are* the evidence for the claim, so now the claim fails loudly if
  they ever stop being identical.
* The ending changed once I lined the table up properly. I assumed "careful" was the
  usual safety-versus-accuracy trade. It is not: the careful reader answers **none** of
  the 30 made-up questions where the eager one answers 97%, *and* it is the most accurate
  row on the board, 95% against 93%. Being careful was free. That is the beat I ended on.
* **Caught a real pedagogy bug in my own scenes at the pacing audit.** All five cartoon
  scenes staged their reveals in the first two seconds, because I had written the spring
  delays in frames (10, 30, 62) without checking them against the narration, which runs
  27–30 seconds. The sticky-note scene was the bad one: it showed the product names on
  the notes *while the narration was still asking why eight identical notes cannot be
  told apart*. It gave away the answer before posing the question. Made the reveal a prop
  instead of a timer, split that beat in two so one shows the problem and the next shows
  the fix, and restaged the other four so each reveal lands when the narration reaches it.
* Two beats came in at 35 and 28 seconds on a single static card. Split both. Total
  runtime did not change; it is the same words on two cards instead of one.

**What Claude contributed, and what I did with it.** Mine: leading with the three traps
rather than the demo, and the decision to end on "careful costs nothing" once the table
contradicted what I assumed. Claude's: five cartoon scenes, the notebook parsing, the
eleven assertions — and the pacing audit that caught the reveal-before-the-question bug,
which I would not have seen until watching the finished cut.

**What I understand now, and what I still do not.**
* Understood: an assertion can pin a claim about *two rows being equal*, not just a
  value. That is a shape I had not used before and it is the right guard for "this looks
  like wisdom but it is a blind spot".
* Understood: scene timing is part of the teaching, not decoration. A reveal that fires
  early does not just look wrong, it answers the question before the viewer has been
  asked it. Frame-count delays need checking against the real audio, every time.
* Not resolved: the whole-document row scores a perfect 100% and I deliberately kept it
  off screen as a recommendation, because it only works when documents are seven short
  sentences that each name their product. I am fairly sure that is the right call and
  slightly uneasy that the reel shows a number it then declines to recommend.
* Not resolved: the notebook's reader is a rule, not an LLM, which is what makes the
  retrieval half measurable. The reel describes what the checking does and does not claim
  a real model would do it unprompted. Whether a child hears that distinction, I do not know.

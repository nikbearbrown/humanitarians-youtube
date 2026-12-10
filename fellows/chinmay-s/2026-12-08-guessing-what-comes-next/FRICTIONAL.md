# Frictional log — Guessing What Comes Next

## 2026-12-08 — 5:32, 17 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidSpec.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch speculative
decoding notebook — a 108,199-parameter target GPT, a 5,367-parameter draft, and the
accept/reject rule that makes the output provably identical to the target's own.

**What I tried, and what I expected.** I expected to explain the speedup and assert the
exactness, because the proof is a page of algebra and you cannot put algebra in front of
a ten-year-old.

**Where it resisted, and what I did next.**
* You do not have to. The notebook does not prove exactness with algebra, it proves it
  with an *experiment*, and the experiment is the better thing to show. It builds a
  deliberately terrible guesser — one that writes visibly differently from the target —
  hands it the job, and measures whether anything changed. Nothing did. That became the
  spine, beats eight through ten.
* The piece that makes it legible is the one most explainers leave out, and I nearly left
  it out too: the **noise floor**. Two batches of the target's own writing differ from
  each other by 0.035, because sampling is random. Without that yardstick on screen,
  "0.031" is a number with no meaning. With it, it means indistinguishable. So the chart
  shows the target measured against *itself* as the top row, before anything else.
* I had to stop myself inventing numbers. The leftover-distribution scene wants two
  probabilities — how sure the guesser was, how sure the big one was — and the notebook
  records neither, because it never prints per-token probabilities for a rejected guess.
  Drawing plausible-looking bars would have been the easy thing and would have put two
  invented figures on screen in a reel whose whole subject is not changing the numbers.
  Stripped the percentage readouts, kept the bars as relative heights, and put
  "drawn to explain the rule — not measured values" in the corner of that scene.
* `assert G_SAME` is the smallest and most important line in the build. The notebook
  checks that greedy speculative decoding gives a byte-identical sentence to greedy
  decoding alone. That boolean is the reel's entire claim, so the build now fails if it
  ever comes back False rather than shipping a video that says "identical" over data
  that no longer agrees.
* Same scene-pacing bug as the RAG reel built the day before: spring delays written in
  frames, all firing inside two seconds, against narration running 27–30 seconds. The
  proof chart was the worst — the narration walks top row, bottom row, then the middle
  row as the punchline, but all three appeared at once. Gave each row an explicit delay
  from the beat sheet so they arrive in the order the narration names them.
* One beat came in at 31.7 seconds on a single scene. Rebalanced the accept rule across
  two beats: the keeping rule on the jars, the leftover rule and the exactness on the
  next card.

**What Claude contributed, and what I did with it.** Mine: building the reel around the
notebook's own stress test rather than around the speedup, and the refusal to invent the
two jar probabilities. Claude's: five cartoon scenes, the parsing, the ten assertions,
and spotting that the proof chart revealed its three rows in the wrong order.

**What I understand now, and what I still do not.**
* Understood: "build the worst case yourself and measure it" is a more teachable idea
  than any proof, and it is transferable far outside this subject. That is what the
  closing beat asks the viewer to copy, not the decoding trick.
* Understood: a yardstick has to be established before the measurement, or the
  measurement is unreadable. I will be reaching for a noise floor more often.
* Not resolved: the speedup here is counted in target passes, not seconds, because on a
  NumPy CPU a five-position pass genuinely costs more than a one-position pass and
  wall-clock would show no gain at all. The reel counts "walks to the library" and never
  claims a measured time saving. That is honest and it is also less satisfying than a
  stopwatch, and I do not have a better answer.
* Not resolved: our draft is only 20× smaller than the target and gets 95% of its guesses
  kept, which is a property of a toy review grammar rather than of real text. The
  mechanism transfers. The acceptance rate certainly does not, and I say so, but a child
  may still come away with 95% in their head.

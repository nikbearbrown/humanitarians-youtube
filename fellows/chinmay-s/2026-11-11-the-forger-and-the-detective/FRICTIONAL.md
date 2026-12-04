# Frictional log — The Forger and the Detective

## 2026-11-11 — 4:15, 16 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidGAN.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch GAN notebook —
29 cells, NumPy only, a toy 2D problem and then a small image GAN.

**What I tried, and what I expected.** I expected the standard shape: here is a forger,
here is a detective, they get good by competing, look at the pictures.

**Where it resisted, and what I did next.**
* The notebook deliberately runs **both** classic failure modes instead of only the
  happy path, then checks whether the standard fix actually helps across five seeds,
  then finds the same failure again in its own image GAN. That structure *is* the reel,
  so I kept it rather than flattening it into a demo. Mode collapse gets three beats,
  and the one that matters explains why collapse is *rational*: every fake is judged
  alone, never as a set, so variety is never scored and therefore disappears.
* An assertion caught a bug of mine that would otherwise have shipped. My regex for the
  fixed model's quality figure anchored on `"with minibatch std"`, which also appears in
  the five per-seed lines *above* the summary row — so with `re.S` the lazy match ran
  forward and picked up the plain GAN's **84%** instead of the fix's 86%. The reel would
  have claimed, confidently and on screen, that the fix changed nothing about quality.
  Anchored the pattern to the summary row and added `assert int(FIX_Q) >= int(PLAIN_Q)`
  so this class of mis-anchoring fails the build instead of printing a wrong number.
* Caught one visible typo at the contact-sheet stage: the shape bar chart read
  `crosss`, because the label code appended `s` to the notebook's own `cross`. Fixed the
  pluralisation, re-rendered that single beat, re-ran the stream audit and recompiled.

**What Claude contributed, and what I did with it.** Mine: keeping the two failure modes
as the spine instead of the demo; the framing that collapse is a rule problem rather than
a brain problem. Claude's: five cartoon scenes, the notebook parsing, and the assertions
— one of which caught the regex bug above within seconds of being written.

**What I understand now, and what I still do not.**
* Understood: assertions that encode the *argument* (`FIX_M > PLAIN_M`, `FIX_Q >= PLAIN_Q`,
  `rings < 0.35 × max`) catch the errors that a value check never would. A figure can be
  perfectly well-formed and still be the wrong figure.
* Understood: the contact sheet earns its place. A typo three characters long survived
  a typecheck, a stream audit and a clean compile, and only a rendered frame showed it.
* Not resolved: the eight-clump animation is schematic. The mechanism matches the
  notebook — clumps found one at a time, collapse hopping between them — but the
  specific dots are drawn parametrically and do not replay its arrays.
* Not resolved: the image GAN's shape counts are "by nearest real shape", which is the
  notebook's own classification of its samples. That is a reasonable measure and it is
  also not a human looking at the drawings.

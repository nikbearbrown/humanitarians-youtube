# Frictional log — Why You Decide the Rules Before You See the Results

*Drafted with Claude from the build logs and this session; reviewed by me.*

## 2026-12-06 — STEM explainer, both cuts and final masters

- **Drive:** https://drive.google.com/drive/folders/1sboI6X6aAOXLBc_0Wl8NB2xoJ0DX_rGH?usp=drive_link
- **Folder:** [README.md](README.md) · [SOURCES.md](SOURCES.md) · [BUILD-LOG.md](BUILD-LOG.md) · [vertical/BUILD-LOG.md](vertical/BUILD-LOG.md)

**What I decided.**
- This week's STEM topic is pre-registration, told as: the problem, what it is, a simple example,
  my Mycroft module registering its rules first, what it does and doesn't guarantee, and a prompt for the viewer.
- Sources: no claim may rest on Nosek et al. (2018) unless the exact claim can be checked in the paper.
  The paper couldn't be opened, so it isn't cited. Every general claim rests on the Center for Open Science
  page, and anything else is labelled INFERENCE in `SOURCES.md`.
- I reviewed the narration and on-screen text before anything was built.
- Before finals: the AI-voice note on B01 and on the closing card, in soft ink, matching my
  insider-signals-scoring video. Then I signed off the pedagogy check (PASS, known weaknesses accepted).

**What Claude did.**
- Drafted the narration, on-screen text, beat sheets and Manim scenes, and computed B03's number with a
  script (`evidence/twenty_tests.py`: exact 0.6415, seeded simulation 0.6421).
- Built both orientations and ran the gates. It fixed several layout problems, including one the gates missed
  (a box cutting through a heading in the vertical B08).
- While making the finals it found two problems:
  - The B08 Mycroft box border read as overlapping text, and passed only on a mid-fade frame. The border
    is now grey.
  - Three drawn beats each ended one frame short, so the end of the narration was cut. The cause was the
    scenes' rounding and Manim's render cache.
  - Both were fixed and re-checked before the final masters.
- Reported, without changing the shared toolkit, that the toolkit's build-stamp step fails and leaves beat
  timings stale.

**What I corrected.**
- B06: Claude's first version of the Mycroft timeline didn't match the commit history. I rewrote it: "My project wrote its first rules before any price existed, and every
  later rule before any return was viewed." The on-screen text was changed to match.
- B07: "Then it fixed the backtest" became "Then it locked in the backtest plan".
- The longer AI-voice footer was replaced by the short note.

**Still open.** PM review and the YouTube 4K check. Mycroft's backtest (Rule 14) has not run, so the film
makes no claim about results.

# SOURCES — claude-hai-dqn

Full claim-by-claim table: FACTCHECK.md.

- Mnih et al. 2013, arXiv:1312.5602 — https://arxiv.org/abs/1312.5602
- Mnih et al. 2015, Nature 518 — https://www.nature.com/articles/nature14236
- Kumaran & Hassabis, Google Research blog, 25 Feb 2015 — https://research.google/blog/from-pixels-to-actions-human-level-control-through-deep-reinforcement-learning/
- van Hasselt et al. 2015 (Double DQN; reprints Nature DQN scores) — https://arxiv.org/abs/1509.06461
- Bellemare et al. 2016 (Montezuma's Revenge, sparse reward) — https://arxiv.org/abs/1606.01868
- Silver et al. 2016, Nature 529 (AlphaGo) — https://www.nature.com/articles/nature16961
- Tunnel game counts in coverage: Holloway (≈500) https://holloway.com/g/making-things-think/sections/deepmind-learning-from-experience · Discover (600) https://www.discovermagazine.com/technology/googles-artificial-intelligence-masters-classic-atari-video-games

Corrections applied while scripting (DOUBLE-CHECK LAW):
- "Human level" is the paper's own bar: ≥ 75% of a professional tester's score (normalised against random play). Stated on screen.
- Hassabis's game count has no verbatim transcript found; shown as a paraphrase, "a few hundred games" (coverage says 500–600).
- Target network belongs to the 2015 paper (2013 had replay only); the narration does not date each trick.

Evidence run: evidence/dqn_toy.py (numpy 2.5.3, seed 2013). Hesitant-writer seed: dqn-f.

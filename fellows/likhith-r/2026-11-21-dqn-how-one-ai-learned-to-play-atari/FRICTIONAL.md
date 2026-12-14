# Frictional Log — DQN: How One AI Learned to Play Atari

> Append dated entries as you go; never rewrite an earlier one.

## 2026-11-21 — Build a 60-second explainer on DQN, in 16:9 and 9:16

*Drafted with Claude Code from the build record and reviewed by me.*

- **What I tried, and what I expected:**
  I gave eight points, from the Breakout tunnel to Montezuma's Revenge, and expected a tiny DQN on a toy game to be enough to show Q-values and learning on screen.

- **Where it resisted, and what I did next:**
  The first toy run worked but its Q-values were unreadable (every move about 1.3), because the target leaked across balls. Ending each ball's episode fixed that without touching the settings. The Nature paper couldn't be read in the build session, so two numbers were flagged until I checked them in the paper. At the master stage the type check flagged the bricks, ladders and bars as text, so their colours and sizes changed.

- **What Claude or another person contributed — and what I accepted, changed, or rejected:**
  Claude Code drafted the beat sheet, wrote the numpy DQN and the scenes, checked the claims against the 2013 and 2015 papers and later work, and fixed the audio, layout and type-check issues. I accepted showing the draft run as superseded instead of hiding it, and confirmed the two flagged numbers myself.

- **What I understand now, and what I still do not:**
  I understand what a Q-value is and why replay and a frozen target keep the learning steady. I still don't fully understand how later methods add curiosity to solve games like Montezuma's Revenge.

- **Evidence:** [beat sheet](beat_sheet.json) · [vertical beat sheet](vertical/beat_sheet.json) · [build log](BUILD-LOG.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/)

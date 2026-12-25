# PROMPTS — Spotting a Market Regime

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

No open slots: every beat is generated from code and toolkit components. No pantry media, and no
paid or generated imagery.

## B80 — the viewer's prompt (shown in the composer and read aloud)
> Write numpy code for a 2-state Gaussian hidden Markov model (forward-backward + Baum-Welch) on
> synthetic calm and stormy daily returns. Measure how many days late it flags each storm. Then make
> stormy days only 1.5x as volatile: longer or shorter delay?

What to expect (code/results.json → sensitivity): **longer**. With stormy days 1.5× as volatile as calm
ones, the median real-time delay rises from 2 to 6 days and 10 of 27 storms are never flagged (6 of 27
at 2×). The regimes look more alike, so the filter needs more days of evidence.

## B00 — the ask shown in the cold open
> Can a model tell a calm market from a stormy one, and how late does it notice a switch?

## Build brief (for the record)
Brutalist toolkit (brutalist.art @ a99b5323), ai-explainer chassis, the claude-hai brand and the
Boopesh house look. Executable evidence: `code/regime_hmm.py`, numpy only, seed-locked, run twice.
Paper anchor: Hamilton (1989), not readable from this machine (⚠️ in FACTCHECK.md, nothing quoted).

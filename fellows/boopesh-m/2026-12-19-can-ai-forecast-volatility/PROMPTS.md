# PROMPTS — Can AI Forecast Volatility?

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

No open slots: every beat is generated from code and toolkit components. No pantry media, and no
paid or generated imagery.

## B80 — the viewer's prompt (shown in the composer and read aloud)
> Write numpy code: simulate a GARCH(1,1) market, then forecast tomorrow's volatility with a 20-day average, a
> GARCH fitted by maximum likelihood, and ridge regression on the last 20 squared returns. Score each against the
> true volatility. Guess first: with 40 years of training data instead of 10, does ridge catch GARCH?

What to look for: the guess comes first. In `code/volatility.py`, run on 200 synthetic markets, the ridge model's
average error cut (against the long-run average) rises from 61.9% with 10 training years to 73.7% with 40, but
GARCH reaches 95.5% and the ridge beats it in 0 of 200 markets. More data helps the learned model; it does not
catch a model that already has the right shape. (With only 2 training years the ridge falls to 28.5%.)

## B00 — the ask shown in the cold open
> Can a model forecast how much prices will move tomorrow, even if it can't call the direction?

## Build brief (for the record)
Weekly STEM explainer (AI in finance) for Boopesh M., week of 13–19 Dec 2026. Brutalist toolkit
(brutalist.art @ a99b5323), ai-explainer chassis, the claude-hai brand and the Boopesh house look. Executable
evidence: `code/volatility.py` (numpy simulation, seed-locked, run twice, identical). Paper anchors: Engle (1982)
and Bollerslev (1986), not reachable from the build machine; cited for the idea only (⚠️ in FACTCHECK.md).

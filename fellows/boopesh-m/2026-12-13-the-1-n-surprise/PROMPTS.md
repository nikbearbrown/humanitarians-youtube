# PROMPTS — The 1/N Surprise

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

No open slots: every beat is generated from code and toolkit components. No pantry media, and no
paid or generated imagery.

## B80 — the viewer's prompt (shown in the composer and read aloud)
> Write numpy code for a synthetic market of 10 assets. Compare equal weights with a mean-variance optimiser
> estimated from 60 months, scored on the true parameters. Guess first: with 50 assets, does the optimiser need
> more data or less?

What to look for: the guess comes first. With more assets there are more means and covariances to estimate
from the same months, so the optimiser needs more data, not less. The paper's Proposition 1, re-run in
`code/one_over_n.py` for its US-stock calibration, gives 3,239 months for 25 assets and 6,470 for 50.
(The viewer's own 50-asset simulation was not run in this build; it is the viewer's experiment.)

## B00 — the ask shown in the cold open
> Why does a portfolio optimiser that learns from data often lose to splitting money equally?

## Build brief (for the record)
Weekly STEM explainer (AI in finance) for Boopesh M. Brutalist toolkit (brutalist.art @ a99b5323), ai-explainer
chassis, the claude-hai brand and the Boopesh house look. Executable evidence: `code/one_over_n.py`, numpy only,
seed-locked, run twice (7 Dec and again 13 Dec, identical). Source: DeMiguel, Garlappi & Uppal, RFS 2009 (read).

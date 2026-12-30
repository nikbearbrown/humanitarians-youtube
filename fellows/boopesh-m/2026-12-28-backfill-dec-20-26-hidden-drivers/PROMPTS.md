# PROMPTS — Can AI Find a Market's Hidden Drivers?

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

No open slots: every beat is generated from code and toolkit components. No pantry media, and no
paid or generated imagery.

## B80 — the viewer's prompt (shown in the composer and read aloud)
> Write numpy code: simulate 50 stocks driven by 3 hidden factors (market, sector, rates) plus noise, 10 years of
> daily returns. Fit PCA on the first 5 years and correlate the top 3 components with the true factors on the last
> 5. Guess first: learning from only 21 days, does PCA still find the rates factor?

What to look for: the guess comes first. In `code/hidden_drivers.py`, learning from only the last 21 days before the
test years, the rates component's correlation with the true rates driver is 0.15 on the main market and 0.32 at
the median over 200 more markets (0.71 and 0.77 with five years). The market component barely notices: 0.97 either
way. Strong drivers show up in a month of data; weak ones need years.

## B00 — the ask shown in the cold open
> Can PCA find the hidden forces that move a market, from the returns alone?

## Build brief (for the record)
Weekly STEM explainer (AI in finance) for Boopesh M., a **backfill** for week 11 (20–26 Dec 2026), built on
28 Dec 2026. Brutalist toolkit (brutalist.art @ a99b5323), ai-explainer chassis, the claude-hai brand and the
Boopesh house look (copied from the week 10 STEM reel). Executable evidence: `code/hidden_drivers.py` (numpy
simulation, seed-locked, run twice, identical). Paper anchors: Connor & Korajczyk (1986) and Avellaneda & Lee
(2010), not reachable from the build machine; cited for the idea only (⚠️ in FACTCHECK.md).

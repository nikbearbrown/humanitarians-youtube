# PROMPTS — Catching the Odd Trade

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

No open slots: every beat is generated from code and toolkit components. No pantry media, and no
paid or generated imagery.

## B80 — the viewer's prompt (shown in the composer and read aloud)
> Write Python with scikit-learn: make 2,000 synthetic trades (size, price gap), plant 20 odd ones, fit an
> Isolation Forest and flag the 20 shortest paths. Then add a third column, trade hour, and plant odd trades
> at 3 a.m. Does the forest catch them now?

What to look for: the guess comes first. If the odd trades differ only in the new column, the forest can
now cut them off on that column, so they should move up the list; trades that look ordinary in every
column still will not. (Not run in this build; it is the viewer's experiment.)

## B00 — the ask shown in the cold open
> How can an AI spot an odd trade without being told what fraud looks like?

## Build brief (for the record)
Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026 at the coordinator's request. Brutalist toolkit
(brutalist.art @ a99b5323), ai-explainer chassis, the claude-hai brand and the Boopesh house look.
Executable evidence: `code/isolation_forest.py`, numpy + scikit-learn, seed-locked, run twice.

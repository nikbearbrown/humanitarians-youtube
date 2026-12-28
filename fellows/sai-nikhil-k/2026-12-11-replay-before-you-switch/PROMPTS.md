# PROMPTS — Replay Before You Switch

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> Netflix migrates critical services with no downtime. How do they test a new system on real traffic before switching anyone over?

## B07 — the handoff the viewer can paste
> Here are two JSON responses to the same request, from an old service and its rewrite. Which differences are noise, like timestamps or list order, and which are real bugs?

## Evidence command
```bash
python3 -I weekly_updates/2026-12-11-replay-before-you-switch/evidence/replay_test.py > weekly_updates/2026-12-11-replay-before-you-switch/evidence/replay_test.out
```

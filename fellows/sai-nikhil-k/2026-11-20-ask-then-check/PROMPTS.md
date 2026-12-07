# PROMPTS — Ask, Then Check

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> Netflix lets staff search its catalog in plain English. How does an AI turn the question into a filter, and how do they check its work?

## B07 — the handoff the viewer can paste
> Allowed genres: ACTION, COMEDY, SCIENCE_FICTION. Allowed countries: US, GB, KR. Write a filter for: 90s robot movies from the US. Use only those values.

## Evidence command
```bash
llama-server -m ~/.ollama/models/blobs/sha256-a9d0a3e1d8c91732a3812becd31f8d4a8ff57414903f226306069f0437e2ac50 --jinja -c 8192 --port 8091 -ngl 99
python3 -I weekly_updates/2026-11-20-ask-then-check/evidence/text_to_filter.py > weekly_updates/2026-11-20-ask-then-check/evidence/text_to_filter.out
```

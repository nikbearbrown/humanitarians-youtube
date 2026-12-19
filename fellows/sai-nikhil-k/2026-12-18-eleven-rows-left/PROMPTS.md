# PROMPTS — Eleven Rows Left

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> Gavia 0.7.0 passed 56 of 67 hand checks: 2 failed, 3 worked with a catch, 6 weren't tested. What's the plan to finish testing, and in what order?

## B09 — the handoff the viewer can paste
> Here is my app's test checklist: 56 passed, 2 failed, 3 partly work, 6 untested. Put what's left in order: what should I fix first, what should I test next, and why?

## Evidence commands
```bash
cd weekly_updates/2026-12-18-eleven-rows-left/evidence
python3 tally.py Gavia-test-checklist-2026-12-14.xlsx > tally.out
bash repo_state.sh ~/Documents/gavia > repo_state.out
```

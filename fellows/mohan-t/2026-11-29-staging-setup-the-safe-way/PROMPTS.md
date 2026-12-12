# PROMPTS.md — Timesheet Redesign – Staging, Part 1: Setting Up the Safe Way

All beats render from props in beat_sheet.json. No generated images, no paid API, no open slots.

## BHTF — Your Turn prompt

```
Here is the setup guide for my staging database: [paste it]. Review it as if you were trying to break production by mistake. List every step where a real database, real account or real secret could slip in, and the check that would catch it.
```

Rubric:

- Does it name a check for each risk?
- Does it catch the wrong database?
- Does it keep secrets out of files and chat?

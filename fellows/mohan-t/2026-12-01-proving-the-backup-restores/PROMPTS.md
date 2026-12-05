# PROMPTS.md — Timesheet Redesign – Staging, Part 2: Proving the Backup Restores

All beats render from props in beat_sheet.json. No generated images, no paid API, no open slots.

## BHTF — Your Turn prompt

```
Here is my database's backup setup: [describe it]. Write me a restore test: what to record before, what change to make, how to restore to the earlier moment, and how to prove the restored copy matches.
```

Rubric:

- Does it compare checksums, not just counts?
- Does it handle time zones explicitly?
- Does it restore to a separate copy, not over the live one?

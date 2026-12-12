# PROMPTS.md — Timesheet Redesign – Week 4: Up to Date, and a Staging Kit

All beats render from props in beat_sheet.json. No generated images, no paid API, no open slots.

## BHTF — Your Turn prompt

```
Here is my database migration plan: [paste it]. Write a staging script that refuses to run if it finds any real user, plus a check that the app's database login cannot delete history or grant itself admin rights.
```

Rubric:

- Does the script stop before changing anything?
- Does the check run as the app's own login?
- Does it test what the login must not be able to do?

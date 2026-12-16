# SOURCES - The Number Lock (Donor-Assistant Ep. 8)

Primary (repo: donor-assistant):
- DECISIONS.md - D37 (number lock + citation + leak checks; primary metric), D39 ('AGES OF 1218' -> '12 to 18' caught), D41 (fail closed, 503, 300-char cap, guard).
- app/guard.py - regex_injection + judge_injection (Nova Micro), fail closed; leak check.
- app/api.py / app/pipeline.py - output checks, fail-closed serving.
- ARCHITECTURE.md - checks row (number lock, citations, prompt leak).

External:
- Charity Navigator Data API (Essentials plan) - the only data source for the project.

All figures are CN fields or counts measured in the repo. No external numbers introduced.

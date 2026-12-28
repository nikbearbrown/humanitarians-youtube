# SOURCES - The Cheaper Model That Resisted More Attacks (Donor-Assistant Ep. 7)

Primary (repo: donor-assistant):
- DECISIONS.md - D39 (generator A/B result table; gpt-oss-120b chosen), D36 (arms + judge), D24 (tie goes to cheaper), D38 (trick questions).
- app/generator.py - SERVED_ARM gpt-oss-120b, ARMS/PRICES, cited JSON via Bedrock Converse.
- ARCHITECTURE.md - generator row (gpt-oss-120b; groundedness 0.919; $0.23 per 1,000).

External:
- Charity Navigator Data API (Essentials plan) - the only data source for the project.

All figures are CN fields or counts measured in the repo. No external numbers introduced.

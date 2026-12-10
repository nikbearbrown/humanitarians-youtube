# FACTCHECK — "Mind the 100% Line." (resource over-allocation, project management)

Register: Teardown (Liam / Kokoro am_onyx). A how-to cli-explainer. Demo assignments are a
worked example; the math is run live in src/resources.py. Owner names are fictional placeholders.

| # | Claim (on screen / narrated) | Status | Basis |
|---|---|---|---|
| 1 | Capacity is per person (100% each), not a team pool | TRUE (method) | Standard resource-management principle; a person can't exceed their own time. |
| 2 | Aggregate: demand 480% of 500% = 96% utilized | VERIFIED | src/resources.py aggregate(), run live (sum of pct / people×100). |
| 3 | Per-person load: Priya 125, Dana 125, Maya 110, Sam 85, Raj 35 | VERIFIED | src/resources.py by_person(), run live (sum of each person's pct across projects). |
| 4 | 3 people over 100% (Priya, Dana, Maya) | VERIFIED | by_person() flags load > 100. |
| 5 | Raj has slack (35%) | VERIFIED | by_person(); 35 < 60 → slack. |
| 6 | The aggregate number hides individual over-allocation | TRUE | 96% team average is true yet hides 3 over-100% individuals — the film's core point. |
| 7 | Limit: percentages are planned, not actual | TRUE | Allocations are plan figures; without time tracking they drift. |
| 8 | Limit: 100% is a ceiling, not a target (need slack) | TRUE | Full allocation leaves no room for meetings / context-switching. |

All code shown is the real `src/resources.py`; the on-screen bars reflect its exact output.
No real team or person is named; owners are illustrative placeholders.

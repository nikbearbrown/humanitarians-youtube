# FACTCHECK: Week 34 work video, "Weight on Paper" (draft 3, 2026-12-06)

Every claim in the narration, with its source. **Sources, all committed in nikbearbrown/mycroft on `main`:** the audit and its summary (`data/verified/what-if-simulation-agent/run-audit-summary.md`, change #101, merge `dd6f9f9`); the input sensitivity map (`data/verified/what-if-simulation-agent/sensitivity/input-sensitivity.md` and `.json`, change #102, merge `6de4fc7`); the step-5 port (`scripts/tools/what-if-simulation-agent-run-approved-tools.py`); step 4 (`scripts/gigo/what-if-simulation-agent-transform-quality-check.py`); and the declared workflow's code nodes (read by section D of the map).

| Beat | Claim | Source | Verdict |
|---|---|---|---|
| B00 | a different company name leaves the answer unchanged; price one dollar to five thousand, and market value, leave it unchanged | map section A: company 1 score (3 values), current_price 1 score (501 values, 0 to 5000), market_cap 1 score (501 values) | OK |
| B00, B01 | the program scores stocks from ten inputs and gives a score out of five and a recommendation | workflow Parse node (ten fields) and Aggregate node (1 to 5 score, recommendation) | OK |
| B01 | Mycroft pairs a book with a repository you can run, full of finance recipes | README line quoted on screen | OK |
| B01 | the recipe is the What-If Simulation Agent; the first change finished three steps and added an audit, merged; the second, merged, measures what the answer depends on | #101 (steps 2, 4, 6 and the run audit) and #102 (the map), both merged 2026-12-06 | OK |
| B01 | 170 comparisons, 113 agree, none differ, 57 nobody ran | `run-audit-summary.md` (34 x 5 = 170; 34+11+17+34+17 = 113; 0 differ; 57 not available) | OK |
| B01 | the 57 are comparisons nobody ran because those steps have no output for those sets | audit "not available" rows: outputs never produced (step 4 for the defective set; steps 5 and 6 where not run) | OK |
| B02 | change one input at a time across the whole accepted range; count distinct answers; 300 random requests; one middle request can mislead | map procedure (A, C); the debt-to-equity case: 1 score at the middle request (A), 19 of 300 requests can move the recommendation (C) | OK |
| B03 | growth swept from minus 100% to 2000%, over two thousand values (2,101), three recommendations, 153 scores | map A: 2101 values, BUY / HOLD / SELL, 153 distinct scores | OK |
| B03 | at 100%, 500% and 2000%: 4.11, BUY, 91 | map B: growth 1, 5, 20 (also 2, 10, 19.5): 4.11, BUY, 91 | OK |
| B03 | "Past a doubling, growth alone no longer changes the answer" | growth 1.0 means revenue doubled; every value 1.0 to 20.0 gives the same result with the other inputs at the middle request | OK-scope (other inputs held at the middle request, said on screen) |
| B04 | P/E 0 to 2000: two answers in total; step at 40; 40 gives HOLD 2.82, 40.01 gives SELL 2.4 | map A (2 scores over 2001 values) and B | OK |
| B04 | forty is a limit one simulator carries for a balanced investor | the port and workflow Sim 2: balanced `pe_max: 40` | OK |
| B05 | debt-to-equity is one of four criteria in one simulator, worth a fifth (0.20) of that simulator's fit score | map E: Sim 2 criterion weights growth 0.30, sentiment 0.25, P/E 0.25, debt/equity 0.20 | OK |
| B05 | over 300 random requests debt-to-equity changed the recommendation in 19; growth in all 300 | map C (seed 34; ranges listed in the map) | OK-scope (one field varied at a time) |
| B05 | the fit score only changes band at fixed cuts | map E: Sim 2 band cuts 0.80, 0.55, 0.30 | OK |
| B05 | a criterion worth a fifth changes the band only when the other three sit just short of a cut | checked by enumeration this session: of the 8 pass/fail combinations of the other three (0.30, 0.25, 0.25), debt-to-equity moves the band in 3, those whose sum is 0.25 or 0.50 (each is within 0.20 below a cut), and in none of the other 5 | OK |
| B05 | the film asks "why would a fifth of a score move the answer so rarely?", holds 2.4 s on the three cuts, then answers | the two measures above and the band cuts; the pause is 2.4 s of silence in the narration | OK (a question and a pause, no new claim) |
| B05 | "A weight says how much a criterion counts when it counts; it does not say how often" | the two measures above (weight in E, count in C) | OK (the film's own wording) |
| B06 | company, ticker, price, market value appear in the parse, briefing, record and response code, not in Sim 1 to 3 or the score; horizon only scales return estimates | map D: node-by-node property reads; the port's aggregate uses `time_horizon` only in the scenario multiplier | OK |
| B06 | zero of 300 for those five | map C: all 0 for recommendation and score | OK |
| B06 | what the briefing does with them is outside what was measured; sample mode never calls the AI | run envelope `mode: sample`, `live_calls: false`; the map says so under "What this does not cover" | OK |
| B07 | 300 / 260 / 130 / 121 / 19 / 0 | map C `can_move_recommendation` | OK |
| B07 | dial, step, never: dial = 10 or more different scores at the middle request, step = fewer, never = 0 of 300 | map A and C; "the grouping is ours" is written in the map | OK (labelled as ours) |
| B07 | dials (growth, sentiment), steps (P/E, risk appetite, debt-to-equity), never (five fields) | map `grouping` | OK |
| B08 | step four flags a request when five or more of ten fields are supplied by the workflow; the line is ours (a judgment) | `DEFAULT_LINE = 5` in step 4; every step-4 output says the numeric lines are ours | OK |
| B08 | leaving out company, ticker, horizon, price, market value: flagged (5), high severity | map F; step 4's `MANY_DEFAULTS` severity high | OK |
| B08 | leaving out growth, sentiment, P/E, debt-to-equity: counts 4, not flagged | map F | OK |
| B08 | "not one of those five can move the verdict" | B06's zero of 300 | OK |
| B09 | invented requests; sample mode; recipe not edited; no gate cleared; one input at a time | #101 and #102 (0 modified files); map "What this does not cover"; run envelope | OK |

**Short:** every figure in `READ-ALOUD-SHORT.md` (growth 4.11 BUY 91 at 1, 5, 20; a fifth against 19 of 300 and growth 300 of 300; five fields at 0 of 300) is one of the rows above; the Short adds no claim the long film does not make.

**Not claimed:** that any rule suits investing; that any flat region is wrong; anything about real companies; what the AI briefing does with the ignored fields; that the 300 requests represent any real use; any effect of two inputs changed together.
**Watch:** "weight on paper" and the dial / step / never labels are the film's own wording (both said as such); the 300 is a seeded sample whose ranges are written in the map and shown on screen.

# FACTCHECK: Building a City for an AI Taxi Driver

Two sources: the plan in ~/code/rl-taxi-driver/README.md (read only), and a made-up three-zone example computed in
`evidence/make_evidence.py`. The script stops if the README no longer says what the reel says, or if any number spoken
or shown differs from the computed one. The README's SHA-256 is in `evidence/evidence.json`.

Status: checked 2026-12-27 by Claude Code (delegated by Laksh D.); every row is PASS, CORRECTED or EXEMPT.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B00 | AI voice; the project is Laksh D.'s own work, built with help from Claude Code | PASS | Kokoro af_bella; `metadata.ai_disclosure` |
| 2 | B00 | Made from real 2013 taxi trips; checked against real drivers; a plan, the city is not built yet | PASS | README Data, Scoring, Status ("No simulator or agent yet") |
| 3 | B01 | A new AI driver will make many mistakes, so it should practise in a rebuilt city | EXEMPT | The reason for the plan, no measured claim |
| 4 | B02 | New York will be rebuilt from the taxi trips of 2013; a recorded trip will become a passenger at the same place and time, with the same fare | PASS | README Environment, Rides: "Replayed from the real trips of that day". Not all trips will be usable: the README lists trips that need cleaning (left out for length) |
| 5 | B02 | Our taxi will be one more car | PASS | README Known limits: one extra taxi barely changes the city |
| 6 | B02 | The street map | EXEMPT | Labelled "an illustration" |
| 7 | B03 | Sees zone, time, time left; stays or moves to a neighbouring zone; earns fare and recorded tip minus driving cost; one shift | PASS | README Environment. The plan also lists the day of week (left out for length). The screen says "tip"; the voice says "recorded tip" |
| 8 | B03 | This is called a reinforcement learning (RL) environment | PASS | Standard term; see SOURCES |
| 9 | B04 | Park $4, 8 in 10, $10; station $0, 5 in 10, $12; airport $12, 2 in 10, $40 | PASS | Made up, labelled on screen and said aloud; `WORLD` |
| 10 | B05 | -$4, +$10, total $6; no ride, still $6 | PASS | Made up; `STEPS`, running total asserted |
| 11 | B06 | One point per ride: 0.8, 0.5, 0.2, the park is best | PASS | Exact average over both outcomes (ride, no ride) for one choice from the station |
| 12 | B06 | Fare minus driving cost: $4, $6, -$4, the station is best | PASS | 0.8 x 10 - 4; 0.5 x 12 - 0; 0.2 x 40 - 12. The two rewards pick different choices (asserted) |
| 13 | B07 | Airport rides 8 in 10 instead of 2 in 10: the airport looks best at $20; with the true chance it loses $4 | PASS | 0.8 x 40 - 12 = 20; 0.2 x 40 - 12 = -4 |
| 14 | B06, B07 | "Best" and "learns" | PASS | No agent was trained. "Best" is the exact best choice, which is what an agent that learns well ends up with. The three picks stay the same when looking ahead over shifts of 1 to 20 steps (asserted) |
| 15 | B08 | Coded driver IDs will let us rebuild real shifts | CORRECTED | README: "Yes, hashed", and the hashes are known to be reversible, so the reel says "coded" |
| 16 | B08 | A simulated driver will copy real choices; its earnings must match real earnings; before trusting any agent | PASS | README Scoring, simulator check. The allowed gap is fixed before the check. Both amounts are question marks: "not run yet" |
| 17 | B09 | Recap card and line | PASS | Restate rows 2, 4, 7, 16 |
| 18 | B10 | Your-turn prompt | EXEMPT | A prompt for the viewer, no result claimed |
| 19 | B11 | Title and channel | EXEMPT | |

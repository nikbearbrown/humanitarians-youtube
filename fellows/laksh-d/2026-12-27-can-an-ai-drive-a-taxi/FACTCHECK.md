# FACTCHECK: Can an AI Drive a Taxi?

Source of truth: ~/code/rl-taxi-driver, README.md (the plan) and data/first_look.json (totals from NYC Open Data, 2013
Yellow Taxi Trip Data). `evidence/make_evidence.py` reads both, read only, stops on any number or phrase that differs
from what the reel says, keeps their SHA-256 in `evidence/evidence.json`, and embeds the numbers in `scenes.py`. No
network query, no single trip and no driver record is used.

Status: checked 2026-12-27 by Claude Code (delegated by Laksh D.); every row is PASS, CORRECTED or EXEMPT.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B00 | The voice is an AI voice; the project is Laksh D.'s own work, built with help from Claude Code | PASS | Kokoro af_bella; `metadata.ai_disclosure` |
| 2 | B00 | Composer: counting 173 million taxi trips; real trips, New York City, 2013; the test: dollars per hour, same shifts; a plan and a first look, no results | PASS | `trips_2013`; README Question, Scoring, Status |
| 3 | B01 | A taxi driver keeps answering one question: where do I go for the next passenger? | EXEMPT | Framing of the problem, no measured claim |
| 4 | B02 | A hundred and seventy-three million yellow taxi trips in New York City in 2013 (shown 173,179,759) | PASS | `trips_2013`, the Open Data copy, which has no driver ID |
| 5 | B02 | Each trip has a time, pickup, drop-off and fare | PASS | README Data; fields used by first_look.py |
| 6 | B02 | A public-records release of that year adds a coded ID for each driver, so shifts can be rebuilt | CORRECTED | README: "Yes, hashed". The brief says "anonymous"; the README says the hashes are known to be reversible, so the reel says "coded". Said of the public-records release only, not of the Open Data copy |
| 7 | B02 | The shift strip | EXEMPT | Labelled "an illustration"; made-up lengths, not a real driver |
| 8 | B03 | Busiest hour from 19:00 (29,997), quietest from 5:00 (4,757), about six times; average day, January to October | PASS | `mean_trips_by_hour`; 29,997 / 4,757 = 6.3 |
| 9 | B04 | Wednesday 8:00: pickups spread over Midtown and uptown; 19:00: they gather in Midtown | PASS | `pickup_maps`, 9 January 2013: share from about 65th Street up 34.9%, then 24.6%; the two busiest squares at 19:00 are both in Midtown (asserted) |
| 10 | B04 | Saturday 23:00: the busiest squares are downtown | CORRECTED | `pickup_maps`, 12 January 2013: the two busiest squares are downtown and the share south of about 14th Street is 31.2%, against 15.1% and 16.8% on Wednesday (asserted). Most Saturday pickups are still further north, so the reel says "the busiest squares are downtown", not "the pickups moved downtown" |
| 11 | B04 | The colour scale: share of the hour's pickups, 0.1% to 5% or more; one square is about 1 km | PASS | 0.01 degree: 1.11 km north to south, 0.84 km east to west; squares under 0.1% are not drawn; the shares are of all pickups in the city box |
| 12 | B04 | Pickups are rides that happened, not all demand | PASS | README Known limits |
| 13 | B05 | The RL agent sees its zone (1 of 263), the time and the time left; stays or drives to a nearby zone; earns fare and tip minus driving cost | PASS | README Environment and Data (263 zones). The plan also lists the day of week, and only recorded tips; both left out for length |
| 14 | B06 | The simulator must first reproduce what real drivers earned | PASS | README Scoring, simulator check; a plan, not a result |
| 15 | B06 | Train on January to October; November and December are the test, opened once | PASS | README Data, split |
| 16 | B07 | Same start place, start time and shift length; dollars per hour against real drivers, simple rules and the best possible | PASS | README Question (H1) and Scoring; every value is shown as a question mark |
| 17 | B08 | No agent yet, no results; next one month of trips in detail, then shifts, simulator, agent | PASS | README Status and Plan |
| 18 | B09 | Recap card and line | PASS | Restate rows 8 to 10, 13, 15, 16, 17 |
| 19 | B10 | Your-turn prompt | EXEMPT | A prompt for the viewer, no claim |
| 20 | B11 | Can an AI Drive a Taxi? At Humanitarians AI. | EXEMPT | Title and channel |

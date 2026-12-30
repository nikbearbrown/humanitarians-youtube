# Frictional log — week 3 DxGym environment

## 2026-12-27

**Tried and expected.** I planned 5 cases and a simple reward, expecting the hard part to be the environment code.

**Where it resisted.** The reward was the harder part. With only a correctness reward, ordering every test was as good as careful diagnosis. Adding a per-dollar cost fixed that: the order-everything agent now scores below the scripted one. I also wrote 7 cases instead of 5 so every diagnosis has one.

**What Claude contributed.** I used Claude to help draft the case schema, environment code and tests, and to sanity-check the reward design. I reviewed and ran everything, and kept the scripted agent labeled as a target rather than a baseline, since its rules were written alongside the cases.

**Now understood / still open.** Small reward choices change which behavior wins, so the can't-miss penalty needs testing, not guessing. Still open: real CMS prices, more varied cases, and which LLM to use for the gatekeeper.

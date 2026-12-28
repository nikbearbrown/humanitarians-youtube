# PEDAGOGY — shorter-proven-code

**Audience:** PM, fellows and early-career engineers.

**Goal:** the viewer leaves knowing the two ideas of the week:
- tighter proofs shorten code
- proven one-line rules explain most moves

They should also know these are different things, and why CartPole and Acrobot code is already near its minimum.

**Order and why:**
1. **Ask (B00):** last week's "exact but long" sets the question.
2. **Tighter proofs (B01), then the result (B02):** the idea, then the numbers per agent. The "no change" row is shown on the same card so the win isn't overstated.
3. **Certified rules (B03), then decided % (B04):** the second idea, then how many moves one line explains in each environment. A three-bar chart shows the spread clearly.
4. **What broke (B05):** both failures and fixes. This shows the design choices, not just the outcome.
5. **MountainCar v2 (B06):** the training fix, with "settings fixed in advance" and "all 3 reported" as the honesty markers.
6. **Checks (B07):** region map, tests and exact reproduction.
7. **Limits (B08):** explained is not shorter; near the minimum; train sparser networks next.
8. **Your turn (B09):** the viewer separates "explained" from "shorter".

**Left out on purpose:**
- MountainCar v2 tight sizes (7,623 → 7,033, 2,022 → 767, 4,521 unchanged), which are in the work report.
- The number of rules per agent.

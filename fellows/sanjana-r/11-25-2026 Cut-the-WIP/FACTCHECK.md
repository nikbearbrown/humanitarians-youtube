# FACTCHECK — "Cut the WIP." (Little's Law, project management)

Register: Teardown (Liam / Kokoro am_onyx). A how-to cli-explainer. Demo numbers are a
worked example; the math is run live in src/littles_law.py.

| # | Claim (on screen / narrated) | Status | Basis |
|---|---|---|---|
| 1 | Little's Law: L = λ·W (WIP = throughput × cycle time) | VERIFIED | Standard queueing result (J.D.C. Little, 1961); holds for any stable system. |
| 2 | Cycle time = WIP / throughput | VERIFIED | Rearrangement of L = λ·W → W = L/λ. |
| 3 | Throughput is capped by the bottleneck | TRUE | Theory of Constraints; system throughput = bottleneck throughput. |
| 4 | Before: WIP 24 / 6 per week = 4.0 weeks | VERIFIED | src/littles_law.py run live. |
| 5 | Add 3 people → WIP 32 / 6 = 5.3 weeks (slower) | VERIFIED | src/littles_law.py; hiring raises WIP, not bottleneck throughput. |
| 6 | Cap WIP at 12 / 6 = 2.0 weeks (half the wait) | VERIFIED | src/littles_law.py; same throughput, lower WIP. |
| 7 | Limit: holds for a stable system (arrivals ≈ departures) | TRUE | Little's Law assumes a steady state; growing WIP → optimistic estimate. |
| 8 | Limit: it's an average, not a per-item guarantee | TRUE | L, λ, W are long-run averages. |

All code shown is the real `src/littles_law.py`; the on-screen bars reflect its exact output.
No real team or person is named; the scenario is illustrative.

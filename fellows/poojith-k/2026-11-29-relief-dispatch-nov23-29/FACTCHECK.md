# Claim ledger and fact check

All numeric findings come from the final report, verified SHA-256 `6f7fbd521f00737209849f0692f150e8e0f3ee7c1bef978988fc688d9ddc9428`. Line references below bind that exact snapshot. The replay images show the same recorded 1013 push repeats; no new experiment is inferred from them.

| Beat | Claim | Final report lines | Scope and status |
| --- | --- | --- | --- |
| B01SHIFT | 150 requests; changing roads/trucks; deadlines; exact coverage ceiling | 11, 15 | Environment and verifier contract |
| B02RESULTS | Primary push coverage gain 11.67 requests; 9 worlds, 2 repeats per arm | 7, 33 | Preregistered primary comparison; coverage sign deliberately positive |
| B02RESULTS | Separate held-out gain 0.22; 9 fresh worlds, 1 per arm; inconclusive | 7, 37 | Separate replication; no pooled or universal claim |
| B03CERT | 263 distinct retained worlds; simulator replay, equal-capacity cut, independent LP | 148 | VERIFIED certificates on retained worlds, not evidence of model success |
| B04REPLAY | 1013-P1 coverage 82+1=83 and 56 false alarms; P2 136+1=137 and 1 false alarm | 41, 53–54 | EXPLORATORY consistency illustration; both are PUSH repeats, same world |
| B04REPLAY | Premature feasible closes mattered in several weak runs; silent misses and deadlines also mattered | 7, 41–105 | Descriptive replay diagnosis, not one explanation for every loss; a false alarm is a feasible close that lowers the online bound (line15) |
| B05EXPLORE | Average late-deadline gaps to scripted baselines larger; primary action sequences differ | 152–169 | EXPLORATORY; bookkeeping differs, so cannot isolate memory; no claim of monotonic decline |
| B05EXPLORE | Fresh-status prompt procedure followed on 5 of 29 close attempts | 141 | EXPLORATORY selected-world prompt probe; not enforced |
| B06RL | Coverage-change reward; no immediate reward for closing | 135 | Verified reset/step interface; partner fills included |
| B06RL | RL replay returns matched exact scored B3 coverage across all 108 replays | 133–135 | Verified RL interface accounting; cumulative coverage-change rewards include partner fills and tick-zero reset credit. Replay-return parity, not every individual step reward equaling total coverage. |
| B07NEXT | Push with/without harness-enforced close check; each world's worst-of-3 gap; fresh-world replication | 183–186 | Prospective study, no result claimed |

The current voice record uses the explicit human advance approval supplied for re-narration, received 2026-11-28T15:00:56-08:00. The pronunciation-only repair leaves all narration words unchanged. Kokoro bm_fable, British English, speed 1; expected subject SHA-256 `b0e9e4c9d28d361070f92b420623bc2cbc7c165915f94282b629b83fdfd9b6c8`. Canonical validation must match before synthesis. No feedback attribution is used.

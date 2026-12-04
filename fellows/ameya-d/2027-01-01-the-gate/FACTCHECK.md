# FACTCHECK — The Gate That Caught My Bug (Donor-Assistant Ep. 10)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Gate = frozen sample of 20 golden find + 8 trick questions | DECISIONS.md D42 | "a frozen sample of 20 golden find + 8 trick questions through the served path" |
| Runs through the REAL served path (Bedrock + DB over HTTP), not a mock | DECISIONS.md D42 | "through the served path"; e2e "real Bedrock + DB over HTTP" |
| Runs before every deploy; deploy.sh runs the gate before building | DECISIONS.md D42 | "deploy.sh runs unit tests and the gate before building" |
| Thresholds: groundedness < 0.85 blocks | DECISIONS.md D42 | "blocks the deploy if groundedness < 0.85" |
| citations < 100% blocks | DECISIONS.md D42 | "citations < 100%" |
| number lock < 95% blocks | DECISIONS.md D42 | "number lock < 95%" |
| tricks < 87.5% blocks | DECISIONS.md D42 | "tricks < 87.5%" |
| withheld > 10% blocks | DECISIONS.md D42 | "or withheld > 10%" |
| First run BLOCKED at groundedness 0.0 (API response had no mission field) | DECISIONS.md D42; PANEL_NOTES.md line 18 | "first gate run BLOCKED (groundedness 0.0): the API response had no mission field, so the judge had no context" |
| Second run PASS: groundedness 0.891 | DECISIONS.md D42 | "second run PASS: groundedness 0.891" |
| citations 100%, number lock 100% | DECISIONS.md D42 | "citations 100%, number lock 100%" |
| tricks 7/8 (exactly at threshold) | DECISIONS.md D42 | "tricks 7/8 (exactly at the threshold)" |
| withheld 0% | DECISIONS.md D42 | "withheld 0%" |
| 35 unit tests | DECISIONS.md D42 | "unit tests (35; 14 of them run in CI ...)" |
| 3 integration tests (real Postgres) | DECISIONS.md D42 | "integration tests (3, real Postgres)" |
| 3 end-to-end tests (real Bedrock + DB over HTTP) | DECISIONS.md D42 | "end-to-end tests (3, real Bedrock + DB over HTTP)" |

## Honesty guards applied
- No "trained model" claim (shipped path has none; this is a CI / eval-gate episode).
- Pass numbers are the D42 served figures (groundedness 0.891, tricks 7/8), not a later deploy's.
- "Tricks 7/8 exactly at the threshold" kept as a stated finding, per D42.

## Could NOT confirm / notes
- D42 notes "14 of 35 run in CI with only serving dependencies"; narration says 35 unit tests (the full count), which matches D42's headline figure. No number was unconfirmed.

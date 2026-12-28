# Physics Engine — Week 11

## 2026-11-30 to 2026-12-06 — Pivot to UGPhysics benchmark; landing page, SEO, Lighthouse; merge gatekeeper; admin dashboard
*Written 2026-12-07*

Hours Worked - 32

Planned (mid-point roadmap): End-to-end tests for every main flow; visual regression tests.

**What I worked on**
- UGPhysics plan (master prompt with staged gates). Decisions I made: the AI may choose which physics laws apply (code still does all maths); free models only; target lowered from ~300 to 'at least 50 numericals solved and verified', with under 5% wrong answers as the real limit; benchmark model `gemini-3.6-flash` free tier in a separate Google Cloud project; Explorer cluster only as backup.
- Engine/eval: difficulty audit (DIFFICULTY.md: problems are undergraduate level); parse cache + `--replay-only` in `run_benchmark.py`; 'partial closure' fix (only require inputs needed for the asked quantity); unit conversion in `answer_match.py` and 'not comparable' vs 'wrong'; frozen seeded split (`make_split.py`, 83 dev / 55 test); `demo_ugphysics.py` regression tier in CI.
- Two book-checked cards: MECH-CIRC-FRICTION (Halliday & Resnick) and EM-ELEC-IMAGE-PLANE (Griffiths).
- `review_reasons` rule: Verified only if checks pass AND the parse has no unrecognized variable names.
- Frontend: sample-data safety fix on the problem log (real database by default), 18 integration tests, URL-based history filters, public landing page with a showcase of 3 real engine outputs (zero-API-call script), SEO/Open Graph, Lighthouse 64 → 97 locally (lazy routes, gzip, caching, HEAD support), UGPhysics example chips in my own wording (dataset is non-commercial).
- Became merge gatekeeper for `main`. Reviewed Shailly's PRs; merged `atharva-frontend-dec` into `main`; reviewed and merged her PR #14 (pgvector, RLS, `/similar`).
- Analysed all 83 dev problems; ranked candidate formula cards.
- Admin analytics dashboard `/app/admin`: data layer `dashboard.ts`, three Chart.js charts with data-table fallbacks and dark mode, 'most asked' section, admin nav link, `api-contract.md` update; `not_embedded` count via a new SQL migration pushed with the Supabase CLI.
- 3 Dec: status summary for the weekly meeting with Prof. Nik, plus a section on why we use Gemini, not open-weight models.

**What I tried, and what I expected**
- Expected around 50 numerical problems to be reachable.
- Expected the golden set and 'Verified' badge to be strong evidence of accuracy.

**Where it resisted, and what I did next**
- Knowledge-base review found bugs: glossary mapping errors ('period', duplicate 'V'), a symbolic-input crash, unit errors, scorer double-match risk, stale docs, and only 4 UGPhysics problems ever solved correctly — all used while building the cards (no held-out evidence).
- 39 of 83 'in-reach' dev problems were actually out of reach (missing data, chained laws, scaling-only questions). The 50 target is not achievable; realistic dev ceiling ~26–28.
- Doppler card could give a confidently wrong answer when the model misjudged toward/away, invisible even to the benchmark tolerance. Added `sign_from_parse` so these go to Needs Review.
- Scorer bug: one engine value could match two expected values. Fixed with best pairing.
- Gemini free tier (5/min, ~20/day) caused repeated failed runs. Fixed pacing/retry in `parse.py`; Claude's own error-message fix then misclassified daily-quota exhaustion as bad output. Fixed. I paused all benchmark runs — debugging was taking too long.
- Proton-in-a-field example declined to answer: variable-name ambiguity between Gemini and the paid Claude fallback. Also a documented paid-model leak into benchmarking, flagged for a decision.
- Security gap in a Shailly PR: a non-admin could spend shared AI quota before being refused.
- As new gatekeeper I accidentally edited directly on `main`; untangled it. Stash conflict from applying fixes on the wrong branch; missing split file from branch confusion.
- Replay after fixes: 13 of 83 dev problems parsed, 0 wrong among Verified. Status for Nik: 2 right of 5 attempted on UGPhysics.
- Dashboard: Claude duplicated `filtersFromParams`/`historyHref` already in my `filterLog.ts`, breaking passing tests — I caught it and we removed the duplicate. My own errors: misplaced code, an unused prop, wrong test values.
- Many 'changed' files were only Windows CRLF/LF noise. 29+ commits sat only on my laptop.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote most scripts, fixes, tests, pages and the dashboard, and analysed the dev problems. I set the decisions (free models, targets, law selection, pausing frontend, pausing runs), supplied the Griffiths page, ran CI locally (23 → 31 checks) and pushed the migration.
- Claude flagged that the 16/16 golden set may be circular (cards written one per problem) and that 'Verified' only checks maths consistency, not the right formula or reading. I accepted these caveats for the Nik summary.
- Claude said 'cannot use open-weight models' was too strong (only Qwen 2.5 7B tested, not a fair comparison). 
- Claude said I should say I 'extended' the engine, not 'built' it.
- I decided to pause frontend work (including a half-built dashboard) to focus on UGPhysics — then built the dashboard later the same week.

**What I understand now, and what I still don't**
- Understand: a benchmark number means nothing without a frozen held-out split and an honest count of attempted problems.
- Open: UGPhysics report due 19 Dec (earlier plans said 16 Dec) with far fewer solved problems than planned.
- Open: Shailly's PR items (admin check order on `/similar`, pgvector schema placement, RLS on two tables).
- Open: renaming or narrowing the Verified badge; quantum task still blocked.

**Evidence**
- https://github.com/jashshah127/humanitariansai: branches `atharva-ugphysics-dec`, `atharva-frontend-dec` (merged to `main`), `atharva-dashboard`; PR #14 (Shailly, merged); `eval/make_split.py`, `eval/demo_ugphysics.py`, `eval/answer_match.py`, `engine/parse.py`

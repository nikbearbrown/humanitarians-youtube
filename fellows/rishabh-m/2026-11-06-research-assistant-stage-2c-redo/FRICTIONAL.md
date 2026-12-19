# Frictional log — AI Research Assistant, Stage 2 redo (2C)

## 2026-11-06 — the daily pipeline rebuilt, with the checks the first pass skipped

- **Drive:** https://drive.google.com/drive/folders/1dfBA1ilETqfPVpmvMEz6ao8sabDAeOmN
- **Evidence of commit:** [`36fac5e`](https://github.com/RishabhHM/AI-Research-Assistant/commit/36fac5e784ddfcee56ce87ebbc29166f74efd389)

**What I was working on.** Finishing the Stage 2 redo: the overlapping window, the daily schedule,
cache pruning, a report that keeps failures red, and a papers API that shows the pipeline. Then type
checks and tests for the DAG and API code, and a README rewritten for no Alembic.

**What I tried, and what I expected.**
- I expected the second time through 2C to be mostly typing; the design was already settled.
- I expected testing the red path to be quick.
- I expected the API to answer right after a rebuild.

**Where it resisted, and what I did next.**
- **My first diff for the schedule missed the `Param` change** and kept a dead `limit =` line. Both were
  fixed before the commit.
- **Testing the red path, the run seemed to hang.** It was waiting out the 30-minute retry. Ctrl+Z only
  suspended the local client; the process inside the container kept running and I had to kill it by PID.
- **`JSONDecodeError` from the API:** I called it while it was restarting. I now wait on
  `until curl -fs localhost:8000/api/v1/ping …` first.
- **The redo had skipped the first pass's pre-commit fix,** so pre-commit and `make lint` could disagree.
  I moved pre-commit to local hooks that run the project's own tools and config.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** as the week before, I worked out each step's reasoning by brainstorming it with
  Claude, then wrote a rough version myself against the first-pass commit.
- **Code:** Claude helped with error handling, as we had agreed: the retries and timeouts, and the report
  raising when an upstream result is missing.
- **Tests:** Claude helped write the papers API tests and the lookback-window tests.
- **Logic checks:** before each commit, Claude helped me check the logic against lint and tests.
- Accepted:
  - **mypy on `airflow/dags/` and `scripts/`**, narrowing `Engine | None` with an `assert` at the three
    `create_tables` call sites.
  - **API tests without a database:** a fake repository and `dependency_overrides`, cleared after each test.
- Deferred, not rejected:
  - **A `Database.engine` property** instead of the asserts — cleaner, but not needed this week.

**What I understand now, and what I still do not.**
- Understood:
  - **Know the retry delay before testing a failure,** and Ctrl+Z is not Ctrl+C.
  - Patch a dependency **where it is used**, not where it is defined.
  - Redoing the work surfaced a fix the first pass had and the redo had dropped: the build log is worth
    comparing against.
- Not understood / not verified:
  - The DAG is still paused; the first unattended scheduled run hasn't happened.
  - The single force-push of `main` is waiting for the go-ahead.

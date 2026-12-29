# Frictional log: Week 1, stack and SEC test

**Written 9 Dec 2026, after the week it describes (30 Nov – 6 Dec).** Reconstructed
from the commits and dated test results; later entries are appended, never rewritten.

## 9 Dec 2026 (covering 30 Nov – 6 Dec)

**Tried and expected.** I planned a laptop-sized stack with Airflow, Spark, Delta
Lake and dbt, expecting Spark to be needed for the SEC data.

**Where it resisted.**
- Airflow's slim image needed an extra Postgres driver, and port 8080 was already
  taken on my machine, so the web server moved to 8088.
- The first SEC download dropped at 710 MB of 1.43 GB. The downloader now resumes
  from where it stopped and checks every file inside the zip before accepting it.
- Delta Lake merges have an operator-precedence trap with null-safe comparisons;
  each comparison now has its own brackets.
- Mid-week (3 Dec) the scope changed from a data pipeline to RL trading agents,
  so the 10-week plan was replaced by a 14-week one.

**What Claude contributed.** Claude (Claude Code) scaffolded the Docker stack and
the test harnesses, and drafted the plan revisions. I accepted the stack layout,
ran the tests on my machine, and chose the new scope.

**Now understood.** SEC's companyfacts file keeps every filed version of a number,
with its filing date, so point-in-time data is possible from free sources. Apple's
FY2008 restatement is the first known-answer test.

**Still open.** Whether Spark is needed at all (decided in Week 2: it is not).

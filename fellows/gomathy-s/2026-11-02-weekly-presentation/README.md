**Project:** Mycroft insider-trading signal agent  
**Project manager:** Sanjana R.

> **Backfill — covers 2026-11-02 to 2026-11-08.** Posted 2026-12-06. Written then from the commits and RUN_LOG
> entries linked below, which were made at the time. No weekly report was posted that week.

# Weekly report: 2026-11-02 to 2026-11-08

**Fellow:** Gomathy S. ([@GomathySelvamuthiah](https://github.com/GomathySelvamuthiah))  
**Reporting period:** Monday 2 November to Sunday 8 November 2026  
**Posted:** 2026-12-06 (backfill)  
**Presentation:** not presented to the PM or group. The deck is [slides.html](slides.html), made on 2026-12-06
for this backfill.  
**Frictional log:** no `FRICTIONAL.md` in this folder. The dated record written during the week is the RUN_LOG
entries linked below.  
**Videos this week:** none.  
**Hours:** not recorded in this report.

## Summary

Started the Mycroft `insider-signals` module and built its first three stages:

- **INGEST.** Downloads SEC's Form 3/4/5 data sets.
- **PARSE.** Filters Form 4 buys out of them.
- **GIGO.** Runs conformance checks and promotes only checked rows.

Wrote rules 1–6, 2a and 2b into `PRE_REGISTRATION.md` before any price or return existed. Cleared gates G1 and
G2 for the study period, 2023 Q2 to 2026 Q3: 78,495 buys promoted, 98 of 98 halting checks passing, and a
25-filing spot check with 0 mismatches beyond rounding. Wrote the research plan.

## Work and evidence

All Mycroft work is on branch `feature/insider-trading-signals` of
[GomathySelvamuthiah/mycroft](https://github.com/GomathySelvamuthiah/mycroft), in
[nikbearbrown/mycroft PR #86](https://github.com/nikbearbrown/mycroft/pull/86) ([files changed](https://github.com/nikbearbrown/mycroft/pull/86/files)).
PR #86 was opened on 11 November, in the next week. RUN_LOG links point to the lines as they were in the
commit that added them.

| Work | Commit (Pacific time) | Evidence |
|---|---|---|
| Module scaffold: spec, data contract, gates, recipe with 12 TODOs; study period and G6 reviewer TODOs closed | [`ea7433b`](https://github.com/GomathySelvamuthiah/mycroft/commit/ea7433b2c082d7e1dabea5343d9b5b3755955efc), 2026-11-03 14:13 | [recipe](https://github.com/GomathySelvamuthiah/mycroft/blob/ea7433b2c082d7e1dabea5343d9b5b3755955efc/insider-signals/recipes/insider-signal-agent.md); [RUN_LOG: scaffold](https://github.com/GomathySelvamuthiah/mycroft/blob/ea7433b2c082d7e1dabea5343d9b5b3755955efc/insider-signals/logs/RUN_LOG.md?plain=1#L21-L30); [RUN_LOG: TODO closures](https://github.com/GomathySelvamuthiah/mycroft/blob/ea7433b2c082d7e1dabea5343d9b5b3755955efc/insider-signals/logs/RUN_LOG.md?plain=1#L8-L17) |
| INGEST: `ingest.py` (SEC fair-access rules: User-Agent required, 1 request/s); live run on 2026 Q3 with 2 requests, both HTTP 200 | [`13ad592`](https://github.com/GomathySelvamuthiah/mycroft/commit/13ad592384c595508dce465c2eb2f7eb2d8810da), 2026-11-03 15:03 | [`ingest.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/13ad592384c595508dce465c2eb2f7eb2d8810da/insider-signals/ingest.py); [`tests/test_ingest.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/13ad592384c595508dce465c2eb2f7eb2d8810da/insider-signals/tests/test_ingest.py) (33 tests); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/13ad592384c595508dce465c2eb2f7eb2d8810da/insider-signals/logs/RUN_LOG.md?plain=1#L8-L37) |
| PARSE: `parse.py`; 2026 Q3 has 59,885 non-derivative rows, giving 5,115 qualifying buys (an independent recount matched) | [`77e51b0`](https://github.com/GomathySelvamuthiah/mycroft/commit/77e51b0c65cc2f24e4e08cafb66163c851ccdd85), 2026-11-03 15:17 | [`parse.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/77e51b0c65cc2f24e4e08cafb66163c851ccdd85/insider-signals/parse.py); [`tests/test_parse.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/77e51b0c65cc2f24e4e08cafb66163c851ccdd85/insider-signals/tests/test_parse.py) (24 tests); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/77e51b0c65cc2f24e4e08cafb66163c851ccdd85/insider-signals/logs/RUN_LOG.md?plain=1#L8-L35) |
| Rule 1 (flagged buys) pre-registered and committed before the first GIGO run; TODOs 1–2 closed | [`17e51dc`](https://github.com/GomathySelvamuthiah/mycroft/commit/17e51dc676492554716d3d152160ab9a87233d34), 2026-11-04 09:41 | [`PRE_REGISTRATION.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/17e51dc676492554716d3d152160ab9a87233d34/insider-signals/PRE_REGISTRATION.md); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/17e51dc676492554716d3d152160ab9a87233d34/insider-signals/logs/RUN_LOG.md?plain=1#L8-L29) |
| GIGO: `conformance.py` with 7 halting checks and promotion through staging; 5,115 buys promoted for 2026 Q3; spot check of 25 against EDGAR: 15 exact, 10 rounding only | [`a9f6af4`](https://github.com/GomathySelvamuthiah/mycroft/commit/a9f6af41ddfb6bc7ae69e654759653644b278e42), 2026-11-04 09:49 | [`conformance.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/a9f6af41ddfb6bc7ae69e654759653644b278e42/insider-signals/conformance.py); [`conformance-audit.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/a9f6af41ddfb6bc7ae69e654759653644b278e42/insider-signals/data/verified/conformance-audit.md); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/a9f6af41ddfb6bc7ae69e654759653644b278e42/insider-signals/logs/RUN_LOG.md?plain=1#L8-L47) |
| Rules 2–5 pre-registered (2026-11-04); G2 cleared on 2026 Q3 | [`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54), 2026-11-05 14:53 | [RUN_LOG: Rules 2–5](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L127-L153); [RUN_LOG: G2 (2026 Q3)](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L121-L123) |
| Full study period ingested; GIGO halted on 11 buys dated after their filing; decided the dates rule, the study period (2023 Q2 to 2026 Q3), and Rules 2a and 6 | [`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54) | [RUN_LOG: halt](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L88-L117); [RUN_LOG: decisions](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L67-L84) |
| **Gate G1 cleared** (2026-11-04): 15 requests, all HTTP 200, SHA-256 recorded for every quarter | [`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54) | [RUN_LOG: G1](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L57-L63) |
| Study-period PARSE and GIGO: 78,495 buys promoted; 98 of 98 halting checks PASS; new spot check of 25: 15 exact, 10 rounding only, 0 other | [`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54) | [`conformance-audit.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/data/verified/conformance-audit.md); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L30-L53) |
| **Gate G2 cleared for the study period** (2026-11-05); Rule 2b registered; TODO 3 closed | [`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54) | [RUN_LOG: G2](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L24-L26); [RUN_LOG: Rule 2b](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/logs/RUN_LOG.md?plain=1#L8-L20); [`PRE_REGISTRATION.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/fed487c28b47daaf3330a4fa2890e3fce6362d54/insider-signals/PRE_REGISTRATION.md) |
| Research plan for the Insider-Trading Signal Agent | [`3ba05c3b`](https://github.com/nikbearbrown/humanitarians-youtube/commit/3ba05c3b4a1a6f6dd73231be0029ac2a0e4c0d82) (authored 2026-11-03) | [research-plan.md](../research-plan.md); posted in [humanitarians-youtube PR #386](https://github.com/nikbearbrown/humanitarians-youtube/pull/386) ([files changed](https://github.com/nikbearbrown/humanitarians-youtube/pull/386/files)) |

## Tests

From `insider-signals/`, run `python -m unittest discover -s tests`. On 2026-12-06, at the week's last commit
[`fed487c`](https://github.com/GomathySelvamuthiah/mycroft/commit/fed487c28b47daaf3330a4fa2890e3fce6362d54),
it gave **Ran 93 tests … OK**. During the week the RUN_LOG records 33 (INGEST), 57 (PARSE), 83 (GIGO) and
88 tests, all passing each time.

## Dates, stated openly

- **This report is a backfill**, written on 2026-12-06 from records made during the week.
- **The research plan was written this week but posted later.** Its commit is authored 2026-11-03, but it was
  committed and posted on 2026-11-11 in PR #386, which was merged 2026-11-13 (Pacific).
- **The 2026-11-04 entries were committed the next day.** They are in `fed487c` on 2026-11-05, in the same week.
- **G2 was cleared twice:** on 2026-11-04 for 2026 Q3 only, and on 2026-11-05 for the full study period.
- **The test count today is 93, but the last count the RUN_LOG records is 88.** The log does not explain the
  5-test difference. The dates-rule entry says "Tests added" without a count.

## Not done or still open

- **No videos** this week.
- **Not presented** to the PM or group.
- **PR #86 was not opened until 11 November.**
- **Prices, returns, clusters and scores were not computed** this week, by design: the rules come first.

## What came next (week of 9 November)

1. Registered the return windows and the minimum price coverage (Rules 7–8) before fetching any price.
2. Built ENRICH.
3. Opened PR #86 to nikbearbrown/mycroft.

See the 9–15 November report (folder `2026-11-09-weekly-presentation/`).

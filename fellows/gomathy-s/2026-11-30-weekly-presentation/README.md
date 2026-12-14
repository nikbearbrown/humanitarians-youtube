**Project:** Mycroft insider-trading signal agent  
**Project manager:** Sanjana R.

# Weekly report: 2026-11-30 to 2026-12-06

**Fellow:** Gomathy S. ([@GomathySelvamuthiah](https://github.com/GomathySelvamuthiah))  
**Reporting period:** Monday 30 November to Sunday 6 December 2026 (current week)  
**Posted:** 2026-12-06, in the pull request that adds this folder  
**Presentation:** none scheduled for my role this term, per my PM (Sanjana R.); this week's [summary deck](slides.html) is included.  
**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)  
**Videos this week:** 2 of 2
- Project update: *From 50,000 Insider Buys to 518 Strong Signals*. Source: [`2026-12-06-insider-signals-scoring/`](../2026-12-06-insider-signals-scoring/README.md); masters: [Drive](https://drive.google.com/drive/folders/1qwzpxPSMe3w1PWXcISjZv7U_F1PfT5AW?usp=drive_link)
- STEM explainer: *Why You Decide the Rules Before You See the Results* (pre-registration). Source: [`2026-12-06-pre-registration/`](../2026-12-06-pre-registration/README.md); masters: [Drive](https://drive.google.com/drive/folders/1sboI6X6aAOXLBc_0Wl8NB2xoJ0DX_rGH?usp=drive_link)

**Hours:** not recorded in this report.

## Summary

I finished three stages of the Mycroft `insider-signals` module this week and cleared two gates:

- **Fund lookup.** Looked up all 4,005 issuers on SEC EDGAR and found 508 funds.
- **Rules 12–14.** Registered them before any cluster, score or return was computed.
- **SIGNALS (gate G4 cleared).** Built the signal stage: 4,341 clusters, 518 STRONG and 3,823 WATCH, with the
  pre-registration check passing 28 of 28.
- **AGENT (gate G5 cleared).** Built the LangGraph agent stage and ran it to the attestation gate. Cleared G5
  after a seeded sample of 25 filing links all resolved on sec.gov.

No return has been read, computed or reported. The recipe is still DRAFT. All logged work this week is dated
5–6 December; nothing is logged for 30 November to 4 December.

## Work and evidence

All of it is on branch `feature/insider-trading-signals` of
[GomathySelvamuthiah/mycroft](https://github.com/GomathySelvamuthiah/mycroft), in
[nikbearbrown/mycroft PR #86](https://github.com/nikbearbrown/mycroft/pull/86) (open; [files changed](https://github.com/nikbearbrown/mycroft/pull/86/files)).
RUN_LOG links point to the lines as they were in the commit that added them.

| Work | Commit (Pacific time) | Evidence |
|---|---|---|
| Fund-issuer lookup: 4,049 requests to EDGAR, all HTTP 200; all 4,005 issuers looked up; 508 are funds; 12,600 of the 63,046 in-scope eligible buys are at fund issuers | [`9a21a37`](https://github.com/GomathySelvamuthiah/mycroft/commit/9a21a372a5cd0d99c014b7ed4a6a26f73086308e), 2026-12-05 17:18 | [`fund_lookup.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/9a21a372a5cd0d99c014b7ed4a6a26f73086308e/insider-signals/fund_lookup.py); [`fund_lookup_summary.json`](https://github.com/GomathySelvamuthiah/mycroft/blob/9a21a372a5cd0d99c014b7ed4a6a26f73086308e/insider-signals/data/verified/fund_lookup_summary.json); [RUN_LOG entry](https://github.com/GomathySelvamuthiah/mycroft/blob/9a21a372a5cd0d99c014b7ed4a6a26f73086308e/insider-signals/logs/RUN_LOG.md?plain=1#L48-L86) |
| Rules 12–14 registered (fund exclusion; clusters, scores and labels; backtest design) before any cluster, score or return was computed; recipe TODOs 7–9 closed | [`9a21a37`](https://github.com/GomathySelvamuthiah/mycroft/commit/9a21a372a5cd0d99c014b7ed4a6a26f73086308e) | [`PRE_REGISTRATION.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/9a21a372a5cd0d99c014b7ed4a6a26f73086308e/insider-signals/PRE_REGISTRATION.md); [RUN_LOG entry](https://github.com/GomathySelvamuthiah/mycroft/blob/9a21a372a5cd0d99c014b7ed4a6a26f73086308e/insider-signals/logs/RUN_LOG.md?plain=1#L8-L44) |
| SIGNALS stage: 50,446 eligible buys give 4,341 clusters (518 STRONG, 3,823 WATCH); `--check-prereg` 28 of 28 PASS | [`838dde3`](https://github.com/GomathySelvamuthiah/mycroft/commit/838dde3334b30f5858baba7889f31e4eb98e0d4a), 2026-12-06 17:24 | [`signals.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/838dde3334b30f5858baba7889f31e4eb98e0d4a/insider-signals/signals.py); [`tests/test_signals.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/838dde3334b30f5858baba7889f31e4eb98e0d4a/insider-signals/tests/test_signals.py); [RUN_LOG: SIGNALS built](https://github.com/GomathySelvamuthiah/mycroft/blob/838dde3334b30f5858baba7889f31e4eb98e0d4a/insider-signals/logs/RUN_LOG.md?plain=1#L49-L94); [RUN_LOG: Rule 13 clarifications and re-run](https://github.com/GomathySelvamuthiah/mycroft/blob/838dde3334b30f5858baba7889f31e4eb98e0d4a/insider-signals/logs/RUN_LOG.md?plain=1#L21-L45) |
| **Gate G4 cleared** by me, 2026-12-05 | [`838dde3`](https://github.com/GomathySelvamuthiah/mycroft/commit/838dde3334b30f5858baba7889f31e4eb98e0d4a) | [RUN_LOG: G4 decision](https://github.com/GomathySelvamuthiah/mycroft/blob/838dde3334b30f5858baba7889f31e4eb98e0d4a/insider-signals/logs/RUN_LOG.md?plain=1#L8-L19) |
| AGENT stage: `langgraph_pipeline.py` built; run `isa-20261206T070023Z` with `--no-llm` paused at the attestation gate (gate checks 10 of 10 PASS; 18,080 filing links, at least 2 for every cluster); review packet marked NOT ATTESTED | [`78872e5`](https://github.com/GomathySelvamuthiah/mycroft/commit/78872e5e35ab7f0f9b4f704ac808d27b14df28a5), 2026-12-06 17:25 | [`langgraph_pipeline.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/langgraph_pipeline.py); [review packet](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/reports/review_packet_isa-20261206T070023Z.md); [run log](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/logs/run_isa-20261206T070023Z.json); [RUN_LOG: AGENT built](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/logs/RUN_LOG.md?plain=1#L48-L80); [RUN_LOG: AGENT decisions and re-run](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/logs/RUN_LOG.md?plain=1#L8-L44) |
| Link-check tool for G5 (`link_check.py`, 6 tests); no request made in this commit | [`78872e5`](https://github.com/GomathySelvamuthiah/mycroft/commit/78872e5e35ab7f0f9b4f704ac808d27b14df28a5) | [`link_check.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/link_check.py); [`tests/test_link_check.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/tests/test_link_check.py) |
| G5 link check: seeded sample of 25 filing links, 25 requests, all HTTP 200, 25 of 25 resolve on sec.gov | [`2c52d54`](https://github.com/GomathySelvamuthiah/mycroft/commit/2c52d5444e73eee7a153797820477a191dae2847), 2026-12-06 18:30 | [results](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/data/raw/link_check/results_isa-20261206T070023Z.json); [request log](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/data/raw/link_check/request_log.jsonl); [RUN_LOG: link check](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/logs/RUN_LOG.md?plain=1#L20-L33) |
| **Gate G5 cleared** by me, 2026-12-06 | [`2c52d54`](https://github.com/GomathySelvamuthiah/mycroft/commit/2c52d5444e73eee7a153797820477a191dae2847) | [RUN_LOG: G5 decision](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/logs/RUN_LOG.md?plain=1#L8-L16); [`status.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/2c52d5444e73eee7a153797820477a191dae2847/insider-signals/status.md) |

## Tests

From `insider-signals/`, run `python -m unittest discover -s tests` with the module's virtual environment.
On 2026-12-06, at [`78872e5`](https://github.com/GomathySelvamuthiah/mycroft/commit/78872e5e35ab7f0f9b4f704ac808d27b14df28a5),
it gave **Ran 222 tests … OK**. The G5 commit changes no code. The RUN_LOG records the suite growing during the
week from 168 (fund lookup) to 200 (SIGNALS), 202, 216 (AGENT) and 222 (link check), all passing each time.
Each new test file was also checked against deliberate bugs, and each bug made the tests fail. The 216 entry,
for example, lists six such bugs ([RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/78872e5e35ab7f0f9b4f704ac808d27b14df28a5/insider-signals/logs/RUN_LOG.md?plain=1#L48-L80)).

## Dates, stated openly

- **The AGENT and SIGNALS work is logged 2026-12-05 but committed 2026-12-06.** It was committed at 17:24–17:25
  Pacific on 6 December, which is **2026-12-07 01:24–01:25 UTC**. GitHub shows these commits on 7 December to
  anyone viewing in UTC, the first day of the next week.
- **The fund lookup is logged and committed on 2026-12-05 Pacific.** The commit is at 17:18 Pacific, which is
  2026-12-06 01:18 UTC.
- **Run IDs use UTC.** `isa-20261206T070023Z` is 2026-12-06 07:00 UTC, which is 23:00 Pacific on 5 December.
  That matches its RUN_LOG date. The superseded first run, `isa-20261206T023943Z`, is 18:39 Pacific on
  5 December.
- **The link check is dated 2026-12-06 local and 2026-12-07 UTC.** Its 25 requests ran 01:26:18–01:26:42 UTC
  on 7 December, which is 17:26 Pacific on 6 December.
- **G5 was cleared in a later commit than the one that mentions it.** The message of `78872e5` mentions G5
  because it adds `link_check.py`. That commit contains no link-check run and no G5 decision. Both are in the
  later commit [`2c52d54`](https://github.com/GomathySelvamuthiah/mycroft/commit/2c52d5444e73eee7a153797820477a191dae2847),
  committed 18:30 Pacific on 6 December, which is 2026-12-07 02:30 UTC.
- **Nothing is logged for the first four days of the week.** There are no commits or RUN_LOG entries for
  30 November to 4 December.

## Not done or still open

- **G6 not started.** No attestation has been written for run `isa-20261206T070023Z`. The recipe stays DRAFT and
  the G6 reviewer is myself until an external reviewer is named.
- **Rule 14 backtest not run**, so no returns have been read or reported.
- **AI research notes are out of scope for v1.** I decided this on 2026-12-05.
- **The RUN_LOG records two loose ends in the fund lookup.** An exploratory first fetch used a generic User-Agent
  and its output was discarded. Three Capital Southwest requests in the request log have no recorded source.

## Next steps

1. Write the G6 attestation for run `isa-20261206T070023Z` at
   `logs/attestations/insider-signal-agent-isa-20261206T070023Z.md`, with an honest "Did not test" section.
2. Run the Rule 14 backtest exactly as registered, and report the survivorship caveat with it.

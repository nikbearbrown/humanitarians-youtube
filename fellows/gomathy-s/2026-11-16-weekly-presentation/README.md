**Project:** Mycroft insider-trading signal agent  
**Project manager:** Sanjana R.

> **Backfill — covers 2026-11-16 to 2026-11-22.** Posted 2026-12-06. Written then from the commits, RUN_LOG
> entries and pull request linked below, which were made at the time. No weekly report was posted that week.

# Weekly report: 2026-11-16 to 2026-11-22

**Fellow:** Gomathy S. ([@GomathySelvamuthiah](https://github.com/GomathySelvamuthiah))  
**Reporting period:** Monday 16 November to Sunday 22 November 2026  
**Posted:** 2026-12-06 (backfill)  
**Presentation:** not presented to the PM or group. The deck is [slides.html](slides.html), made on 2026-12-06
for this backfill.  
**Frictional log:** no `FRICTIONAL.md` in this folder. The dated record written during the week is the RUN_LOG
entries linked below. On 2026-11-20 I also added entries to the FRICTIONAL.md of each video folder (PR #430).  
**Videos this week:** none.  
**Hours:** not recorded in this report.

## Summary

- **Rules 10–11.** Committed them; they were written 12–13 November.
- **No-data retry.** Retried, once, the 808 price symbols cached as "no data". The first attempt halted on the
  refusal guard. I added a known-good control symbol (SPY) and resumed, and 4 symbols were recovered.
- **New halting check.** Added one, after the retry exposed a gap in the existing checks.
- **Gate G3 cleared**, at 81.96% in-scope price coverage.
- **Fellow folder.** Brought it in line with the Fellows rules (PR #430).
- **No return was viewed.**

## Work and evidence

All Mycroft work is in [nikbearbrown/mycroft PR #86](https://github.com/nikbearbrown/mycroft/pull/86)
([files changed](https://github.com/nikbearbrown/mycroft/pull/86/files)). RUN_LOG links point to the lines as
they were in the commit that added them.

| Work | Commit or PR (Pacific time) | Evidence |
|---|---|---|
| Rules 10–11 committed (written 12–13 November; reported in folder `2026-11-09-weekly-presentation/`); `share_types.py`, `rule10_scope` halting check | [`81e0dde`](https://github.com/GomathySelvamuthiah/mycroft/commit/81e0dde7c86698e17167e530f193d12d2f05286c), 2026-11-20 12:46 | [`share_types.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/share_types.py); [`PRE_REGISTRATION.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/PRE_REGISTRATION.md); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/logs/RUN_LOG.md?plain=1#L8-L41) |
| No-data retry: the first run halted (exit 3) on the refusal guard; I decided on a SPY control in every batch and resumed: 808 symbols requested once each; 4 recovered (ADGM, ARAY, JOB, ROKU); symbol-reuse limitation recorded | [`6e77624`](https://github.com/GomathySelvamuthiah/mycroft/commit/6e77624672099576ed71e9399ea18d2a939365ae), 2026-11-20 14:11 | [`enrich.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/enrich.py); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/logs/RUN_LOG.md?plain=1#L44-L93) |
| New halting check `unpriced_current`: every unpriced buy's status must match the current price cache (3 tests; with the check disabled, the tests fail) | [`6e77624`](https://github.com/GomathySelvamuthiah/mycroft/commit/6e77624672099576ed71e9399ea18d2a939365ae) | [`tests/test_enrich.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/tests/test_enrich.py); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/logs/RUN_LOG.md?plain=1#L23-L42) |
| **Gate G3 cleared** by me, 2026-11-20: in-scope coverage 81.96% (61,993 of 75,638; 78.98% over all buys); 11 of 11 halting checks PASS | [`6e77624`](https://github.com/GomathySelvamuthiah/mycroft/commit/6e77624672099576ed71e9399ea18d2a939365ae) | [RUN_LOG: G3 decision](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/logs/RUN_LOG.md?plain=1#L8-L21); [`enrich-audit.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/6e77624672099576ed71e9399ea18d2a939365ae/insider-signals/data/verified/enrich-audit.md) |
| Fellow folder brought in line with `fellows/README.md`: README, RENEWAL, and a 2026-11-20 FRICTIONAL entry in each video folder linking its commits and PRs | [`4ecf5275`](https://github.com/nikbearbrown/humanitarians-youtube/commit/4ecf5275db700c159574cf963897900f804e5a2d), 2026-11-20 16:15; [PR #430](https://github.com/nikbearbrown/humanitarians-youtube/pull/430), merged 2026-11-24 | [PR #430 files changed](https://github.com/nikbearbrown/humanitarians-youtube/pull/430/files) (11 files) |

## Tests

From `insider-signals/`, run `python -m unittest discover -s tests`. On 2026-12-06, at the week's last commit
[`6e77624`](https://github.com/GomathySelvamuthiah/mycroft/commit/6e77624672099576ed71e9399ea18d2a939365ae),
it gave **Ran 147 tests … OK**, the same count the RUN_LOG records on 2026-11-20. That day the suite grew from
137 to 141, 144 and 147, all passing each time, and each new test was checked against deliberate bugs.

## Dates, stated openly

- **`81e0dde` (2026-11-20) commits work the RUN_LOG dates 12–13 November.** That work was in the previous week.
- **PR #430 was opened at 16:15 Pacific on 2026-11-20**, which is 2026-11-21 00:15 UTC, so GitHub lists it as
  opened 21 November. It was merged on 24 November, in the following week; the merge was not my action.
- **All of this week's logged work is dated 2026-11-20.** The retry ran 21:20–21:37 UTC that day.

## Not done or still open

- **No videos** this week.
- **Not presented** to the PM or group.
- **Two symbols still have no price data.** TCBI and LGF, which look like fetch failures rather than
  delistings, are still marked "no data"; no mapping or renaming was tried.
- **4 recipe TODOs are still open.**
- **SIGNALS not started.**

## What came next

Nothing is logged for the week of 23–29 November: no commits and no RUN_LOG entries. The next work is in the
30 November to 6 December report (folder `2026-11-30-weekly-presentation/`).

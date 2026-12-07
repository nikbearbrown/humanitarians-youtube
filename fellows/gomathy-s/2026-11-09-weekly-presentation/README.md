**Project:** Mycroft insider-trading signal agent  
**Project manager:** Sanjana R.

> **Backfill — covers 2026-11-09 to 2026-11-15.** Posted 2026-12-06. Written then from the commits, RUN_LOG
> entries and pull requests linked below, which were made at the time. No weekly report was posted that week.

# Weekly report: 2026-11-09 to 2026-11-15

**Fellow:** Gomathy S. ([@GomathySelvamuthiah](https://github.com/GomathySelvamuthiah))  
**Reporting period:** Monday 9 November to Sunday 15 November 2026  
**Posted:** 2026-12-06 (backfill)  
**Presentation:** not presented to the PM or group. The deck is [slides.html](slides.html), made on 2026-12-06
for this backfill.  
**Frictional log:** no `FRICTIONAL.md` in this folder. The dated records written during the week are the
RUN_LOG entries linked below and the video's own
[FRICTIONAL.md](../2026-11-10-most-insider-trades-arent-buys/FRICTIONAL.md), whose 2026-11-10 entry covers this
week.  
**Videos this week:** one, the project update *Most Insider Trades Aren't Buys*. No STEM video was made.  
**Hours:** not recorded in this report.

## Summary

- **Rules 7–9.** Registered the return windows, the 80% price-coverage minimum and a filed-price check, all
  before any price was fetched or any return was looked at.
- **ENRICH.** Built and ran the price-enrichment stage: 80.09% coverage after Rule 9.
- **Survivorship risk.** Recorded it.
- **Share-type classifier and Rules 10–11.** Built the classifier and wrote Rules 10–11 (instrument scope;
  separate reporting periods) on 12–13 November. They were not committed until 20 November; see the dates
  section.
- **Video.** Made the project-update video and posted it in PR #386.
- **PR #86.** Opened it to nikbearbrown/mycroft.

## Work and evidence

| Work | Commit or PR (Pacific time) | Evidence |
|---|---|---|
| Rules 7–8 registered (21-day primary and 63-day secondary return windows; 80% minimum coverage for G3), before any price for the study's buys was fetched; TODOs 4–5 closed | [`f760c01`](https://github.com/GomathySelvamuthiah/mycroft/commit/f760c01c7bca581b65f82851f05a810ef4626152), 2026-11-12 15:32 | [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/logs/RUN_LOG.md?plain=1#L110-L122); [`PRE_REGISTRATION.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/PRE_REGISTRATION.md) |
| ENRICH: `enrich.py` and 17 tests; 4,641 symbols in 117 batches with 0 refusals; coverage 83.09% before Rule 9 | [`f760c01`](https://github.com/GomathySelvamuthiah/mycroft/commit/f760c01c7bca581b65f82851f05a810ef4626152) | [`enrich.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/enrich.py); [`tests/test_enrich.py`](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/tests/test_enrich.py); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/logs/RUN_LOG.md?plain=1#L74-L106) |
| Rule 9 (filed price vs market close, 25% tolerance) registered, built and run: 2,352 mismatches excluded; coverage 80.09% | [`f760c01`](https://github.com/GomathySelvamuthiah/mycroft/commit/f760c01c7bca581b65f82851f05a810ef4626152) | [`enrich-audit.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/data/verified/enrich-audit.md); [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/logs/RUN_LOG.md?plain=1#L43-L70) |
| Survivorship risk recorded (8,832 buys with no price data, mostly in older quarters); share-type counts without viewing any return | [`f760c01`](https://github.com/GomathySelvamuthiah/mycroft/commit/f760c01c7bca581b65f82851f05a810ef4626152) | [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/logs/RUN_LOG.md?plain=1#L8-L39); [`status.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/f760c01c7bca581b65f82851f05a810ef4626152/insider-signals/status.md) |
| Share-type classifier `share_types.py` (12 tests) and Rule 10 scope by instrument type, written 2026-11-12 | committed later in [`81e0dde`](https://github.com/GomathySelvamuthiah/mycroft/commit/81e0dde7c86698e17167e530f193d12d2f05286c) (2026-11-20 12:46) | [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/logs/RUN_LOG.md?plain=1#L65-L96) |
| Rule 10 scope decisions (calls 1–5), 2026-11-13 | committed later in [`81e0dde`](https://github.com/GomathySelvamuthiah/mycroft/commit/81e0dde7c86698e17167e530f193d12d2f05286c) | [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/logs/RUN_LOG.md?plain=1#L45-L61) |
| Rules 10–11 registered and the Rule 8 denominator amended, 2026-11-13; ENRICH re-run offline: 81.93% in-scope coverage | committed later in [`81e0dde`](https://github.com/GomathySelvamuthiah/mycroft/commit/81e0dde7c86698e17167e530f193d12d2f05286c) | [RUN_LOG](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/logs/RUN_LOG.md?plain=1#L8-L41); [`share_types-audit.md`](https://github.com/GomathySelvamuthiah/mycroft/blob/81e0dde7c86698e17167e530f193d12d2f05286c/insider-signals/data/raw/share_types/share_types-audit.md) |
| PR to nikbearbrown/mycroft opened, 2026-11-11 11:59 | [PR #86](https://github.com/nikbearbrown/mycroft/pull/86) (open) | [files changed](https://github.com/nikbearbrown/mycroft/pull/86/files) |
| Video *Most Insider Trades Aren't Buys* (project update; 16:9 and 9:16, about 64.7 s), built only from the committed audit files at `fed487c`; passed GATE T and strict GATE V | [`75f168ea`](https://github.com/nikbearbrown/humanitarians-youtube/commit/75f168ea75e22efa619b16d9e2743f6c674d33f6), 2026-11-11 12:19; [PR #386](https://github.com/nikbearbrown/humanitarians-youtube/pull/386), merged 2026-11-13 | [video folder](../2026-11-10-most-insider-trades-arent-buys/README.md); [CHECKS-REPORT.md](../2026-11-10-most-insider-trades-arent-buys/CHECKS-REPORT.md); [PR #386 files changed](https://github.com/nikbearbrown/humanitarians-youtube/pull/386/files); watch: [Drive folder](https://drive.google.com/drive/folders/1ycNcATgR7NhZOC9Qd7e0tp6oIDXTWJZ6) |

## Tests

From `insider-signals/`, run `python -m unittest discover -s tests`. On 2026-12-06, at the week's last Mycroft
commit [`f760c01`](https://github.com/GomathySelvamuthiah/mycroft/commit/f760c01c7bca581b65f82851f05a810ef4626152),
it gave **Ran 119 tests … OK**, the same count the RUN_LOG records for Rule 9. Three deliberate Rule 9 bugs
each made the tests fail. The 131- and 137-test suites the RUN_LOG records for 12–13 November were not
committed until 20 November (`81e0dde`).

## Dates, stated openly

- **Rules 10–11 were written 12–13 November but committed 20 November**, in the next week. The work is listed
  here because the RUN_LOG dates it to this week. The public record of it starts on 20 November.
- **ENRICH and Rule 9 are logged 2026-11-09 but committed 2026-11-12.** The price fetches ran 23:18 UTC on
  9 November to 00:10 UTC on 10 November.
- **The video folder is dated 2026-11-10, but the video was committed on 2026-11-11.** The masters were built
  on 2026-11-11 (UTC).
- **PR #386 was merged on 2026-11-13 Pacific**, which is 2026-11-14 01:16 UTC.

## Not done or still open

- **No STEM video** this week.
- **Not presented** to the PM or group.
- **The video doesn't use the required opening line**, as its README states.
- **G3 not cleared** this week.
- **No return was viewed.**

## What came next (week of 16 November)

Committed Rules 10–11, retried the symbols that had no price data, and cleared G3. See the
16–22 November report (folder `2026-11-16-weekly-presentation/`).

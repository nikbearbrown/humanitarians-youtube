# Madison — Madison Export Connector for VeriScope

**Fellow:** Karishma Suresh Kumar  
**Project:** Madison — VeriScope  
**Project manager / weekly reviewer:** Sanjana Rao  
**Reporting period:** December 12–19, 2026  
**Report date:** December 19, 2026

## Summary

This week I added a local connector that converts an authorized Madison scraper export into the account-record structure expected by VeriScope’s `/score` endpoint. The connector combines post-level engagement data from CSV or Excel with separately supplied account metadata, normalizes fields, derives required values, and produces a JSON record for the next stage of the local review workflow.

This is a data-conversion utility, not a live Instagram integration or production deployment.

## Evidence of work

| Work completed | Evidence |
|---|---|
| Added the Madison export connector | [Commit `fa0566e`](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/fa0566e) |
| Documented expected inputs and command-line usage | [`integrations/README.md`](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/integrations/README.md) |
| Added account-field mapping, post loading, engagement summaries, and JSON output | [`integrations/madison_adapter.py`](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/integrations/madison_adapter.py) |
| Added a focused mapping and engagement-calculation test | [`tests/test_madison_adapter.py`](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/tests/test_madison_adapter.py) |

## Test results

Focused connector test run on December 19:

```text
.                                                                        [100%]
1 passed in 0.49s
```

The repository-wide test collection did not run to completion because optional legacy scraper modules require `praw` and `pymongo`, which are not installed in the current test environment. This environment issue is recorded rather than treating the focused test as evidence that the full repository passed.

## Video-production evidence

Two Humanitarians AI video packages were completed for this week in both 16:9 and native 9:16 4K formats:

- `videos/project-update/` — *Connecting Madison Exports to VeriScope*
- `videos/ai-explainer/` — *What Is a Data Adapter?*

The approved planning, narration, beat sheets, sources, Gate P/Gate V records, and QC files are included in these folders. Large MP4, audio, and render-cache files remain outside Git.

## Presentation

No formal slide presentation was delivered during this reporting period. The weekly project-update and AI/STEM explainer videos serve as the prepared presentation materials.

## Current limitations

- The connector operates on authorized local exports; it does not fetch live Instagram data.
- Account metadata must be supplied separately because the current post export does not contain all required account fields.
- Several missing fields currently receive defaults, which must be strengthened with explicit validation before operational use.
- The focused unit test does not establish end-to-end API compatibility or production readiness.
- Privacy, authorization, retention, and client review remain separate requirements.

## Next steps

1. Add stronger schema and missing-value validation.
2. Add representative CSV, Excel, and account-metadata fixtures.
3. Run the converted record through the local VeriScope API.
4. Compare the connector output with a manually prepared reference record.
5. Separate optional legacy scraper tests from the core test configuration so the repository suite can report more clearly.

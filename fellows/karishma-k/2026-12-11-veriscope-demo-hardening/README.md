# VeriScope — Repeatable Demo and Verification

**Fellow:** Karishma Suresh Kumar  
**Project:** Madison — VeriScope  
**Project manager / weekly reviewer:** Sanjana Rao  
**Reporting period:** December 5–11, 2026  
**Report date:** December 11, 2026

## Summary

This week I made the existing VeriScope offline prototype easier to start, test, demonstrate, and review. I added API smoke tests, configurable demo scenarios, a repeatable launcher, project-root import fixes, an expanded client walkthrough, and a consolidated project-status and production-roadmap document.

No new model was trained this week, and no live Instagram data was collected. VeriScope remains an offline research prototype that produces suspicious-pattern risk estimates for human review.

## Evidence of work

| Work completed | Evidence |
|---|---|
| Added smoke tests for service health, scoring, and model scope | [Commit 54f12f9](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/54f12f9), [test file](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/tests/test_smoke.py) |
| Documented pre-demo checks and the client walkthrough | [Commit 40717c6](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/40717c6), [DEMO.md](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/DEMO.md) |
| Added configurable demo scenarios and a repeatable launcher | [Commit 7be99e0](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/7be99e0), [configuration](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/veriscope_config.py), [launcher](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/run_demo.sh) |
| Fixed project-root imports for predictable dashboard and API startup | [Commit abd2cd0](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/abd2cd0) |
| Consolidated project status, validation evidence, capabilities, limits, and production roadmap | [Commit 55af053](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/55af053), [PROJECT_STATUS.md](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/PROJECT_STATUS.md) |

## Test result

I reran the API smoke-test suite on December 11:

```text
...                                                                      [100%]
3 passed in 4.12s
```

This verifies the current health, scoring, and model-information paths. It does not establish production readiness or live-platform performance.

## Presentation

No formal slide presentation was delivered this reporting week. I prepared and ran the local client-demo workflow using the documented walkthrough. The weekly video deliverables are being prepared separately under the Humanitarians AI review workflow.

## Video-production evidence

- [Project-update video package](videos/project-update/) — *From Prototype to a Repeatable VeriScope Demo*
- [AI/STEM explainer video package](videos/ai-explainer/) — *What Is a Smoke Test?*

These folders contain the current Brutalist plan, narration, beat sheet, and sources. Large video, audio, and render-cache files are intentionally excluded from Git.

## Current limitations

- No approved live Instagram/Meta data connection is configured.
- Current validation uses offline benchmark data.
- Decision thresholds still require calibration on representative, human-reviewed examples.
- Authentication, secure hosting, monitoring, and production deployment remain future work.

## Next steps

1. Confirm the approved client data-ingestion route, beginning with a documented CSV or JSON schema.
2. Collect representative human-reviewed examples for threshold calibration.
3. Test realistic edge cases and document reviewer decisions.
4. Plan authentication, secure deployment, monitoring, and data-retention controls.

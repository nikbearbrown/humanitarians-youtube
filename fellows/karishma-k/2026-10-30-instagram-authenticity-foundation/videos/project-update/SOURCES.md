# Sources — Building the Instagram Authenticity Dataset for Madison

Project records inspected on 2026-10-30:

- `instagram-authenticity-tool/PROJECT_PLAN.md`
- `instagram-authenticity-tool/README.md`
- `instagram-authenticity-tool/data/README.md`
- `instagram-authenticity-tool/features/prepare_dataset.py`
- `instagram-authenticity-tool/data/processed/account_features.csv`
- Git history for `SKKarishma20/instagram-authenticity-tool`
- Recent Humanitarians/Madison planning thread with Aneesh project scope and responsibility split

## Verified facts

- 1,165 processed rows and 12 columns.
- Benchmark label counts: 965 genuine-labeled and 200 suspicious/fake-labeled.
- No duplicate rows in the processed output.
- Two derived ratios: follower/following and posts/follower.
- Repository contains committed project structure, plan, data contract, and preparation code.

## Claim controls

- Dataset labels are not treated as ground truth about real people.
- No trained model, performance result, risk score, dashboard, API, live-account analysis, or completed scraper integration is claimed.

# SOURCES — Madison Weekly — Dec 18.

Primary sources are the three files attached to this week’s brief.
Do not add a live Instagram fetch, a proof-of-fake claim, an App Store
listing, a teammate name, or a GitHub URL on the cut.

| Claim | Source | Bound |
|---|---|---|
| Date tested 14 December 2026. Installed Gavia 0.7.0. Drove the real app window plus every automated suite. | `Gavia-test-checklist-2026-12-14.xlsx` Summary | Test date ≠ ship date |
| 67 features in 8 areas. Status dropdown: Pass / Fail / Partial / Not tested. | Same · Checklist (67 rows) | Counted from cells |
| 56 Pass · 3 Partial · 2 Fail · 6 Not tested | Same · counted from Checklist Status; HTML *Click Every Button* slide “The count” | 56+3+2+6 = 67 |
| Ticked off = Pass+Fail+Partial = 61/67 ≈ 91%. Passed = 56/67 ≈ 84%. “91% done” is true of the testing, not of the app. | HTML “Ticked off is not passed”; Excel Summary formula note | Report both |
| Fail: Vegnet on drone_two_loons.jpg → Common reed 43% and 30% (Issue #2). Fail: Use default nested ~/Library/Gavia/Gavia (Issue #1, .DS_Store). | Excel Issues + Checklist rows 25, 60; HTML “Two failures” | Two fails, not six |
| Partial: scroll kept (Issue #5); model menu keys (Issue #3); audio player after file moved (Issue #4). | Checklist rows 8, 21, 46 | Caveats ≠ fails |
| Six not tested: hamburger, drag photos, drag audio, empty-state button, GAVIA_DATA_DIR, update banner. Each has a unit test. | Checklist rows 7, 36, 48, 54, 61, 67; HTML count slide | Person or newer than 0.7.0 |
| Issues sheet logs six (#1–#6). Next-steps four in work: #1 nest, #2 Vegnet, #3 keys, #5 scroll. Update next week. | Excel Issues; HTML “Next steps”; user brief | In work ≠ closed |
| All 15 automated suites pass. npm test 340/340. cargo test 165 passed, 0 failed. | Excel Automated; HTML “The machine half” | Suites ≠ hand rows |
| VeriScope: Instagram bot-detection capability for Madison Intelligence Agents. Explainable risk score, not a black-box verdict. | `/Users/komalganapathy/Downloads/VeriScope.pdf` | Review aid ≠ accuse/clear |
| TwiBot-20 ground truth: 229,573 users; labeled subset 11,826 (5,273 bots / 6,589 humans); 7:2:1 split. | Same | Public benchmark ≠ live Instagram |
| Random Forest over Logistic Regression. 1,165 labeled records, 10 engineered features. FastAPI (/health, /score, /model-info) + Streamlit dashboard; three smoke tests pass. | Same | Built ≠ live fetch |
| Ten influencer-vetting platforms reviewed. All ten account-level-only and rule-based. None combine a trained classifier with a separate engagement-level check. | Same · Competitive Landscape | Differentiator, not a ranking of vendors |
| Still open: approved live data — no unrestricted scraping; edge-case labels; threshold with the client; security, deployment, monitoring. Working prototype, not production. | Same · Honest Status | Prototype ≠ production |

## What this reel does not claim

- That the four issues are closed.
- Live Instagram fetch or unrestricted scraping.
- That VeriScope proves an account is fake or real.
- An App Store listing, TestFlight cohort, or Gavia 0.7.1.
- Teammate names (HTML title credits Sai Nikhil Kunapareddy; PDF names Asheesh Nellutla, Karishma Suresh Kumar, Nina Harris — **not spoken, not on plates**).
- GitHub URLs or commit hashes.
- A remake of Dec 11’s App Review / 0.6.0 / 0.17 s story.
- Vendor prices as a comparison chart (PDF lists some; not spoken).

Distinct from: Madison Weekly Dec 11 (0.6.0 store rules; 0.990/0.965/34.8% as the VeriScope plate); *The Boutique Test.*

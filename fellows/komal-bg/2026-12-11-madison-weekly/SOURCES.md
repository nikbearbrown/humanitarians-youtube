# SOURCES — Madison Weekly — Dec 11.

Primary sources are the two files attached to this week’s brief.
Do not add a live Instagram fetch, a proof-of-fake claim, an App Store
listing, a teammate name, or a GitHub URL on the cut.

| Claim | Source | Bound |
|---|---|---|
| VeriScope: validated prototype, ready for calibration. Prioritization aid for human reviewers, not a fake/real verdict. | VeriScope Status Slide (PDF) | Validated prototype ≠ live verdict |
| ROC-AUC 0.990, 5-fold CV on training data | Same | Training CV ≠ external |
| ROC-AUC 0.965 on an independent 5,000-record external dataset | Same | Ranking ≠ catch rate |
| Fake-account recall 34.8% externally at the default threshold — too conservative as-is | Same | Not a definitive judgment |
| Fully built: FastAPI (health, scoring, model-info); Streamlit dashboard (risk meter, feature importance, engagement evidence); batch CSV/XLSX; automated smoke tests and demo runbook | Same | Built ≠ live fetch |
| Next: approved live data integration — no unrestricted scraping; threshold calibration against client-labeled examples; edge cases (private, celebrity, coordinated); secure deployment, access control, monitoring | Same | Remaining ≠ done |
| Random Forest selected over Logistic Regression baseline. Offline prototype — not yet connected to live data | Same | Hard lock |
| App Review sets no speed target; rejects crashes (2.1), battery drain/heat (2.4.2), private APIs (2.5.1), Mac not sandboxed (2.4.5(i)), Mac self-update (2.4.5(vii)) | HTML *Test It Before Apple Does* (week of Dec 4, 2026) | Guidelines, not a listing |
| One pass median 0.17 s (slowest 0.65 s); tiling on median 2.8 s (slowest 5.5 s); peak memory ~580 MB | Same · MacBook Pro M2 Pro · ONNX Runtime CPU, 8 threads · 26 field photos (`loonnet_v1` val) | One machine. Not every Mac |
| Tiled time: 45 tiles × 76 ms ≈ 3.42 s predicted vs 3.35 s measured | Same | Spoken as tiling-on median; math stays on the plate if used |
| On `Gavia_0.6.0_aarch64.dmg`: fail no sandbox, DMG not signed pkg, own GitHub updater; pass models inside, utilities category, otool -L private frameworks 0 | Same · `evidence/appstore_check.sh` | Download ≠ store listing |
| Ad-hoc sandboxed copy runs as-is; crashes if storage pointed outside (os error 1). Separate app IDs | Same · `evidence/sandbox_test.sh` | Copy ≠ shipping build |
| Next: storage in sandbox or hide in store build; sandbox entitlement + signed `.pkg`; turn off GitHub updater in store build; TestFlight | Same | TestFlight is a next step, not done |
| HTML still names the download Gavia 0.6.0 | Same | Do not invent that Loon net has shipped |

## What this reel does not claim

- Live Instagram fetch or unrestricted scraping.
- That VeriScope proves an account is fake or real.
- An App Store listing, TestFlight cohort, or signed store build.
- Teammate names (the HTML credits Sai Nikhil Kunapareddy; **not spoken**).
- GitHub URLs.
- That Gavia has already been renamed to Loon net (Dec 4 hedge still open).
- Hugging Face dataset name (the status slide says independent external set).

Distinct from: Madison Weekly Dec 4 (ranking vs catch; App Store process
named, not measured); *The Agent Brief.*

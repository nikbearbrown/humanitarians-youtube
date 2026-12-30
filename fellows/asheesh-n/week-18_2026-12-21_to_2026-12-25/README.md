# Week 18 — Dec 21, 2026 to Dec 25, 2026

**Reporting period:** Dec 21, 2026 – Dec 25, 2026  
**Entry status:** Backfilled — written Dec 28, 2026

## Previous week

Wrote the end-to-end VeriScope report with Karishma Suresh Kumar, covering the problem, data foundation, model results including the external validation, the dashboard and backend, the competitive landscape, and what remains before production. Restructured the weekly reports in the fellows folder per Nik's request, separating each reporting period from the date it was written. Also prepared beat sheets for ten AI explainer videos (hallucinations, tokens and context windows, attention, RAG, overfitting, data leakage, precision vs. recall, training data bias, clinical NLP, and embeddings).

## Work that was done this week

VeriScope is built and validated, but it can't go live without access to real Instagram data. Manual entry and benchmark datasets were enough to prove the model works; they aren't enough for a client to use it. This week focused on getting past that blocker.

Reached out to Yatra with the end-to-end report attached, explaining what VeriScope does, where it stands, and the specific problem: getting permitted access to live data. Asked for help working out a strategy and requested a call to discuss options.

Alongside the data-access question, looked at how VeriScope could extend beyond Instagram to other social media platforms. The model relies on profile-level signals (follower ratios, posting frequency, bio, profile picture), and most platforms expose similar signals, so the approach should carry over. Which platform to target first depends largely on which one offers a realistic, permitted path to data.

## Next steps

- Hold the strategy call with Yatra and agree on a direction for live data access.
- Compare permitted data options: Meta API access, Madison's authorized export, or client CSV upload, explicitly not unrestricted scraping.
- Decide which platform to prioritize based on data availability.
- Once a data source is confirmed, calibrate the decision threshold against client-labeled examples.


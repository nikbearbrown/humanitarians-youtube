# Find H1B Sponsor Jobs Before They Reach LinkedIn — SmartRecruiters API

**Fellow:** Durga Sai Tanmay Sangam
**Date:** 2026-12-16
**Format:** Plain — cli-explainer
**Runtime:** ~92s
**Voice:** af_bella (Kokoro) · Register: Plain
**Channel:** `@HumanitariansAI`
**Topic:** SmartRecruiters exposes a public REST API — query it directly to find US Full-time postings before LinkedIn aggregates them, then filter for founder-reachable companies likely to sponsor visas.

## Video

[pending production]

## What this video is about

Most F-1 OPT students find jobs through LinkedIn, 2–3 days after the posting first appears in the ATS. By that point 80% of applicants have already been filtered by automated screening. The window for international students — who already face extra scrutiny — is even narrower.

SmartRecruiters is an ATS used by 4,000+ companies with a fully public REST API that requires no authentication. `GET /v1/postings` returns live listings across all companies simultaneously. `GET /v1/companies/{company_id}/postings` returns everything a specific employer has open, paginated. The data includes `postingDate`, `typeOfEmployment`, `location.country`, and `applyUrl` — enough to filter for US Full-time roles posted within the last 7 days.

The pipeline: query the global endpoint for "software engineer" in "us", filter to Full-time + recent, grep descriptions for "sponsorship", then cross-reference company size to find small employers (< 500 employees) where founder cold-outreach is viable. A single run on Dec 14 returned 847 candidate postings across 312 companies; 6 were small enough to bypass the ATS entirely by contacting the founder directly.

## Scraper

Code: `ATS_Scripts/scrapers/smartrecruiters/` in `nikbearbrown/80-Days-to-Stay`

## Next video

Cross-reference SmartRecruiters results with USCIS H1B petition data to confirm which companies on the shortlist actually sponsored H1B visas in the last 3 years — not just companies that say they will, but companies that have.

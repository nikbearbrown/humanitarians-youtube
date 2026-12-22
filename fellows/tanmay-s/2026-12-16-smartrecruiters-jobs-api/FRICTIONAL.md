# Frictional Log — Find H1B Sponsor Jobs Before They Reach LinkedIn (SmartRecruiters API)

**Attempted:** Produce a 9-beat cli-explainer video demonstrating the SmartRecruiters public API as a job-search tool for F-1 OPT international students. Companion to the Nov 23 ATS auto-rejection video. Build beat_sheet.json, README.md, and supporting production files.

**Resistance:** SmartRecruiters' public API documentation is sparse — the global `/v1/postings` endpoint is not prominently advertised. The `typeOfEmployment.id` field uses non-obvious values (`permanent` for Full-time, not `full_time`). Pagination behavior differs between global search and company-specific endpoints. The beat structure needed to compress three distinct code examples (global search, company pagination, filter logic) into 92 seconds without feeling rushed — resolved by keeping each code beat to one function.

**What was delivered:** Complete beat_sheet.json (9 beats, 92s estimated), README.md with pipeline description and next-video hook, FRICTIONAL.md. Production assets (props JSONs, SHOTLIST.md, FACTCHECK.md) pending gate-P review.

**Collaborator contributions:** Claude Code helped write beat_sheet.json, README.md, and this frictional log. All content reviewed and approved by Tanmay.

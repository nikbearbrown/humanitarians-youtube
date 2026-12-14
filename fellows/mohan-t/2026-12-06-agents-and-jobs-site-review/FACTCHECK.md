# FACTCHECK.md — Agents and Jobs – Website Review and Testing

Checked against `humanitarians.ai/agents and jobs.humanitarians.ai` and Mohan's notes. Only public pages were read. No sign-in, no form was submitted and no personal data was entered.

| Claim | Evidence | Status |
|---|---|---|
| Agents page: 5 projects, all project-site and Substack links return 200 | crawl_results.json; link-check.csv | VERIFIED (site test, 11 Dec 2026) |
| No browser console errors on /agents, jobs home, /jobs, /skills, /explorer, /ecosystem | Browser test | VERIFIED (site test, 11 Dec 2026) |
| /agents and /jobs fit a 375 px screen (no horizontal scroll) | Browser test (scrollWidth = 375) | VERIFIED (site test, 11 Dec 2026) |
| 99 pages crawled, 294 unique links checked | crawl_results.json | VERIFIED (site test, 11 Dec 2026) |
| Job filters: 'engineer' 19 of 48, + Internship 7, + Remote 1; no-match message shown | Browser test | VERIFIED (site test, 11 Dec 2026) |
| 81 'Find course evidence' links on /skills return 404; /courses returns 404 | link-check.csv; browser | VERIFIED (site test, 11 Dec 2026) |
| 9 sample postings return 404 (Ashby ×4, Lever, Brex, Esri, AQR, Toast) | link-check.csv | VERIFIED (site test, 11 Dec 2026) |
| Musinique 'Project site' (/musinique) is titled 'Lullabize - Create Gentle Lullabies' | Browser test | VERIFIED (site test, 11 Dec 2026) |
| /jobs says 'Not cleared for public release'; pages load without sign-in; no robots.txt | Browser test; HTTP check | VERIFIED (site test, 11 Dec 2026) |
| Roadmap lists sign-in, real listings, gap analysis, projects-instead-of-courses as Planned | jobs.humanitarians.ai/roadmap | VERIFIED (site test, 11 Dec 2026) |

FROM MOHAN'S NOTES = Mohan's own report with no public record to check it against. The video states these as his account and adds no numbers beyond his notes.

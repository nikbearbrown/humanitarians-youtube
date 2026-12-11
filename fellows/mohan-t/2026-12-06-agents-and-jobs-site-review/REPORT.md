# Weekly report: 6–12 Dec 2026 (Mohan T.)

| | |
|---|---|
| **Fellow** | Mohan T. (Full Stack Developer) |
| **Project** | Agents & Jobs: website review and testing |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Week** | 6–12 Dec 2026 |
| **Hours** | 20 |
| **Slides** | [slides.html](slides.html). Not presented live this week (no team call); shared with my PM with this report |
| **Video** | See [README.md](README.md) |

## Summary

My PM asked me to review the website, go through the projects and check which planned tasks and next steps
are complete. I reviewed and tested the **Agents** page (humanitarians.ai/agents) and the **Jobs** site
(jobs.humanitarians.ai). I also confirmed with my PM where the timesheet work stands after Professor Nik's
decision of 4 Dec.

## What I shipped

- **A full test pass of both sites (11 Dec 2026):**
  - Crawled 99 pages and checked all 294 unique links. Results are in [`tests/link-check.csv`](tests/link-check.csv) and [`tests/crawl_results.json`](tests/crawl_results.json), and the script is in [`tests/crawl.py`](tests/crawl.py).
  - Tested the job search by hand in a browser.
  - Checked six key pages for browser console errors.
  - Checked the phone layout at 375 px.
  - Checked response times and HTTP security headers.
- **A findings list with suggested fixes** (below), ready to hand to the teams that own each site.
- **A status table** of what each site says is built, in preview or planned.

## Test results

| Area | Test | Result |
|---|---|---|
| Agents page | All 5 project cards (Dayhoff, Madison, Musinique, Mycroft, Popper) load | Pass |
| Agents page | Every "Project site" and "Substack" link | Pass (all 200) |
| Agents page | Browser console errors | Pass (none) |
| Agents page | Phone layout, 375 px | Pass (no sideways scroll) |
| Jobs site | Search "engineer" → Level Internship → Where Remote | Pass (48 → 19 → 7 → 1 listings) |
| Jobs site | Search with no match | Pass ("No listings match. Clear a filter.") |
| Jobs site | AI jobs map loads | Pass |
| Jobs site | Console errors on home, /jobs, /skills, /explorer, /ecosystem | Pass (none) |
| Jobs site | Phone layout of /jobs, 375 px | Pass |
| Both | Response time | Pass (all pages under 0.6 s) |
| Both | Every page has a title, a description and exactly one main heading | Pass |
| Jobs site | Links on /skills | **Fail:** 81 broken (see F1) |
| Jobs site | Job posting links | **Fail:** 9 closed (see F2) |
| Agents page | Musinique project link | **Fail:** opens a different product (see F3) |

## Findings

| # | Site | Finding | Severity | Suggested fix |
|---|---|---|---|---|
| F1 | Jobs | All **81** "Find course evidence →" links on `/skills` go to `/courses?skill=…`, which returns **404**. `/courses` does not exist. The roadmap lists "Projects instead of courses" as planned. | High: every skill has a dead link | Hide the link until the page exists, or point it to the planned projects view |
| F2 | Jobs | **9 of the 48** sample postings return 404: 1Password, Cohere, Delinea, Shield AI (Ashby), Lyra Health (Lever), Brex, Esri, AQR, Toast. Four more (Epic Games, Coinbase, Pinterest ×2) block automated checks and need a manual check. | Medium: the page already warns that listings may have closed | Remove closed postings, or refresh the sample until real listings arrive |
| F3 | Agents | Musinique's "Project site →" opens `/musinique`, titled **"Lullabize - Create Gentle Lullabies"**. The Agents card describes Musinique as music agents with Spotify research. | Medium: the link doesn't match the description | Confirm with the Musinique team which page is correct |
| F4 | Jobs | `/jobs` says **"Not cleared for public release"**, and the roadmap says the site is closed to outsiders until sign-in is built. In testing, every page opened **without signing in**. There is no `robots.txt` and no `noindex` tag, so search engines can list it. | **To confirm with the team** | If it should be private, add access protection or at least `noindex` until sign-in ships |
| F5 | Jobs | The header shows "AI exposure: planned, not built yet", but `/explorer` ("AI Exposure Explorer") is live and reachable from the site. | Low | Confirm whether `/explorer` is meant to be visible |
| F6 | Both | HTTPS (HSTS) is on. There is no Content-Security-Policy, X-Frame-Options, X-Content-Type-Options or Referrer-Policy header. | Low | Add standard security headers in the hosting config |

Not counted as broken: 9 links to USCIS, State Department, DOL and BLS pages returned 403 to the automated
check because those sites block bots. I opened a USCIS link in a real browser and it loaded normally.

## Planned tasks and next steps: status

These come from the Jobs site's own roadmap at jobs.humanitarians.ai/roadmap. The Agents page has no roadmap or
status section, so I couldn't check planned tasks there.

| Item | Site says | What I found |
|---|---|---|
| Sign-in with fellow account | Planned | Not built; pages are public (F4) |
| Real listings (daily collection) | Planned | Still the 48-posting sample from 24 Oct; 9 now closed (F2) |
| Resume to structured data | Preview | Works from text or JSON; PDF/Word not read (as stated) |
| Gap analysis against real listings | Planned | Runs on sample jobs only (as stated) |
| Sponsorship research lab | Preview | Evidence pages live; forecasts still planned (as stated) |
| Projects instead of courses | Planned | Not built, and the old course links are dead (F1) |
| AI exposure | Planned | An explorer page is already live (F5) |

## What didn't work

- **The review request was open-ended.** "Review the website" could mean the whole site, the Agents & Jobs projects, or the Project Ledger. I started with the Agents and Jobs sites, since those are my PM's projects, and asked my PM to confirm the scope.
- **I couldn't check every external link automatically.** Government sites and some employer sites block automated checks, so I separated "blocked" from "broken" and checked a sample by hand.
- **I tested only public pages.** I didn't sign in, submit forms, enter personal data, or review source code.

## Status of earlier work

- **Timesheet redesign (PR #16):** on 4 Dec Professor Nik decided not to move forward with the timesheet ledger, and asked me to pause PR #16 and the Vercel preview. Both are paused; nothing was deployed. This is not a blocker; the work stopped by that decision.
- **Project Ledger (PR #14):** live at humanitarians.ai/ledger since 23 Oct.

## Blockers

- **No new assignment yet.** I need to agree my next project and first deliverable with my PM (and Nina, as Professor Nik asked). We are scheduling a call to decide it.

## Next steps

1. Agree my next assignment and first deliverable, and report both next week.
2. Share findings F1–F6 with the owners of the Jobs site and the Musinique page, and confirm F4 (public access) with the team.
3. If asked, re-run [`tests/crawl.py`](tests/crawl.py) after fixes to confirm them.

## How this was done

I chose what to test and reviewed every finding. The crawler and the browser tests were run with Claude Code
under my direction, and every finding above was checked against the saved results or a browser test on 11 Dec 2026.

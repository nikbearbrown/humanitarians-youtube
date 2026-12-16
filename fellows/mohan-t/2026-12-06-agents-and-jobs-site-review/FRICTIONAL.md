# FRICTIONAL: Agents & Jobs website review and testing

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned. Entries are added as the work goes and never rewritten.
What an entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-04: The timesheet work stops

**Expected.** I expected the next step to be the timesheet preview site, as my 1 Dec README said.

**What happened.** Professor Nik wrote that Humanitarians AI won't move forward with the timesheet ledger and is
switching to Frictional PM. He asked me to pause PR #16 and the Vercel preview, and to choose my next
assignment with Nina.

**What I did next.** I stopped work on PR #16 and the preview. I didn't deploy anything, and I didn't send or
enter staging credentials.

## 2026-12-09/10: The review request, and a mismatch

**Expected.** I expected a call with my PM to set this week's work.

**What happened.** My PM couldn't find a time for a call. Instead they asked me to review the website and the
projects, and check whether the planned tasks and next steps were complete. A second email listed "deploy the
preview site" as the priority, and asked me to report PR #16 as "awaiting Nik's merge". That conflicts with
Professor Nik's 4 Dec decision.

**What I did next.** I replied with Professor Nik's decision and forwarded his email, and said I would not
deploy the preview unless he restarts that work. "The website" was ambiguous, so I chose the Agents page and
the Jobs site (my PM's projects), and asked my PM to confirm the scope.

## 2026-12-11: Testing

**Tried.** Crawled the Agents page and the Jobs site (99 pages, 294 links), then tested in a real browser: the
job filters, console errors, the phone layout and the response headers.

**Where it resisted.**

- 81 links came back 404, all of the same shape (`/courses?skill=…`). Reading the roadmap explained it: the
  course view was replaced by a planned "projects instead of courses", but the links stayed.
- Government sites (USCIS, State, DOL, BLS) and some employers returned 403. That looked like breakage, but a
  USCIS link loaded normally in a browser, so these sites block bots. I kept "blocked" separate from "broken".
- I couldn't open one employer page (Brex) in the browser, so its 404 rests on the automated check alone.

**What Claude contributed: accepted, changed, rejected.**

- Claude Code wrote and ran the crawler (`tests/crawl.py`) and the browser checks under my direction, and
  grouped the results. I accepted the grouping into broken and blocked, and checked the Musinique mismatch
  and the public-access finding in the browser myself before including them.
- Claude built this week's video and slides from the report with the brutalist.art toolkit.

**Understand now.** A page that loads is not a page that works: the Jobs site returned 200 everywhere I looked
first, yet 90 of the 294 links it led to returned 404. The site's own claims ("closed to outsiders", "not built yet")
are also worth testing against what it actually does.

**Still don't know.** Whether the Jobs site is meant to be public right now (F4), and which page Musinique's
link should open (F3). Both are questions for the teams that own them.

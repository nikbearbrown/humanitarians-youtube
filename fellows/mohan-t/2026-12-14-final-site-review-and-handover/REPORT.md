# Weekly report: 13–15 Dec 2026 (Mohan T.), final report

| | |
|---|---|
| **Fellow** | Mohan T. (Full Stack Developer) |
| **Project** | Agents & Jobs: website review and testing (continued), and handover |
| **Project manager** | Durga Sai Tanmay Sangam |
| **Period** | 13–15 Dec 2026 (worked 14–15 Dec). **15 Dec 2026 is my last working day.** |
| **Hours** | 6 |
| **Slides** | [slides.html](slides.html). Not presented live (no team call); shared with my PM with this report |
| **Video** | See [README.md](README.md) |

## Summary

After my 6–12 Dec report, my PM asked me to keep documenting issues and to use my judgment on recommendations.
In my last two days I ran the same tests on the rest of the site: the main humanitarians.ai pages, the
**Dayhoff**, **Mycroft** and **Popper** project pages, and the **Madison** site. I also wrote a handover:
a summary of my work since September, and the recommendations for every site I tested.

## What I shipped

- **A second test pass, on 15 Dec 2026:**
  - Crawled **200 pages** and checked **2,080 unique links**. Results are in [`tests/link-check.csv`](tests/link-check.csv) and [`tests/crawl_results.json`](tests/crawl_results.json), and the script is in [`tests/crawl.py`](tests/crawl.py).
  - Checked six key pages in a real browser for console errors and phone layout.
- **Findings G1–G8 with suggested fixes** (below).
- **A handover:** a summary of my work and the full list of recommendations, sent to my PM by email with this folder.

## Test results

| Area | Test | Result |
|---|---|---|
| Home, Dayhoff, Mycroft, Popper, Madison | Page loads (all under 0.6 s) | Pass |
| Same six pages, incl. AI for Good | Browser console errors | Pass (none) |
| Home, Dayhoff, Mycroft, Popper, Madison | Phone layout, 375 px | Pass (no sideways scroll) |
| All 200 pages | Title, description, page language | Pass (every page) |
| All 200 pages | Exactly one main heading | 8 blog posts have two (G6) |
| 2,080 links | Link works | **11 broken** (G1–G4); 6 blocked by bot protection, not counted |

**Coverage:** the crawl stopped at its 200-page limit. It reached 101 video pages, 45 blog posts, 32 main
pages, 11 Madison pages and 7 book pages, but not every video and blog page on the site. Re-run
`tests/crawl.py` with a higher `MAX_PAGES` to cover the rest.

## Findings

| # | Site | Finding | Severity | Suggested fix |
|---|---|---|---|---|
| G1 | Main | The **"Lectures"** card on AI for Good (`/ai-for-good`, and the duplicate `/ai1`) links to **lectures.humanitarians.ai**, which **does not exist** (DNS lookup fails). | High: a main-page card is a dead end | Remove the card or point it to the right address |
| G2 | Madison | Madison pages (home, brand audit) link to **humanitarians.substack.com**, which returns **404**. | Medium | Link to the current Substack (humanitariansai.substack.com works from the Agents page) |
| G3 | Blog | **"The Infrastructure of Good"** has **7 dead links**: five Substacks (80 Days to Stay, Boyle, Branding AI, Lyrical Literacy, Madison) and two GitHub repos (humanitarians-ai/dayhoff, nikbearbrown/Lyrical-Literacy). "Can't we do this ourselves" links to livingmodels.org, which returns 404. | Medium | Update or remove the links; the GitHub repos may be private or renamed |
| G4 | Blog | A link to **hypothetical.ai** fails (the bare domain's HTTPS certificate doesn't match); **www.hypothetical.ai** resolves. | Low | Link to `https://www.hypothetical.ai` |
| G5 | Main | **`/ai1`** shows the same page as `/ai-for-good` (same title and content) and is linked from the site. | Low | Confirm whether `/ai1` is a leftover; redirect it to `/ai-for-good` |
| G6 | Blog, Videos | **8 blog posts** have two main headings. One video page's title is cut off: "\| Running Full Episodes from Financial Filings to Debt Ledge". | Low | One main heading per page; fix the title |
| G7 | All | Every image has **empty alt text** (`alt=""`), including the home page and 28 images on Madison's brand guidebook. That's fine for decorative images, but images that carry meaning need a description. | Low: accessibility | Add descriptions to meaningful images |
| G8 | Blog | "Introducing Theorist.ai" links to two sites over plain **http://**. | Low | Change to https:// |

Not counted as broken: SSRN, DOI, ICE and Unsplash links returned 401/403 to the automated check (bot
protection), and the rdcu.be link returned 202 (a redirect service).

## Handover: my work, 10 Sep – 15 Dec 2026

| Period | Work | Status |
|---|---|---|
| 10–16 Sep | National Loon Center: four Godot web games on one Next.js page | Done |
| 17 Sep – 21 Oct | Project Ledger: built, then merged to the live site ([PR #14](https://github.com/nikbearbrown/humanitarians_html/pull/14), 23 Oct) | **Live** at humanitarians.ai/ledger |
| 22 Oct – 5 Dec | Timesheet redesign ([PR #16](https://github.com/nikbearbrown/humanitarians_html/pull/16)): built, security-reviewed, staging set up and backup restore tested | **Paused** by Professor Nik on 4 Dec (switch to Frictional PM). Not merged, nothing deployed |
| 6–12 Dec | Agents & Jobs site review: 99 pages, 294 links, findings F1–F6 | [Report](../2026-12-06-agents-and-jobs-site-review/REPORT.md) |
| 13–15 Dec | Rest of the site: 200 pages, 2,080 links, findings G1–G8; handover | This report |

**Open items for the team:**
- **Jobs site:** F1 (81 dead course links), F2 (closed postings), F4 (public access, which my PM is following up), F5, F6.
- **Agents page:** F3 (the Musinique link).
- **Rest of the site:** G1–G8 above.
- **PR #16** stays paused. The branch and the staging guide (`sql/staging/README.md` at commit `4fa5909`) are there if the timesheet work is ever restarted.

**For whoever continues the testing:**
- `tests/crawl.py` works on any site: edit `SEEDS`, `SCOPES` and `MAX_PAGES` at the top.
- Running it weekly, for example in GitHub Actions, would catch broken links early.

## What didn't work

- **The crawl didn't cover everything.** The 200-page limit stopped it before every video and blog page was reached. I chose depth on the main pages over completeness in my last two days, and said so above.
- **Some links can't be checked automatically.** Sites with bot protection return 401/403 to the crawler. I kept those separate from broken links, as in last week's report.
- **The hypothetical.ai link couldn't be opened in my test browser either,** so G4 rests on the automated check and the certificate error.

## Blockers

None for this report. This is my last working day, so the findings are handed to my PM and the team.

## How this was done

I chose what to test and reviewed every finding. The crawler and the browser checks were run with Claude Code
under my direction, and every finding above was checked against the saved results or a browser test on
15 Dec 2026.

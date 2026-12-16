# FRICTIONAL: Final week, site review and handover

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned. Entries are added as the work goes and never rewritten.
What an entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-14: Picking up from my PM's reply

**Expected.** A call to agree my next assignment.

**What happened.** My PM reviewed the 6–12 Dec report, said they would follow up on the Jobs site's public
access with the team, and asked me to keep documenting issues and to use my judgment on recommendations.
15 Dec is my last working day, so there was no time for a new project.

**What I did next.** I chose the work that fit two days and my PM's instruction: run the same tests on the
rest of the site, then hand everything over.

## 2026-12-15: Testing the rest of the site

**Tried.** Pointed the same crawler at the main site and Madison (200 pages, 2,080 links), then checked six key
pages in a real browser for console errors and phone layout.

**Where it resisted.**

- **The crawl hit its 200-page limit.** Over half the pages it reached were video pages. I kept the limit, so the run finished in my last day, and wrote the gap down in the report instead of claiming full coverage.
- **"Images without alt text" was misleading at first.** The first count flagged 2,102 images. Rechecking the HTML showed every image *has* an alt attribute, but an empty one. Empty alt text is correct for decorative images, so I downgraded this to a low-priority accessibility note (G7).
- **The hypothetical.ai link** failed with a certificate error, and my test browser couldn't open it either. I reported only what the evidence supports: the bare domain fails, and www resolves.

**What Claude contributed: accepted, changed, rejected.**

- Claude Code adapted and ran the crawler and the browser checks under my direction. I accepted the grouping into broken, blocked and redirected links. I rejected the first alt-text count after the recheck above.
- Claude built this week's video and slides from the report with the brutalist.art toolkit, and drafted the handover email from my report folders.

**Understand now.** A handover is part of the work. The findings are only useful if the next person can find
them, trust them and re-run the checks, so the script and raw results are in the folder.

**Still don't know.** Whether the dead GitHub links in G3 point to private repositories or deleted ones. Only
the repo owners can say.

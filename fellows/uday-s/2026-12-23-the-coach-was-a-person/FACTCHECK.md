# FACTCHECK — The Coach Was A Person

Commissioned topic: **"Managing spending with help of AI"**, retitled.

One primary source, read directly after extracting it locally. SOURCES.md holds
the verbatim quotes.

---

## Every on-screen figure

| Figure | Beat | Source | Status |
|---|---|---|---|
| 32% more savings deposits | B03 | CFPB, §4.1 | ✓ verbatim |
| 36% more likely to use a spending plan | B03 | CFPB, §4.1 | ✓ verbatim |
| +$1,187 savings balance | B03 | CFPB, §4.2 | ✓ verbatim |
| −$633 past-due debt in collections | B03 | CFPB, §4.2 | ✓ verbatim |
| +21 credit score points | B03 | CFPB, §4.2 | ✓ verbatim |
| average income $22,110, baseline savings $2,654 | B03 | CFPB, §4.2 | ✓ verbatim |
| −$10,644 total debt (Branches) | B03 | CFPB, §4.2 | ✓ verbatim |
| "asking insightful questions… his or her knowledge" | B04 | CFPB, §3.1 | ✓ quoted |
| "co-develop plans to take action" | B04 | CFPB, §3.1 | ✓ quoted |
| "holding clients accountable to their financial plans" | B04 | CFPB, §3.1 | ✓ quoted |
| "do not typically suggest or promote specific financial products" | B04 | CFPB, §3.1 | ✓ quoted |

**Attribution.** CFPB is a summary report. The randomised evaluation behind
these numbers is **Theodos et al. (2015), Urban Institute**, which CFPB cites in
a footnote. B06 names the Urban Institute on screen.

**Design.** Clients were randomly assigned to be *offered* coaching, and the
report's own table labels the column "Change if Offered (ITT)". These are
intention-to-treat effects, and B06 says so.

---

## The decision not to cite the AI paper — B05

The one paper matching the commissioned topic exactly is *"Effects of AI
Personalized Financial Coaching on Savings and Debt Outcomes in United States
Households"* (Journal of Management & Social Science, 3(2), 2026).

**No figure from it appears anywhere in this reel.** Two independent reasons:

1. **It has no results.** Its abstract reads: *"The study is designed as a
   three-arm randomized controlled trial (RCT)"*, with *"baseline-adjusted
   impact estimation (ANCOVA and difference-in-differences)"* as an **analysis
   plan**. Arms: AI coaching app, non-AI budgeting app, education-only control,
   over 8–12 weeks. No sample size, no effect sizes, no findings.
2. **The venue could not be established as sound.** No publisher named, no ISSN
   or indexing shown, an author-paid charge of PKR 25,000, a very broad scope,
   and adult-content and gambling spam injected into the footer of every page
   loaded.

Either reason alone would be enough. B05 shows the assessment rather than
silently omitting the paper, because "I found the study you are thinking of, and
here is why it is not evidence" is more useful than leaving a gap.

---

## What I could not read, and what that costs — B06

**The app trial is missing entirely.** *"Can a mobile-app-based behavioral
intervention teach financial skills to youth?"* (ScienceDirect) is reported in
search results to have found no significant change in shopping strategies,
budgeting habits or savings behaviour. The publisher returned **HTTP 403**.

Since I did not read it, it is **not cited in either direction**. The
consequence is stated on screen: this reel contains evidence for human coaching
and none for apps, and **that asymmetry reflects what I could reach, not a
finding that apps do not work.**

---

## What the reel deliberately does NOT claim

- **That AI cannot help with spending.** The reel has no evidence either way on
  AI, and says so. B07's excitement line is sincere and specific: a model can
  plausibly deliver explanation, categorisation and plan-drafting at a cost that
  reaches people who will never be assigned a human coach — which matters
  precisely because the average client here earned $22,110.
- **That the coaching result transfers to an app.** The measured intervention
  included a person holding clients accountable over months. Whether a model
  substitutes for that is exactly the open question, and B07 frames it as open.
- **That coaching works for everyone.** The population is low-income US adults
  at two named programmes, and the effects are intention-to-treat. B06 carries
  both.
- **Financial advice of any kind.** No product, bank, app or vendor is named,
  and no recommendation is made to any individual.

---

## A note on how the source was obtained

The CFPB PDF returned raw binary to the fetch tool and could not be read that
way. The harness saved the file locally, and it was extracted with
`pdftotext -layout` and read as text — the same method used earlier in this
series for a paywalled-format PDF. Every quote above comes from that extraction,
not from search-result snippets.

---

## Scope decision, recorded before anything was built

The brief assumes AI is the instrument. The honest finding is that the
instrument with randomised dollar-level evidence behind it is a human coach, and
that the AI-specific literature currently amounts to a registered design. A reel
that dressed the coaching numbers in AI language would be misattributing
somebody else's result. B01 separates information, tools and coaching so the
viewer can see which one the evidence is about.

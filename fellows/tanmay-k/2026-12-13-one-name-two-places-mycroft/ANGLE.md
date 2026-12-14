# Week 35 work video: what we did, and the angle (proposal, 2026-12-13)

**Status: APPROVED by Tanmay, 2026-12-13: angle A, "One Name, Two Places".** Scripts for both formats to be drafted. Standing instructions carried forward: show nothing negatively (say what the work gives before what is left); say nothing about other fellows' work; humble, first-person learning register; every company and number is invented sample data, not investment advice.

## 1. The work, as it happened

**Recipe:** `portfolio-dashboard` (the second half of the Portfolio Price Fetcher; its step 1 and two stubs came in Week 26).
**Merged:** [nikbearbrown/mycroft#110](https://github.com/nikbearbrown/mycroft/pull/110) as `b3464eb`, 2026-12-14 00:13 UTC (one commit `52ba14c`, 151 files, all added, 0 modified, 0 removed, 0 renamed; recipe unedited, so it is still DRAFT with 5 open TODOs; no gate cleared; no live call).

**Where the recipe stood:** four nodes: a webhook, a call to the price fetcher, one code node ("Generate HTML Dashboard", 177 lines of JavaScript) that writes the page and a pie chart, and the reply. Only provenance existed.

**What #110 adds (new files only):**
- Twelve frozen sample inputs with SHA-256 in a manifest: 5 derived from the fetcher's own verified records (the `clean` one is byte-identical to the fetcher's committed summary), 7 invented odd hands, each the clean set changed in one way.
- Steps 2 (ingest), 3 (validate), 4 (quality check), 5 (run the approved tools) and 6 (human report, 15 sections, 16 log fields, refuses on disagreement).
- A **Python port** of the one JavaScript node, checked against the workflow's own code run in Node: 11 of 12 pages identical character for character, both throw on the twelfth, 0 differences on 400 generated summaries (the first fuzz run found a real bug in the port, fixed and covered).
- A **render check**: every page read with an HTML parser, and the chart's script run in Node with a stub for the chart library, each set compared with a control (the same document with plain-letter tickers).
- A **run audit**: 256 comparisons across 12 sets, 163 agree, 0 differ, 93 not available (the page was never made).
- Three self-tests (33, 34, 23 checks; 63 deliberate breaks), a README and a run-log entry.

**What the measuring found (all committed in `data/verified/portfolio-dashboard/render-check.md`):**
1. Every figure on every page agrees with the fetcher's. The page is built wrongly only around the data.
2. The ticker is written into the page in **two places**: a table cell (`<td><strong>…`) and a quoted string inside the chart's script. The same text then does different things in each:
   - an apostrophe is plain text in the table and ends the string in the script (the script fails to parse);
   - a closing script tag is dropped from the table cell (it reads `NVDA`) and cuts the chart script to 145 of 1,270 characters;
   - a tag such as `<b>` becomes a real bold element in the table, while the chart's own label list keeps it as literal text.
3. Text where a price belongs prints `NaN` in three cells and one chart value, while the summary cards still show the fetcher's totals.
4. A missing summary makes the node throw: no page at all. A summary total that is not the sum is displayed as given (70,000.00 beside holdings that sum to 65,098.125).
5. The page prints "Real-time tracking" and "Data from Yahoo Finance" on every page, over sample data dated 64 days before the run. Percentages print as JavaScript numbers (`-15.00` shows as `-15%`).

## 2. The five axes, against the earlier work videos (Weeks 18 to 34)

Corpus: every work-video read-aloud, Short line and script for Weeks 18 to 34 (about 704 KB of text, topic films excluded), searched for the ideas and words below, hits read in context. Earlier claims (from the Week 31 to 33 audits plus Week 34): 18 an outcome figure is not a method; 19 define what the record leaves out; 20 two ideas became one; 21 tests that assert which stages must not run; 22 confirm, construct or refuse where the record is silent; 23 score four systems on two axes; 24 audit a purchase from the output back; 25 check a port against the original (the rounding tie); 26 what a dashboard takes on trust at four hand-offs; 27 what an AI is handed (weighted voices); 28 a number is a sum, take it apart; 29 one set of facts written for a program and for a person; 30 presence of a secret, never its value; 31 a status is a claim; 32 a stand-in is a loan; 33 write which rows should notice before you break one; 34 a rule's declared weight is not how often an input moves the answer.

**Vocabulary search, zero hits in any earlier work video:** `apostrophe`, `inject`/`injection`, `escape`/`escaping`, `chart`, `browser`, `pasted`, `special character`, `Real-time`, `Yahoo`, `stale`/`old data`, `markup` (none in a narration). Words used elsewhere, handled with care: `page` (W29 and W30, meaning a report's page), `NaN` (one W27 evidence panel, a test row), `control` (W17's topic film and a W28 beat, a different sense), `lands` (incidental uses). **Taken, so avoided:** `hand-off`, `trust`, `quietly`, `stand-in`, `ledger`, `fingerprint`, `ladder`, `rung`, `attestation`, `did not test`, `ripple`, `predict`, "one number, two answers", "it says draft, on purpose", "nothing deleted".

| Candidate | Claim and move | Nearest earlier film and why | Verdict |
|---|---|---|---|
| **A. One Name, Two Places** | A value written into an output is not one thing: each place it lands has its own rule for what ends it. Make a *landing map* (list every place a value is written into a page, name what ends each place, try one value per place). | **W26** also concerns the dashboard, but it is about what flows *in* (a zero price becomes yesterday's close, a link held by name only). A is about what the page does *with* the data on the way out. **W29** has one set of facts in two renderings (program, person); A has one value in two places on one page. New claim, move and shape. | **PASS, with watch items** |
| **B. Every Figure Agreed** | 163 agree, 0 differ, and the page still breaks, so agreement of numbers is not a working page. | **W26** ("the math is right, the reader just doesn't know"), **W33** (the numbers agreed, the differences were sentences), **W29**. | **FAIL** (claim). Keep as one beat inside A. |
| **C. The Part You Can't See** | Run the page's unseen part (the chart's script) with a stub, no browser. | **W25** runs the original beside the port; the move (run it and compare) is the same family. | **FAIL as a thesis**, good as a beat inside A. |
| **D. A Sentence Always Printed** | "Real-time" and "Yahoo Finance" are constants in the template, not computed from the data. | **W31** (a status is a claim), **W27/W28/W30** ("it says draft"). | **FAIL** (claim). |
| **E. A Test That Has Never Failed** | Removed `$` from the unsafe set to prove a self-test could fail. | **W28/W29** (twelve deliberate breaks), **W33** (23 deliberate attempts). | **FAIL** (claim, move). |
| **F. The Zeros That Vanished** | `-15.00` prints as `-15%`: formatting drops information. | **W25** (a rounding tie, number formatting). | **FAIL** (claim, vocabulary). |

## 3. Recommended angle: A, "One Name, Two Places"

**Working title:** "One Name, Two Places" (slug `one-name-two-places`). Alternatives: "Where the Ticker Goes"; "The Same Letters, Two Meanings".
**Claim:** when a program writes a value into a page, the value is not one thing. Every place it lands is its own small language, with its own idea of what ends it. The letters `AM'D` are harmless in a table cell and end a quoted string in the chart's script; a closing tag vanishes from the table and cuts the script to a tenth of its length; `<b>` is bold in the table and plain text in the chart's label. The figures never moved; the page is built wrongly only around them.
**Hook (an action, not a number with two answers):** "I gave one stock an apostrophe." Then the page's two places, then what each did.
**What the viewer can do afterwards that no earlier film gave them:** for any template, email, report or query they write, make a **landing map**: list every place a value is written, name what ends each place, put one odd value in each, and read the page the way a parser would. It needs no browser; the film shows the chart's script run on its own.
**Shape (derived from the subject):** the page template drawn once, with the ticker as a single token on screen from the first frame to the last; it is lifted out and set down in each place in turn, and the place lights with what it did.
**Beats (about 12):** B00 hook (an apostrophe in a stock's name); B01 where this sits (the dashboard calls the price fetcher; sample mode; invented data); B02 what the page is (one node, 177 lines, a table and a pie chart); B03 what we built around it (six steps, twelve inputs, a port checked against the original, one sentence); B04 the first read (163 agree, 0 differ: every figure is right); B05 where the ticker lands (two places); B06 place one, the table cell; B07 place two, the chart's script string (with the apostrophe and the closing tag); B08 the control (each odd set against the same document with plain letters, so the difference belongs to the ticker); B09 the landing map (the viewer's method, said once, plainly); B10 what else the map shows (text where a price goes; a total shown as given) in a clause; B11 what the build gives you (what to do and what is left for the next week: the recipe's TODOs, the guard, the page's fixed sentences); B12 sign-off.
**Short:** one scene, the page; hook, the ticker set down in two places, what each did, the viewer's map, the title.
**Tone:** first person, learning register: the page was built before the idea that a value has places; the measuring is what showed it; the film is about the page's design as a thing to learn from, with no verdict on its authors.

### Watch items
- **Channel safety.** This is the topic of unsafe pasted text, treated defensively and with benign values only: the odd tickers are plain strings, a closing tag carries no payload, nothing is crafted to run, the word "attack" and any named vulnerability class are not used on screen, and the film says the page was never opened in a browser. Whether to name the class at all is Tanmay's call; the film works without it.
- **W26 boundary.** B05 to B07 must not say "takes on trust" or "hand-off"; the dashboard is only the setting.
- **W25 boundary.** The port and its fuzz check get one sentence; no rounding, no parity as a beat.
- **Honesty.** The chart was never drawn; "the script does not parse" is what the parser said, not what a browser would show. Say so.
- **Positive framing.** Lead with what the work gives (a checked port, 256 comparisons all agreeing, a render check) before what the page does with odd data; the page's design is an example, not a defect list.
- **Recipe is unedited and still DRAFT.** Say it plainly once.

## 4. Fallback that was not chosen
**B.** "Every Figure Agreed" as a film is a repeat of W26, W29 and W33 on claim. If A is rejected, a fallback would be **C. The Part You Can't See** as a thesis (run an artifact's unseen part in isolation), but it fails on W25's move and is better as a beat.

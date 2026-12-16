# READ-ALOUD: Gate P sheet (work video, long film)
*One Name, Two Places* (working title) · structure: ONE PAGE TEMPLATE, one token set down in two places · voice `am_onyx`
**Draft 1.** Reply **"Gate P PASS"** or list the beats that tripped you. No audio is generated before that.

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Mycroft | MY-croft (respelled "My-croft" in the script; captions keep "Mycroft") | B01 |
| Tanmay Kulkarni | TAN-may Cool-car-knee | B01, B11 |
| the odd names | spelled out letter by letter: "A, M, apostrophe, D"; "N, V, closing script tag, D, A" | B00, B05, B06 |
| years and figures | every figure in words; no years appear | all |

## Where to listen hardest
- **B00**: the apostrophe is a small, plain action. Let "the figures were all right" land flat.
- **B05**: the two places named once, evenly. This is the idea of the film; do not hurry it.
- **B06 and B07**: each is one thing set down and what happened. No drama.
- **B09**: the landing map is said once, as the film's own wording.

## The script

### [0:00] B00 · COLD OPEN, an apostrophe
_Tone: curious, matter of fact_

I gave one stock an apostrophe. Just a made-up name for a made-up holding: the letters A and M, an apostrophe, and a D. Every figure on the page came out right. But the script that draws the chart could no longer be read. This is about how one name can mean two things inside a single page.

_On screen: a single token, `AM'D`, centred on a blank page outline; caption "Sample run · invented holding". The token stays on screen for the whole film._

> ☐ reads cleanly   ☐ note: ______________________

### [0:22] B01 · WHAT THIS IS
_Tone: friendly, plain; a contribution, not a boast_

Hi, this is Tanmay Kulkarni, in for Humanitarians AI. This week I added to My-croft, which pairs a book with a repository you can run, full of finance recipes. The recipe is the Portfolio Dashboard. It takes the stock summary from the Portfolio Price Fetcher recipe and builds a web page with a table and a pie chart. Every company and number you will see is made up, and nothing here is investment advice. My change is merged, number one hundred and ten, and it is only new files.

_On screen: the Mycroft README line quoted with its source; two boxes, "Portfolio Price Fetcher" → "Portfolio Dashboard"; "#110 · merged". Evidence panel: `recipes/portfolio-dashboard.md`. A line: "Every company and number in this video is invented. Not investment advice."_

> ☐ reads cleanly   ☐ note: ______________________

### [0:55] B02 · THE PAGE
_Tone: brisk, clear_

The page comes from one node in the workflow, a hundred and seventy-seven lines of JavaScript. It takes the list of holdings and writes a table, four cards of totals, and the script that draws the pie. I could not run the real workflow, so I ported that one node to Python and ran the workflow's own code in Node beside it. Eleven of the twelve pages matched, character for character. On the twelfth, both stopped, in the same way.

_On screen: the page outline fills in: table, four cards, a script block at the bottom. A parity strip: twelve cells, eleven green, one marked "both stop". Evidence panel: `data/verified/portfolio-dashboard/parity-check.json`._

> ☐ reads cleanly   ☐ note: ______________________

### [1:30] B03 · WHAT WE BUILT AROUND IT
_Tone: steady; one sentence per thing_

Around it I built the steps the recipe was missing: ingest, validate, check quality, run, and write the report. I made twelve sample inputs, five from the fetcher's own records and seven that I changed on purpose, one thing each. And I wrote a run audit that compares the page with the numbers the fetcher produced. My quality step stops names like these before any page is built, so for this film I ran the page step directly, on purpose, to see what it does.

_On screen: five step chips left to right; a row of twelve small cards, the last seven offset. Evidence panel: `data/raw/portfolio-dashboard/sample/manifest.json` and the step scripts' folder listing._

> ☐ reads cleanly   ☐ note: ______________________

### [1:55] B04 · THE FIRST READ
_Tone: pleased, plain; the numbers steady_

Two hundred and fifty-six comparisons. A hundred and sixty-three agree. None differ. Ninety-three could not be made, because on those sets one of my steps, or the node itself, stopped before a page was made. Every table cell, every card, every chart value matched the fetcher. So the figures were right. What I wanted to know was what the page does with the names around them.

_On screen: the audit summary table; 256, 163, 0, 93 highlighted. Evidence panel: `data/verified/portfolio-dashboard/run-audit-summary.md`._

> ☐ reads cleanly   ☐ note: ______________________

### [2:20] B05 · TWO PLACES
_Tone: even, unhurried; the idea of the film_

Here is what I had not seen. The page writes each name into two places. One is a cell in the table. The other is a quoted string inside the script that draws the chart. It is the same letters, but each place has its own idea of what ends it. In the table, an apostrophe is only a letter. In the script, an apostrophe is the end of the string.

_On screen: the token lifts from the page outline and its path splits: one arrow to a table cell, one to a script line with the name in single quotes. The slots are labelled "table cell" and "chart script". The empty two-column landing map ("place" and "what ends it") appears beside the page here, with these two rows named and the second column blank, and fills in as B06 and B07 are said._

> ☐ reads cleanly   ☐ note: ______________________

### [2:50] B06 · PLACE ONE, THE TABLE
_Tone: plain, a little curious_

Put the apostrophe in the table, and nothing happens. It reads A, M, apostrophe, D. Put a closing script tag in, N, V, then the tag, then D, A, and the table drops the tag. The cell reads N, V, D, A. Put a bold tag around a name, and the table keeps it as a real tag, one extra element that the clean page does not have.

_On screen: the table slot lit; three rows as the parser read them: "AM'D", "NVDA" (marked "tag dropped"), "MSFT" with a `<b>` element (marked "one extra element"). Evidence panel: `data/verified/portfolio-dashboard/render-check.md`._

> ☐ reads cleanly   ☐ note: ______________________

### [3:20] B07 · PLACE TWO, THE SCRIPT
_Tone: plain; measured numbers stated, not dramatised_

Now the same names in the chart's script. The apostrophe ends the string early, and the script stops parsing. The closing tag cuts the script to a hundred and forty-five characters out of twelve hundred and seventy. The bold tag is only text there, so it parses fine, and the chart would show the tag itself as a label. One name. Two places. Three different results.

_On screen: the script slot lit; the script drawn as a bar of 1,270 characters, cut at 145 for the tag case; three short outcome rows. Caption: "script run on its own with a dummy chart object; the page was not opened in a browser"._

> ☐ reads cleanly   ☐ note: ______________________

### [3:55] B08 · THE CONTROL
_Tone: brisk; method, not boast_

I did not just look at the odd pages. For each one I made a control, the same document with plain-letter names, and compared the two. So whatever differed belonged to the name and to nothing else.

_On screen: two pages side by side, the odd one and its control, the differences ringed. Evidence panel: `data/verified/portfolio-dashboard/render-check.md` (the control column)._

> ☐ reads cleanly   ☐ note: ______________________

### [4:15] B09 · THE LANDING MAP
_Tone: the film's own rule, said once, evenly_

What I would keep from it, for any page, email, report or query you write. Make a landing map. List every place a value is written. Name what ends each place. Put one odd value in each, and read the result the way a parser would. You do not need a browser for that.

_On screen: a blank two-column table on the page outline, "place" and "what ends it"; the two places from B05 fill in as examples._

> ☐ reads cleanly   ☐ note: ______________________

### [4:40] B10 · WHAT ELSE THE MAP SHOWED
_Tone: light; two clauses_

The same reading found two smaller things. When a price is text, three cells show not-a-number, while the cards still show the fetcher's totals. And when a summary total is not the sum, the page prints it as given.

_On screen: two small callouts on the page outline, one in the table, one in a card. Evidence panel: `data/verified/portfolio-dashboard/render-check.md` (rows odd-price-text and odd-total-mismatch)._

> ☐ reads cleanly   ☐ note: ______________________

### [4:55] B11 · WHAT THE BUILD GIVES YOU, AND WHAT IS LEFT
_Tone: warm, plain; the draft status said once_

What this gives you is a dashboard recipe you can run end to end in sample mode, a port checked against the original, and a render check that tells you what a page contains. The recipe itself is untouched and still marked draft; closing its to-do list is for a maintainer, and nothing has been called live. I'm Tanmay Kulkarni, for Humanitarians AI. Thank you for watching.

_On screen: the page outline complete, the token `AM'D` beside it; "#110 · merged · new files only · sample mode"; the title card._

> ☐ reads cleanly   ☐ note: ______________________

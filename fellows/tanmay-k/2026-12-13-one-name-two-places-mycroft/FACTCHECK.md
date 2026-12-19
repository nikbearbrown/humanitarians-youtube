# FACTCHECK: Week 35 work video, "One Name, Two Places" (signed draft, 2026-12-13)

Every claim in the narration, with its source. **Sources, all committed in nikbearbrown/mycroft on `main` (change #110, merge `b3464eb`):** the render check (`data/verified/portfolio-dashboard/render-check.md` and `.json`), the run audit summary (`data/verified/portfolio-dashboard/run-audit-summary.md`), the parity check (`data/verified/portfolio-dashboard/parity-check.json`), the step 5 port (`scripts/tools/portfolio-dashboard-run-approved-tools.py`), the sample manifest (`data/raw/portfolio-dashboard/sample/manifest.json`), and the workflow's own node (`data/mycroft-main/n8n-workflows/originals/n8n_Workflows/Portfolio_Visualization_Agent/Portfolio_Dashboard_code.json`, read for this check, not cited on screen). Every company and number is invented; nothing is investment advice. Verdicts: OK, OK-scope (true under a stated condition), INFERENCE (reasoned, not measured), OPEN.

| Beat | Claim | Source | Verdict |
|---|---|---|---|
| B00, S01 | one holding given a name with an apostrophe; every figure on the page came out right | `render-check.md`: odd-ticker-quote, table rows equal, card value same as holdings | OK-scope (the audit marks this page "not available" because step 4 stops it; the figures were read from the page the port made when run directly) |
| B00, S01 | the script that draws the chart could no longer be read | `render-check.md`: odd-ticker-quote, chart script SyntaxError: Unexpected identifier | OK (parsed in Node with a dummy chart object, not in a browser) |
| B01, S02 | Mycroft pairs a book with a repository you can run, full of finance recipes | `README.md`: "both a book and a working agentic repository"; "verified-finance recipes" | OK |
| B01, S02 | the Portfolio Dashboard takes the Portfolio Price Fetcher's stock summary and builds a page with a table and a pie chart | `recipes/portfolio-dashboard.md`; the node writes a table, cards and a Chart.js pie | OK |
| B01 | #110 merged, only new files | merge `b3464eb`; GitHub compare: 151 files, 0 modified, 0 removed, 0 renamed | OK |
| B02 | the page comes from one node of 177 lines of JavaScript | workflow JSON "Generate HTML Dashboard" `jsCode`: 177 lines | OK |
| B02, S04 | the page has a table, four cards of totals and the chart script | the port's template: four `card` blocks (Portfolio Value, Total Cost, Total Gain/Loss, Holdings), a table, a script block | OK |
| B02, S03 | the node was ported to Python and checked against the workflow's own code run in Node; 11 of 12 pages identical, on the twelfth both stop | `parity-check.json`: 11 identical, 1 both throw, 0 different | OK |
| B03 | five steps built: ingest, validate, check quality, run, write the report | steps 2 to 6 of the recipe; scripts under `scripts/` | OK |
| B03 | twelve sample inputs: five from the fetcher's own records, seven changed on purpose, one thing each | `make-sample-inputs.py`; `manifest.json` (12 sets) | OK |
| B03, S03 | my quality step stops names like these before a page is built | step 4 rejects tickers containing `< > & " ' \` \ $` or control characters; `quality-audit.md` for odd-ticker-quote, -script-close, -tag shows 1 reject each | OK |
| B04, S03 | 256 comparisons, 163 agree, none differ, 93 could not be made | `run-audit-summary.md`: sum of twelve rows 256 / 163 / 0 / 93 | OK |
| B04 | the 93 could not be made because a step or the node stopped before a page was made | audit "not available" rows: odd-ticker sets (step 4 reject), odd-no-summary and odd-price-text (step 3 reject), odd-empty (no-data page) | OK |
| B05, S04 | the page writes each name into two places: a table cell and a quoted string in the chart's script | port template: `<td><strong>` + ticker and `'` + ticker + `'` in the labels list | OK |
| B05, S04 | an apostrophe is only a letter in the table, and ends the string in the script | `render-check.md`: odd-ticker-quote table cell unchanged; script SyntaxError | OK |
| B06 | the cell for the apostrophe name reads as typed | `render-check.md`: "ticker cells that differ from the input: []" | OK |
| B06, S05 | a closing script tag in a name is dropped from the table; the cell reads NVDA | `render-check.md`: odd-ticker-script-close, cell reads NVDA | OK |
| B06, S05 | a bold tag around a name leaves one extra element in the table | `render-check.md`: odd-ticker-tag, elements the ticker added `{"b": 1}` | OK (the cell sits inside a `<strong>`, so the film says "real tag", not "bold") |
| B07, S05 | the closing tag cuts the script to 145 characters of 1,270 | `render-check.md`: 145 vs control 1,270 | OK |
| B07, S05 | the bold tag is plain text in the script and the chart would show it as a label | `render-check.md`: chart labels contain `<b>MSFT</b>`; the script parses | OK for the label list; **INFERENCE** that the chart draws it as text (the chart library was never loaded; said "would") |
| B08 | each odd page compared with a control, the same document with plain-letter names | `render-check.md` header; `render-check.py` | OK |
| B10 | text where a price belongs prints not-a-number in three cells; the cards still show the fetcher's totals | `render-check.md`: odd-price-text, NaN cells 3, chart values 1; card shows 65,098.13 | OK |
| B10 | a summary total that is not the sum is printed as given | `render-check.md`: odd-total-mismatch shows 70,000.00; holdings sum 65,098.125 | OK |
| B11 | a recipe you can run end to end in sample mode; the recipe is untouched, still marked draft; nothing called live | the recipe frontmatter DRAFT, `todos_open: 5`; run logs list live handoffs "not approved" | OK |
| B01, S02 | change number one hundred and ten | PR nikbearbrown/mycroft#110 | OK |

## Not claimed, on purpose
- No claim that a browser draws the page or the chart. The film says the script was run on its own.
- No claim about who wrote the node, and no verdict on it; the film describes what was measured.
- No payload, no instructions to make a page do anything; the odd names are plain text.
- The vulnerability class is not named.

## Open
- The video's mention of "a parser" in B09 is a plain-language stand-in for the HTML and script readers used in the render check; no source needed.
- YouTube link placeholders for the description are not filled.

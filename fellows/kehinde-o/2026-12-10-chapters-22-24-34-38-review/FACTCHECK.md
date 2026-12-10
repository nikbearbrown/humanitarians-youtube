# FACTCHECK — Fact-Checking Chapters 22, 24 and 34 to 38

Source of record: the Chapter 22, 24, 34, 35, 36, 37 and 38 Evidence Documents, REVIEWED
workbooks and MDX TextEdit guides, and open textbook PR #58 on `Medhavy/medhavi-cancer`
(`text-edits` into `development`).

| # | Claim | Beat | Verdict | Source |
|---|---|---|---|---|
| 1 | Seven chapters: 22, 24, 34, 35, 36, 37, 38 | B00 | TRUE | Master workbook order |
| 2 | Corrections: Ch22 30, Ch24 23, Ch34 29, Ch35 28, Ch36 13, Ch37 19, Ch38 46 | B02 | TRUE | Rows decided Needs Revision in each REVIEWED workbook |
| 3 | 188 corrections in total | B02 | TRUE | 30+23+29+28+13+19+46 = 188 |
| 4 | 160 text edits, 40 commits, 41 content files | B02 | TRUE | PR #58 commit list and file list for these seven chapters |
| 5 | The pull request is still waiting on review | B02, B10 | TRUE | PR #58 open, not merged |
| 6 | 1,594 workbook rows read across 21 review tabs | REPORT | TRUE | Populated rows per tab: main 623, AI-Only 920, editorial 51 |
| 7 | 524 distinct main-tab sentences, 123 needing a change | B02 | TRUE | Distinct main-tab IDs; 123 carry a Needs Revision decision |
| 8 | 65 corrected rows trace to a source the book does not name | B01, B08 | TRUE | Reviewer comments identifying verbatim or near-verbatim text |
| 9 | 46 of the 65 are in Chapters 37 and 38 | B01, B08 | TRUE | Ch38 30, Ch37 16 |
| 10 | Per chapter: Ch38 30, Ch37 16, Ch35 11, Ch24 3, Ch36 3, Ch22 1, Ch34 1 | B08 | TRUE | Same count, by chapter |
| 11 | The bare word "RECOMMENDATION." sits mid-paragraph in Chapter 38 | B03 | TRUE | Ch38 editorial finding 14; the string is in the .mdx before PR #58 |
| 12 | It is a heading fragment from an IOM workshop summary | B03 | TRUE | *Delivering Affordable Cancer Care in the 21st Century: Workshop Summary* (2013) |
| 13 | Ch38 says Part D enrollees pay 5% coinsurance in the catastrophic phase | B04 | TRUE | Ch38 main ID 15 |
| 14 | The Inflation Reduction Act removed that coinsurance in 2024 | B04 | TRUE | Inflation Reduction Act of 2022, Part D redesign effective 2024 |
| 15 | Ch34 prints the residual disease threshold as <1.5 cm | B05 | TRUE | Ch34 main ID 154, editorial finding 4 |
| 16 | The threshold is an area, 1.5 cm squared | B05 | TRUE | NCI PDQ childhood medulloblastoma, which states it as an area four times |
| 17 | Ch34 gives age bands of 44%, 23% and 12% | B06 | TRUE | Ch34 main ID 119 |
| 18 | Those sum to 79%, and none of the three has a source | B06 | TRUE | 44+23+12 = 79; no source found for any band |
| 19 | Ch22 prints the Johns quotation ending "if you can't cure it, you can't cure it" | B07 | TRUE | Ch22 AI-Only ID 235 and editorial finding 6 |
| 20 | The line is a three-step chain with its middle step missing | B07 | TRUE | Correct form: "if you can't hit it, you can't cure it" |
| 21 | One Ch37 copied sentence inverts the study's finding | B08 | TRUE | Ch37 main ID 65; the joining clause differs from the source |
| 22 | One Ch38 sentence could not be sourced, and is recorded as such | B09 | TRUE | Ch38 main ID 170; reviewer comment states the searches run and the result |
| 23 | 36 of 38 chapters have been fact-checked | B10 | TRUE | All but 17 and 18, which were never issued as workbooks |
| 24 | Chapters 17 and 18 were never issued | B10 | TRUE | No workbook exists for either; their repo history holds no content correction |
| 25 | 58 broken characters repaired and a byte-order mark stripped from 19 files | REPORT | TRUE | Ch22 31 sequences and 7 files; Ch24 27 sequences and 12 files |

Claims not carried into the video because I could not measure them to my own standard: the
share of each chapter that is copied text. 65 is a count of corrected rows, not a word count,
and it is a floor rather than a total, because I only traced sources for rows I was already
correcting.

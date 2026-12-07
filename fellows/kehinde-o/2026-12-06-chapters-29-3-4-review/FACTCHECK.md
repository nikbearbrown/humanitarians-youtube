# FACTCHECK — Fact-Checking Chapters 29, 3 and 4

Source of record: the Chapter 29, 3 and 4 Evidence Documents, REVIEWED workbooks and MDX
TextEdit guides, and open textbook PR #58 on `Medhavy/medhavi-cancer` (`text-edits` into
`development`, 15 files, one commit per subsection).

| # | Claim | Beat | Verdict | Source |
|---|---|---|---|---|
| 1 | Ch29 21, Ch3 36, Ch4 20 corrections | B00, B02 | TRUE | Text changes applied in PR #58 |
| 2 | 77 text changes across 15 files, five per chapter | B02 | TRUE | PR #58 file list; 21 + 36 + 20 = 77 |
| 3 | The pull request is still waiting on review | B02 | TRUE | PR #58 open |
| 4 | Copied words: Ch29 218, Ch3 655, Ch4 502 | B02 | TRUE | 10-word shingle sweep against each source |
| 5 | Uncited sources: Ch29 2, Ch3 6, Ch4 4 | B02 | TRUE | Same sweep |
| 6 | At least 1,375 words from twelve uncited sources | B03 | TRUE | 218 + 655 + 502; a floor, five more sources found but not measured |
| 7 | Ch3 says "Since our 2005 review ... based on our MEDLINE search" | B03 | TRUE | Ch3 file 5 before PR #58 (base `2902877`), line 35 |
| 8 | The sentence is from Clapp, Jacobs and Loechler (2008) | B03 | TRUE | PMC2791455, read word for word |
| 9 | "We argue for a new cancer prevention paradigm" is in the same file | B03 | TRUE | Ch3 file 5, line 37 |
| 10 | Ch29 copies 175 words from the IOM's 2011 National Cancer Policy Summit, without the speakers | B04 | TRUE | Ch29 ED10; NAP 13101 chapter 2 |
| 11 | The FDA's two oncology divisions became three in 2019 | B04 | TRUE | FDA Office of Oncologic Diseases (ID 91) |
| 12 | The correction attributes and dates the copied material | B04 | TRUE | PR #58 commit "attribute the IOM summit material" |
| 13 | Ch3 opens with "the latest GLOBOCAN 2022 estimates" | B05 | TRUE | Ch3 ID 101 |
| 14 | The section uses the 2018, 2020 and 2022 editions and a 2007 report on 2002 data | B05 | TRUE | Ch3 IDs 104, 107, 112; ED1 |
| 15 | Ages in 2026: 4, 6, 8 and 24 years | B05 | TRUE | 2026 minus 2022, 2020, 2018, 2002 |
| 16 | 64 words from the 2020 abstract; 36 from the 2018 abstract | B05 | TRUE | Ch3 IDs 107 and 104 |
| 17 | The 25-fold colorectal figure is from the 2007 report | B05 | TRUE | Ch3 ID 112 |
| 18 | GLOBOCAN 2024 is current: 20.6 million new cases in 2024 | B05 | TRUE | Sung et al., CA Cancer J Clin 2026;76(4):e70090 |
| 19 | I moved the section onto GLOBOCAN 2024 | B05 | TRUE | PR #58 commit "bring 3.2 onto GLOBOCAN 2024" |
| 20 | The 2015 Nobel in Chemistry was shared by Lindahl, Modrich and Sancar; the chapter names two | B06 | TRUE | nobelprize.org press release; Ch4 ID 218 |
| 21 | Lindahl base excision, Modrich mismatch, Sancar nucleotide excision repair | B06 | TRUE | nobelprize.org |
| 22 | Ch4 states about one error in a billion, credits proofreading with it, then adds more repair | B07 | TRUE | Ch4 ID 41, ED8 |
| 23 | Proofreading reaches about 1 in 10^7; mismatch repair adds about 10^3 | B07 | TRUE | PMC4465240; Nobel committee summary |
| 24 | Eleven corrections were right but could not be applied as written | B08 | TRUE | Brief, "the honest moment" |
| 25 | Two carried a doubled bullet marker; two ended with a note to the editor | B08 | TRUE | Same |
| 26 | A fourth pass checks my own corrections | B08 | TRUE | Workflow: four verification passes per chapter |
| 27 | Seven flagged Ch4 sentences were correct and left unchanged | B09 | TRUE | Ch4 IDs 14, 17, 25, 36, 142, 164, 214 |
| 28 | 22 of the book's 38 chapters reviewed | B09 | TRUE | Running total |

## Counts rechecked against the record
- The three TextEdit guides number 21, 39 and 23 edits. The applied count is 21, 36 and
  20: some guide entries were folded into others when applied (ID 122 into ID 121), so
  the video uses the applied count.
- The brief gives six first-person constructions in Ch3 file 5 in one place and seven in
  another; the file before PR #58 has eight first-person hits. The video quotes the lines
  and gives no count.

## Deliberately not claimed
- Not "77 sentences were wrong"; 77 counts text changes.
- No percentage of a chapter. No use of the word plagiarism. No person named.
- Not that the corrections are live; PR #58 is open.
- Not the "tumour" spelling as fixed, nor the Pivotal Trials heading; both are on hold.

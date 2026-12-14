# FACTCHECK — The Rule That Dropped 84% of Real Sites (Donor-Assistant Ep. 2)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Naive URL-validity rule dropped 84% of real websites | PANEL_NOTES.md (Cleaning row) | "a naive URL rule dropped 84% of real websites; the fixed one keeps 98%" |
| Fixed URL rule keeps 98% | PANEL_NOTES.md (Cleaning row) | "the fixed one keeps 98%" |
| Contract validates/types every row; bad rows quarantined with a reason | DECISIONS.md D7, D8 | contract + quarantine; "0 quarantined" |
| 0 rows quarantined | DECISIONS.md D7 | "search index = 19,466 orgs ... of 20,253; 0 quarantined" |
| Facts table keeps all 20,253 orgs | DECISIONS.md D8; step0_profile.md:30 | "facts table 20,253 orgs"; "Rows: 20,253" |
| Search index = 19,466 orgs (of 20,253) | DECISIONS.md D7/D8 | "search index 19,466"; "19,466 orgs ... of 20,253" |
| Mission present 97.5% | reports/step0_profile.md:34; D4 | "With a mission: 97.5% (19,746)" |
| Mission usable 93.4% | reports/step0_profile.md:34; D1 | "Usable (not boilerplate, 5+ words): 93.4% (18,923)" |
| Usable-mission rule: exclude empty / no-content / under 3 words | DECISIONS.md D9 | "exclude empty missions and no-content ones ... require at least 3 words after cleaning" |
| Excluded 787 total = 508 empty + 148 no-content + 131 under 3 words | DECISIONS.md D9 | "excluded 508 empty, 148 no content, 131 under 3 words (787 total)" |
| 68.5% of missions are ALL CAPS, kept as-is | DECISIONS.md D9 | "68.5% of missions are ALL CAPS, kept as is" |
| Boilerplate dropped: "SEE SCHEDULE O", "LOW INCOME HOUSING" | reports/step0_profile.md:42 | "Most common boilerplate values: SEE SCHEDULE O (78); LOW INCOME HOUSING (57); ..." |
| Near-duplicate missions: 19.3% neighbor >= 0.8 cosine | reports/step0_profile.md:125 | "closest neighbor has TF-IDF cosine >= 0.8: 19.3%" |
| Near copies: 13.1% >= 0.95 | reports/step0_profile.md:125 | ">= 0.95 (near copies): 13.1%" |
| Raw layer never edited; cleaning built downstream | DECISIONS.md D3 | "exactly as the API returned it ... Never edited." |
| Next episode teaser: embedding (512 vs 1024) | DECISIONS.md D30 | served embedder choice (Ep. 3 topic) |

## Honesty guards applied
- No "trained model" claim (shipped path has none).
- 84% / 98% URL-rule figures taken from PANEL_NOTES.md, the only repo file that states them.
- "LOW INCOME HOUSING" is listed as boilerplate in step0_profile.md:42 (used per the file). Note: D9 cites it as an example of a short real mission the under-5-word rule would lose; the on-screen claim follows the profile file's boilerplate list, which is the cited source.
- 787 is the D9 index-exclusion count (empty + no-content + under-3-words); step0_profile.md:42 separately reports 823 "boilerplate or under 5 words" from its quality scan. These are different metrics; narration uses the D9 rule and count.

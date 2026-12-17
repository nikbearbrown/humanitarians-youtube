# FACTCHECK — A Blank Page and 49 AI Figures

Every claim spoken on camera, checked against its source.

**Checked against:** local clone of `Medhavy/bio-art` (`main`), with the viewer fix applied.
**Checked on:** 2026-11-02.

| # | Beat | Claim on camera | Source | Verdict |
|---|---|---|---|---|
| 1 | B03 | 234 of the 245 catalog entries have no `file` field | `index.json`: 245 entries, 234 without `file` | **PASS** |
| 2 | B03 | The crash was a TypeError at module load, from `chapterFromFile(entry.file)` | `viewer-fix.diff` — the old `loadFigures` mapped every entry through it | **PASS** |
| 3 | B05 | Vite was only serving `images/`, so `figures/` would 404 | `viewer-fix.diff`, `vite.config.js` | **PASS** |
| 4 | B06 | 49 molecule and drug figures | `index.json`: 49 entries with category `molecule` | **PASS** |
| 5 | B06 | 16 are "pixel-identical"; 15 more share a second template; 31 of 49 (63%) are one of five | audit table; PNGs re-checked | **PARTIAL** — no two PNGs are byte-identical (49 distinct MD5s). Many are visually near-identical: the closest pairs differ by < 1/255 mean grey at 64 px. Clustering at a threshold of 3/255 gives groups of 12, 8, 7, 6, 3, 2, 2 — not 16 and 15. 63% stands as the audit's visual judgment. |
| 6 | B07 | Zero of the figures attempt a chemical structure — grep for skeletal formula, bond angle, chemical structure | `grep -rliE` over `annotations/` (234 files): 0 matches | **PASS** |
| 7 | B01 | "Four separate bugs were stacked" | B01 names the auth prompt plus three: npm cache, dev server folder, loader | **PARTIAL** — four only if the clone's auth failure counts; the sentence lists three after "four" |

Five pass, two partial. Neither partial changes the reel's argument; both change a sentence.

## Re-cut claims — 2026-12-04 (drafted by Claude, awaiting review)

The 2026-12-04 re-cut rewrote B00, B01, B06, B07 and B09, and re-voiced every beat in
`af_bella`. These rows replace rows 5 and 7 for the re-cut. They are **not signed**.
A person must check each one before the re-cut is final.

| # | Beat | Claim on camera | Source | Verdict |
|---|---|---|---|---|
| 5a | B06 | The 49 molecule and drug figures hold 16 distinct drawings | `../2026-12-04-bio-art-duplicate-audit/out/clusters.csv`: the 49 hand-labelled keys fall in 16 clusters at 2/255 | TRUE (measured) |
| 5b | B06 | Base excision, nucleotide excision, mismatch and double-strand-break repair are one drawing | `clusters.csv` cluster 8 (6 members, all molecule); checked by eye | TRUE |
| 5c | B06 | Twelve more, mostly p53 pathway figures, share another | `clusters.csv` cluster 0: 12 molecule members, most of them p53, MDM2 or p21 | TRUE |
| 5d | B06 | 44 of the 49 repeat a drawing used elsewhere; not pixel-identical | `summary.json` `by_category.molecule` 44/49; 49 distinct MD5s | TRUE |
| 5e | B06 | Caption: 0 useful · 7 partial · 39 not useful · 3 incorrect | `audit-molecule-drug-figures.md` grade counts | TRUE |
| 7a | B01 | Four bugs: the dead password login, npm cache, dev server folder, loader | B01 now names all four | TRUE |
| 8 | B07 | "The same few drawings" (was "the same five templates") | `REPORT.md` — 16 drawings for 49 figures | TRUE (wording) |

Reviewed by: ________  Date: ________

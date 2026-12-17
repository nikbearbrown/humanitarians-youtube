# Chapter 21 Figures: Caption vs. Blind Description and Fact-Check Report

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| Figure 21.5.1 (`images/20-4-2.jpg`), "Breast Reconstruction Post-Mastectomy" | **Needs review** | Caption and description match (no conflict). However, 3 caption claims are **Not found** in allowed sources: the photographer/NCI credit (NCI Visuals Online could not be reached), the "cicatrix" synonym, and the image-specific scar path "from the nipple area to the underarm". The description also notes image-quality problems (soft/grainy, upper-right axilla too dark to read). The phrase "nipple area" is ambiguous because the reconstructed mound has no nipple. | NCI Dictionary /def/breast-reconstruction, /def/mastectomy, /def/total-mastectomy, /def/scar-tissue, /def/axilla, /def/nipple, /def/areola; NCI fact sheet "Breast Reconstruction After Mastectomy" (cancer.gov/types/breast/reconstruction-fact-sheet) |

Inputs (read only, not edited): `Chapter_21_figures_inventory.md`, `Chapter_21_figures_blind_descriptions.md`. Date of this report: 2026-12-17.

---

## Figure 21.5.1: Breast Reconstruction Post-Mastectomy

- **Inventory path:** `/images/20-4-2.jpg` (`Chapter21/5_Reconstructive_Surgery.mdx`, lines 21–24, §21.5.2)
- **Caption (verbatim from inventory):** "Breast Reconstruction Post-Mastectomy: Side view showing breast reconstruction following mastectomy. The surgical scar (cicatrix) extends from the nipple area to the underarm, demonstrating the healing process and outcomes of reconstructive surgery. Source: Linda Bartlett (Photographer) / NIH National Cancer Institute"

### 1. Image file check

| Check | Result |
|---|---|
| Inventory path | `/images/20-4-2.jpg` |
| File in `images/` | `images/20-4-2.jpg`: **present** |
| Name and extension match | **Yes.** Same base name and the same `.jpg` extension, and the content is really JPEG (`file`: "JPEG image data, JFIF standard 1.02"). |
| Size / dimensions vs. inventory | 691,044 bytes, 1350×900. **Matches the inventory exactly.** |
| Minor note | `file` reads JFIF density 150×150, as the inventory says. macOS `sips` reports dpiWidth 320, probably taken from the EXIF block. This doesn't affect the figure. |
| Naming | The name `20-4-2` follows the old Chapter 20 numbering. The inventory and the blind description both flag this. It is not an error, but it doesn't match "21.5.1". |

### 2. Caption vs. description: claim by claim

| # | Caption claim | Status vs. description | Notes |
|---|---|---|---|
| C1 | The figure shows breast reconstruction following mastectomy | **Shown (indirectly)** | The description shows a "large rounded breast mound" with no nipple or areola, a curved surgical-looking scar, and a mound that is "much larger than the partially visible breast at the left and … shaped differently". All of this fits a reconstruction. The describer deliberately did not infer a cause. |
| C2 | Side view | **Shown** | "photographed from the side". |
| C3 | There is a surgical scar | **Shown** | "A thin, pinkish-red curved linear scar runs across the central breast mound". |
| C4 | The scar extends from the nipple area to the underarm | **Partly shown** | The underarm end matches: the scar runs "right toward the axilla" and ends in a "darker, slightly puckered/indented scar area near the axilla". The "nipple area" end can't be confirmed because "Neither breast shows a nipple or areola". The scar "starts near the upper middle of the mound". The description also says the scar "curves down across the lower-left part of the mound (roughly an inverted-'S' or arc shape)", which the caption leaves out. This is not a direct conflict. |
| C5 | "cicatrix" is another word for scar | **Not visual** | This is a terminology claim. |
| C6 | The figure demonstrates "the healing process and outcomes" of reconstructive surgery | **Partly shown** | A single photo shows one healed outcome (thin pinkish-red scar, smooth skin). It does not show a *process* over time. |
| C7 | Photo credit: Linda Bartlett / NIH NCI | **Not visual** | The description reports "no text, label … anywhere in the image". |

**Classification: Match.** No claim conflicts with the description. C4 and C6 are only partly shown, and the description adds observations the caption doesn't mention (see §3, D1–D4).

### 3. Fact-check

Allowed sources only. All quotations were taken from raw text I fetched myself (curl, with HTML stripped locally), not from search summaries. NCI Dictionary text came from NCI's glossary API (`webapis.cancer.gov/glossary/v1/...`), which serves the same entries as the /def/ pages (see Method limits). Each entry is cited by its /def/ URL.

#### Caption claims

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| F1 | Breast reconstruction is surgery that follows mastectomy (C1) | **Supported** | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/breast-reconstruction | "Surgery to rebuild the shape of the breast after a mastectomy." |
| | | | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mastectomy | "Surgery to remove part or all of the breast." |
| | | | https://www.cancer.gov/types/breast/reconstruction-fact-sheet | "Many women who have a mastectomy—surgery to remove an entire breast to treat or prevent breast cancer—have the option of having the shape of the removed breast rebuilt." |
| F2 | Surgery leaves a scar (C3, "surgical scar") | **Supported** | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/scar-tissue | "Fibrous tissue that forms when normal tissue is destroyed by disease, injury, or surgery. For example, scar tissue forms when a wound heals after a cut, sore, burn, or other skin condition, or when an incision (cut) is made into the skin during surgery." |
| F3 | "cicatrix" = scar (C5) | **Not found** | None in allowed sources | NCI Dictionary has no entry for "cicatrix" or "scar" (API: "No match … pretty url 'cicatrix'" / "'scar'"). NCBI Bookshelf pages returned a reCAPTCHA page to curl. None of the PubMed review abstracts I fetched (see access log) defines cicatrix as scar. NLM MeSH treats them as synonyms, but MeSH is not an allowed source. |
| F4 | The scar runs from the nipple area to the underarm (C4) | **Not found** (image-specific) | Only the terminology can be checked: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/axilla | "The underarm or armpit." No allowed source can confirm where the scar runs in this particular photo. Related context: /def/total-mastectomy: "Some of the lymph nodes under the arm may also be removed to check for cancer." That makes an incision reaching toward the axilla plausible, but it doesn't confirm this image. |
| F5 | The figure demonstrates the healing process/outcomes of reconstruction (C6) | **Supported (simplified)** | https://www.cancer.gov/types/breast/reconstruction-fact-sheet | "…or it can be done after the mastectomy incisions have healed and treatment has been completed, called delayed reconstruction." and "After the chest heals from reconstruction surgery and the position of the breast mound on the chest wall has had time to stabilize, the nipple and areola can be reconstructed." The sources support healing as part of reconstruction. One photo can show an outcome but not a "process", so the wording is simplified. |
| F6 | Photo by Linda Bartlett, credited to NIH/NCI (C7) | **Not found** | NCI Visuals Online (`visualsonline.cancer.gov`): **unreachable** | The host returned NXDOMAIN from the local resolver, 1.1.1.1 and 8.8.8.8. A web search listed a Visuals Online page, "Breast Reconstruction: Image Details" (imageid=2073), as a candidate, but I could not fetch it, so no verdict rests on it. |

#### Things the description shows that the caption doesn't mention

| # | Description observation | Verdict | Source | Passage |
|---|---|---|---|---|
| D1 | The reconstructed mound has no nipple or areola | **Supported** (consistent with mastectomy and staged reconstruction) | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/total-mastectomy | "Surgery to remove the whole breast, which may include the nipple, areola (the dark-colored skin around the nipple), and skin over the breast." |
| | | | https://www.cancer.gov/types/breast/reconstruction-fact-sheet | "In the final stage of breast reconstruction, a nipple and areola may be re-created on the reconstructed breast, if these were not preserved during the mastectomy." |
| | | | /def/nipple, /def/areola | "the small raised area in the center of the breast through which milk can flow to the outside"; "The area of dark-colored skin on the breast that surrounds the nipple." |
| D2 | The reconstructed mound is larger than the other breast and shaped differently | **Supported** (as a recognized outcome) | https://www.cancer.gov/types/breast/reconstruction-fact-sheet | "Sometimes breast reconstruction surgery includes surgery on the other, or contralateral , breast so that the two breasts will match in size and shape." and "Fat grafting is mainly used to correct deformities and asymmetries that may appear after breast reconstruction." |
| D3 | A darker, puckered scar area near the axilla | **Not found** (observation only) | /def/total-mastectomy (context only) | "Some of the lymph nodes under the arm may also be removed to check for cancer." No source can explain this particular mark. The describer made no claim about its cause. |
| D4 | Small red dots, possibly "cherry-angioma-like" spots | **Not found** | NCI Dictionary: no entry for `cherry-angioma`, `angioma` or `hemangioma` | The description itself hedges this ("possibly"). It is incidental to the figure's purpose. |
| D5 | Soft/grainy image; upper-right axilla too dark to make out detail | n/a (visual quality) | — | Counted as a visual problem in the figure verdict. |

### 4. Figure verdict: **Needs review**

- No conflict, and the image has no garbled or misspelled text (it contains no text).
- The figure fails "every claim Supported" because F3 (cicatrix), F4 (scar path) and F6 (photo credit) are **Not found**.
- The description reports a visual problem: the photo is soft and grainy, and the upper-right axilla area is too dark to make out detail.
- Suggested fixes:
  1. Verify the credit against the NCI Visuals Online record from a network that can reach it (candidate imageid=2073).
  2. Reword "from the nipple area to the underarm". The mound has no nipple, so something like "across the reconstructed breast mound toward the underarm" would fit better.
  3. Change "demonstrating the healing process" to "showing a healed scar".
  4. Drop "(cicatrix)" or cite a source for it.
  5. Add an in-text reference to the figure. The inventory found none.

---

## Chapter-level notes (from the inventory)

1. **One figure in the current chapter:** Figure 21.5.1 in `5_Reconstructive_Surgery.mdx` (§21.5.2). Pages 1, 2, 3, 4 and 6 have no images.
2. **Nothing in the text refers to the figure.** No prose mentions Figure 21.5.1.
3. **No numbering gaps or duplicate numbers.** 21.5.1 is correct under the Chapter.Section.Number scheme (`dd05398`).
4. **Naming mismatch:** `20-4-2.jpg` is used as Figure 21.5.1. The name comes from the old Chapter 20 numbering.
5. **Three surgery figures were dropped in merge `dba47eb`** (audit2026 → development, 2026-07-03). The merge kept the audit-branch versions of the pages, which never had these figures (they were added in `0ac258d` and `fc82d18`, which are not ancestors of `610a83c`). Their original sections still exist in this chapter:
   - `20-1-1-2.png`, *Figure 20.2: Radical Mastectomy*. It belongs in §21.2.1, `2_Principles_of_Cancer_Surgery.mdx:7`. **The file contains JPEG data despite its `.png` extension.**
   - `20-1-1-1.png`, *Figure 20.1: Wedge Resection of the Lung*. It belongs in §21.2.1, `2_Principles_of_Cancer_Surgery.mdx:7`.
   - `20-2-1.png`, *Figure 20.3: Transverse Colectomy with Anastomosis*. It belongs under "Examples of Curative Procedures", `3_Types_of_Surgical_Procedures.mdx:18` (§21.3.1).
   - The loss was carried forward by merges `64ae43d` and `57e9db8`. All three files still exist in `public/images/` but are **orphaned**: no `.mdx` references them.
   - If restored, they need new numbers (21.2.1, 21.2.2, 21.3.1). The old set reused "Figure 20.1" twice, put 20.2 before 20.1, and had no text references.
   - Their verbatim captions are in `../Chapter20/Chapter_20_figures_inventory.md` §2.
6. **`d69fbd8` lost nothing.** It only carried the caption renumbering 21.1 → 21.5.1. No ordinary commit removed an image reference.
7. **`origin/development` is ahead of `main`** by five Ch21 text-edit commits (2026-12-08). None of them changes a figure. On that branch, `4_Minimally_Invasive_Surgery.mdx` contains "Those figures are set out under surgeon volume below." Here "figures" means numbers, but the sentence could be misread as a reference to a figure.
8. The old Radiation Therapy figure `21-2-1.jpg` moved to Chapter 22 at dba47eb. It is not a Chapter 21 loss.

---

## Method limits

### Who ran what

| Step | Model |
|---|---|
| Figure inventory (`Chapter_21_figures_inventory.md`) | Not stated in the file. Produced in an earlier session. |
| Blind description (`Chapter_21_figures_blind_descriptions.md`) | Claude Opus 5.5 (`claude-opus-5-5`), as stated in the file's footer |
| Claim comparison, file check, source fetching, fact-check and this report | Claude Opus 5.5 (`claude-opus-5-5`), in this session. No subagents were used. |

- I did **not** open or view the image in this session. The comparison relies on the blind description.
- I checked the image file only with `file`, `stat` and `sips`.

### Access log

All fetches used `curl` (raw HTML or JSON). Text was extracted locally with Python and nothing was summarized.

| # | Target | Result |
|---|---|---|
| 1 | `https://visualsonline.cancer.gov/searchaction.cfm?q=breast+reconstruction` | **Failed.** Could not resolve host. |
| 2 | `https://visualsonline.cancer.gov/` | **Failed.** Could not resolve host. |
| 3 | DNS lookups for `visualsonline.cancer.gov` (local resolver via `nslookup`; `dig` via 1.1.1.1 and 8.8.8.8) | **NXDOMAIN / no answer.** Unreachable. |
| 4 | `https://www.cancer.gov/types/breast/reconstruction-fact-sheet` | 200. Used. |
| 5 | `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/{breast-reconstruction, mastectomy, scar, cicatrix, axilla, underarm, areola, nipple}` | 200, but the definition is rendered client-side and was not in the raw HTML. |
| 6 | `https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/{breast-reconstruction, mastectomy, axilla, areola, nipple, total-mastectomy, scar-tissue}` | 200. Definitions used, cited by the matching /def/ URL. |
| 7 | Same API for `scar`, `cicatrix`, `underarm`, `cherry-angioma`, `angioma`, `hemangioma` | 404 "No match". |
| 8 | `https://webapis.cancer.gov/glossary/v1/Terms/search/.../{scar, cicatrix}?matchType=Contains` | 200. Found `scar-tissue`. No entry for cicatrix. |
| 9 | NCBI E-utilities esearch: `db=books`, "cicatrix AND scar" and "cicatrix[All Fields] AND statpearls"; esummary on the results | 200. Candidate Bookshelf IDs only. |
| 10 | `https://www.ncbi.nlm.nih.gov/books/NBK613296/`, `NBK470249/`, `NBK537058/` | **Blocked.** A reCAPTCHA page ("Checking your browser") came back instead of content. |
| 11 | NCBI E-utilities esearch/esummary/efetch, `db=pubmed`: "cicatrix[tiab] AND scar[tiab] AND review[pt]" (10 PMIDs) and "cicatrix[ti] AND review[pt]" (PMIDs 27166482, 19111147, 12501471, 11263325, 10452089, 9759321, 8849585, 8761784, 7656278, 8378651) | 200. No abstract defines cicatrix as scar, so nothing was cited. |
| 12 | E-utilities `idconv` request | Error ("Invalid eutil name"). Not needed. |

### Web searches

These were used only to find candidate sources. No verdict rests on them.

1. "Linda Bartlett photographer National Cancer Institute breast reconstruction mastectomy scar side view". It returned mostly non-allowed sites (Wikimedia mirror, DocCheck, news). I did not use any of them.
2. `"cicatrix" "scar" definition site:ncbi.nlm.nih.gov/books`. It returned MeSH, MedGen, Merriam-Webster and Wikipedia, none of which is allowed. I did not use any of them.
3. `"Linda Bartlett" breast reconstruction cancer.gov` (limited to cancer.gov). It found candidate Visuals Online pages (imageid=2073, 2080). Both were unreachable (see log #1–3).

### What I couldn't check

- **Photo credit (F6):** I couldn't verify it because NCI Visuals Online doesn't resolve on this network or on public DNS.
- **"cicatrix" synonym (F3):** I couldn't verify it. Bookshelf full text is behind a reCAPTCHA for scripted access, and MeSH is outside the allowed sources.
- **NCI Dictionary text:** I took it from NCI's glossary API rather than the HTML /def/ pages, because those pages render the definition client-side. The API is the cancer.gov data source for the same entries.

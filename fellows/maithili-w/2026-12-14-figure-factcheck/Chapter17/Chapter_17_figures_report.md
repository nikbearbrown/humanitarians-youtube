# Chapter 17 Figures: Fact-Check Report

**Chapter:** 17. Principles of Cancer Classification
**Inputs:** `Chapter_17_figures_inventory.md` (captions and consistency findings) and `Chapter_17_figures_blind_descriptions.md` (descriptions written without seeing the captions). Neither file was edited.
**Date:** 2026-12-17 (UTC)
**Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 17.2.1 Prostate Cancer Gleason Histology (`30-1-3-1.jpg`) | **Needs review** | Two caption claims are **contradicted**. (1) "The Gleason score is the sum of the two worst areas": NCI says it adds the two grades that make up the *largest* areas. (2) "Gleason 4 … highly undifferentiated": pattern 4 still forms (poorly formed) glands, and NCI's scale puts "very poorly differentiated" at grade 5. "x300" can't be checked because there is no scale bar. The description also reports a dust speck and uneven lighting. | NCI Dict [gleason-score](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gleason-score), [undifferentiated](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/undifferentiated), [grade](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/grade), [hematoxylin-and-eosin-staining](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hematoxylin-and-eosin-staining); [Prostate Cancer Treatment PDQ (HP)](https://www.cancer.gov/types/prostate/hp/prostate-treatment-pdq); PMID 26492179, 7524306 |
| 17.3.1 VHL Renal Tumors, Bilateral (`30-2-4-1.jpg`) | **Needs review** | The caption matches the image, and the VHL facts are supported almost word for word by NCI. However, the image has no R/L markers, so no source confirms that the caption's "left kidney" is the patient's left. The red and white arrows are not explained in the caption, although NCI's original legend explains them. The image-specific claims rest only on NCI's legend for this same image, which is where the caption was copied from, so they are not independently confirmed. | [VHL Syndrome PDQ (HP)](https://www.cancer.gov/publications/pdq/information-summaries/genetics/vhl-syndrome-hp-pdq) (Figure 1; image 778858); NCI Dict [von-hippel-lindau-syndrome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/von-hippel-lindau-syndrome), [clear-cell-renal-cell-carcinoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/clear-cell-renal-cell-carcinoma), [bilateral](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/bilateral); PMID 20301636 (GeneReviews); NCBI Gene VHL (7428) |

---

## Figure 17.2.1: Prostate Cancer Gleason Histology

**Image:** `images/30-1-3-1.jpg` (inventory path `/images/30-1-3-1.jpg`)
**Location:** `2_Histopathological_Classification.mdx`, 17.2.3 Tissue-Specific Classification Systems
**Caption:** "Histological slide (H&E stain at x300) showing prostate cancer. On the right is a somewhat normal Gleason Value of 3 (out of 5) with moderately differentiated cancer. On the left is less normal tissue with a Gleason Value of 4 (out of 5) that is highly undifferentiated. The Gleason score is the sum of the two worst areas of the histological slide." *Source: Otis Brawley / NIH National Cancer Institute*

### A. Caption vs. blind description

| # | Caption claim | Description | Status |
|---|---|---|---|
| 1 | Histological slide of (prostate) tissue | "One photomicrograph (microscope image of a tissue section)." The organ can't be identified from the image. | Shown (tissue section). Prostate origin is not visible. |
| 2 | H&E stain | "stained pink and purple (it looks like a hematoxylin and eosin–type stain)" | Shown |
| 3 | x300 magnification | "No scale bar or magnification marker visible … size cannot be judged from the image alone" | Not shown |
| 4 | Right side: Gleason 3, moderately differentiated, "somewhat normal" | Right half: "Larger, separate, rounded to elongated or irregular gland-like structures," each with "a single rim of cells lining a large open (white) central space," separated by "wider bands of pale pink, fibrous-looking stroma" | Shown (better-formed, separate glands on the right). The grade itself can't be read from a lay description. |
| 5 | Left side: Gleason 4, less normal, "highly undifferentiated" | Left half: "many small, crowded gland-like or tubule-like structures. Some have small clear or pale spaces at their centers, and others look like solid clusters or sheets of cells … less orderly than on the right" | Shown (more crowded, less orderly tissue on the left). **Tension:** the description still sees gland-like structures with lumens, which does not fit "highly undifferentiated." |
| 6 | The Gleason score is the sum of the two worst areas | n/a (a definition, not a visual claim) | n/a |

**Classification: Match.** The left/right layout and the more-normal vs. less-normal contrast match the description. The wording "highly undifferentiated" is in mild tension with the glands the description sees on the left. This is dealt with in the fact-check below.

### B. Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | H&E stain | Supported | NCI Dict [hematoxylin-and-eosin-staining](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hematoxylin-and-eosin-staining) | "Hematoxylin shows the ribosomes, chromatin (genetic material) within the nucleus, and other structures as a deep blue-purple color. Eosin shows the cytoplasm, collagen, connective tissue … as an orange-pink-red color." This confirms only that the appearance in the description (purple nuclei, pink stroma) is consistent with H&E. No source can confirm the stain used on this particular slide. |
| 2 | x300 magnification | Not found | — | Image-specific. No allowed source covers it, and the image has no scale bar. |
| 3 | Prostate cancer tissue | Not found (image-specific) | — | The original NCI image record (Visuals Online) could not be reached (see Method limits). |
| 4 | Gleason grades run "out of 5" | Supported | [Prostate PDQ (HP)](https://www.cancer.gov/types/prostate/hp/prostate-treatment-pdq) | "The Gleason score is calculated based on the dominant histological grades, from grade 1 (well differentiated) to grade 5 (very poorly differentiated)." |
| 5 | Gleason 3 = "somewhat normal," moderately differentiated | Supported (simplified) | Prostate PDQ (HP), above; PMID 7524306 (Bostwick, *Am J Clin Pathol* 1994, Review); NCI Dict [grade](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/grade) | PDQ scale: grade 1 well differentiated to grade 5 very poorly differentiated, which puts 3 in the middle. Bostwick: "All existing grading systems successfully identify well-differentiated cancer … and poorly differentiated cancer … but they are less successful in subdividing most moderately differentiated cancers." NCI: "Low-grade cancer cells look more like normal cells." No fetched source says "Gleason 3 = moderately differentiated" in so many words. "Somewhat normal" is loose wording for tissue that is still cancer. |
| 6 | Gleason 4 is "less normal" | Supported | NCI Dict [grade](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/grade) | "Low-grade cancer cells look more like normal cells and tend to grow and spread more slowly than high-grade cancer cells." |
| 7 | Gleason 4 is "highly undifferentiated" | **Contradicted** | PMID 26492179 (2014 ISUP Consensus, *Am J Surg Pathol* 2016, publication type includes Review); NCI Dict [undifferentiated](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/undifferentiated); Prostate PDQ (HP) | ISUP: "Gleason pattern 4 includes cribriform, fused, and poorly formed glands." NCI: undifferentiated cells "do not have specialized ('mature') structures or functions." PDQ places "very poorly differentiated" at grade 5. Pattern 4 still forms glands, so it is *poorly* differentiated, not "highly undifferentiated." The description also sees gland-like structures with lumens on the left. |
| 8 | "The Gleason score is the sum of the two worst areas of the histological slide" | **Contradicted** | NCI Dict [gleason-score](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gleason-score); Prostate PDQ (HP); PMID 7524306 | NCI: "The Gleason score is calculated by adding together the two grades of cancer cells that make up the largest areas of the biopsied tissue sample." PDQ: "The classical score is derived by adding the two most prevalent pattern grades." Bostwick: "combining primary and secondary patterns into a cancer score." |
| 9 | Credit: Otis Brawley / NCI | Not found | — | NCI Visuals Online was unreachable, so the credit couldn't be checked. |

**Items in the description that the caption doesn't mention:**
- **No scale bar or magnification marker.** This is why "x300" can't be checked.
- **Visual artifacts:** "A small black mark or speck … at the far right edge, near the bottom … a dust, scanning or slide artifact," and "slight dark or uneven tint" (possible vignetting) in the upper-left corner.
- **Pink-to-lilac material and darker angular fragments in some right-side lumens.** The caption doesn't mention these. No source was checked for them because they are image-specific and not claimed.
- No text in the image, so there is nothing garbled or misspelled.

**Figure verdict: Needs review.** Two claims are contradicted (7, 8), two are not found (2, 9), and the description reports minor visual artifacts.

**Suggested fix for the reviewer:** "…The Gleason score is the sum of the grades of the two most common (largest) patterns in the sample," and replace "highly undifferentiated" with "poorly differentiated (poorly formed or fused glands)."

**Cross-reference (no effect on the verdict):** `images/30-1-3-1.jpg` is **byte-identical** to the textbook's `public/images/31-4-1.jpg`. Both are 777,351 bytes with SHA-256 `26998248edf28431ecde87fa92080907176b9c16e51f1d7310538e5fe290e911`; `cmp` reports no difference. This was checked against `~/Documents/medhavi-cancer` (git `main` @ `c88475d`) and the `medhavi-cancer-main` copy. That file is used in Chapter 31 as **Figure 31.5.1: Prostate Cancer Histology** (`content/docs/Chapter31/5_Genitourinary_Cancers.mdx`, line 28). Its caption body is the same text, including the same "two worst areas" and "highly undifferentiated" wording, with small differences: "H & E" and "Otis Brawley (Photographer)". Any caption fix should be applied in both chapters. The Chapter 31 report already flags the same two contradictions.

---

## Figure 17.3.1: VHL Renal Tumors, Bilateral

**Image:** `images/30-2-4-1.jpg` (inventory path `/images/30-2-4-1.jpg`)
**Location:** `3_Anatomical_Classification.mdx`, 17.3.4 Site-Specific Modifications, directly after the "Wilms Tumor Staging" list
**Caption:** "Axial view of an individual's midsection showing tumors in both kidneys. The left kidney has a tumor with a dark cystic component and the right kidney has a predominantly solid tumor. VHL-associated renal cell carcinomas are characteristically multifocal and bilateral, presenting as a combined cystic and solid mass." *Source: Brian Shuch, MD, Yale University School of Medicine / NIH National Cancer Institute*

### A. Caption vs. blind description

| # | Caption claim | Description | Status |
|---|---|---|---|
| 1 | Axial view of the midsection | "grayscale cross-sectional medical image of the abdomen, shown as a transverse (axial) slice" | Shown |
| 2 | Tumors in both kidneys | Two kidneys, one on each side of the spine. Each has a finding marked by an arrow. | Shown |
| 3 | Left kidney: tumor with a dark cystic component | Image-left kidney: "a distinct **well-defined dark oval area** surrounded by a bright rim," marked by the red arrow | Shown **if "left" means the viewer's left.** The description notes "no R/L labels, so the image itself does not confirm which side is the patient's right or left." |
| 4 | Right kidney: predominantly solid tumor | Image-right kidney: "a **mottled or heterogeneous region**," marked by the white arrow | Shown in part (a heterogeneous region, not clearly a solid mass), with the same left/right caveat |
| 5 | VHL RCCs are multifocal, bilateral, combined cystic and solid | n/a (general statement). The image does show findings in both kidneys, one cystic-looking and one mottled. | n/a |

**Classification: Match**, with the left/right caveat in claim 3.

### B. Fact-check

**Provenance found during the check:** this image is Figure 1 of NCI's [VHL Syndrome PDQ (HP)](https://www.cancer.gov/publications/pdq/information-summaries/genetics/vhl-syndrome-hp-pdq), served at `https://nci-media.cancer.gov/pdq/media/images/778858.jpg`. NCI's file is also 1536×982 but its bytes differ (SHA-256 `fdada7c1…`). After both files were decoded to raw pixels with `sips`, the mean absolute difference was 0.66/255 (maximum 30; 0.017% of values differ by more than 10). It is the same picture, re-encoded. The chapter caption's first two sentences are **word for word** NCI's alt text for this image, and its third sentence paraphrases NCI's legend. So NCI's text is the origin of the caption. For the image-specific claims (1–4) it is the only source available, and it is not independent confirmation.

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Axial view of an individual's midsection | Supported | VHL PDQ (HP), alt text of Figure 1 | "Axial view of an individual's midsection showing tumors in both kidneys." This is the caption's origin and not independent. The blind description independently calls it axial. |
| 2 | Tumors in both kidneys | Supported | VHL PDQ (HP) | "Figure 1 depicts bilateral renal tumors in a patient with VHL." |
| 3 | Left kidney: tumor with a dark cystic component | Supported (simplified); **laterality Not found** | VHL PDQ (HP), Figure 1 legend | "The red arrow shows a lesion with a solid and cystic component." NCI describes the lesion as solid *and* cystic, while the caption says only "dark cystic component." NCI's legend names the arrow color, not a side. No fetched allowed source states the display convention for this image (viewer's left vs. patient's left), so no source confirms that "left" means the patient's left kidney. |
| 4 | Right kidney: predominantly solid tumor | Supported; **laterality Not found** | VHL PDQ (HP), Figure 1 legend | "…and the white arrow shows a predominantly solid lesion." Same left/right caveat as claim 3. |
| 5 | VHL-associated RCCs are characteristically multifocal and bilateral | Supported | VHL PDQ (HP), body text (Renal Manifestations) | "VHL-associated renal cell carcinomas (RCCs) are characteristically multifocal and bilateral." |
| 6 | …presenting as a combined cystic and solid mass | Supported | VHL PDQ (HP), body text | "These RCCs present as masses with both cystic and solid characteristics." Also in the Figure 1 legend: "present as combined cystic and solid masses." |
| 7 | (Implied) VHL is linked to renal cell carcinoma | Supported | NCI Dict [von-hippel-lindau-syndrome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/von-hippel-lindau-syndrome); NCI Dict [clear-cell-renal-cell-carcinoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/clear-cell-renal-cell-carcinoma); PMID 20301636 (GeneReviews, NCBI Bookshelf, indexed in PubMed); NCBI Gene [VHL (7428)](https://www.ncbi.nlm.nih.gov/gene/7428) | NCI: "Patients with von Hippel-Lindau syndrome have an increased risk of certain types of cancer, especially kidney cancer … It is caused by a mutation (change) in the VHL gene." NCI: "People with an inherited condition called von Hippel-Lindau syndrome are at an increased risk of developing clear cell renal cell carcinoma." GeneReviews: "renal cysts and clear cell renal cell carcinoma … Renal cell carcinoma occurs in about 70% of individuals with VHL." NCBI Gene: "Variants of this gene are associated with von Hippel-Lindau syndrome, … renal cell carcinoma." |
| 8 | Credit: Brian Shuch, MD, Yale / NCI | Not found | VHL PDQ (HP) | The fetched PDQ page shows no credit line for Figure 1. Shuch appears only as an author in the reference lists. |

**Items in the description that the caption doesn't mention:**
- **Red and white arrows are never explained in the caption.** The description says: "The image does not explain why one arrow is red and the other white, or what each marks." NCI's original legend explains them (red = solid and cystic lesion; white = predominantly solid lesion), but the chapter caption dropped that sentence and describes the lesions by side instead.
- **No orientation markers (R/L), scale bar or acquisition text.** Without R/L markers the caption's left/right can't be checked against the image.
- **Imaging type.** The description says it "looks like an MRI, possibly contrast-enhanced." The caption doesn't name the imaging type, and NCI's legend doesn't either, so this can't be checked.
- **Arrow tips:** "the red arrow's tip sits on the bright rim below the dark oval rather than on the oval itself." The description judges this typical of annotation arrows, not an error.
- **"VHL" is never spelled out** in the caption. Body text near the figure was not checked for it.
- No text in the image, so there is nothing garbled or misspelled.

**Figure verdict: Needs review.** The left/right sides can't be confirmed (no R/L markers and no source for the display convention). The arrows are unexplained in the caption. The image-specific claims rest only on NCI's legend for the same image, which the caption copied. The credit line is not found.

**Suggested fix for the reviewer:** restore NCI's arrow sentence ("The red arrow shows a lesion with a solid and cystic component, and the white arrow shows a predominantly solid lesion"), spell out von Hippel-Lindau (VHL), and either drop "left/right" or confirm patient sides against the original source. Consider citing the NCI PDQ as the source.

---

## Image file check

| Inventory path | File in `images/` | Match? | Size (inventory / local) | Type |
|---|---|---|---|---|
| `/images/30-1-3-1.jpg` | `30-1-3-1.jpg` | Yes (name and `.jpg` extension) | 777,351 / 777,351 | JPEG 1350×900 (matches inventory) |
| `/images/30-2-4-1.jpg` | `30-2-4-1.jpg` | Yes (name and `.jpg` extension) | 126,642 / 126,642 | JPEG 1536×982 (matches inventory) |

There are no other files in `images/`. Both local files are byte-identical (SHA-256) to the copies in the textbook repo, `public/images/` at `c88475d`. The `.mdx` references in the repo (`2_Histopathological_Classification.mdx`:34 and `3_Anatomical_Classification.mdx`:51) use the same paths.

---

## Chapter-level notes (from the inventory)

1. **Neither figure is referred to in the body text.** Figures 17.2.1 and 17.3.1 appear only in their own captions. There are no numbering gaps or duplicate numbers under the `17.<section>.<n>` scheme, and no stub image files.
2. **Two figures were dropped in merge `dba47eb`** (2026-07-03, `origin/audit2026` into `development`). Both content conflicts were resolved by taking the audit2026 side whole. The two figures were:
   - **Tumor Grading System** (`/images/30-1-2.png`, formerly after the WHO Grade I–IV list in what is now 17.2.2)
   - **TNM Staging System** (`/images/30-2-1.png`, formerly after the T/N/M list in what is now 17.3.1)

   The loss reached `main` through `64ae43d` (PR #18) and `57e9db8` (PR #23). **Both figures still appear in Chapter 2** as Figure 2.4.1 (`/images/2-4-2.png`) and Figure 2.4.2 (`/images/2-4-3.png`) in `4_Terminology_in_Oncology.mdx`. I spot-checked this: lines 137 and 149 reference those files, and `30-1-2.png` = `2-4-2.png` and `30-2-1.png` = `2-4-3.png` by SHA-1. `30-1-2.png` and `30-2-1.png` are now orphaned (referenced nowhere in `content/`). According to the inventory, all four files are JPEG data with a `.png` extension. Whether to restore the figures in Chapter 17 is an editorial decision. I did not re-run the git history analysis. Only the current-state facts above were spot-checked.
3. **VHL figure placement.** Figure 17.3.1 (VHL-associated bilateral *renal cell carcinoma*) sits directly under the **Wilms tumor** staging list. The likely link is bilateral disease. The [Wilms Tumor Treatment PDQ (HP)](https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq) says: "In stage V Wilms tumor (5% of patients), bilateral involvement by tumor is present at diagnosis." But Wilms tumor is a different disease that "usually occurs in children younger than 5 years old" (NCI Dict [wilms-tumor](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/wilms-tumor)), and the caption never mentions Wilms. Readers may take the image for a bilateral Wilms tumor. The reviewer should consider moving the figure or adding a bridging sentence such as "Bilateral renal tumors also occur in hereditary syndromes such as VHL…".
4. **Shared image with Chapter 31.** `30-1-3-1.jpg` is byte-identical to `31-4-1.jpg` (Figure 31.5.1), which has the same caption text (see Figure 17.2.1 above).
5. **Mojibake** in `4_Molecular_and_Genomic_Classification.mdx` (no figures): `53â€“gene` and `(TMB)â€”a` should be an en dash and an em dash. This comes from the inventory and was not re-checked.

---

## Method limits

### Who ran each step
| Step | Model / tool |
|---|---|
| Inventory (`Chapter_17_figures_inventory.md`) | Not stated in the file. Taken as given; current-state facts spot-checked here. |
| Blind descriptions | Claude Opus 5.5 (`claude-opus-5-5`), as stated at the end of that file |
| Claim comparison, fact-check, image-file check, byte comparison, pixel comparison, this report | Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, all in one session. No subagents. |

### Scope limits
- **The images were not viewed** in this step. Every statement about image content comes from the blind descriptions. Sizes, types and hashes come from `stat`, `file` and `shasum`. The pixel comparison with NCI's image 778858 was numeric only: both files were decoded with `sips` to BMP and the raw bytes compared in Python.
- **Image-specific facts** (x300, the slide's stain, prostate origin, patient laterality, credit lines) can't be checked from reference text. NCI Visuals Online, the likely record for Figure 17.2.1, was unreachable.
- **Figure 17.3.1's only source for its image-specific claims is NCI's own legend for the same image**, which the caption copied. This is noted as non-independent.
- **The display convention for left/right** in this cross-sectional image is not stated in any fetched allowed source. A PubMed review search for it returned nothing.
- **PubMed** evidence comes from abstracts (E-utilities `efetch`), not full texts. Each cited PMID's record lists "Review" among its publication types. PMID 20301636 is a GeneReviews chapter (NCBI Bookshelf) indexed in PubMed. PMID 26492179 is also tagged Consensus Statement and Practice Guideline.
- **NCI Dictionary:** every cited term's `/def/` page returned HTTP 200 but has no definition text in the static HTML (it is built with JavaScript; checked for gleason-score and von-hippel-lindau-syndrome). The definitions were read from NCI's glossary API (`https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`), which backs those pages. The `/def/` URLs are given as the citations.
- **No web searches were run.** Candidate sources came from direct cancer.gov URLs, the NCI glossary API, PubMed E-utilities `esearch` with a `review[pt]` filter, and the source list in the earlier Chapter 31 report. Every source in that list was fetched again in this session.

### Could not be reached
| Target | Outcome |
|---|---|
| https://visualsonline.cancer.gov/ | No connection (HTTP 000, 20 s timeout) |
| https://www.ncbi.nlm.nih.gov/books/NBK1463/ (GeneReviews VHL) | HTTP 200, but the body was a reCAPTCHA page with no content. GeneReviews was used only through its PubMed abstract (PMID 20301636). |
| https://www.cancer.gov/types/kidney/hp/child-kidney-treatment-pdq | 404 |
| NCI glossary API: poorly-differentiated, cystic, axial-plane, multifocal | 404 (no such dictionary term) |
| NCI Dictionary `/def/` pages (all requested) | HTTP 200 but no definition text in the HTML (see above) |

### Access log
All times are UTC on 2026-12-17 (local date 2026-12-16).

**NCI glossary API** (`webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`, 05:04:54):
- Found (200): gleason-score, grade, undifferentiated, differentiation, well-differentiated, von-hippel-lindau-syndrome, vhl-gene, renal-cell-carcinoma, clear-cell-renal-cell-carcinoma, cyst, mri, ct-scan, kidney, wilms-tumor, bilateral, hematoxylin-and-eosin-staining, histology, biopsy
- 404: poorly-differentiated, cystic, axial-plane, multifocal

**NCI Dictionary `/def/` pages** (`www.cancer.gov/publications/dictionaries/cancer-terms/def/<term>`, all 200, about 05:05 and 05:06:43): gleason-score, grade, differentiation, undifferentiated, well-differentiated, hematoxylin-and-eosin-staining, von-hippel-lindau-syndrome, vhl-gene, clear-cell-renal-cell-carcinoma, renal-cell-carcinoma, cyst, bilateral, mri, ct-scan, wilms-tumor

**cancer.gov pages (curl, 05:05:05):**
- https://www.cancer.gov/types/prostate/hp/prostate-treatment-pdq (200)
- https://www.cancer.gov/types/kidney/hp/kidney-genetics-pdq (200, redirected to /types/kidney/hp/renal-cell-carcinoma-genetics; not cited)
- https://www.cancer.gov/publications/pdq/information-summaries/genetics/vhl-syndrome-hp-pdq (200; "Updated: October 23, 2024")
- https://www.cancer.gov/types/kidney/hp/kidney-treatment-pdq (200; not cited)
- https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq (200)
- https://www.cancer.gov/types/kidney/hp/child-kidney-treatment-pdq (404)

**nci-media.cancer.gov (05:05:37):**
- https://nci-media.cancer.gov/pdq/media/images/778858.jpg (200; 1536×982; used for the pixel comparison)
- https://nci-media.cancer.gov/pdq/media/images/778858-750.jpg (200; 750×479 thumbnail; not used)

**NCBI E-utilities (PubMed). esearch, all with `AND review[pt]`, sorted by relevance (05:05:53 and 05:06:16):**
| Query | PMIDs returned |
|---|---|
| Gleason pattern 4 poorly formed fused cribriform glands | 26492179, 30363452, 28177964 |
| Gleason score primary secondary pattern grading prostate | 7524306, 12231051, 25355547, 17111167 |
| von Hippel-Lindau renal cell carcinoma multifocal bilateral cystic solid | 11144893 |
| von Hippel-Lindau disease | 35709961, 12814730, 40042715, 37337409, 38390862, 38639572 |
| Gleason pattern 3 discrete well-formed glands | none |
| Gleason grading moderately differentiated pattern 3 | 7524306, 27342594, 39266004, 22007567, 26792003, 33197836 |
| axial image orientation patient right displayed left radiology convention | none |

- **esummary:** 26492179, 30363452, 28177964, 7524306, 11144893, 35709961, 12814730, 20301636, 27342594, 39266004, 22007567, 26792003, 33197836. 28177964 and 35709961 are not tagged Review and were not used.
- **efetch abstracts read:** 26492179, 7524306, 11144893, 35709961, 12814730, 20301636, 30363452. **Cited:** 26492179, 7524306, 20301636.

**NCBI Gene:** esummary for Gene ID 7428 (VHL), 05:06:16.

**NCBI Bookshelf:** https://www.ncbi.nlm.nih.gov/books/NBK1463/ was blocked by reCAPTCHA (05:06:16).

**NCI Visuals Online:** https://visualsonline.cancer.gov/ gave no connection (05:06:43).

**Web searches:** none run.

**Local files read (not sources for verdicts):** the two input files; `images/*`; textbook repo `~/Documents/medhavi-cancer` at `c88475d` (Chapter 17 and Chapter 31 `.mdx` files, Chapter 2 `4_Terminology_in_Oncology.mdx`, and `public/images` hashes); `~/Documents/medhavi-cancer-main/public/images/31-4-1.jpg` (hash only); `../Chapter31/Chapter_31_figures_report.md` and `../Chapter30/Chapter_30_figures_report.md`, used only to find candidate sources.

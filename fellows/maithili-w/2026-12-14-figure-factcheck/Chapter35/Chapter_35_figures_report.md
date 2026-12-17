# Chapter 35 Figures: Fact-Check Report

**Inputs (read only, not edited):** `Chapter_35_figures_inventory.md`, `Chapter_35_figures_blind_descriptions.md`, `images/35-1.jpg`
**Date:** 2026-12-17
**Allowed sources:** cancer.gov (incl. NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles. Every quote below was copied from raw text fetched with `curl` (HTML tags removed, whitespace collapsed). Nothing went through a summarizing tool.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| Figure 35.2.1 (`35-1.jpg`), Soft Tissue Sarcoma | **Needs review** | All the tissue claims are shown in the image and supported by NCI. The "~1%" statistic is Supported (simplified). However, the caption's credit line ("U.S. Government has reuse rights") conflicts with the text in the image ("© 2023 Terese Winslow LLC / U.S. Govt. has certain rights"), and no allowed source confirms either the credit or the reuse rights. NCI's reuse policy says graphics by private-sector designers need the creator's permission. | [NCI PDQ Adult STS (patient)](https://www.cancer.gov/types/soft-tissue-sarcoma/patient/adult-soft-tissue-treatment-pdq); [NCI PDQ Childhood STS (patient)](https://www.cancer.gov/types/soft-tissue-sarcoma/patient/child-soft-tissue-treatment-pdq); [NCI Dictionary: soft tissue sarcoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/soft-tissue-sarcoma); [NCI Dictionary: lymph vessel](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/lymph-vessel); [SEER Stat Facts: Soft Tissue](https://seer.cancer.gov/statfacts/html/soft.html); [NCI Copyright & Reuse](https://www.cancer.gov/policies/copyright-reuse); PMID 40366309; PMID 42192903; PMID 34207243 |

---

## Figure 35.2.1: Soft Tissue Sarcoma (`/images/35-1.jpg`)

**Caption (on `main`, from the inventory):**
> **Figure 35.2.1: Soft Tissue Sarcoma:** Drawing showing different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves. Soft tissue sarcomas are rare, accounting for approximately 1% of all cancer incidence.
> Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.

### 1. Caption vs. blind description (compared by claim)

| # | Caption claim | In description? | Notes |
|---|---|---|---|
| C1 | The figure's subject is soft tissue sarcoma | **Shown** | Heading "Soft Tissue Sarcoma" |
| C2 | It is a drawing of tissue types in the body where soft tissue sarcomas form | **Shown** | Full-body drawing with five circled tissue regions. The description says the "where STS forms" meaning is "implied only by the heading". |
| C3 | Lymph vessels | **Shown** | Label "Lymph vessels"; green branching lines with bead-like nodes at the shoulder/armpit |
| C4 | Blood vessels | **Shown** | Label "Blood vessels"; red branching lines in the right arm |
| C5 | Fat | **Shown** | Label "Fat"; small yellow patch on the thigh (the description says it is "hard to make out") |
| C6 | Muscles | **Shown** | Part of the combined label; red-brown muscle bundles on the left leg |
| C7 | Tendons | **Shown** | Part of the combined label; white tendon-like bands at the knee and shin |
| C8 | Ligaments | **Shown** | Part of the combined label; white structures at the knee |
| C9 | Cartilage | **Shown** | Part of the combined label; kneecap region |
| C10 | Nerves | **Shown** | Label "Nerves"; yellow branching lines in the left arm |
| C11 | Soft tissue sarcomas are rare | Not shown | Not in the image (and not expected there) |
| C12 | They make up approximately 1% of all cancer incidence | Not shown | Not in the image (and not expected there) |
| C13 | Illustration by Terese Winslow | **Shown** | Image text "© 2023 Terese Winslow LLC" |
| C14 | National Cancer Institute (source) | Not shown | The image does not mention NCI |
| C15 | "U.S. Government has reuse rights" | **Conflicting** | The image says "U.S. Govt. has certain rights", next to a private copyright notice. "Certain rights" is narrower than "reuse rights". |

**Classification: Conflict.** The conflict is only in the credit/rights line (C15). All the scientific and visual content (C1–C10) matches the description.

### 2. Fact-check of caption claims

| # | Claim | Verdict | Source | Passage (exact) |
|---|---|---|---|---|
| C1 | Soft tissue sarcoma (term) | **Supported** | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/soft-tissue-sarcoma (text from the NCI glossary API, see Method limits) | "A cancer that begins in the muscle, fat, fibrous tissue, blood vessels, or other supporting tissue of the body." |
| C2 | The drawing shows tissue types where STS forms | **Supported** | NCI PDQ Adult Soft Tissue Sarcoma Treatment (patient), https://www.cancer.gov/types/soft-tissue-sarcoma/patient/adult-soft-tissue-treatment-pdq, image `nci-media.cancer.gov/pdq/media/images/770049` | Alt text: "Soft tissue sarcoma; drawing shows different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves." Caption: "Soft tissue sarcoma forms in the soft tissues of the body, including the muscles, tendons, ligaments, cartilage, fat, blood vessels, lymph vessels, nerves, and tissues around joints." |
| C3 | Lymph vessels | **Supported** | Same PDQ page; NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/lymph-vessel | PDQ: "The soft tissues of the body include the following: … Blood vessels . Lymph vessels . Nerves ." Dictionary: "Lymph vessels branch, like blood vessels, throughout the body." |
| C4 | Blood vessels | **Supported** | NCI Dictionary (soft tissue sarcoma, URL above); PDQ (above) | "…begins in the muscle, fat, fibrous tissue, blood vessels, or other supporting tissue of the body." |
| C5 | Fat | **Supported** | NCI Dictionary (soft tissue sarcoma); PDQ | "…the muscle, fat, fibrous tissue…"; PDQ list: "Fat." |
| C6 | Muscles | **Supported** | PDQ adult (patient) | "Muscles. Tendons (bands of fiber that connect muscles to bones). Fat." |
| C7 | Tendons | **Supported** | PDQ adult (patient) | "Tendons (bands of fiber that connect muscles to bones)." |
| C8 | Ligaments | **Supported** | PDQ adult (patient) caption for image 770049; also PDQ Childhood STS (patient), https://www.cancer.gov/types/soft-tissue-sarcoma/patient/child-soft-tissue-treatment-pdq | "Soft tissue sarcoma forms in the soft tissues of the body, including the muscles, tendons, ligaments, cartilage, fat, blood vessels, lymph vessels, nerves, and tissues around joints." |
| C9 | Cartilage | **Supported** | PDQ adult (patient) | "The soft tissues of the body include the following: A mix of bone and cartilage . Fibrous tissue ." plus the image caption above |
| C10 | Nerves | **Supported** | PDQ adult (patient) | "Lymph vessels . Nerves . Tissues around joints ( synovial tissue )." |
| C11 | STS are rare | **Supported** | PMID 40366309 (Review, *Int J Cancer* 2025) | "Soft tissue sarcoma (STS) is a rare and heterogeneous cancer, comprising approximately 1% of all adult cancers and 7%-15% of all childhood cancers." |
| C12 | ~1% of all cancer incidence | **Supported (simplified)** | SEER Cancer Stat Facts, https://seer.cancer.gov/statfacts/html/soft.html; PMID 40366309; PMID 42192903 (Review, *Cancers* 2026); PMID 34207243 (Review, *Cancers* 2021) | SEER: "Soft tissue cancer represents 0.7% of all new cancer cases in the U.S." PMID 40366309: "approximately 1% of all adult cancers". PMID 42192903: "accounting for less than 1% of all cancers". PMID 34207243: "Although constituting only 1% of all human malignancies…" See §4. |
| C13 | Illustration by Terese Winslow | **Not found** | None. The NCI PDQ pages that use image 770049 do not name the illustrator in their HTML text (searched for "Winslow"). Visuals Online (visualsonline.cancer.gov) could not be reached. | The figure's own "© 2023 Terese Winslow LLC" cannot be used to support its own caption. |
| C14 | National Cancer Institute as source | **Supported (simplified)** | NCI PDQ adult and childhood STS patient pages | NCI publishes the same drawing (image 770049, with alt text almost identical to the caption). "Supported (simplified)" because "Illustration by Terese Winslow, National Cancer Institute" could be read as NCI owning the image, while the image carries a private copyright. |
| C15 | "U.S. Government has reuse rights" | **Not found** (and conflicts with the image text) | NCI Copyright & Reuse, https://www.cancer.gov/policies/copyright-reuse | No allowed source states the rights for this image. NCI policy: "Graphics created and owned by private-sector designers will be credited to individuals or companies. Permission to reuse these copyrighted graphics must be negotiated directly with the creators, and not NCI." and "Graphics explicitly credited to NCI are copyright-free and may be used without our permission." The image text credits a private company (Terese Winslow LLC), so textbook reuse may need Winslow's permission. This is a licensing question for the editors, not something this check can settle. |

### 3. Things the description reports that the caption doesn't mention

| Item | Verdict | Source / note |
|---|---|---|
| Image text "© 2023 Terese Winslow LLC" / "U.S. Govt. has certain rights" | **Not found** | No allowed source text confirms the copyright year or holder (see C13/C15). This text conflicts with the caption's "reuse rights". |
| Lymph vessels drawn as branching lines with bead-like nodes | **Supported (simplified)** | NCI Dictionary, lymph-vessel (URL above): "Lymph vessels branch, like blood vessels, throughout the body." Nodes are drawn but not labeled. |
| Blood vessels and nerves drawn as branching lines running into the hand | **Supported** (blood vessels) / no claim (nerves) | Same dictionary passage covers blood vessels branching. The nerve drawing makes no claim beyond the label. |
| Each tissue drawn on only one limb (description calls it "a deliberate simplification") | N/A (visual convention) | This is not a factual claim, and NCI uses the same drawing. |
| Unlabeled heart, midline great vessels with leg branches, pelvic bones | N/A (anatomical background, nothing claimed about STS) | Not fact-checked as claims. SEER's soft-tissue category is "Soft Tissue including Heart" ("Soft tissues of the body include the heart, muscles, tendons…"), but the heart is not circled or labeled, so there is nothing to check. |
| "Fat" circle holds a very small, hard-to-see yellow patch | Visual note | Minor. Editors may want a higher-resolution copy (NCI serves 3000 × 2452 px; the local file is 720 × 588). |
| Spelling / garbled text | None found | The description reports no misspellings, garbled text, or broken connectors. |

### 4. Statistic check: "approximately 1% of all cancer incidence" vs. development's "about 0.7% of new US cancer diagnoses"

- **SEER (cancer.gov), current estimate:** "Estimated New Cases in 2026 13,910 % of All New Cancer Cases 0.7%" and "Soft tissue cancer represents 0.7% of all new cancer cases in the U.S." The page heading is "Cancer Stat Facts: Soft Tissue including Heart Cancer", so the SEER number includes heart tumors.
- **NCI PDQ (health professional)**, https://www.cancer.gov/types/soft-tissue-sarcoma/hp/adult-soft-tissue-treatment-pdq: "Estimated new cases and deaths from soft tissue sarcoma in the United States in 2025:[ 1 ] New cases: 13,520. Deaths: 5,410." It gives no percentage.
- **PubMed reviews:** "approximately 1% of all adult cancers" (PMID 40366309); "less than 1% of all cancers" (PMID 42192903); "less than 1% of adult cancers in the USA" (PMID 40289241); "only 1% of all human malignancies" (PMID 34207243).

**Conclusion:** "Approximately 1%" is a common rounded figure in reviews (often said of *adult* cancers), so it counts as **Supported (simplified)**. The development branch's **"about 0.7% of new cancer diagnoses in the United States" matches the SEER 2026 estimate exactly** and is the more precise, better-sourced choice, with two caveats: SEER's category includes heart, and the number is a 2026 estimate that will change. If the 0.7% wording is kept, the body text at 35.2 line 7 (which repeats the ~1% claim, per the inventory) should be updated to match.

### 5. Image file check

| Check | Result |
|---|---|
| Path in inventory / .mdx | `/images/35-1.jpg` → `public/images/35-1.jpg` |
| File in `images/` | `images/35-1.jpg`: **name and extension (`.jpg`) match** |
| Format | JPEG, JFIF 1.01, 720 × 588 px, 36,081 bytes (matches the inventory) |
| Git blob | `git hash-object` = `68f31d24d83b…`, matches the inventory's blob `68f31d24` |
| Provenance | NCI PDQ image 770049 (3000 × 2452 and 750 × 613) has the same aspect ratio (~1.224). The files are not byte-identical (the local copy is resized). The images were not compared visually. |

---

## Chapter-level notes (from the inventory)

1. **Doubled caption on `origin/development`:** commit `d3f333d` (2026-12-10, "Ch35: correct the sarcoma incidence…", also on `origin/text-edits`, not on `main`) pastes the label and description twice ("… and nerves. - *Figure 35.2.1: Soft Tissue Sarcoma:* Drawing showing …"), and changes the statistic to "about 0.7% of new cancer diagnoses in the United States". This must be cleaned up before `development` is promoted to `main`.
2. The caption's "approximately 1%" sentence repeats the body text at `35.2_Sarcomas.mdx` line 7. Whichever statistic is chosen should be used in both places.
3. Figure 35.2.1 is **never referred to** in the body text. Suggest adding "(Figure 35.2.1)" in 35.2.
4. The chapter has only **one figure**. Sections 35.1 and 35.3–35.7 have none.
5. No missing files, stubs, numbering gaps, or figures lost in merges (incl. `dba47eb`, `d69fbd8`) or ordinary commits.
6. The inventory's remote refs may be out of date (no `git fetch` was run).
7. New from this check: the credit line ("U.S. Government has reuse rights") should be checked against the actual license or permission for this Terese Winslow LLC illustration, and possibly reworded to match the image's "U.S. Govt. has certain rights".

---

## Method limits

**Models:** Every step of this report (reading the inputs, checking the file, fetching sources, comparing claims, assigning verdicts, writing) was run by **Claude Opus 5.5 (`claude-opus-5-5`)** in one session, with no subagents. The blind descriptions were also written by Claude Opus 5.5, according to that file's footer. The inventory does not say which model or person wrote it.

**Limits:**
- No image was opened or viewed in this check. The caption comparison relies entirely on the blind description, and the provenance check used only metadata (dimensions and hashes).
- The NCI Dictionary `/def/` pages are JavaScript shells. Raw HTML from both `/def/` URLs returned the same 28,876-byte page with no definition text. Definitions were taken from the NCI glossary API on cancer.gov (`webapis.cancer.gov/glossary/v1/…`), which serves the same dictionary. The `/def/` URLs are cited as required.
- `seer.cancer.gov`, `nci-media.cancer.gov` and `webapis.cancer.gov` are treated as cancer.gov.
- PubMed passages come from abstracts only (E-utilities efetch). Full texts were not read.
- No allowed source was found that names the illustrator or states the reuse terms for this image.
- **No web searches were run** (no WebSearch tool). Candidate PubMed and Bookshelf records were found with NCBI E-utilities queries, logged below.
- NCBI Gene was not relevant (no gene claims). NCBI Bookshelf was searched, but no record was fetched or cited.

**Access log (all via `curl`, 2026-12-17):**

| # | URL / query | Result |
|---|---|---|
| 1 | https://www.cancer.gov/types/soft-tissue-sarcoma/patient/adult-soft-tissue-treatment-pdq | 200, 200,489 B, used |
| 2 | https://www.cancer.gov/types/soft-tissue-sarcoma/hp/adult-soft-tissue-treatment-pdq | 200, 266,431 B, used |
| 3 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/soft-tissue-sarcoma | 200, JS shell, no definition text |
| 4 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/soft-tissue | 200, JS shell, no definition text |
| 5 | https://seer.cancer.gov/statfacts/html/soft.html | 200, 92,217 B, used |
| 6 | https://www.cancer.gov/types/soft-tissue-sarcoma | 200, 41,059 B, scanned for images, not cited |
| 7 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/soft-tissue-sarcoma | 200, used |
| 8 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/soft-tissue | 200, fetched, not cited |
| 9 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/lymph-vessel | 200, used |
| 10 | https://www.cancer.gov/types/soft-tissue-sarcoma/patient/child-soft-tissue-treatment-pdq | 200, 165,461 B, used |
| 11 | https://visualsonline.cancer.gov/search.cfm?searchText=soft%20tissue%20sarcoma | **Unreachable** (curl status 000) |
| 12 | https://visualsonline.cancer.gov/ | **Unreachable** (curl status 000, 30 s timeout) |
| 13 | https://www.cancer.gov/policies/copyright-reuse | 200, 34,509 B, used |
| 14 | PubMed esearch: `"soft tissue sarcoma"[ti] AND review[pt] AND "1%"[tiab] AND (malignancies[tiab] OR cancers[tiab])` | 43 hits, top 15 IDs taken |
| 15 | PubMed efetch (abstracts): 43044015, 42192903, 40366309, 40289241, 40075674, 39216184, 38234385, 37819711, 36738505, 36326232, 35258792, 34238508, 34207243, 34107450, 34023166 | 200. All 14 returned records are tagged Review / Systematic Review. 43044015 appeared in esearch but no record came back from efetch. |
| 16 | Bookshelf esearch: `soft tissue sarcoma statpearls` (db=books) | 791 hits, no record fetched |
| 17 | https://nci-media.cancer.gov/pdq/media/images/770049.jpg and 770049-750.jpg | 200, metadata/hash only (not viewed) |

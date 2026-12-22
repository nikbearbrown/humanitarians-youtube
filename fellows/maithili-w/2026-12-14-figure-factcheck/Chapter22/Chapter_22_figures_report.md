# Chapter 22 (Radiation Oncology): figure fact-check report

- **Date:** 2026-12-17
- **Inputs (read only, not edited):** `Chapter_22_figures_inventory.md`, `Chapter_22_figures_blind_descriptions.md`, `images/21-2-1.jpg`
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| Figure 22.3.1 (`21-2-1.jpg`) | **Needs review** | Caption and description match, with no conflict. But (1) the blind description flags visual problems: oversized feet, compressed legs, an unclear arm on the clinician, and blank label-like marks. (2) Two caption claims are **Not found**: "simple single-field treatments" and the "NIH Medical Arts" credit. (3) cancer.gov uses a **different version** of this illustration: the same machine and clinician, but the patient is drawn differently and the proportions look normal. So the provenance of the local file is unconfirmed. | [cancer.gov EBRT page](https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam); [cancer.gov Radiation Therapy page](https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy); NCI Dictionary [/def/external-beam-radiation-therapy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/external-beam-radiation-therapy), [/def/3-dimensional-conformal-radiation-therapy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/3-dimensional-conformal-radiation-therapy), [/def/intensity-modulated-radiation-therapy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/intensity-modulated-radiation-therapy); [NCI reuse policy](https://www.cancer.gov/policies/copyright-reuse); PMIDs 41775566, 34667842, 40459975, 42995144, 36377546, 15613799 |

---

## Figure 22.3.1: Patient Receiving External Radiation Therapy

**Caption (verbatim from inventory):**
> **Figure 22.3.1: Patient Receiving External Radiation Therapy:** External beam radiation therapy comes from a machine that aims radiation at the cancer. EBRT has evolved from simple single-field treatments to sophisticated computer-optimized delivery systems including 3D conformal radiation therapy, intensity-modulated radiation therapy, and volumetric modulated arc therapy.
> <small>Source: NIH Medical Arts, National Cancer Institute. Public domain.</small>

### 1. Image file check

| Item | Inventory | `images/` folder | Match? |
|---|---|---|---|
| File name and extension | `/images/21-2-1.jpg` (`public/images/21-2-1.jpg`) | `images/21-2-1.jpg` | **Yes.** Same name, same `.jpg` extension, same case. |
| Size | 163,333 bytes | 163,333 bytes | Yes |
| Format and dimensions | JPEG, JFIF 1.02, 1346×1155 | JPEG, JFIF 1.02, 1346×1155 (`file`) | Yes |

### 2. Caption compared with the blind description (by claim)

| # | Caption claim | In the description? | Notes |
|---|---|---|---|
| C1 | The figure shows a patient receiving external radiation therapy | **Shown** | The description shows a patient lying face-up on a treatment table, with the head and upper torso under the downward-facing head of a large gantry machine. |
| C2 | EBRT comes from a machine that aims radiation at the cancer | **Shown** (partly) | The description shows a large machine whose head points down at the patient. No beam or target is drawn. |
| C3 | EBRT has evolved from simple single-field treatments to sophisticated computer-optimized delivery systems | **Not shown** | This is a history claim. A single illustration does not try to show it. |
| C4 | These systems include 3D-CRT, IMRT and VMAT | **Not shown** | The figure has no labels and shows no specific technique. |
| C5 | Source: NIH Medical Arts, NCI. Public domain. | **Not shown** | The description found no text in the image. |

The description also mentions things the caption does not: the clinician with a handheld controller, the bare patient under a sheet, the floor disc or turntable, the screen and cabinet, and the table pedestal with a bellows cover.

**Classification: Match.** Nothing in the description conflicts with the caption. The visual claims (C1, C2) are shown. C3–C5 are text context that the image does not attempt to show.

### 3. Fact-check of caption claims

| # | Claim | Verdict | Source | Passage (exact, from fetched text) |
|---|---|---|---|---|
| C1 | Title: "Patient Receiving External Radiation Therapy" | **Supported (simplified)** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam (image alt text and long description https://www.cancer.gov/media/1115169/long-description) | Alt text: "Illustration of a patient receiving external radiation therapy". Long description: "Illustration of patient in external beam radiation therapy machine." On the same page: "The radiation therapist will leave the room just before your treatment begins." |
| C2 | EBRT comes from a machine that aims radiation at the cancer | **Supported** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam ; NCI Dictionary https://www.cancer.gov/publications/dictionaries/cancer-terms/def/external-beam-radiation-therapy | "External beam radiation therapy comes from a machine that aims radiation at your cancer." Dictionary: "A type of radiation therapy that uses a machine outside the body to send high-energy radiation beams toward the area of the body with cancer." |
| C3a | EBRT evolved **from simple single-field treatments** | **Not found** | PMID 41775566 (Caicedo-Martínez et al., *Int J Gynecol Cancer* 2026, Review); PMID 15613799 (Seong et al., *Korean J Hepatol* 2004, Review, English abstract) | The sources describe the starting point as 2-D, not single-field: "Technologic evolution from 2- to 3-dimensional conformal radiotherapy to intensity-modulated radiotherapy/volumetric arc therapy…" (41775566); "3-DCRT, is rapidly replacing the more conventional 2-D radiotherapy." (15613799). No allowed source says EBRT began as "single-field" treatment. |
| C3b | …**to sophisticated computer-optimized delivery systems** | **Supported** | PMID 15613799; PMID 36377546 (Mohan et al., *Med Phys* 2023, Review); NCI Dictionary https://www.cancer.gov/publications/dictionaries/cancer-terms/def/3-dimensional-conformal-radiation-therapy | "3-DCRT has evolved into a more sophisticated technology, intensity modulated radiotherapy (IMRT). In IMRT, with the powerful computer-aided optimization process, the radiation dose can be delivered to the target using highly complex isodose profiles." (15613799). "In IMRT, intensities of small segments or beamlets of multiple incident beams are optimized to produce the best approximation of desired dose distributions…" (36377546). 3D-CRT: "A procedure that uses a computer to create a 3-dimensional picture of the tumor." |
| C4a | The systems include 3D conformal radiation therapy | **Supported** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam | "Types of external beam radiation therapy include: 3-D conformal radiation therapy … 3-D conformal radiation therapy is a common type of external beam radiation therapy." |
| C4b | …intensity-modulated radiation therapy | **Supported** | Same page; NCI Dictionary https://www.cancer.gov/publications/dictionaries/cancer-terms/def/intensity-modulated-radiation-therapy | "IMRT is a type of 3-D conformal radiation therapy." Dictionary: "A type of 3-dimensional radiation therapy that uses computer-generated images to show the size and shape of the tumor. Thin beams of radiation of different intensities are aimed at the tumor from many angles." |
| C4c | …and volumetric modulated arc therapy, as part of the same sequence of development | **Supported** | PMID 34667842 (Buciuman et al., *Laryngoscope Investig Otolaryngol* 2021, Review); PMID 40459975 (Patel et al., *Cancer J* 2025, Review); PMID 42995144 (Maemoto et al., *J Obstet Gynaecol Res* 2026, Review); PMID 41775566 | "Radiotherapy for head and neck cancer (HNC) has evolved rapidly in the past decades from conformal three-dimensional technique (3D-CRT) to intensity-modulated radiotherapy (IMRT) and volumetric-modulated arc therapy (VMAT)." (34667842). "Radiation techniques have evolved considerably from 3D conformal radiotherapy (3D CRT) to the now widely used intensity-modulated radiotherapy (IMRT) and volumetric modulated arc radiotherapy (VMAT)." (40459975). "In external beam radiotherapy, conventional techniques incorporating central shielding are increasingly being replaced by intensity-modulated radiotherapy (IMRT) and volumetric-modulated arc therapy (VMAT)." (42995144). Note: these reviews are site-specific (head and neck, oropharynx, cervix). No general allowed source covering VMAT was reachable (see Method limits). |
| C5a | Source: National Cancer Institute | **Supported (simplified)** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam | Figure caption on cancer.gov: "External beam radiation therapy comes from a machine that aims radiation at your cancer. Credit: National Cancer Institute". **However, the cancer.gov image is a different version of the illustration** (see note below). It is not a byte copy of `21-2-1.jpg`, so the credit is confirmed for NCI's version only. |
| C5b | Source: **NIH Medical Arts** | **Not found** | — | cancer.gov credits only "National Cancer Institute". NCI Visuals Online, which might list the artist, could not be reached (DNS failure). |
| C5c | Public domain | **Supported (simplified)** | https://www.cancer.gov/policies/copyright-reuse | "Graphics explicitly credited to NCI are copyright-free and may be used without our permission. Please credit the National Cancer Institute as the source." NCI says "copyright-free", not "public domain". This applies only if the local version is NCI-credited (C5a). |

C1 note: the illustration shows the therapist at the table, which is the positioning step. NCI says the therapist leaves the room before treatment begins. NCI gives its own version of this drawing the same title ("patient receiving external radiation therapy"), so this is a simplification, not an error.

### 4. Fact-check of things the description shows but the caption does not mention

| # | Description item | Verdict | Source | Passage |
|---|---|---|---|---|
| D1 | A large machine with a head over the patient, not touching them | **Supported** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy | "The machine is large and may be noisy. It does not touch you, but can move around you, sending radiation to a part of your body from many directions." |
| D2 | The patient lies face-up on a treatment table | **Supported** | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam | "Depending on where your cancer is, you will either lie down on a treatment table or sit in a special chair." |
| D3 | A clinician stands beside the patient holding a handheld device | **Supported (simplified)** | Same page | "The radiation therapist will use the dots on your skin and body mold or face mask, if you have one, to help place you in the right position." / "The radiation therapist will leave the room just before your treatment begins." The scene fits patient setup. During the beam itself, the therapist would be outside the room. No allowed source mentions a handheld controller. |
| D4 | No head support or immobilization is visible | **Supported (simplified)** (as a drawing choice) | Same page | NCI describes optional immobilization: "body mold or face mask, if you have one". A mask is not always used, so leaving it out is not wrong. |
| D5 | A circular floor disc or turntable, a screen or window, a cabinet, and a bellows-covered pedestal | **Not found** | — | The description reports appearance only, with no labels. No allowed source fetched describes these parts. Each part is an appearance note, not a factual claim. |

### 5. Garbled text and visual problems (from the blind description)

- **No text in the image.** Small label-like rectangles on the cabinet and the table pedestal are blank or unreadable.
- **Body proportions:** the feet look oversized, and the covered torso and legs look too short.
- **Clinician's pose:** only one arm is clearly drawn, so the pose is unclear.
- **No head support:** noted only as an observation. See D4.
- **Machine parts are unlabeled.**

**Provenance note.** cancer.gov uses this illustration on its EBRT page (`https://www.cancer.gov/media/1115169`, 610×524 JPEG, SHA-1 `00c315e8…`). The local file is 1346×1155, SHA-1 `3d5ba2e9…`. I opened both images to compare them. This check is separate from the blind description. The machine, the clinician and the layout are the same. The patient is not: in the cancer.gov version the patient has hair, wears a blue gown and white socks, and has normal proportions. In the local version the patient is bald, lies under a white sheet, and has bare, oversized feet. The cancer.gov version avoids the proportion problem the blind description flagged. Editors may want to use NCI's current version or confirm where the local file came from.

### 6. Figure verdict: **Needs review**

- Compared with the description: **Match**, with no conflict.
- The description reports visual problems (proportions, pose, blank label marks), so neither Pass nor Pass (simplified) applies.
- Not every claim is Supported. C3a ("simple single-field") and C5b ("NIH Medical Arts") are **Not found**.
- Suggested fixes: change "simple single-field treatments" to wording the sources support, such as "two-dimensional (2D) treatments". Change the credit to "National Cancer Institute", or verify "NIH Medical Arts". Consider replacing the image with the current cancer.gov version.

---

## Chapter-level notes (from the inventory)

- Chapter 22 has **exactly one figure**, Figure 22.3.1. It is byte-identical on `main` (`c88475d`) and on `origin/development` (`109bd5c`).
- **The figure is never referred to in the body text.** "Figure 22.3.1" appears only in its own caption.
- **No numbering gaps, duplicate numbers or dangling references.**
- The filename `21-2-1.jpg` still uses the old Chapter 21 numbering. This is cosmetic, and the path resolves.
- The caption describes EBRT in general but sits inside the 3D-CRT sub-block of section 22.3.1. The inventory considers this acceptable.
- On `main`, the body text of `3_Types_of_Radiation_Therapy.mdx` still contains mojibake (e.g. `â€”` on line 16). It is fixed on `origin/development` by `45cff15`. The caption lines are unaffected.
- No radiation-oncology figure was lost in any merge (`dba47eb`, `d69fbd8`, or any of the 66 merges checked) or in any commit.
- The chemo-era figures moved to Chapter 23. The old Radiopharmaceuticals figure (`22-6-2.jpg`) was deleted from Chapter 22. It is now an orphan file, byte-identical to `24-9-5b.jpg`, which Chapter 25 uses as Figure 25.6.
- Possible improvement: section 22.3.5 Systemic Radioisotope Therapy has no figure. The Radiopharmaceuticals image would fit there, but it would duplicate Figure 25.6. The editors should decide.
- The 2026-12-10 Ch22 text and fact-check commits are on `origin/development` but not yet on `main`.

---

## Method limits

### Models
- **Blind description:** Claude Opus 5.5 (`claude-opus-5-5`), as stated in the description file.
- **Inventory:** the file does not name a model.
- **This report:** Claude Opus 5.5 (`claude-opus-5-5`) ran every step: reading the inputs, the file check, the claim comparison, all fetches and queries, the image provenance comparison, and the writing. No subagents were used.

### How pages were fetched
All pages were fetched with `curl` as raw HTML or XML, with no summarizing tool. Tags were stripped with a local Python script, and the quotes above are copied from that text. The NCI Dictionary `/def/` pages return only a JavaScript shell when fetched without a browser ("You need to enable JavaScript to run this app."). So the definition text was fetched from NCI's own glossary API on cancer.gov (`webapis.cancer.gov`), using the same term slugs. The `/def/` URLs are cited as the public pages.

### Access log

| # | Site or query | Result |
|---|---|---|
| 1 | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy/external-beam | 200. Text used. Page shows "Reviewed: May 15, 2025". |
| 2 | https://www.cancer.gov/about-cancer/treatment/types/radiation-therapy | 200. Text used. |
| 3 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/external-beam-radiation-therapy | 200, but JavaScript shell only, no definition text |
| 4 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/3-dimensional-conformal-radiation-therapy | 200, JavaScript shell only |
| 5 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/intensity-modulated-radiation-therapy | 200, JavaScript shell only |
| 6 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/linear-accelerator | 200, JavaScript shell only. Not cited. |
| 7 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/external-beam-radiation-therapy | 200. Definition used. |
| 8 | …/Patient/en/3-dimensional-conformal-radiation-therapy | 200. Definition used. |
| 9 | …/Patient/en/intensity-modulated-radiation-therapy | 200. Definition used. |
| 10 | …/Patient/en/linear-accelerator | 200. Fetched, not needed for any verdict. |
| 11 | …/Patient/en/volumetric-modulated-arc-therapy | **404.** The NCI Dictionary has no VMAT entry under this slug. |
| 12 | https://www.cancer.gov/media/1115169/long-description | 200. Long description used. |
| 13 | https://www.cancer.gov/media/1115169 | 200. JPEG image, 610×524, used for the provenance comparison. |
| 14 | https://www.cancer.gov/policies/copyright-reuse | 200. Text used. |
| 15 | https://visualsonline.cancer.gov/search.cfm?searchterm=external+radiation+therapy | **Unreachable.** curl exit 6 (could not resolve host). |
| 16 | https://visualsonline.cancer.gov/ (2 tries) | **Unreachable.** curl exit 6. |
| 17 | NCBI E-utilities esearch, PubMed: `("volumetric modulated arc therapy"[ti] OR VMAT[ti]) AND review[pt]` | 12 results listed. None used: the results were site-specific or unrelated (VMAT-2 transporter). |
| 18 | E-utilities esearch, PubMed: evolution/history/advances + radiotherapy + IMRT + VMAT + review[pt] | 12 results listed |
| 19 | E-utilities esearch and esummary, Bookshelf: `"volumetric modulated arc therapy" AND "intensity-modulated"` and three StatPearls queries | Candidate chapters found (NBK621194, NBK613284, NBK564358, NBK459267, among others) |
| 20 | https://www.ncbi.nlm.nih.gov/books/NBK621194/, /NBK613284/, /NBK564358/, /NBK459267/ | **Blocked.** Each returned a reCAPTCHA page ("Checking your browser"). No Bookshelf text was used. |
| 21 | E-utilities esearch and efetch, PubMed: review[pt] + VMAT + IMRT + (2D/3D-CRT/conventional) + (evolution/history/advances) | 14 abstracts fetched and searched |
| 22 | E-utilities esearch and efetch, PubMed: review[pt] + IMRT + (inverse planning/optimization) + (history/evolution/2D) | 14 abstracts fetched and searched |
| 23 | E-utilities esearch and efetch, PubMed: review[pt] + (single field/single beam/parallel-opposed) + radiotherapy + (IMRT/conformal) | 10 abstracts fetched. **None supports "single-field" as EBRT's starting point.** |
| 24 | E-utilities efetch, PubMed: PMIDs 41775566, 36377546, 15613799, 34667842, 40459975, 42995144 | Full abstracts and publication types fetched. All are tagged "Review". 15613799 is in Korean with an English abstract, and only the English abstract was used. |

- **Web searches:** none. No WebSearch tool was used. Candidate sources were found only through NCBI E-utilities queries and cancer.gov URLs.
- **NCBI Gene:** not queried. No gene claims were involved.
- **PubMed evidence is abstract-only.** Full texts were not fetched.
- **Coverage gap:** no general, non-site-specific allowed source for VMAT could be read. The NCI Dictionary has no VMAT entry, and Bookshelf was blocked. The VMAT verdict rests on site-specific review abstracts.

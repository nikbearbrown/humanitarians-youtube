# Chapter 27 — Figure Inventory and Audit

**Chapter:** 27. Gene Therapy and Oncolytic Virotherapy
**Source:** `content/docs/Chapter27/` (branch `main`, HEAD `c88475d`)
**Audit date:** 2026-12-16
**Method:** text/MDX and git history only. No image file was opened or viewed; file type and size were read from filesystem metadata and file headers.

---

## 1. Summary

| | |
|---|---|
| Figures in the chapter | 4 |
| Image files referenced | 4 (all distinct) |
| Referenced files that exist under `public/` | 4 / 4 |
| Referenced files that are real, non-stub images | 4 / 4 |
| Sections with no figure | 27.1, 27.5, 27.6, 27.7 (4 of 7) |
| Duplicate figure numbers | none |
| Text references to a non-existent figure | none |
| Figures never referred to in the body text | **all 4** |
| Repeated / near-duplicate captions | none |
| Figures lost in a merge | none (see §6) |

---

## 2. Figures in order

### Figure 27.2.1

* **Figure number as written:** `Figure 27.2.1`
* **Image path in the .mdx:** `/images/27-2-2.png`
* **File under `public/`:** `public/images/27-2-2.png` — **exists**, tracked in git. PNG, 2048 × 2048, 8-bit RGBA, non-interlaced, 6,218,638 bytes. Real image, not a stub.
* **File / section:** `content/docs/Chapter27/2_Principles_of_Gene_Therapy_for_Cancer.mdx`, lines 54–57 — end of section **27.2.2 Therapeutic Mechanisms**, after the "Antisense and RNA Interference" block.
* **`alt` text:** `Suicide Gene Therapy: HSV-tk / Ganciclovir Prodrug System`
* **Caption (full text):**
  > **Figure 27.2.1: Suicide Gene Therapy — HSV-tk / Ganciclovir Prodrug System:** Suicide gene therapy achieves tumor-selective cell killing through a three-component enzymatic prodrug system. In Step 1, a viral vector delivers the herpes simplex virus thymidine kinase (HSV-tk) gene to the cancer cell nucleus, where it is transcribed and translated. In Step 2, HSV-tk enzyme accumulates in the cytoplasm — an enzyme absent from normal human cells. In Step 3, the prodrug ganciclovir, systemically non-toxic in its unmodified form, enters the transduced cell. In Step 4, HSV-tk phosphorylates ganciclovir into a toxic monophosphate metabolite, which is further phosphorylated by cellular kinases into a triphosphate form. In Step 5, the toxic metabolite is incorporated into replicating DNA during S-phase, causing chain termination and blocking DNA synthesis. In Step 6, accumulated DNA damage triggers tumor cell death. Selectivity arises because only HSV-tk-transduced tumor cells can activate the prodrug — surrounding normal cells lacking the enzyme remain unaffected. An additional bystander effect extends killing to adjacent non-transduced tumor cells through gap-junction transfer of the toxic metabolite.
* **Source line in caption:** none.
* **References to "27.2.1" in the chapter text:** none anywhere in Chapter 27. The only occurrence of the string is in the caption itself (`2_Principles_of_Gene_Therapy_for_Cancer.mdx:57`). The figure is placed directly under the related "Suicide Gene Therapy" prose but is never called out.

---

### Figure 27.3.1

* **Figure number as written:** `Figure 27.3.1`
* **Image path in the .mdx:** `/images/26-2-1.jpg`
* **File under `public/`:** `public/images/26-2-1.jpg` — **exists**, tracked in git. JPEG (JFIF 1.01, Exif), 467 × 466, baseline, 3 components, 299,396 bytes. Real image, not a stub.
* **File / section:** `content/docs/Chapter27/3_Gene_Editing_Technologies.mdx`, lines 25–29 — section **27.3.1 CRISPR/Cas9 System**, after "Cancer-Specific Applications" and before "Current Clinical Development".
* **`alt` text:** `Self-Driven Probiotic-CRISPR/Cas9 Nanosystem`
* **Caption (full text):**
  > **Figure 27.3.1: Self-Driven Probiotic-CRISPR/Cas9 Nanosystem:** Elemental mapping of transmission electron microscopy images of a probiotic-CRISPR/Cas9 nanosystem. This system uses a Lactobacillus rhamnosus delivery vector to efficiently deliver the CRISPR-Cas9 nanosystem for gene knockdown in order to amplify immunogenic cell death and reverse tumor immunosuppression in lung metastasis.
  > <small>Source: National Cancer Institute (NCI)</small>
* **References to "27.3.1" in the chapter text:** none. Only occurrence is the caption (`3_Gene_Editing_Technologies.mdx:28`).
* **Note:** the file name `26-2-1.jpg` follows the Chapter 26 convention, not Chapter 27's. It is used **only** here; nothing in `content/docs/Chapter26/` references it. Legacy name from the pre-audit renumbering (see §6), cosmetic only — the path resolves.

---

### Figure 27.4.1

* **Figure number as written:** `Figure 27.4.1`
* **Image path in the .mdx:** `/images/27-4-1.png`
* **File under `public/`:** `public/images/27-4-1.png` — **exists**, tracked in git. PNG, 2048 × 2048, 8-bit RGB, non-interlaced, 2,957,089 bytes. Real image, not a stub.
* **File / section:** `content/docs/Chapter27/4_Viral_Vectors_Mechanisms_and_Safety.mdx`, lines 7–10 — chapter-opening position, after the intro paragraph and **before** section 27.4.1 Retroviral Vectors. (The figure number matches the section it precedes rather than the one it sits in; it is effectively a section-opener for the whole 27.4 group.)
* **`alt` text:** `Viral Vector Comparison: Retrovirus vs Adenovirus vs AAV`
* **Caption (full text):**
  > **Figure 27.4.1: Viral Vector Comparison — Retrovirus vs. Adenovirus vs. AAV:** Retroviral, adenoviral, and adeno-associated viral (AAV) vectors differ across four clinically critical properties that determine their suitability for specific therapeutic applications. Cell tropism: retroviruses transduce only actively dividing cells, limiting their use to rapidly proliferating tumors, while adenoviruses and AAV infect both dividing and non-dividing cells, broadening their applicability. Genome integration: retroviruses stably integrate into the host genome, providing durable gene expression but carrying risk of insertional mutagenesis; adenoviruses remain episomal and are lost over cell divisions; AAV persists predominantly episomally with limited site-specific integration. Immunogenicity: adenoviruses provoke strong innate and adaptive immune responses that can limit repeated dosing and cause inflammatory complications; retroviruses elicit moderate immune activation; AAV is the least immunogenic, supporting its use in in vivo delivery applications. Insert capacity: AAV accommodates approximately 4 kb of therapeutic DNA, restricting its use to smaller gene payloads, while adenoviruses accommodate up to 36 kb, enabling delivery of larger or multiple therapeutic sequences.
* **Source line in caption:** none.
* **References to "27.4.1" in the chapter text:** none. Only occurrence is the caption (`4_Viral_Vectors_Mechanisms_and_Safety.mdx:10`).
* **Content note (not a figure defect, worth a fact-check pass):** the caption gives adenoviral insert capacity as "up to 36 kb", while the body text of 27.4.2 in the same file (line 37) says "Large cloning capacity (up to 8.5 kb of foreign DNA)". 36 kb is the gutless/helper-dependent figure, 8.5 kb the first-generation E1/E3-deleted figure; as written the caption and the body appear to contradict each other.

---

### Figure 27.4.2

* **Figure number as written:** `Figure 27.4.2`
* **Image path in the .mdx:** `/images/26-3-4.jpg`
* **File under `public/`:** `public/images/26-3-4.jpg` — **exists**, tracked in git. JPEG (JFIF 1.02, Photoshop APP13), 1337 × 900, baseline, 1 component (greyscale), 501,303 bytes. Real image, not a stub.
* **File / section:** `content/docs/Chapter27/4_Viral_Vectors_Mechanisms_and_Safety.mdx`, lines 65–69 — section **27.4.4 Herpes Simplex Virus (HSV) Vectors**, after "Vector Design" and before "Helper-Dependent and Independent Systems".
* **`alt` text:** `HHV-6 Electron Micrograph`
* **Caption (full text):**
  > **Figure 27.4.2: HHV-6 Electron Micrograph:** An electron micrograph of HHV-6 (human herpes virus-6) with a labeled insert of the mature virus particle. The HHV-6 is a double-stranded DNA virus of the herpes family. The characteristic "owl's eye" appearance of the virus particles is typical of the herpes family.
  > <small>Source: Bernard Kramarsky / NIH National Cancer Institute</small>
* **References to "27.4.2" in the chapter text:** none. Only occurrence is the caption (`4_Viral_Vectors_Mechanisms_and_Safety.mdx:68`).
* **Notes:** (a) file name `26-3-4.jpg` again follows the Chapter 26 convention; it is used only here and by nothing in Chapter 26. (b) The figure illustrates **HHV-6**, while the section it sits in is about **HSV-1** vectors — a different herpesvirus. The caption does not bridge the two, so the figure is only loosely relevant to its section. Flagged for editorial review, not a broken reference.

---

## 3. Numbering gaps and duplicates

Figure numbers present, in document order: **27.2.1, 27.3.1, 27.4.1, 27.4.2**.

* **Duplicates:** none. Each number appears exactly once in the chapter.
* **Within-section sequences:** complete and gapless — 27.2 has .1; 27.3 has .1; 27.4 has .1 and .2 in that order.
* **Section-level gaps:** no figures at all in sections **27.1** (Introduction), **27.5** (Oncolytic Virotherapy), **27.6** (Current Trials and Clinical Use), **27.7** (Summary). This is a gap in coverage, not a numbering error — the scheme is Chapter.Section.Number, so a section with no figure produces no gap in any sequence. 27.5 is the most noticeable omission: it is a long mechanism-heavy section (ONYX-015, G207, reovirus, transcriptional targeting) with no illustration.
* **Document order vs numbering:** consistent. Numbers ascend monotonically through the chapter.
* **Placement caveat:** Figure 27.4.1 sits *above* the `## 27.4.1` heading rather than inside that subsection. The number is still correct under the scheme, but the figure is in practice a header image for all of 27.4.

## 4. Text references to figures

**Every figure in Chapter 27 is uncited in the prose.** A case-insensitive sweep for `fig`/`figure` followed by a number across all seven `.mdx` files and `meta.json` returns exactly four hits, and all four are the caption lines themselves:

| Hit | File:line | Kind |
|---|---|---|
| Figure 27.2.1 | `2_Principles_of_Gene_Therapy_for_Cancer.mdx:57` | caption |
| Figure 27.3.1 | `3_Gene_Editing_Technologies.mdx:28` | caption |
| Figure 27.4.1 | `4_Viral_Vectors_Mechanisms_and_Safety.mdx:10` | caption |
| Figure 27.4.2 | `4_Viral_Vectors_Mechanisms_and_Safety.mdx:68` | caption |

* **Text references to figures that don't exist:** **none.** There is no "see Figure X", "shown in Figure X", "(Fig. X)" anywhere in the chapter, so there is nothing that could dangle.
* **Figures never referred to in the text:** **all four (27.2.1, 27.3.1, 27.4.1, 27.4.2).** Each is placed next to topically related prose but is never named by the surrounding text.

## 5. Repeated or near-duplicate captions

**None.** The four captions are entirely distinct in subject (prodrug suicide-gene mechanism; CRISPR probiotic nanosystem TEM; vector comparison; HHV-6 micrograph), wording and length. No shared opening sentences, no recycled source lines. The two NCI-sourced captions (27.3.1, 27.4.2) share only the `<small>Source: …</small>` pattern, with different credits.

All four follow one house style: `<div align="center">` + `<img … width="80%"/>` + a justified `<p>` holding `<em><strong>Figure N: Title:</strong> body</em>`. Formatting is internally consistent across the chapter; all four use `width="80%"`.

## 6. History: were any figures lost in a merge or a deletion commit?

**Short answer: no figure was lost from this chapter in any merge, including `dba47eb` and `d69fbd8`. The six images that disappear from the `content/docs/Chapter27/` path in mid-2026 belong to a different chapter's content that was moved to Chapter 28, and all six are still live there.**

### What happened

Before the 2026 audit, `content/docs/Chapter27/` held the **nanomedicine** chapter (`0_Introduction.mdx`, `1_Nanoparticles_for_Drug_Delivery.mdx`, `2_Nanomaterials_for_Imaging_and_Diagnosis.mdx`, `3_Theranostics_and_Multifunctional_Platforms.mdx`, `4_Emerging_Technologies_And_Future_Directions.mdx`, `5_Conclusion.mdx`) with six figures, then numbered Figure 27.1 – 27.6:

| Old number | Image | Where it lives today |
|---|---|---|
| Figure 27.1 Enhanced permeability and retention effect | `/images/27-1-1.svg` | `Chapter28/2_Nanoparticles_for_Drug_Delivery.mdx:11` |
| Figure 27.2 Liposomal drug delivery systems | `/images/27-1-2.jpg` | `Chapter28/2_Nanoparticles_for_Drug_Delivery.mdx:44` |
| Figure 27.3 Micelle formation | `/images/27-1-2-2.svg` | `Chapter28/2_Nanoparticles_for_Drug_Delivery.mdx:82` |
| Figure 27.4 Gold nanoparticles | `/images/27-1-2-3.jpg` | `Chapter28/2_Nanoparticles_for_Drug_Delivery.mdx:131` |
| Figure 27.5 The Blood-Brain Barrier | `/images/27-1-4.jpg` | `Chapter28/3_Clinical_Translation_and_Drug_Resistance.mdx:101` |
| Figure 27.6 Carbon-Coated FeCo Nanoparticles | `/images/27-3-2.jpg` | `Chapter28/5_Theranostics_and_Multifunctional_Platforms.mdx:69` |

The content was renumbered to Chapter 28 and the slot renumbered 27 was refilled with the present gene-therapy chapter. The six image files are all still present under `public/images/` and still referenced — nothing orphaned, nothing deleted.

### Commit-by-commit

* **`cf58e45` (2025-10-08)** — adds the six nanomedicine figures to Chapter 27.
* **`203679a` (2026-02-20)** / **`1a0a585` (2026-02-27)** — image paths move `/images/chapter27/<f>` → `/images/<f>` and back-and-forth; path-only churn, no figure added or lost.
* **`a9c2b88` (2026-06-27) "chapter 27 audit"** — on branch `audit2026`; touches the same six figure blocks, net zero.
* **`47dacbd` (2026-06-29) "audit restructuring"** — the one ordinary commit that **removes image references** from the Chapter 27 path: it deletes all six nanomedicine `<img>`+caption blocks and adds the two current reused figures (`26-2-1.jpg` as Figure 27.1, `26-3-4.jpg` as Figure 27.2). This is the chapter-swap commit, not a loss: the deleted content reappears under `content/docs/Chapter28/`.
* **`dba47eb` (2026-07-03) "Merge remote-tracking branch 'origin/audit2026' into development"** — **no figure lost.** The −6/+2 that shows against the `development`-side parent (`e1b0ac5`) is purely the merge bringing `47dacbd` in. There is no additional deletion introduced by the merge resolution itself, and no figure present on either parent is missing from the result.
* **`1c470bc` (2026-07-09)**, **`64ae43d` (2026-07-09)**, **`57e9db8` (2026-07-15)** — the same audit changeset propagating to other branches / to `main`. Same −6/+2 against the pre-audit parent; no further loss.
* **`d25c3c9` / `3ea99bd` (2026-08-18)** — **add** Figure 27.2.1 (`27-2-2.png`) and Figure 27.4.1 (`27-4-1.png`); figure count goes 2 → 4.
* **`f22e9fa` (2026-08-18) "Merge pull request #39 from Medhavy/visual-edits"** — brings those two additions in; no loss.
* **`dd05398` (2026-08-19) "Renumber figures, videos and tables to Chapter.Section.Number format"** + **`241550a`** — Figure 27.1 → 27.3.1 and Figure 27.2 → 27.4.2. Caption-text renumbering only; no `<img>` line touched.
* **`d69fbd8` (2026-09-17) "Merge branch 'development' into visual-edits"** — **no figure lost.** The only Chapter 27 figure change against the `visual-edits`-side parent (`d3e03d6`) is the caption renumber `Figure 27.1:` → `Figure 27.3.1:`, carried in from `dd05398`. No `<img>` tag added or removed, count unchanged at 4.
* **`7094ac0` (2026-08-20)**, **`618b32e` (2026-09-30)** — further merges of the same work across branches; each shows the +2 additions and the renumbers against the lagging parent, never a net deletion.
* **`a3c035b` … `48ea0da` (2026-10-17 → 2026-12-10)** — eight fact-check / typography commits (em dashes, primes, ONYX-015 p53 claim, dollar signs, mojibake, BOM strip). **None touches an `<img>` tag or a figure number.**

### Cross-check

Comparing `main` (HEAD `c88475d`) against `origin/development` for `content/docs/Chapter27/` shows **no difference in any `<img>` line or any `Figure 27.…` line** — the two branches agree on all four figures, so nothing is stranded on an unmerged branch. (`origin/development` does carry one later text-only commit, `48ea0da`, "repair mojibake and strip byte-order marks", which is not yet on `main` and does not affect figures. The chapter's `.mdx` files on `main` still begin with a UTF-8 BOM.)

## 7. Issues to act on

Ranked, highest value first. All editorial — nothing is broken at build time.

1. **No figure is cited in the prose (all 4).** Add "see Figure 27.x.y" call-outs, or at minimum a parenthetical in the paragraph each figure illustrates. This is the only finding that affects every figure in the chapter.
2. **Figure 27.4.2 shows HHV-6 in a section about HSV-1 vectors.** Either replace with an HSV-1 image or extend the caption to explain why a related herpesvirus is shown.
3. **Caption / body contradiction on adenoviral capacity**: Figure 27.4.1's caption says "up to 36 kb"; `4_Viral_Vectors_Mechanisms_and_Safety.mdx:37` says "up to 8.5 kb". Reconcile (gutless vs first-generation vector).
4. **Sections 27.5, 27.6 and 27.7 have no figures**; 27.5 in particular would carry a diagram well (ONYX-015 / p53 selectivity, or the Ras–reovirus axis).
5. **Two images carry Chapter 26 file names** (`26-2-1.jpg`, `26-3-4.jpg`) while being used only in Chapter 27 and nowhere in Chapter 26. Cosmetic; renaming would touch `public/` and both `.mdx` files.
6. **Figure 27.4.1 sits above the `## 27.4.1` heading.** Consider renumbering it as a chapter-opening figure or moving it inside 27.4.1.

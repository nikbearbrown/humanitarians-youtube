# Chapter 16 — Figure Inventory

- **Repo:** medhavi-cancer, branch `main` @ `c88475d` (working tree clean)
- **Scope:** `content/docs/Chapter16/*.mdx` (7 files) and `public/images/`
- **Date:** 2026-11-22
- **Method:** Read the .mdx source and git history only. No image files were opened or viewed.

## Summary

| | Count |
|---|---|
| Figure numbers (captions) | 18 |
| `<img>` tags | 19 (Figure 16.6.1 has two images side by side) |
| Image files that exist | 18 of 19 |
| **Broken image paths** | **1** (`/images/16-4-3.png`, Figure 16.4.2) |
| In-text references to any figure | **0** |
| Figures lost in merge dba47eb | **0** |

The chapter numbers figures by section (`16.<section>.<n>`). Every figure's section number matches the file it is in.

---

## Figure-by-figure inventory

Columns: figure number as written · image path in the .mdx · file under `public/` and whether it exists · file:line · section / subsection · text references.

### Figure 16.1.1 — How Does the Immune System Interact with Cancer?
- **Image path:** `/images/16-0-1.jpg`
- **public file:** `public/images/16-0-1.jpg` — **exists**
- **Location:** `1_Introduction.mdx:12` (caption at line 14) — section *16.1 Introduction to Tumor Immunology › ## Introduction*
- **Caption:** "Figure 16.1.1: How Does the Immune System Interact with Cancer? Immune system cells can detect and attack cancer cells. But some cancer cells avoid detection or thwart an attack. Some cancer treatments can help the immune system better detect and kill cancer cells. Source: NIH National Cancer Institute"
- **Text references:** none

### Figure 16.2.1 — Anti-Tumor Immune Response
- **Image path:** `/images/16-1-0.jpg`
- **public file:** `public/images/16-1-0.jpg` — **exists**
- **Location:** `2_Immune_Surveillance_and_Escape.mdx:8` (caption line 10) — section *16.2 Immune Surveillance and Escape*, placed after the page title and before the first `##` heading (16.2.1)
- **Caption:** "Figure 16.2.1: Anti-Tumor Immune Response: Using a novel imaging technique called transparent tumor tomography that three-dimensionally visualizes the tumor microenvironment at a single cell resolution, researchers obtained this image from a mouse model for HER2-positive breast cancer. Shown are cytotoxic T cells (CD3 in yellow; CD8 in red; CD31 in blue) attacking the tumor after treatment with radiation and a PD-L1 immune checkpoint blockade therapy. Source: Steve Seung-Young Lee / NIH National Cancer Institute"
- **Text references:** none

### Figure 16.2.2 — Cancer Immunotherapy
- **Image path:** `/images/16-1-1.jpg`
- **public file:** `public/images/16-1-1.jpg` — **exists**
- **Location:** `2_Immune_Surveillance_and_Escape.mdx:20` (caption line 22) — *16.2.1 The Concept of Immune Surveillance › Historical Perspective and Theoretical Foundation*
- **Caption:** "Figure 16.2.2: Cancer Immunotherapy: Shown here is a pseudo-colored scanning electron micrograph of an oral squamous cancer cell (white) being attacked by two cytotoxic T cells (red), part of a natural immune response. Nanomedicine researchers are creating personalized cancer vaccines by loading neoantigens identified from the patient's tumor into nanoparticles. When presented with immune stimulants, this activates the patient's own immune system, leading to expansion of tumor-specific cytotoxic T cells. Source: Rita Elena Serda / NIH National Cancer Institute"
- **Text references:** none

### Figure 16.2.3 — MHC Class I Loss and the NK "Missing Self" Paradox
- **Image path:** `/images/16-2-3.png`
- **public file:** `public/images/16-2-3.png` — **exists**
- **Location:** `2_Immune_Surveillance_and_Escape.mdx:50` (caption line 52) — *16.2.2 Mechanisms of Tumor Immune Evasion › Tumor Cell-Intrinsic Escape Mechanisms*
- **Caption:** "Figure 16.2.3: MHC Class I Loss and the NK "Missing Self" Paradox: Consequences of MHC class I loss for tumor immune recognition. Tumor cells with normal MHC class I expression are recognized and killed by antigen-specific CD8+ cytotoxic T lymphocytes (CTLs). Tumor cells with complete loss of MHC class I become invisible to CTLs but are recognized by natural killer (NK) cells via "missing self" detection, triggering NK-mediated killing. Tumor cells with selective loss of specific MHC class I alleles can evade CTL clones specific for peptides presented by the lost allele while retaining sufficient overall MHC class I expression to avoid NK cell recognition — a more effective escape strategy termed "MHC downregulation escape.""
- **Text references:** none

### Figure 16.2.4 — Mechanisms of T-Cell Trafficking Impairment
- **Image path:** `/images/16-2-4.png`
- **public file:** `public/images/16-2-4.png` — **exists**
- **Location:** `2_Immune_Surveillance_and_Escape.mdx:59` (caption line 61) — *16.2.2 Mechanisms of Tumor Immune Evasion › Tumor Cell-Intrinsic Escape Mechanisms*
- **Caption:** "Figure 16.2.4: Mechanisms of T-Cell Trafficking Impairment: Mechanisms of tumor-mediated T-cell trafficking impairment. Tumor cells downregulate CXCR3 ligands (CXCL9, CXCL10, CXCL11) needed to recruit CD8+ T cells, and enzymatically cleave these chemokines into fragments that act as receptor antagonists, further blocking recruitment. VEGF produced by tumor cells reduces expression of adhesion molecules on tumor vascular endothelium, impairing T-cell extravasation into the tumor. T cells that do infiltrate encounter an immunosuppressive milieu of IL-10 and prostaglandin E2 (PGE2), which induces Fas ligand-mediated apoptosis of the infiltrating CD8+ T cells. Together these four mechanisms produce the immunologically "cold," non-inflamed tumor phenotype associated with poor checkpoint inhibitor response."
- **Text references:** none

### Figure 16.2.5 — T-Cell Exhaustion — Differentiation States and Functional Consequences
- **Image path:** `/images/16-2-5.png`
- **public file:** `public/images/16-2-5.png` — **exists**
- **Location:** `2_Immune_Surveillance_and_Escape.mdx:74` (caption line 76) — *16.2.3 Host-Mediated Immune Dysfunction › T-Cell Exhaustion: Molecular Mechanisms and Clinical Implications*
- **Caption:** "Figure 16.2.5: T-Cell Exhaustion — Differentiation States and Functional Consequences: T-cell exhaustion as a differentiation continuum with distinct functional and therapeutic implications. Under chronic antigen stimulation, effector T cells progressively acquire co-expression of inhibitory receptors (PD-1, LAG-3, TIM-3, 2B4, CD160, TIGIT) and an altered transcriptional program driven by NFAT, TOX, NR4A1, and IRF4. Progenitor exhausted T cells (Tpex) retain stem-like self-renewal capacity and residual effector function, and are the primary subset reinvigorated by checkpoint blockade therapy. Intermediate exhausted T cells retain partial cytolytic capacity. Terminally exhausted T cells (Ttex) show the most severe functional impairment and respond poorly to checkpoint blockade, representing a state current immunotherapies largely cannot reverse."
- **Text references:** none

### (Section 16.3 — Tumor Antigens and Neoantigens: no figures)

### Figure 16.4.1 — Killer T Cells Surround a Cancer Cell
- **Image path:** `/images/16-3-2.jpg`
- **public file:** `public/images/16-3-2.jpg` — **exists**
- **Location:** `4_Innate_and_Adaptive_Immune_Responses.mdx:38` (caption line 40) — *16.4.2 Adaptive Immune Responses to Cancer › T-Cell Mediated Immunity*
- **Caption:** "Figure 16.4.1: Killer T Cells Surround a Cancer Cell: Superresolution image of a group of killer T cells (green and red) surrounding a cancer cell (blue, center). When a killer T cell makes contact with a target cell, the killer cell attaches and spreads over the dangerous target. The killer cell then uses special chemicals housed in vesicles (red) to deliver the killing blow. Source: Alex Ritter, Jennifer Lippincott Schwartz, and Gillian Griffiths / NIH National Cancer Institute"
- **Text references:** none

### Figure 16.4.2 — T-Cell Activation — The Two-Signal Model ⚠️ BROKEN IMAGE
- **Image path:** `/images/16-4-3.png`
- **public file:** `public/images/16-4-3.png` — **DOES NOT EXIST**
  - `public/images/16-4-2.png` exists and is not used anywhere in `content/`. It was uploaded in `fb79211` ("Uploading Chapter 16-4 image", risa-samanta, 2026-08-18 12:51). Thirty-five seconds later, `224191e` added this `<img>` tag pointing to `16-4-3.png`. This is very likely a filename mismatch: the intended image is almost certainly `16-4-2.png`. Not visually confirmed, because images were not opened.
  - `public/images/16-4-3.jpg` (the hypoxia spheroid, Figure 16.5.3) has the same base name with a different extension. It is a separate image.
- **Location:** `4_Innate_and_Adaptive_Immune_Responses.mdx:54` (caption line 56) — *16.4.2 Adaptive Immune Responses to Cancer › T-Cell Activation Requirements*
- **Caption:** "Figure 16.4.2: T-Cell Activation — The Two-Signal Model: The two-signal model of T-cell activation. Signal 1 is delivered when a foreign peptide bound to an MHC molecule on an antigen-presenting cell engages the T-cell receptor (TCR) complex. Signal 2 is delivered independently when B7 co-stimulatory proteins (CD80, CD86) on the antigen-presenting cell engage CD28 on the T-cell surface. Both signals are required for full T-cell proliferation and differentiation into an effector cell; Signal 1 without Signal 2 can instead induce T-cell anergy, which normally helps prevent autoimmune attacks by self-reactive T cells that lack costimulatory signals."
- **Text references:** none

### Figure 16.4.3 — Dendritic Cell Engulfing T Cell
- **Image path:** `/images/16-3-3.jpg`
- **public file:** `public/images/16-3-3.jpg` — **exists**
- **Location:** `4_Innate_and_Adaptive_Immune_Responses.mdx:65` (caption line 67) — *16.4.3 The Role of Dendritic Cells › Antigen Presentation Function*
- **Caption:** "Figure 16.4.3: Dendritic Cell Engulfing T Cell: Artist's model of a dendritic cell engulfing an HIV-infected T cell. Based on three-dimensional focused ion beam scanning electron microscopy (FIB-SEM) data. Dendritic cells are essential antigen-presenting cells that bridge innate and adaptive immunity. Source: Donald Bliss (NLM), Sriram Subramaniam / NIH National Cancer Institute"
- **Text references:** none

### Figure 16.5.1 — Activation-Induced Cell Death and the "Fas Counter-Attack"
- **Image path:** `/images/16-5-2a.png`
- **public file:** `public/images/16-5-2a.png` — **exists**
- **Location:** `5_Tumor_Induced_Immune_Suppression.mdx:30` (caption line 32) — *16.5.2 Activation-Induced Cell Death (AICD) › Fas-FasL Pathway*
- **Caption:** "Figure 16.5.1: Activation-Induced Cell Death and the "Fas Counter-Attack": Activation-induced cell death (AICD) and tumor exploitation via the "Fas counter-attack." Under normal AICD, repeated T-cell receptor engagement upregulates FasL on activated T cells; FasL engagement of Fas on the same or neighboring T cells activates caspase-8 via the death-inducing signaling complex (DISC), triggering apoptosis as a physiological mechanism to limit T-cell responses. Th1 cells express substantially more FasL upon stimulation than Th2 cells, making Th1-dominant anti-tumor responses particularly vulnerable. Many tumor types exploit this same pathway through a "Fas counter-attack": constitutive tumor FasL expression induces apoptosis in Fas-expressing tumor-infiltrating lymphocytes, progressively depleting effector T cells at the tumor site while the tumor cells themselves resist Fas-mediated death via anti-apoptotic Bcl-2 family proteins."
- **Text references:** none

### Figure 16.5.2 — TRAIL Pathway and Tumor Resistance Mechanisms
- **Image path:** `/images/16-5-2b.png`
- **public file:** `public/images/16-5-2b.png` — **exists**
- **Location:** `5_Tumor_Induced_Immune_Suppression.mdx:39` (caption line 41) — *16.5.2 Activation-Induced Cell Death (AICD) › TRAIL Pathway and Resistance Mechanisms*
- **Caption:** "Figure 16.5.2: TRAIL Pathway and Tumor Resistance Mechanisms: TRAIL pathway signaling and tumor resistance mechanisms. TRAIL binding to signaling receptors DR4 or DR5 on tumor cells can trigger the extrinsic apoptotic cascade. Tumor cells resist this in three ways: upregulating anti-apoptotic proteins (Bcl-2, Bcl-xL) that block the intrinsic mitochondrial pathway downstream of death receptor activation; expressing decoy receptors (DcR1, DcR2) that structurally bind TRAIL without transducing an apoptotic signal, sequestering the ligand away from signaling receptors; and relying on the same Bcl-2 family proteins that confer TRAIL resistance to simultaneously resist Fas-mediated death — creating a selective asymmetry in which tumor cells can kill infiltrating lymphocytes via Fas counter-attack while remaining resistant to death-receptor-mediated killing themselves."
- **Text references:** none

### Figure 16.5.3 — Spheroids Cultured Under Hypoxia
- **Image path:** `/images/16-4-3.jpg`
- **public file:** `public/images/16-4-3.jpg` — **exists**
- **Location:** `5_Tumor_Induced_Immune_Suppression.mdx:58` (caption line 60) — *16.5.3 Metabolic Immunosuppression › Hypoxia and Acidification*
- **Caption:** "Figure 16.5.3: Spheroids Cultured Under Hypoxia: This image shows a cultured tumor spheroid in a state of hypoxia under 1 percent oxygen. Hypoxic areas of the spheroid are marked in green, with nuclear DAPI co-staining (blue). As tumors grow, they outpace the surrounding blood vessels' ability to provide enough oxygen, a state known as hypoxia. Rather than killing the tumor, however, hypoxia triggers changes in cancer cell metabolism that allow for the tumor's continuous growth and spread into nearby tissues. Source: Lei Jiang / NIH National Cancer Institute"
- **Text references:** none

### Figure 16.5.4 — Immune Checkpoint Inhibitor (PD-1)
- **Image path:** `/images/16-5-4-1.png`
- **public file:** `public/images/16-5-4-1.png` — **exists**
- **Location:** `5_Tumor_Induced_Immune_Suppression.mdx:72` (caption line 74) — *16.5.4 Checkpoint Inhibition and Immune Suppression › PD-1/PD-L1 Pathway*
- **Caption:** "Figure 16.5.4: Immune Checkpoint Inhibitor (PD-1): Checkpoint proteins, such as PD-L1 on tumor cells and PD-1 on T cells, help keep immune responses in check. The binding of PD-L1 to PD-1 keeps T cells from killing tumor cells in the body (left panel). Blocking the binding of PD-L1 to PD-1 with an immune checkpoint inhibitor (anti-PD-L1 or anti-PD-1) allows the T cells to kill tumor cells (right panel)."
- **Text references:** none
- Note: the alt text ("PD-1/PD-L1 Immune Checkpoint Pathway") differs from the caption title. There is no source line, unlike the other NCI images in this chapter.

### Figure 16.5.5 — Immune Checkpoint Inhibitor (CTLA-4)
- **Image path:** `/images/16-5-4-2.png`
- **public file:** `public/images/16-5-4-2.png` — **exists**
- **Location:** `5_Tumor_Induced_Immune_Suppression.mdx:81` (caption line 83) — *16.5.4 Checkpoint Inhibition and Immune Suppression › CTLA-4 Pathway*
- **Caption:** "Figure 16.5.5: Immune Checkpoint Inhibitor (CTLA-4): the panel on the left shows the binding of the T-cell receptor (TCR) to antigen and MHC proteins on the antigen-presenting cell (APC) and the binding of CD28 on the T cell to B7-1/B7-2 on the APC. It also shows the binding of B7-1/B7-2 to CTLA-4 on the T cell, which keeps the T cells in the inactive state. The panel on the right shows immune checkpoint inhibitor (anti-CTLA antibody) blocking the binding of B7-1/B7-2 to CTLA-4, which allows the T cells to be active and to kill tumor cells."
- **Text references:** none
- Notes: the caption body starts with a lowercase "the". "anti-CTLA antibody" should probably read "anti-CTLA-4 antibody". The alt text ("CTLA-4 Immune Checkpoint Pathway") differs from the caption title. There is no source line.

### Figure 16.6.1 — Monoclonal Antibodies (2 images)
- **Image paths:** `/images/16-5-1.gif` (line 14) and `/images/16-5-2.jpg` (line 15), shown side by side at 45% width each
- **public files:** `public/images/16-5-1.gif` — **exists**; `public/images/16-5-2.jpg` — **exists**
- **Location:** `6_Clinical_Implications_and_Therapeutic_Applications.mdx:14–15` (caption line 17) — *16.6 Clinical Implications and Therapeutic Applications › Immune Checkpoint Inhibitors: Mechanisms and Clinical Impact* (this file uses bold run-in headings only, with no `##` headings)
- **Caption:** "Figure 16.6.1: Monoclonal Antibodies: Monoclonal antibodies are immune system proteins created in the lab that recognize specific targets. Many monoclonal antibodies are used to treat cancer as a type of targeted therapy. Some are also immunotherapy because they help turn the immune system against cancer. Source: NIH National Cancer Institute"
- **Text references:** none
- Note: both `<img>` tags have the same alt text ("Monoclonal Antibodies"). The caption does not say which panel is which.

### Figure 16.6.2 — Anatomy of a Chimeric Antigen Receptor (CAR)
- **Image path:** `/images/16-6-car.png`
- **public file:** `public/images/16-6-car.png` — **exists**
- **Location:** `6_Clinical_Implications_and_Therapeutic_Applications.mdx:31` (caption line 33) — *16.6 › CAR T-Cell Therapy: Engineering Tumor-Targeting Lymphocytes*
- **Caption:** "Figure 16.6.2: Anatomy of a Chimeric Antigen Receptor (CAR): Structure of a chimeric antigen receptor (CAR). An extracellular single-chain variable fragment (scFv), derived from an antibody, provides antigen-recognition specificity and binds target antigen directly on the tumor cell surface, independent of MHC presentation. This domain is fused via a hinge and transmembrane region to intracellular signaling domains — typically CD3ζ paired with a co-stimulatory domain from CD28 and/or 4-1BB — that together trigger T-cell activation, proliferation, and cytotoxicity upon antigen engagement, combining Signal 1 and Signal 2 into a single synthetic receptor."
- **Text references:** none

### Figure 16.6.3 — CAR T-Cell Therapy
- **Image path:** `/images/16-5-3.jpg`
- **public file:** `public/images/16-5-3.jpg` — **exists**
- **Location:** `6_Clinical_Implications_and_Therapeutic_Applications.mdx:36` (caption line 38) — *16.6 › CAR T-Cell Therapy: Engineering Tumor-Targeting Lymphocytes*
- **Caption:** "Figure 16.6.3: CAR T-Cell Therapy: This schematic shows the steps for creating CAR T-cell therapy, a type of treatment in which a patient's T cells (a type of immune system cell) are changed in the laboratory so they will attack cancer cells. T cells are collected from the patient's blood, modified to express chimeric antigen receptors, expanded in the laboratory, and then infused back into the patient to target and destroy cancer cells. Source: NIH National Cancer Institute"
- **Text references:** none

### Figure 16.6.4 — Bispecific T-Cell Engager (BiTE) Mechanism
- **Image path:** `/images/16-6-bite.png`
- **public file:** `public/images/16-6-bite.png` — **exists**
- **Location:** `6_Clinical_Implications_and_Therapeutic_Applications.mdx:77` (caption line 79) — *16.6 › Emerging Strategies and Future Directions*
- **Caption:** "Figure 16.6.4: Bispecific T-Cell Engager (BiTE) Mechanism: Mechanism of a bispecific T-cell engager (BiTE). A single antibody-derived construct contains two distinct antigen-binding domains: one binds a tumor-specific surface antigen, and the other binds CD3 on any nearby T cell. By simultaneously engaging both, the BiTE physically bridges the T cell to the tumor cell and triggers T-cell receptor signaling independent of the T cell's native antigen specificity or MHC restriction, redirecting cytotoxic killing toward the tumor cell without requiring genetic modification of the patient's T cells — enabling an "off-the-shelf" cellular immunotherapy approach."
- **Text references:** none
- Note for fact-check: a BiTE is an antibody-based drug, not a cellular therapy. Calling it an "off-the-shelf cellular immunotherapy approach" is questionable.

### (7_Summary.mdx: no figures)

---

## Flags

### 1. Numbering gaps
**None within any section.** Each section numbers its figures consecutively from 1: 16.1.1; 16.2.1–16.2.5; 16.4.1–16.4.3; 16.5.1–16.5.5; 16.6.1–16.6.4.
- **Section 16.3 has no figures**, so there is no 16.3.x series. This follows from the per-section numbering scheme and is not a skipped number. It is worth noting only if 16.3 was expected to have a figure.
- Sub-sections with no figure: 16.3.1–16.3.4, 16.4.1, 16.4.4, 16.5.1, and the Summary.

### 2. Duplicate figure numbers
**None.** All 18 figure numbers are unique.

### 3. Text references to figures that don't exist
**None.** The prose never refers to a figure number. I searched for "Figure", "Fig.", "shown above/below", "illustrated", "diagram", "see above/below", and bare `16.x.x` numbers outside captions. The only `16.x.x` hit is a section cross-reference: `3_Tumor_Antigens_and_Neoantigens.mdx:59` says "section 16.3.3". That section exists.

### 4. Figures never referred to in the text
**All 18 figures.** No figure is cited in the body text anywhere in the chapter. Every figure appears only through its placement near related prose.

### 5. Repeated or near-duplicate captions
- **16.5.4 vs 16.5.5:** the caption titles follow the same template, "Immune Checkpoint Inhibitor (PD-1)" and "Immune Checkpoint Inhibitor (CTLA-4)". Both use the same left-panel/right-panel description structure. This is acceptable as a pair, but the titles name the receptor, not the pathway, and both titles differ from their alt text.
- **16.5.1 vs 16.5.2 (and 16.2.4):** the content overlaps. 16.5.1 ends with tumors resisting Fas death "via anti-apoptotic Bcl-2 family proteins". 16.5.2 repeats that point ("the same Bcl-2 family proteins … resist Fas-mediated death … Fas counter-attack"). 16.2.4 also describes FasL-mediated apoptosis of infiltrating T cells.
- **Title repeated as first sentence:** in 8 captions, the first sentence restates or closely paraphrases the bold title:
  - 16.2.3: "…Paradox: Consequences of MHC class I loss…" (paraphrase, milder)
  - 16.2.4: "Mechanisms of T-Cell Trafficking Impairment: Mechanisms of tumor-mediated T-cell trafficking impairment."
  - 16.2.5: "T-Cell Exhaustion — …: T-cell exhaustion as a differentiation continuum…"
  - 16.4.2: "T-Cell Activation — The Two-Signal Model: The two-signal model of T-cell activation."
  - 16.5.1: "Activation-Induced Cell Death and the "Fas Counter-Attack": Activation-induced cell death (AICD) and tumor exploitation via the "Fas counter-attack.""
  - 16.5.2: "TRAIL Pathway and Tumor Resistance Mechanisms: TRAIL pathway signaling and tumor resistance mechanisms."
  - 16.6.2: "Anatomy of a Chimeric Antigen Receptor (CAR): Structure of a chimeric antigen receptor (CAR)."
  - 16.6.4: "Bispecific T-Cell Engager (BiTE) Mechanism: Mechanism of a bispecific T-cell engager (BiTE)."
- **16.6.1:** two images share one caption and the same alt text.

### 6. Broken / missing image files
- **Figure 16.4.2 → `/images/16-4-3.png` does not exist in `public/images/`.** The image will not render.
- **Orphan file:** `public/images/16-4-2.png` exists and nothing in `content/` references it. Commit timing (see the Figure 16.4.2 entry) suggests it is the intended image for Figure 16.4.2. **Likely fix: change the src to `/images/16-4-2.png`, or rename the file.** Not applied, per instructions.
- **Naming hazard:** `16-4-3.jpg` (hypoxia, 16.5.3) and the broken `16-4-3.png` (two-signal model, 16.4.2) share a base name. Image filenames generally follow older section numbering (for example, `16-5-x` files are used in section 16.6, and `16-3-x` files in section 16.4), so filenames do not match figure numbers.

### 7. Other placement notes (minor)
- Figure 16.2.1 sits between the page title and the first `##` heading (16.2.1). It works as an opening figure for section 16.2.
- Figure 16.6.1 (Monoclonal Antibodies) sits under the bold heading "Immune Checkpoint Inhibitors: Mechanisms and Clinical Impact". That placement is reasonable, since checkpoint inhibitors are monoclonal antibodies.
- Figure 16.4.3's caption describes an *HIV-infected* T cell, not a cancer context. Consider whether that fits a tumor-immunology chapter.

---

## Merge dba47eb check

`dba47eb` — "Merge remote-tracking branch 'origin/audit2026' into development" (dhruv0206, 2026-07-03). Parent 1 is `e1b0ac5` (development). Parent 2 is `610a83c` (audit2026).

| Snapshot | Chapter16 files | `<img>` srcs | Figure labels |
|---|---|---|---|
| `dba47eb^1` (development) | `0_Introduction` … `5_Clinical…` (6 .mdx, no Summary) | 9 | 16.1–16.8 |
| `dba47eb^2` (audit2026) | `1_Introduction` … `7_Summary` (7 .mdx) | 9 | 16.1–16.8 |
| `dba47eb` (merge result) | same as ^2 | 9 | 16.1–16.8 |
| `HEAD` (main, c88475d) | same as ^2 | 19 | 16.1.1 – 16.6.4 (18 figures) |

- **The chapter lost no figures in the merge.** The merge result keeps all 9 image tags and all 8 figure captions (16.1–16.8) from both parents. The merge result's Chapter16 content is identical to parent 2 (`git diff dba47eb^2 dba47eb -- content/docs/Chapter16` is empty). Compared with parent 1, the merge changed no figure, image, or caption lines; it only renamed and renumbered files and added `7_Summary.mdx`.
- The merge added, deleted, or changed no `public/images/16-*` files. The 9 Chapter 16 images present at the merge are all still present and still referenced.
- Every figure in HEAD that was not present at the merge (16.2.3–16.2.5, 16.4.2, 16.5.1, 16.5.2, 16.5.4, 16.5.5, 16.6.2, 16.6.4) was added later. Figure numbering also moved from `16.N` to `16.S.N` after the merge. The broken 16.4.2 image comes from commit `224191e` (2026-08-18), after the merge, and is unrelated to it.

### Old → current figure mapping
| At dba47eb | Current | Image |
|---|---|---|
| Figure 16.1 | Figure 16.1.1 | 16-0-1.jpg |
| Figure 16.2 | Figure 16.2.1 | 16-1-0.jpg |
| Figure 16.3 | Figure 16.2.2 | 16-1-1.jpg |
| Figure 16.4 | Figure 16.4.1 | 16-3-2.jpg |
| Figure 16.5 | Figure 16.4.3 | 16-3-3.jpg |
| Figure 16.6 | Figure 16.5.3 | 16-4-3.jpg |
| Figure 16.7 | Figure 16.6.1 | 16-5-1.gif + 16-5-2.jpg |
| Figure 16.8 | Figure 16.6.3 | 16-5-3.jpg |

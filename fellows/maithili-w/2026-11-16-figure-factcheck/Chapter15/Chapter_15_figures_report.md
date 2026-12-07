# Chapter 15 Figures: Caption vs. Blind Description and Fact-Check Report

**Chapter:** 15. Cancer Stem Cells and Tumor Heterogeneity
**Inputs:** `Chapter_15_figures_inventory.md` (captions, consistency findings) and `Chapter_15_figures_blind_descriptions.md` (descriptions written without the captions). Neither file was edited.
**Date:** 2026-11-18
**Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles. Every verdict below rests on text fetched from one of these. Search-engine summaries and background knowledge were not used as evidence. No figure's own text was used as a source for its own claims.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 15.2.1 CSC Hierarchical Organization (`15-2-2.png`) | **Needs review** | Caption claims are Supported or Supported (simplified). The description flags visual problems: no arrow from progenitors to bulk cells, arrows start at a text label rather than a cell, an unclear double-headed arch, and no colour key. Dedifferentiation is in the caption but not drawn. The figure's label "limited self-renewal" for progenitors was Not found, and one review says progenitors lack self-renewal. | PMID 25928070, 33869685, 38411768, 16284686, 28038467; NCI Dictionary `stem-cell`, `differentiation` |
| 15.3.1 Two Models of Tumor Heterogeneity (`15-3-3.png`) | **Needs review** | **Conflict.** In Panel A, the teal and yellow clones are drawn as eliminated but then reappear in the final population. This contradicts the selection step the caption describes. "Both models operate simultaneously in most tumors" was Not found: the reviews say only that the models are "potentially complementary". The figure's own text repeats the overstatement. | PMID 25928070, 28301871, 33869685; NCI Dictionary `tumor-heterogeneity` |
| 15.4.1 What is Drug Resistance? (`15-3-1.jpg`) | **Needs review** | Caption is too brief to compare: it restates the infographic's intro and says nothing about the three panels. All claims in the caption and the description are Supported or Supported (simplified) by cancer.gov. The description flags low resolution, orange "therapy-induced" cells that no panel caption explains, white cells missing from the key, and a stray comma ("Although, a drug…"). | cancer.gov drug-combo-resistance page; cancer.gov infographic page and long description; cancer.gov ARTNet pages; NCI Dictionary `drug-resistance`; PMID 41247642 |
| 15.4.2 ABC Transporter-Mediated Drug Efflux (`15-4-2.png`) | **Needs review** | All caption claims are Supported. Visual problem: the ATP→ADP line joins the drug, not the transporter's intracellular nucleotide-binding domains, but the review says the NBDs are where ATP is bound and hydrolysed. The channel is drawn open at both ends at once, while the review describes inward-facing and outward-facing conformations. "Against concentration gradient", "reduced accumulation" and "multidrug resistance" are in the caption but not drawn. | NCBI Gene ABCB1, ABCG2, ABCC1; PMID 32055397, 34388310, 25554624; NCI Dictionary `multidrug-resistance`, `p-glycoprotein`; cancer.gov drug-combo-resistance page |
| 15.4.3 Treatment-Resistant Breast Cancer Cells (`15-3-4.jpg`) | **Needs review** | Caption matches the image (blue nuclei, green field, red cluster). The AKT-low/HES1-high, integrin-β1 and slow-cycling-resistance claims are Supported. "ER+ primary tumor" and "green = AKT-high" were Not found, because NCI Visuals Online (the image's source page) could not be reached. The image has no scale bar or legend, and the caption is the only key. | cancer.gov drug-combo-resistance page; PMID 36835173, 33979674, 31576550; NCBI Gene AKT1, HES1, ITGB1 |
| 15.4.4 Convergence of Stemness Signaling Pathways (`15-4-5.png`) | **Needs review** | The pathway steps are Supported or Supported (simplified). STAT3 as a **direct** transcriptional activator of SOX2 and NANOG was Not found: sources say STAT3 binds the MYC promoter, "cooperates with Nanog", and acts through an "EGFR/STAT3/SOX2" axis. The caption lists OCT4 and KLF4 but the figure doesn't show them. "Independently" is simplified, because reviews describe crosstalk (Wnt induces GLI1). The description lists many visual problems: no ligands or receptors labelled, a misshapen STAT3, an unreadable icon, and NANOG/SOX2 cut off from GLI. | PMID 32296030, 29588647, 32957513, 38920995, 37176108, 38965243, 37305676, 33869685, 16284686, 31247937; NCBI Gene STAT3, PTCH1, SMO, GLI1, MYC, NANOG, SOX2, POU5F1, KLF4; NCI Dictionary `hedgehog-signaling-pathway`, `apoptosis` |

**Summary:** 0 Pass, 0 Pass (simplified), 6 Needs review. Comparison classes: 4 Match (15.2.1, 15.4.2, 15.4.3, 15.4.4), 1 Conflict (15.3.1), 1 Caption too brief to compare (15.4.1).

---

## Source key

Short labels are used in the per-figure tables. Full links:

**NCI Dictionary of Cancer Terms.** Definition text was fetched from NCI's glossary API (`webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`), which serves the same entries as these pages:
- D-drug-resistance: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/drug-resistance
- D-multidrug-resistance: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/multidrug-resistance
- D-p-glycoprotein: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/p-glycoprotein
- D-tumor-heterogeneity: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-heterogeneity
- D-hedgehog: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hedgehog-signaling-pathway
- D-apoptosis: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/apoptosis
- D-stem-cell: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/stem-cell
- D-differentiation: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/differentiation

**cancer.gov pages**
- CG-combo: "Why Do Cancer Treatments Stop Working? Overcoming Treatment Resistance" (posted 2016-12-21), https://www.cancer.gov/about-cancer/treatment/research/drug-combo-resistance
- CG-infog: "What is Drug Resistance?" infographic page, https://www.cancer.gov/research/leading-progress/scientific-topics/what-is-drug-resistance-infographic
- CG-longdesc: infographic long description, https://www.cancer.gov/media/1155596/long-description
- CG-ARTNet: https://www.cancer.gov/about-nci/organization/dcb/research-programs/artnet
- CG-ARTNet-adv: https://www.cancer.gov/about-nci/organization/dcb/research-programs/artnet/research-advances

**NCBI Gene** (RefSeq summaries via E-utilities esummary): `https://www.ncbi.nlm.nih.gov/gene/<ID>`. ABCB1 5243 · ABCG2 9429 · ABCC1 4363 · STAT3 6774 · SMO 6608 · PTCH1 5727 · GLI1 2735 · MYC 4609 · SOX2 6657 · NANOG 79923 · POU5F1 5460 · KLF4 9314 · AKT1 207 · HES1 3280 · ITGB1 3688 · CTNNB1 1499

**PubMed review articles.** All are tagged Publication Type "Review" in PubMed. Where a PMCID is shown, the passage came from the PMC full text of that review. Otherwise it came from the PubMed abstract.
- PMID 25928070 (PMC4053234): Breast cancer intra-tumor heterogeneity. *Breast Cancer Res* 2014
- PMID 33869685 (PMC8024885): Molecular pathology underlying the robustness of cancer stem cells. *Regen Ther* 2021
- PMID 38411768 (PMC10897644): Asymmetric division of stem cells and its cancer relevance. *Cell Regen* 2024
- PMID 16284686: Cancer stem cells. *Neoplasma* 2005 (abstract)
- PMID 28038467 (PMC5370042): Induced cancer stem cells generated by radiochemotherapy and their therapeutic implications. *Oncotarget* 2017
- PMID 28301871 (PMC5396111): A unified model of the hierarchical and stochastic theories of gastric cancer. *Br J Cancer* 2017
- PMID 41247642 (PMC12623568): Drug resistance in cancer: molecular mechanisms and emerging treatment strategies. *Mol Biomed* 2025
- PMID 32055397 (PMC6961416): Multidrug transporters: recent insights from cryo-EM-derived atomic structures and animal models. *F1000Res* 2020
- PMID 34388310: ATP-binding cassette (ABC) transporters in cancer: a review of recent updates. *J Evid Based Med* 2021 (abstract)
- PMID 25554624: The modulation of ABC transporter-mediated multidrug resistance in cancer: a review of the past decade. *Drug Resist Updat* 2015 (abstract)
- PMID 33979674 (PMC8576068): Slow-cycling (dormant) cancer cells in therapy resistance, cancer relapse and metastasis. *Semin Cancer Biol* 2022 (abstract used)
- PMID 31576550: Tumor dormancy and slow-cycling cancer cells. *Adv Exp Med Biol* 2019 (abstract)
- PMID 36835173 (PMC9959385): Quiescent cancer cells: a potential therapeutic target to overcome tumor resistance and relapse. *Int J Mol Sci* 2023
- PMID 32296030 (PMC7005297): Targeting cancer stem cell pathways for cancer therapy. *Signal Transduct Target Ther* 2020
- PMID 29588647 (PMC5863838): STAT3, stem cells, cancer stem cells and p63. *Cell Mol Biol Lett* 2018
- PMID 32957513 (PMC7565963): Hedgehog signaling and truncated GLI1 in cancer. *Cells* 2020
- PMID 38920995 (PMC11202538): Unravelling the mysteries of the Sonic Hedgehog pathway in cancer stem cells. *Curr Issues Mol Biol* 2024
- PMID 37176108 (PMC10179672): Self-renewal and pluripotency in osteosarcoma stem cells' chemoresistance. *Int J Mol Sci* 2023
- PMID 38965243 (PMC11224386): Cancer stem cells: advances in knowledge and implications for cancer therapy. *Signal Transduct Target Ther* 2024
- PMID 37305676 (PMC10247984): Profiling and targeting cancer stem cell signaling pathways for cancer therapeutics. *Front Cell Dev Biol* 2023
- PMID 31247937 (PMC6678716): Implication for cancer stem cells in solid cancer chemo-resistance. *J Clin Med* 2019

---

## Per-figure details

### Figure 15.2.1: CSC Hierarchical Organization (`/images/15-2-2.png`)

**Comparison class: Match.** No caption claim conflicts with the description. One claim (dedifferentiation) is not drawn.

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | CSCs sit at the apex of a hierarchy | Shown (CSC at top) |
| 2 | Symmetric division expands the stem cell pool | Shown ("Symmetric division — CSC pool expansion", two red daughters) |
| 3 | Asymmetric division produces transit-amplifying progenitor cells | Shown, but the arrows to the progenitor row start at the "Asymmetric division" label, not at the purple daughter |
| 4 | Progenitors give rise to differentiated bulk tumor cells at the base | Shown by position only. No arrow links progenitors to bulk cells. |
| 5 | The hierarchy is not fixed: differentiated cells can reacquire stem-like properties by dedifferentiation | **Not shown.** There is no reverse arrow or label. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| CSCs at the apex | Supported | PMID 25928070 | "a phenotypic hierarchy exists, with a minor subset of the so-called CSCs at the apex" |
| | | PMID 33869685 | "CSCs are proposed to exist at the top of a tumor cell hierarchy" |
| Symmetric division expands the CSC pool | Supported (simplified) | PMID 38411768 | "Symmetric cell division serves the purpose of either replenishing the stem cell pool or producing terminal differentiated cells." (Said of stem cells in general. Symmetric division can also give two differentiated cells, which the figure leaves out.) |
| Asymmetric division gives progenitors | Supported (simplified) | PMID 16284686 | "Stem cells divide asymmetrically producing two daughter cells -- one is a new stem cell and the second is progenitor cell" |
| | | PMID 33869685 | "plasticity with regard to the transition between dormant CSC and transit-amplifying progenitor cell phenotypes" |
| Progenitors give differentiated cells at the base | Supported | PMID 25928070 | "…CSCs at the apex and highly proliferating, lineage-committed progenitors and terminally differentiated cells at the base" |
| | | D-differentiation | "the processes by which immature cells become mature cells with specific functions" |
| Hierarchy not fixed; dedifferentiation | Supported | PMID 28038467 | "non-stem cancer cells can also be induced or dedifferentiate into CSCs" |
| | | PMID 33869685 | "According to this model, the transition between undifferentiated CSCs and differentiated non-CSCs is reversible." |
| *(Description only)* Progenitors "limited self-renewal, high proliferation" | High proliferation: Supported. **Limited self-renewal: Not found.** | PMID 25928070; PMID 16284686 | "highly proliferating, lineage-committed progenitors" (25928070). In tension: progenitor "has the ability for differentiation and proliferation, but not the capability for self-renewal" (16284686, describing normal stem-cell progenitors). |
| *(Description only)* Stem cells give rise to other cell types | Supported | D-stem-cell | "A cell from which other types of cells develop." |

**Description problems carried into the verdict:** no arrow from progenitors to bulk cells; progenitor arrows start at a text label; six progenitors from one division with no intermediate steps; the double-headed arch over the symmetric pair could be read as cells swapping; no colour key. No spelling errors.

**Verdict: Needs review.** There are visual problems, the dedifferentiation claim is not drawn, and one label in the figure ("limited self-renewal") was Not found.

---

### Figure 15.3.1: Two Models of Tumor Heterogeneity (`/images/15-3-3.png`)

**Comparison class: Conflict.**

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | Clonal evolution: genetic diversification of an ancestral cancer cell creates distinct subclones | Shown ("Ancestral cancer cell" → "Genetic changes" → "Further mutations") |
| 2 | Subclones compete under selective pressure, and fitter subclones expand into a heterogeneous tumor | **Conflicting.** "Selection (survival of the fittest)" removes the teal and yellow clones (dashed arrows to ghost cells), yet teal and yellow cells reappear in the row fed only by the purple and red survivors and in the final "Heterogeneous clonal population". |
| 3 | CSC model: CSCs produce phenotypically diverse progeny through a hierarchy | Shown (CSC with a self-renewal loop → progenitors → "Differentiated progeny (phenotypically diverse)") |
| 4 | Both models operate simultaneously in most tumors | Partly shown. The figure says "Non-mutually exclusive — both mechanisms operate simultaneously." It doesn't say "in most tumors". |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Genetic diversification → subclones; selection; fitter clones expand | Supported (simplified) | PMID 25928070 | "the clonal evolution model explains intra-tumor diversity as speciation by natural selection and does not rely on a hierarchical model"; resistance "would follow Darwinian evolutionary rules … selective pressures imposed by the (micro)environment and/or external selective pressures (for example, therapies)" |
| | | D-tumor-heterogeneity | "some cancer cells in a tumor may have genetic mutations (changes) that aren't present in other cancer cells in that tumor" |
| CSCs produce phenotypically diverse progeny through a hierarchy | Supported | PMID 25928070 | "the CSC hypothesis attributes heterogeneity to aberrant differentiation programs and presupposes the existence of a hierarchical organization of cancer cells" |
| Both models operate simultaneously **in most tumors** | **Not found** (overstated) | PMID 25928070 | The two models were "initially thought to be mutually exclusive, but are now perceived as potentially complementary". |
| | | PMID 28301871 | "alone, each model is insufficient to explain the diversity within tumours … a unified model … is proposed" (gastric cancer). No source says both operate in *most* tumors. |
| *(Description only)* CSC self-renewal loop | Supported | PMID 33869685 | CSCs "manifest enhanced tumorigenic and metastatic potential, self-renewal capacity, and therapeutic resistance" |
| *(Description only)* "Non-mutually exclusive — both mechanisms operate simultaneously" (figure text) | Supported (simplified) for "non-mutually exclusive"; **Not found** for "operate simultaneously" as a general rule | PMID 25928070 | "potentially complementary" (see above) |

**Description problems carried into the verdict:** eliminated clones reappear (a logical contradiction); five arrowheads for seven cells; purple and red lines merge so every cell looks fed by both clones; overlapping, partly merged purple cells; Panel B progeny colours don't match their parents; inconsistent connectors; cells in the final Panel B mass match no drawn progeny; ghost cells are unlabelled; the note between the panels is placed oddly. No spelling errors.

**Verdict: Needs review.** The figure conflicts with the caption's selection logic, and the "in most tumors" claim was Not found. (The inventory already flagged this claim as stronger than the body text, which says only that the models "are not mutually exclusive", line 55.)

---

### Figure 15.4.1: What is Drug Resistance? (`/images/15-3-1.jpg`, Source: NIH NCI)

**Comparison class: Caption too brief to compare.** The caption paraphrases the infographic's intro paragraph. It says nothing about the three tissue blocks, the cell colours or the key, so the description is the main thing checked.

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | Drug resistance is a major cause of cancer treatment failure | Shown (intro text in the figure) |
| 2 | NCI supports research to overcome resistance, including basic science and clinical trials | Shown (intro text in the figure) |

**Fact-check** (caption claims, then what the description says the figure shows)

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Major cause of treatment failure | Supported | D-drug-resistance | "Drug resistance can lead to cancer treatment not working or to the cancer coming back." |
| | | CG-combo | "nearly all current treatments face the same problem: for many patients, they ultimately stop working. Commonly known as drug resistance, this phenomenon is one of the most challenging problems facing cancer researchers and patients today." |
| | | PMID 41247642 | resistance "is not an isolated complication but a core biological process that causes treatment failure and triggers tumor recurrence and metastasis" |
| NCI supports basic science and clinical trials on resistance | Supported | CG-ARTNet | ARTNet (funded by NCI DCB and DCTD) "focuses on the mechanistic bases of acquired resistance … Its central goal is to balance basic, pre-clinical, and translational research … to inform new strategies that can be better translated into future clinical trials." |
| | | CG-ARTNet-adv | "investigators with the OHSU ARTNet Center completed a Phase I clinical trial, which tested ruxolitinib … in combination with venetoclax" |
| *(Description)* Tumors contain cells with different molecular features, so some are sensitive and some resistant (panel 1) | Supported | CG-combo | "Because cancer cells within the same tumor often have a variety of molecular changes, this so-called intrinsic resistance is common." |
| | | D-tumor-heterogeneity | "Tumor heterogeneity can play an important role in … how it responds to treatment." |
| *(Description)* A drug kills sensitive cells and a resistant subset "almost invariably survives" (panel 2) | Supported (simplified) | CG-combo | "Resistance can occur when cancer cells—even a small group of cells within a tumor—contain molecular changes that make them insensitive to a particular drug before treatment even begins." |
| *(Description)* Resistant cells multiply and the tumor regrows (panel 3) | Supported | CG-combo | "When cancer cells resist the effects of drugs used for treatment, they can grow and reform tumors, a process known as recurrence or relapse." |
| *(Description)* Key: sensitive (blue-grey), resistant (maroon), therapy-induced resistant (orange) | Supported | CG-longdesc | "Blue-colored cells are sensitive to treatment, red-colored cells are resistant to treatment, and orange-colored cells are therapy-induced resistant cancer cells." |
| *(Description)* Therapy-induced resistance as a category | Supported | CG-combo | "cancer cells may adapt to the drug while it is being administered, acquiring molecular changes that allow them to escape its effects" |
| | | D-drug-resistance | "Drug resistance may be present before treatment is given or may occur during or after treatment with the drug." |
| *(Description)* Image is an NCI/cancer.gov infographic | Supported | CG-infog; CG-combo | The infographic is hosted on cancer.gov with this title; its alt text on CG-combo begins "What is Drug Resistance? Three images show cancer cells…" |

**Description problems carried into the verdict:** low resolution (870 × 646 px; the copy on cancer.gov is 970 × 720); maroon resistant cells are hard to tell from the maroon outlines; the orange therapy-induced cells are not explained in any panel caption; white (unfilled) cells, the majority in every block, are not in the key (the cancer.gov long description doesn't explain them either); stray comma in "Although, a drug may kill…"; "re-growth" vs "regrow".

**Verdict: Needs review.** Every claim is Supported or Supported (simplified), but the description notes a typographical error and visual problems. Consider swapping in the higher-resolution cancer.gov copy.

---

### Figure 15.4.2: ABC Transporter-Mediated Drug Efflux (`/images/15-4-2.png`)

**Comparison class: Match.** The figure's main message agrees with the caption. Some caption claims are not drawn, and the ATP connection is drawn wrongly (see problems).

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | The ABC transporter uses energy from ATP hydrolysis | Shown ("ATP hydrolysis powers efflux", ATP → ADP + Pi), but the reaction is joined to the drug, not to the transporter |
| 2 | It pumps chemotherapeutic drugs out of the cell | Shown (drug inside → channel → "Drug expelled") |
| 3 | Against their concentration gradient | Not shown |
| 4 | Reducing intracellular drug accumulation | Not shown |
| 5 | Conferring multidrug resistance | Not shown |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Energy from ATP hydrolysis | Supported | PMID 34388310 | ABC transporters "mediate the cross-membrane transportation of various endo- and xenobiotic molecules energized by ATP hydrolysis" |
| | | NCBI Gene ABCB1 | "an ATP-dependent drug efflux pump for xenobiotic compounds with broad substrate specificity" |
| Pumps chemotherapeutic drugs out | Supported | CG-combo | "the ATP-binding cassette (ABC) transporters, expels some chemotherapy drugs, including doxorubicin, and some targeted therapies, like imatinib" |
| | | D-p-glycoprotein | "A protein that pumps substances out of cells." |
| Against the concentration gradient | Supported | PMID 32055397 | "ABC transporters, membrane transporters that use energy derived from ATP hydrolysis to efflux drugs from the cell against a concentration gradient" |
| Reduces intracellular drug accumulation | Supported | NCBI Gene ABCB1 | "It is responsible for decreased drug accumulation in multidrug-resistant cells" |
| | | CG-combo | blocking ABC transporters "might allow greater amounts of anticancer drugs to accumulate in cancer cells" |
| Confers multidrug resistance | Supported | PMID 25554624 | "one of the major causes of multidrug resistance (MDR) and chemotherapeutic failure in cancer therapy is believed to be the ABC transporter-mediated active efflux" |
| | | D-multidrug-resistance | "Adaptation of tumor cells to anticancer drugs in ways that make the drugs less effective." |
| | | NCBI Gene ABCG2 | "this protein functions as a xenobiotic transporter which may play a major role in multi-drug resistance" |
| *(Description)* Two-part transporter with intracellular domains | Supported | PMID 32055397 | "ABC transporters in general have a symmetric or pseudosymmetric structure, with two canonical TMDs … and two nucleotide-binding domains (NBDs)"; "P-gp consists of two TMDs and two functional NBDs." |
| *(Description)* Six helices per half | Supported (simplified) | PMID 32055397 | ABCG2 has "a transmembrane domain (TMD) with six helices" (the general 6 + 6 pattern isn't stated for every transporter) |
| *(Description)* ATP linked to the drug rather than to the lower domains | **Contradicted** (as drawn) | PMID 32055397 | "The TMDs are involved in substrate recognition and translocation, whereas the NBDs bind and hydrolyze ATP." |
| *(Description)* One continuous channel open to both sides | Supported (simplified) at best | PMID 32055397 | Structures show "inward-facing conformations … as well as … the ATP-bound outward-facing conformation". The transporter alternates between these states and is not a permanently open pore. |
| *(Description)* ATP → ADP + Pi | Not found | n/a | No fetched allowed source states the reaction products. This is uncontroversial but unverified under the rules. |

**Description problems carried into the verdict:** the ATP line rises to the drug, not to the NBDs; the channel is drawn open at both ends; the "ABC transporter" leader line touches only one half; the two lower domains are different colours with no reason given; "Pi" sits outside the brace. No spelling errors.

**Verdict: Needs review.** The caption is accurate, but the drawing puts ATP hydrolysis in the wrong place, which a source contradicts, and shows a permanently open channel.

---

### Figure 15.4.3: Treatment-Resistant Breast Cancer Cells (`/images/15-3-4.jpg`, Source: Kabraji, Ramaswamy / NCI)

**Comparison class: Match.** The image has no text, so the caption is its only legend. Every visual element the caption names appears in the description.

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | Human tumors often include slowly proliferating cancer cells that resist treatment | Not visual (general statement) |
| 2 | A cluster of slow-cycling (AKT-low/Hes1-high) breast cancer cells in red | Shown (one compact red area around 6–10 cells, above and left of centre) |
| 3 | Within a human ER+ primary breast tumor | Not verifiable from the image (no labels) |
| 4 | Cell nuclei in blue | Shown (many blue nuclei across the field) |
| 5 | Rapidly cycling AKT-high cancer cells in green | Shown (green network throughout) |
| 6 | Cells enter the AKT-low state when cell-surface β1-integrin interacts less with the ECM | Not visual (mechanism) |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Tumors often contain slow-proliferating, treatment-resistant cells | Supported | PMID 31576550 | "These slow-cycling cells (SCCs) preexist in untreated tumors and frequently become enriched in treatment-failed tumors" |
| | | PMID 33979674 | "tumors also harbor a population of slow-cycling cells (SCCs) that are not in the proliferative cell cycle and thus are intrinsically refractory to anti-mitotic drugs" |
| Red cluster = slow-growing, treatment-resistant cells in a breast tumor | Supported | CG-combo | Caption of the same image (`treatment-resistant-breast-cancer-cells-article.jpg`): "A breast tumor (green and blue) with a cluster of slow-growing treatment-resistant cells (red). Credit: National Cancer Institute" |
| AKT-low / HES1-high marker profile of these quiescent cells | Supported | PMID 36835173 | "These AKT1low QCCs cells also exhibited low levels of ROS, MKI67, MCM2, and H3K9me2, and a high level of HES1" |
| AKT-low state follows reduced β1-integrin interaction with the matrix | Supported (simplified) | PMID 36835173 | "MCF7 and MDA-MB-231 breast cancer cells could form a quiescent, AKT1low cell population (QCCs) to respond to the reduction of integrin-β1 (ITGB1) signaling from the microenvironment" (shown in cell lines) |
| | | NCBI Gene ITGB1 | integrins are "membrane receptors involved in cell adhesion" |
| AKT signalling relates to proliferation and survival | Supported | NCBI Gene AKT1 | AKT proteins "regulate a wide variety of cellular functions including cell proliferation, survival, metabolism" |
| Quiescent cells resist treatment | Supported | PMID 36835173 | "Compared with cancer stem cells (CSCs), QCCs share several common features, such as drug resistance, rarity, and an ability to cause cancer recurrence." |
| Tumor is **ER+ primary** | **Not found** | n/a | Only the NCI Visuals Online record would confirm this, and that site could not be reached (see Method limits). CG-combo says only "A breast tumor". |
| Green = rapidly cycling **AKT-high** cells | **Not found** | n/a | CG-combo gives the tumor as "green and blue" without saying what green marks. |
| *(Description)* Dark band on the right with spindle-shaped nuclei and weaker green | Not addressed | n/a | The caption doesn't mention it, and no source describes it (possibly stroma; unverified). |

**Description problems carried into the verdict:** no scale bar; no channel or stain legend in the image; no marker on the region of interest. No artefacts were seen.

**Verdict: Needs review.** Two specific caption details were Not found because the source page was unreachable, and the image has no scale bar or legend. The mechanism claims are well supported. Note that PMID 36835173 describes the integrin/AKT1-low mechanism in cell lines. Its link to CSCs is "share several common features", which is not identity.

---

### Figure 15.4.4: Convergence of Selected Stemness Signaling Pathways on CSC Drug Resistance Phenotypes (`/images/15-4-5.png`)

**Comparison class: Match.** No caption claim conflicts with the description, but OCT4 and KLF4 are not drawn.

**Caption claims vs. description**

| # | Caption claim | In description? |
|---|---|---|
| 1 | Three axes (Wnt/β-catenin, JAK/STAT, Hedgehog) among several pathways | Shown (three labelled panels) |
| 2 | They independently activate overlapping stemness TFs in the CSC nucleus | Shown (three separate panels, overlapping SOX2/NANOG/MYC) |
| 3 | Wnt: ligand binding stabilizes β-catenin, which moves to the nucleus | Shown (ligand → receptor → β-catenin → dashed arrow to the nucleus) |
| 4 | Wnt drives MYC and SOX2 | Shown (MYC, SOX2 in the nucleus) |
| 5 | JAK/STAT acts through STAT3 phosphorylation | Shown (JAK, "P" labels, STAT3) |
| 6 | STAT3 is a direct transcriptional activator of SOX2, NANOG, MYC | Shown (STAT3 above SOX2, NANOG, MYC on DNA) |
| 7 | Hedgehog relieves Smoothened inhibition and activates GLI | Shown in part (receptor → second receptor → GLI). Neither receptor is labelled. |
| 8 | GLI induces NANOG and SOX2 | Shown, but NANOG/SOX2 sit *below* the DNA with no drawn link to GLI |
| 9 | Shared nuclear program includes OCT4, SOX2, NANOG, MYC, KLF4 | **OCT4 and KLF4 not shown** |
| 10 | Outputs: self-renewal, tumor initiation, apoptosis resistance, differentiation block | Shown (summary box) |
| 11 | These underlie CSC resistance to conventional chemotherapy | Shown ("CSC drug resistance phenotype") |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Several pathways are implicated; these three are among them | Supported | PMID 32296030 | Review covers Wnt, Hh, JAK/STAT, Notch and others. "The JAK/STAT pathway … is also activated in CSCs." |
| "Independently" activate | Supported (simplified) | PMID 32296030 | Reviews describe crosstalk: "Wnt/β-catenin signaling induces the expression of CRD-BP … leading to an increase in Gli1 expression"; "crosstalk between pathways promotes cell growth and metastasis through maintenance of the CSC population." |
| Wnt ligand binding stabilizes β-catenin; nuclear translocation | Supported | PMID 32296030 | Without Wnt, "β-catenin is phosphorylated by … GSK3β, which leads to β-catenin degradation"; with Wnt, receptor binding "inhibits the activity of the Axin complex and the phosphorylation of β-catenin, which makes β-catenin enter the nucleus, and then bind to TEF/TCF" |
| Wnt/β-catenin drives MYC | Supported | PMID 32296030 | "MYC, which is an important direct target of β-catenin/TCF in the intestine" |
| Wnt/β-catenin drives SOX2 | Supported (simplified) | PMID 38920995 | LGR4 "increases the expression of SOX2 … through the Wnt/β-catenin/LEF signalling pathway" (a single context) |
| JAK/STAT acts through STAT3 phosphorylation; STAT3 enters the nucleus | Supported | NCBI Gene STAT3 | "STAT family members are phosphorylated by the receptor associated kinases, and then form homo- or heterodimers that translocate to the cell nucleus where they act as transcription activators" |
| | | PMID 32296030 | "JAK activation to catalyze tyrosine phosphorylation of the receptor … When STAT binds to the receptor, tyrosine phosphorylation of STAT also occurs" |
| STAT3 is both signal transducer and transcriptional activator | Supported | NCBI Gene STAT3 | Gene name "signal transducer and activator of transcription 3"; "act as transcription activators" |
| STAT3 **directly** activates MYC | Supported | PMID 29588647 | STAT3 translocates "to the nucleus where it binds to the promoters of genes including cell cycle regulators cyclin D1 or Myc and Twist1" |
| STAT3 **directly** activates SOX2 | **Not found** (only indirect/axis) | PMID 38965243; PMID 37305676 | "the EGFR/STAT3/SOX2 signaling" (38965243); "C-Myc and Sox2 genes show a strong correlation with VEGFR-2 through activation of JAK2/STAT3 signaling" (37305676). Neither says direct transcriptional activation. |
| STAT3 **directly** activates NANOG | **Not found** | PMID 29588647 | "activated STAT3 is known to cooperate with Nanog" (cooperation, not activation of the NANOG gene) |
| Hedgehog relieves Smoothened inhibition and activates GLI | Supported | NCBI Gene PTCH1 | after Hh binding, PTCH1 "is trafficked away from the primary cilium, relieving inhibition of the G-protein-coupled receptor smoothened" |
| | | PMID 32296030 | Hh ligand "binds to PTCH … removing the inhibition of SMO activating the transcription factor GLI and inducing it to enter the cell nucleus" |
| | | NCBI Gene GLI1 | "activated by the sonic hedgehog signal transduction cascade and regulates stem cell proliferation" |
| | | D-hedgehog | "plays an important role in the maintenance of stem cells" |
| GLI induces NANOG and SOX2 | Supported | PMID 32957513 | "GLI1 proteins regulate the expression of the pluripotency factors Nanog, octamer binding transcription factor 4 (OCT4), SOX2, WNT-2, CD44, and Kruppel-like factor 4 (KLF4)" |
| Shared program of OCT4, SOX2, NANOG, MYC, KLF4 maintains CSC identity | Supported (simplified) | PMID 37176108; NCBI Gene POU5F1, NANOG, SOX2 | Retroviral "OCT3/4, KLF4, and SOX2 … demonstrated enhanced CSC properties … chemoresistance … and tumorigenesis" (37176108); POU5F1 "plays a key role in … stem cell pluripotency"; NANOG "involved in embryonic stem (ES) cell proliferation, renewal, and pluripotency"; SOX2 "required for stem-cell maintenance in the central nervous system" |
| | | PMID 32296030 | Hh signalling upregulates "C-MYC, Nanog, Oct4" among CSC markers |
| Output: self-renewal, tumor initiation | Supported | PMID 16284686 | "Tumor initiating cells -- cancer stem cells have the ability of self-renewal and proliferation, are resistant to drugs" |
| Output: apoptosis resistance | Supported | PMID 31247937 | "CSC resistance to drug cytotoxicity is commonly associated with intrinsic or acquired defects and/or inefficient signaling in either the extrinsic or intrinsic pathway of apoptosis" |
| | | D-apoptosis | "The process of apoptosis may be blocked in cancer cells." |
| Output: differentiation block | Supported (simplified) | NCBI Gene NANOG | "The encoded protein can block ES cell differentiation" (shown in embryonic stem cells) |
| These underlie CSC resistance to conventional chemotherapy | Supported | PMID 16284686 | "Although standard chemotherapy kills most cells in a tumor, cancer stem cells remain viable." |
| | | PMID 33869685 | CSCs "manifest … therapeutic resistance" |
| *(Description)* Hedgehog panel: two receptors in series → GLI | Supported (simplified) | PMID 32296030 | "the transmembrane receptor PTCH on the target cell membrane binds to SMO and inhibits SMO activity". PTCH and SMO are the two membrane proteins, but neither is labelled in the figure. |
| *(Description)* Wnt receptor (multi-pass) | Supported (simplified) | PMID 32296030 | "the ligands combine with Fzd receptors and LRP coreceptors". The LRP co-receptor is not drawn. |
| *(Description)* KLF4 role | Supported (simplified) | NCBI Gene KLF4 | The RefSeq summary describes KLF4 in skin barrier function and the G1/S cell-cycle transition. Its stemness role rests on PMID 32957513 and 37176108 above. |

**Description problems carried into the verdict:** no ligands or receptors labelled; ligand arrows hit the membrane middle and no panel shows which side is outside the cell; one STAT3 is misshapen; the JAK/STAT transcription arrow floats above MYC; NANOG and SOX2 sit below the DNA in the Hedgehog panel with no link to GLI; four unlabelled ovals around β-catenin; nucleus outlines cut off; converging lines start at panel edges, not at gene products; the "Differentiation block" icon is unreadable; no key for "P". No spelling errors.

**Verdict: Needs review.** The "direct activator of SOX2 and NANOG" claim was Not found. OCT4 and KLF4 are in the caption but not drawn. There are many visual problems.

---

## Chapter-level notes (from the inventory)

1. **Broken in-text reference.** `2_Concept_and_Characteristics_of_Cancer_Stem_Cells.mdx:11` says "As shown in figure 1…". No such figure exists. Commit ac150f8 fixes this on `origin/development` and `origin/text-edits` but is **not on `main`**.
2. **No figure is referenced in the text.** None of the six figures, Video 15.4.1 or Table 15.2.1 is cited in the body text.
3. **Image filenames don't match figure numbers.** They keep names from the old section numbering: 15.2.1 → `15-2-2.png`, 15.3.1 → `15-3-3.png`, 15.4.1 → `15-3-1.jpg`, 15.4.3 → `15-3-4.jpg`, 15.4.4 → `15-4-5.png`, Video 15.4.1 → `15-4-3.mp4`. Only 15.4.2 matches.
4. **Old label in a comment.** Table 15.2.1's JSX comment (line 97) still says "Chapter 15, Figure 5".
5. **Caption format is inconsistent.** Figure 15.4.1's title ends with "?" and has no colon.
6. **Missing source lines.** 15.2.1, 15.3.1, 15.4.2 and 15.4.4 have no credit line. Provenance should be confirmed.
7. **Alt text differs from caption titles** for 15.3.1 and 15.4.2 (minor).
8. **Caption claims stronger than the body text.** 15.3.1 says "in most tumors" where the body says "not mutually exclusive" (line 55). 15.4.4 makes specific STAT3 and GLI mechanism claims. This report rates the first Not found and the STAT3→SOX2/NANOG "direct" part Not found.
9. **Placement.** Figure 15.4.4 sits above the 15.4.5 intro and would fit better beside *Targeting CSC-Specific Signaling Pathways* (line 180).
10. **Captions repeat the body text.** The 15.2.1 caption largely restates the surrounding paragraphs (lines 45–52, 63).
11. **Housekeeping checks were clean.** No numbering gaps, duplicate numbers, duplicate captions or unused assets. Merge dba47eb did not lose any figures.
12. **Video 15.4.1** was a still figure until commit 202bbc2 and now has a shortened caption. It was not fact-checked here.

---

## Method limits

**Approach**
- I compared captions with descriptions claim by claim, using only the two input files. I did not open the image files themselves.
- PubMed "review articles" means records tagged Publication Type = Review in PubMed. For open-access reviews I read the passage from the PMC full text of that same review, which is an NCBI copy of the article. Otherwise I used the PubMed abstract.
- I skipped primary research papers that searches surfaced, including Kabraji et al. 2017 (PMC5540189), Dey-Guha et al. 2015 (PMC4336804), PMID 29054988 (PMC4707053) and PMID 30911675. One of them says AKT1-low cells "do not express cancer stem cell markers". That is relevant to whether Figure 15.4.3 belongs in a CSC chapter, but it isn't cited as evidence because it is primary research.
- I asked the WebFetch tool for verbatim quotes, but I didn't use it for any passage I cite. Every quoted passage came from raw text downloaded with curl or E-utilities.

**Couldn't be reached**
- **NCI Visuals Online** (`visualsonline.cancer.gov/details.cfm?imageid=10574` for 15.4.3, and the search page) failed with a DNS error (`Could not resolve host` / `ENOTFOUND`) through both curl and WebFetch. That's why "ER+" and "green = AKT-high" are Not found. A search snippet suggested the record has the full caption, but snippets weren't used as evidence.
- **NCBI Bookshelf** pages NBK26896 (Alberts, *MBoC*, ABC transporters), NBK9847 (Lodish, *MCB*, ATP-driven pumps) and NBK3 (Dean, *Human ABC Transporter Superfamily*) returned a reCAPTCHA page to curl. NBK26896 and NBK9847 did the same through WebFetch. No Bookshelf text was used.
- **NCI Dictionary `/def/` pages** load their content with JavaScript, so curl got only an empty shell. I fetched the same definitions from NCI's glossary API instead. These terms had no entry: cancer-stem-cell, abc-transporter, dedifferentiation, stat3, smoothened, clonal-evolution, self-renewal, progenitor-cell, hedgehog, wnt-signaling-pathway, beta-catenin, efflux-pump, jak-stat-signaling-pathway. Keyword searches for smoothened, efflux, transporter, wnt, stat3 and catenin also found nothing.
- `cancer.gov/research/annual-plan/scientific-topics/drug-resistance` returned a binary PDF that wasn't parsed. Not used.
- I found no allowed source for "ATP → ADP + Pi" (15.4.2) or for the dark band in the 15.4.3 image.

### Access log

**Web searches (5)** were used only to find candidate sources:
1. `cancer.gov "What is drug resistance" infographic sensitive resistant therapy-induced resistant cancer cells` (standard)
2. `Kabraji Ramaswamy slow-cycling AKT-low breast cancer cells beta-1 integrin cancer.gov` (standard)
3. `"Treatment-Resistant Breast Cancer Cells" AKT-low Hes1-high NCI visuals online` (standard)
4. `"slow-cycling" "AKT-low" "beta-1 integrin" breast cancer cells image cancer.gov` (extended, limited to cancer.gov)
5. `cancer.gov NCI drug resistance research basic science mechanisms clinical trials overcome resistance` (standard, limited to cancer.gov)

**cancer.gov, fetched with curl**
- NCI Dictionary `/def/` pages (no text, JS-rendered): cancer-stem-cell, multidrug-resistance, drug-resistance, abc-transporter, p-glycoprotein, dedifferentiation, hedgehog-signaling-pathway, stat3, smoothened, tumor-heterogeneity, asymmetric-cell-division, clonal-evolution, apoptosis, self-renewal
- `webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>` for 22 terms. Returned text for drug-resistance, multidrug-resistance, p-glycoprotein, hedgehog-signaling-pathway, tumor-heterogeneity, apoptosis, stem-cell, differentiation.
- `webapis.cancer.gov/glossary/v1/Terms/search/...` for "stem cell", smoothened, efflux, transporter, hedgehog, wnt, stat3, catenin
- `www.cancer.gov/media/1155596/long-description` (OK)
- `www.cancer.gov/research/leading-progress/scientific-topics/what-is-drug-resistance-infographic` (OK)
- `www.cancer.gov/about-cancer/treatment/research/drug-combo-resistance` (OK)
- `www.cancer.gov/research/annual-plan/scientific-topics/drug-resistance` (PDF, not parsed)
- `www.cancer.gov/about-nci/organization/dcb/research-programs/artnet` (OK)
- `www.cancer.gov/about-nci/organization/dcb/research-programs/artnet/research-advances` (OK)
- `visualsonline.cancer.gov/` and `/results.cfm…` (DNS failure)
- `nci-media.cancer.gov/` (301; reachability test only)

**cancer.gov, fetched with WebFetch**
- `visualsonline.cancer.gov/details.cfm?imageid=10574` (ENOTFOUND)

**NCBI, via E-utilities and PMC tools (curl)**
- `esummary db=gene` for IDs 5243, 9429, 1499, 6774, 6608, 5727, 2735, 4609, 6657, 79923, 5460, 9314, 207, 3280, 3688, 4363
- `esearch db=pubmed`: about 30 queries with `review[pt]` (CSC division and hierarchy, clonal evolution vs. CSC model, ABC transporters, slow-cycling and quiescent cells, AKT1-low, STAT3/SOX2/NANOG, Hedgehog/GLI/NANOG, Wnt/β-catenin/MYC/SOX2, CSC signalling and chemoresistance)
- `esearch db=pmc`: AKT1low and related; "Dey-Guha asymmetric AKT1"; a combined STAT3/Nanog/Sox2/c-Myc/Wnt/Hedgehog/GLI1 CSC review query; several `review[filter]` queries (0 hits)
- `esearch db=books`: "multidrug resistance P-glycoprotein concentration gradient"; "ABC transporters multidrug resistance ATP hydrolysis"; `esummary db=books` for the hits
- `efetch db=pubmed` (XML records and abstracts) for about 100 candidate PMIDs, to screen publication type and abstract
- `efetch db=pmc` full text: PMC7005297, PMC5863838, PMC8576068, PMC4053234, PMC5396111, PMC5826678 (no body returned), PMC10897644, PMC5370042, PMC8024885, PMC8025565, PMC6961416, PMC12623568, PMC4139651, PMC6678716, PMC9959385, PMC7419713, PMC7999675, PMC10425754, PMC4707053 (primary, excluded), PMC7314965, PMC11202538, PMC7565963, PMC10179672, PMC11224386, PMC10247984, PMC11416093, PMC9917165
- `pmc.ncbi.nlm.nih.gov/tools/idconv` (PMID ↔ PMCID mapping)

**NCBI Bookshelf**
- curl: `www.ncbi.nlm.nih.gov/books/NBK26896/`, `/NBK9847/`, `/NBK3/` (reCAPTCHA)
- WebFetch: `/NBK26896/`, `/NBK9847/` (reCAPTCHA)

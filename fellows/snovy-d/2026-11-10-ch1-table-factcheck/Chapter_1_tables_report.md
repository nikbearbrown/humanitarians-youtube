# Chapter 1 — Table report

Same method as the figure check, adapted for tables: internal consistency, table vs. surrounding text (in place of the blind image description), and a fact-check of every cell against NCI, NCBI Gene, NCBI Bookshelf and PubMed reviews.

Urgency: **1** a student would learn something factually wrong · **2** could mislead, or a claim is Not found · **3** editorial only.

## Chapter table

| Table | Verdict | Urgency | Reason | Sources |
|---|---|---|---|---|
| 1.2.1 | Needs review | 2 | All 10 cells supported. The Mitochondria "dysfunction" cell describes a normal function rather than a cancer dysfunction. Color highlighting has no legend. | https://ncbi.nlm.nih.gov/books/NBK9915 ; https://www.cancer.gov/genetics ; https://www.cancer.gov/about-cancer/causes-prevention/genetics ; https://www.ncbi.nlm.nih.gov/books/NBK9897/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9100539 ; https://www.ncbi.nlm.nih.gov/books/NBK9889/ ; https://ncbi.nlm.nih.gov/sites/books/NBK563126 ; https://pmc.ncbi.nlm.nih.gov/articles/pmid/25920797 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8703019 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9102947 ; https://www.ncbi.nlm.nih.gov/books/NBK26882/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3753705 |
| 1.7.1 | Needs review | 2 | All 13 cell claims supported. Table conflicts with body text on apoptosis triggers (the text is wrong). Necrosis trigger given only as external injury, which does not fit tumor necrosis. | https://www.ncbi.nlm.nih.gov/books/NBK499821/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6340950 ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10049335/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8342812/table/T2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2117903/table/T1 ; https://journals.sagepub.com/doi/10.1080/01926230701320337 ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8016797/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4271212 ; https://pmc.ncbi.nlm.nih.gov/articles/4974939 ; https://pubmed.ncbi.nlm.nih.gov/21376230/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5272864 |

## Table 1.2.1: Major cellular organelles: primary function and cancer-relevant dysfunction

`content/docs/Chapter1/2_Cellular_Organelles_and_Their_Functions.mdx:43` · comparison case (table vs. text): **Match** · verdict: **Needs review** (urgency 2)

**Table vs. surrounding text**

| # | Table claim | In surrounding text |
|---|---|---|
| 1 | Nucleus houses genetic material and directs protein production | Agrees (1.2.1: DNA directs enzyme and protein production) |
| 2 | Ribosomes translate mRNA into protein | Agrees with section 1.4.4 (4_DNA_RNA_and_Protein_Synthesis.mdx:42, translation "occurs on ribosomes"); not stated in 1.2.2 itself |
| 3 | Ribosome biogenesis is upregulated in cancer cells | Not in text |
| 4 | Rough ER modifies proteins | Agrees (line 29: rER "primarily modifies synthesized proteins") |
| 5 | ER stress can trigger apoptosis or promote tumor survival | Partly: text describes ER stress, not its outcomes |
| 6 | Golgi sorts and routes proteins and lipids | Agrees (line 35) |
| 7 | Altered Golgi function → aberrant secretion in metastatic cells | Not in text |
| 8 | Mitochondria generate ATP via oxidative phosphorylation | Agrees (line 39) |
| 9 | Mitochondria are a hub for intrinsic apoptosis | Not in this section (covered in 1.7) |

**Fact-check (one claim per cell)**

| ID | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| N1 | Nucleus houses genetic material and directs protein production | Supported | [Cooper, The Cell: internal organization of the nucleus (NBK9915)](https://ncbi.nlm.nih.gov/books/NBK9915) ; [NCI: The Genetics of Cancer](https://www.cancer.gov/genetics) | Paraphrase: Cooper describes the nucleus as organizing the genetic material; NCI says genes are DNA sections carrying instructions to make proteins. |
| N2 | Mutations in nuclear DNA drive oncogenesis | Supported (simplified) | [NCI: The Genetics of Cancer (causes-prevention page)](https://www.cancer.gov/about-cancer/causes-prevention/genetics) | NCI: "Yes, cancer is a genetic disease." Caused by changes in genes controlling growth (paraphrase). |
| R1 | Ribosomes translate mRNA into protein | Supported | [Cooper, The Cell, Ch. 9 overview (NBK9897)](https://www.ncbi.nlm.nih.gov/books/NBK9897/) | Paraphrase: proteins are synthesized on ribosomes, including ribosomes bound to the ER membrane. |
| R2 | Ribosome biogenesis is upregulated in rapidly proliferating cancer cells | Supported | [Zisi et al. 2022, Targeting Ribosome Biogenesis in Cancer (PMC9100539)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9100539) | Review section heading: "Ribosome Biogenesis Is Often Increased in Cancer Cells". |
| E1 | Rough ER modifies proteins | Supported (simplified) | [Cooper, The Cell: The Endoplasmic Reticulum (NBK9889)](https://www.ncbi.nlm.nih.gov/books/NBK9889/) ; [StatPearls: Rough Endoplasmic Reticulum (NBK563126)](https://ncbi.nlm.nih.gov/sites/books/NBK563126) | Cooper: the rough ER "functions in protein processing". StatPearls adds synthesis, folding and sorting (paraphrase). |
| E2 | ER stress can trigger apoptosis or, when dysregulated, promote tumor survival | Supported | [Tameire et al. 2015, UPR in cancer, PMID 25920797](https://pmc.ncbi.nlm.nih.gov/articles/pmid/25920797) | Paraphrase: the UPR generally promotes survival, but under severe or prolonged stress switches to cell death; tumors use it to survive. |
| G1 | Golgi sorts and routes proteins and lipids | Supported (simplified) | [Cooper, The Cell, Ch. 9 overview (NBK9897)](https://www.ncbi.nlm.nih.gov/books/NBK9897/) ; [Bui et al. 2021, Golgi in invasion and metastasis (PMC8703019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8703019) | Paraphrase: the Golgi further processes and sorts proteins for transport (Cooper); it also mediates lipid glycosylation, lipid biosynthesis and intracellular trafficking (Bui). Lipid sorting as such is not stated. |
| G2 | Altered Golgi function contributes to aberrant secretion in metastatic cells | Supported | [Bajaj et al. 2022, Golgi dynamics in metastasis (PMC9102947)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9102947) | Paraphrase: cancer cells have a distinct secretome, partly from altered ER–Golgi trafficking that aids invasion and metastasis. |
| M1 | Mitochondria generate ATP via oxidative phosphorylation | Supported | [NCBI Bookshelf NBK26882 (oxidative breakdown of food molecules)](https://www.ncbi.nlm.nih.gov/books/NBK26882/) | Paraphrase: the final, mitochondrial stage of food breakdown produces most of the cell's ATP by oxidative phosphorylation. |
| M2 | Mitochondria are a central hub for intrinsic apoptosis signaling | Supported | [Tait & Green, PMID 24003207 (PMC3753705)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3753705) | Paraphrase: mitochondria are essential for caspase activation through the intrinsic (mitochondrial) pathway. |

**Issues**

- (Level 2, misleading or unclear) The Mitochondria cell in the "Cancer-relevant dysfunction" column describes a normal function ("central hub for intrinsic apoptosis signaling"), not a dysfunction. The other four rows name what goes wrong in cancer; this one does not (reviews describe deregulated mitochondrial apoptosis, i.e. resistance to apoptosis, in cancer). — *Bhat et al. (PMC5272864) — https://pmc.ncbi.nlm.nih.gov/articles/PMC5272864*
- (Level 3, editorial) Colored bold highlighting (blue for normal function, red for cancer) has no legend; the meaning is not explained anywhere on the page. — *Chapter_1_tables_inventory.md (Formatting)*

## Table 1.7.1: Apoptosis versus necrosis as modes of cell death

`content/docs/Chapter1/7_Cell_Death_Apoptosis_and_Necrosis.mdx:45` · comparison case (table vs. text): **Conflict** · verdict: **Needs review** (urgency 2)

**Table vs. surrounding text**

| # | Table claim | In surrounding text |
|---|---|---|
| 1 | Apoptosis trigger: intrinsic stress or extrinsic death signals | Conflict: line 41 says apoptosis "originates from intrinsic signals"; lines 17–19 agree with the table |
| 2 | Necrosis trigger: overwhelming external injury | Agrees (line 41: "overwhelming noxious stimulus from outside the cell") |
| 3 | Apoptosis process: caspase cascade | Agrees (line 17) |
| 4 | Necrosis: organelle swelling, membrane failure | Agrees (line 39) |
| 5 | Necrosis spills HSPs, uric acid, ATP, DNA, nuclear proteins | Agrees (line 41, same list) |
| 6 | Necrosis: inflammasome activation, IL-1β | Agrees (line 41) |
| 7 | Apoptosis: immunologically silent; contents in apoptotic bodies | Not in text |
| 8 | Cancer relevance of both | Not in text |

**Fact-check (one claim per cell)**

| ID | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| T1 | Apoptosis is triggered by intrinsic stress or extrinsic death signals | Supported | [StatPearls: Apoptosis (NBK499821)](https://www.ncbi.nlm.nih.gov/books/NBK499821/) | Paraphrase: StatPearls describes intrinsic (mitochondrial, stress-induced) and extrinsic (death receptor) pathways. |
| T2 | Necrosis is triggered by overwhelming external injury | Supported (simplified) | [Review: Apoptosis and apoptotic bodies (PMC6340950)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340950) ; [Zapletal et al. 2023, Necrosis in the tumor microenvironment (PMC10049335)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10049335/) | Paraphrase: a review describes necrosis as cell injury in response to acute external damage and trauma. In solid tumors, however, necrosis follows hypoxia and nutrient deprivation in the core (Zapletal). |
| P1 | Apoptosis proceeds through a caspase activation cascade | Supported | [StatPearls: Apoptosis (NBK499821)](https://www.ncbi.nlm.nih.gov/books/NBK499821/) | "All the pathways involve the activation of caspases as the final step." |
| P2 | Necrosis involves organelle swelling and progressive membrane failure | Supported | [Review, Table 2: Differences between apoptosis and necrosis (PMC8342812)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8342812/table/T2) | Paraphrase: necrosis shows cell swelling and swelling and rupture of mitochondria, lysosomes and organelle membranes. |
| I1 | Apoptosis keeps membrane integrity until late apoptotic body formation | Supported (simplified) | [Elmore 2007, Apoptosis: a review of programmed cell death, Table 1 (PMC2117903)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2117903/table/T1) | Elmore Table 1, apoptosis: "Intact cell membrane". |
| I2 | Necrosis ruptures the plasma membrane | Supported | [Elmore 2007, Apoptosis: a review of programmed cell death, Table 1 (PMC2117903)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2117903/table/T1) | Paraphrase: Elmore Table 1 lists a disrupted cell membrane for necrosis. |
| C1a | Apoptotic contents are contained in apoptotic bodies | Supported | [Elmore 2007, Apoptosis: a review of programmed cell death, Table 1 (PMC2117903)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2117903/table/T1) | Paraphrase: Elmore Table 1, cytoplasm retained in apoptotic bodies. |
| C1b | Apoptotic bodies are cleared by phagocytes | Supported | [Elmore 2007, Apoptosis: a review of programmed cell death (full text, SAGE)](https://journals.sagepub.com/doi/10.1080/01926230701320337) | Paraphrase: Elmore says apoptotic bodies are phagocytosed by macrophages, parenchymal cells or neoplastic cells and degraded in phagolysosomes. |
| C2 | Necrosis spills contents incl. HSPs, uric acid, ATP, DNA and nuclear proteins | Supported | [Review: Release mechanisms of major DAMPs, Apoptosis 2021 (PMC8016797)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8016797/) ; [Review: DAMP signaling and inflammation (PMC4271212)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271212) | Paraphrase: necrosis releases DAMPs including HMGB1, ATP, histones, HSPs and cell-free DNA; uric acid is a DAMP. |
| F1 | Apoptosis has no inflammatory consequence (immunologically silent) | Supported (simplified) | [StatPearls: Apoptosis (NBK499821)](https://www.ncbi.nlm.nih.gov/books/NBK499821/) ; [Review: Release mechanisms of major DAMPs, Apoptosis 2021 (PMC8016797)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8016797/) | Paraphrase: StatPearls calls apoptosis immunologically silent and non-lytic; Murao notes apoptotic cells can still release some DAMPs (e.g. ATP early). |
| F2 | Necrosis causes inflammasome activation and IL-1β secretion | Supported | [Review: DAMP signaling and inflammation (PMC4271212)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271212) ; [Review: PRRs and DAMPs after CNS injury, Exp Neurol 2014 (PMC4974939)](https://pmc.ncbi.nlm.nih.gov/articles/4974939) | Paraphrase: uric acid and ATP from dead cells activate the inflammasome (PMC4271212); inflammasome assembly activates caspase-1, which cleaves pro-IL-1β to its active form (PMC4974939). |
| X1 | Evasion of apoptosis is a hallmark; inducing it is a treatment goal | Supported | [Hanahan & Weinberg 2011, PMID 21376230](https://pubmed.ncbi.nlm.nih.gov/21376230/) ; [Bhat et al., ER-mediated UPR and mitochondrial apoptosis in cancer (PMC5272864)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5272864) | Paraphrase: resisting cell death is a hallmark; deregulated mitochondrial apoptosis in cancer is a therapeutic target. |
| X2 | The necrosis/apoptosis balance in tumors shapes immune infiltration and drug response | Supported (simplified) | [Zapletal et al. 2023, Necrosis in the tumor microenvironment (PMC10049335)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10049335/) | Paraphrase: necrosis is near-constant in solid tumors, affects immune evasion, and some therapies induce inflammatory necrosis. |

**Issues**

- (Level 2, misleading or unclear) Table and text disagree on what triggers apoptosis: the table says "Intrinsic stress or extrinsic death signals", but line 41 says apoptosis "originates from intrinsic signals". The table matches the extrinsic pathway described at line 19, so the body sentence is the one to fix. — *content/docs/Chapter1/7_Cell_Death_Apoptosis_and_Necrosis.mdx:19 and :41; StatPearls NBK499821*
- (Level 2, misleading or unclear) Necrosis trigger is given only as "Overwhelming external injury". That is accurate for necrosis in general (claim T2), but in solid tumors necrosis mostly arises internally from hypoxia and nutrient deprivation in the tumor core, which is the setting the table's own "Cancer relevance" row refers to. — *Zapletal et al. 2023 (PMC10049335) — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10049335/*
- (Level 3, editorial) Colored bold highlighting (blue for apoptosis, red for necrosis) has no legend; every necrosis entry is red, which may read as "bad" rather than as a column color. — *Chapter_1_tables_inventory.md (Formatting)*

## Chapter notes

1. Neither table is referred to in the chapter text (no "see Table …" anywhere in Chapter 1), matching the Chapter 1 figure notes.
2. Numbering: Table 1.2.1 and Table 1.7.1, one per section, no duplicates. Table 1.2.1 shares its number with Figure 1.2.1 and Table 1.7.1 with Video 1.7.1, in separate series (not an error).
3. Method: tables have no image, so the blind-description step was replaced by a table-vs-surrounding-text comparison. Each table cell was treated as one claim and checked against NCI, NCBI Gene, NCBI Bookshelf and PubMed reviews, as for figures.
4. Body-text problems seen next to the tables (outside table scope, not fact-checked): line 25 of 2_Cellular_Organelles says ribosome subunits are made of RNA that "may be ribosomal (rRNA), messenger (mRNA), or transfer (tRNA)"; line 39 says mitochondria act in signaling "both as steroid hormones and as messenger molecules", which reads as garbled; line 41 of 7_Cell_Death conflicts with the table on apoptosis triggers.
5. Both tables (and Chapter 2's Table 2.4.1) use colored bold text with no legend.
6. Method limits: PubMed pages returned a CAPTCHA, so reviews were read from PMC copies and search snippets; PMIDs are given where shown, otherwise PMC IDs.

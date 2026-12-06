# Chapter 11 Figures — Caption vs. Blind Description and Fact-Check Report

- **Chapter:** 11. Cancer Metabolism - The Warburg Effect and Beyond
- **Inputs (not edited):** `Chapter_11_figures_inventory.md` (captions and consistency findings), `Chapter_11_figures_blind_descriptions.md` (descriptions made without seeing the captions)
- **Date:** 2026-11-11
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms and the NCI Drug Dictionary), NCBI Gene, NCBI Bookshelf, and PubMed review articles. Every cited PMID was re-checked through PubMed E-utilities: all 52 are tagged "Review" (PMID 35011413 is a "Systematic Review"), and every cited PMC full-text ID belongs to its own PMID.
- **Verdict rules:** **Pass** means no conflict, no garbled or misspelled text or visual problem in the description, and every claim Supported. **Pass (simplified)** means the same, except some claims are Supported (simplified). Anything else is **Needs review**.
- **Result: 0 Pass, 0 Pass (simplified), 14 Needs review.** Classifications: 12 Match and 2 Conflict (11.3.3 and 11.4.2). No figure was classified "Caption too brief to compare". All four NCI micrographs have substantive captions, but their image-specific claims (stain colours, model, method, credit) can't be seen in an unlabeled image and couldn't be sourced.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 11.3.1 | **Needs review** (Match) | All caption claims are sourced (some simplified), but the image has layout and logic problems: "NAD⁺" is duplicated, the TCA/OXPHOS text floats with no arrow, the net-gain callout points at pyruvate, "2 Pyruvate" becomes one sphere, and the 2 NADH output goes nowhere. | NCI Dict "glycolysis"; NCBI Gene LDHA (3939); PMID 36551514; PMID 27437085; PMID 36984785; PMID 26918353; PMID 34749013 |
| 11.3.2 | **Needs review** (Match) | Image fits the caption, but the stain and model claims couldn't be checked: the NCI Visuals Online source page no longer resolves. The image also has no scale bar or legend, the caption duplicates 11.7.3's, and the figure sits in the wrong section (Reverse Warburg Effect). | NCI RAS Dialogue blog (Kashatus 2019), PMID 34661828, PMID 39736443, NCI Dictionary (mitochondria, pancreatic ductal adenocarcinoma, mouse model) |
| 11.3.3 | **Needs review** (Conflict) | The image draws HIF-1α as an *inhibitor* (T-bar) of the CAF glycolysis box, while the caption and sources say HIF-1α drives glycolysis. It also has the garbled label "Glucosis", places IDH1 (a cytosolic/peroxisomal enzyme) in the CAF mitochondrial TCA cycle, and shows unsupported SIRT3/NDUFA4L2 arrows and confusing O₂/ROS arrows. | PMID 29248131 (PMC5737780), PMID 35425996, PMID 34373744 (PMC8343997), PMID 39223656 (PMC11367794), PMID 21300172 (PMC3102770), PMID 24486645, PMID 39682281 (PMC11640239), PMID 36497259 (PMC9741289), PMID 34359884 (PMC8304710), NCBI Gene SLC16A3, SLC16A1, HIF1A, SLC2A1, IDH1, IDH3A, SIRT3, NDUFA4L2 (COXFA4L2), CAV1 |
| 11.4.1 | **Needs review** (Match) | The "15×" ratio in both the caption and the image doesn't match the figure's own numbers (~32 vs 2 ATP is 16×), no source states a fold value, and the "~32 ATP" total is a simplification of a range that sources give as ≈30 to 38. | NCI Dict "mitochondria", "glycolysis"; PMID 34749013; PMID 34502416; PMID 38542116; PMID 27437085 |
| 11.4.2 | **Needs review** (Conflict) | The caption checks out against sources, but the image exports **isocitrate** (not citrate) from the mitochondrion to make cytosolic acetyl-CoA. That conflicts with the caption's "generating citrate for fatty acid synthesis" and with the review literature. The image also has a two-headed green arrow that conflicts with its own legend, plus several unlabeled or ambiguous connectors. | PMID 26001655, PMID 38339256 (PMC10854907), PMID 25476909, PMID 27510477, PMID 36497259 (PMC9741289), PMID 31847543 (PMC7533892), PMID 34733852 (PMC8558415), PMID 34359884 (PMC8304710), NCBI Gene PDK1, PDHA1, HIF1A, IDH1, IDH2 |
| 11.5.1 | **Needs review** (Match) | The caption claims are supported, but the image draws glucose inside the mitochondrion (glycolysis is cytosolic) and places the CTP transporter mostly outside the membrane. The "Acetyl-CoA cannot cross this membrane" callout is supported only by inference. | NCBI Gene ACLY (47), SLC25A1 (6576); NCI Dict "phospholipid"; PMID 29784041; PMID 31819192; PMID 33499062; PMID 33679780; PMID 33425906; PMID 34803494; PMID 30102953; PMID 34749013 |
| 11.5.2 | **Needs review** (Match) | The caption claims are supported, several in simplified form. The image has visual and logic problems: one import channel on the outer membrane only (the carnitine shuttle spans both membranes), a dead-end citric acid cycle, and a callout pointing at empty cytoplasm. | NCI Dict "fatty acid", "carnitine"; NCBI Gene CPT1A (1374), CPT2 (1376), SLC25A20 (788); PMID 29551309; PMID 31819192; PMID 30102953; PMID 34249411; PMID 29784041; PMID 33072764 |
| 11.5.3 | **Needs review** (Match) | The core claims (CAF FASN upregulation, lipid secretion and uptake by cancer cells) are supported by reviews. The "energy demands" framing is simplified. The "nutrient reservoir" and "chemoattractant" claims were not found in an allowed source. The description reports inconsistent lipid icons and an ambiguous loop arrow. | PMID 34373744 (Theranostics 2021 review), PMID 41862733 (Oncogene 2026 review), PMID 36046791 (Front Endocrinol 2022 review), PMID 35945203 (Oncogenesis 2022 review), NCBI Gene FASN (2194), NCI Dictionary "tumor microenvironment" |
| 11.6.1 | **Needs review** (Match) | The caption claims are supported, some only in simplified form. But the image's "c-MYC regulates SHMT expression" arrow points at THF instead of SHMT, and glycine is drawn with a stereo wedge that implies a stereocenter glycine does not have. | NCBI Gene SHMT1, SHMT2, MYC; PMID 34476002 (PMC8408114); PMID 40738465 (PMC12396016) |
| 11.7.1 | **Needs review** (Match) | The image fits the stain description, but "very metabolically active, as evident from many mitochondria" and the confocal provenance couldn't be supported. The NCI source page doesn't resolve, the image has no scale bar or legend, and it shows a normal fibroblast in the CAF section. | NCI Dictionary (fibroblast, collagen, extracellular matrix, mitochondria), PMID 34297930, PMID 9830451, PMID 7961005 |
| 11.7.2 | **Needs review** (Match) | Reviews support CAF→prostate cancer mitochondrial transfer, CDE uptake by pancreatic and prostate cancer cells, KRAS independence, metabolic reprogramming, and amino-acid delivery to starved cells. Two claims were not found: that the transferred mitochondria are "functional" (one review says function was not studied) and "sustaining rapid division under hypoxic conditions". The description also reports layout problems. | PMID 34373744 (Theranostics 2021 review), PMID 31058816 (Cancers 2019 review), PMID 35058933 (Front Immunol 2021 review), PMID 41190394 (Biomol Biomed 2025 review), NCI Dictionary "exosome" |
| 11.7.3 | **Needs review** (Match) | The caption is a word-for-word duplicate of 11.3.2's. The stain and model claims couldn't be checked because the NCI source page doesn't resolve, and the image has no scale bar or legend. The figure is also off-topic for 11.7.3 (Alanine Metabolism). | NCI RAS Dialogue blog (Kashatus 2019), PMID 34661828, PMID 39736443, NCI Dictionary (mitochondria, pancreatic ductal adenocarcinoma, mouse model) |
| 11.8.1 | **Needs review** (Match) | AZD3965 is described as MCT1-selective with only partial MCT2 activity and no MCT4 activity, yet the figure draws it blocking the "MCT1/MCT4" transporter. "ACCA" is a nonstandard name for CHC, which no allowed source lists as an MCT1/2 inhibitor under that name. H⁺ is drawn crossing membranes without a transporter, although MCTs are proton-linked. | NCI Drug Dictionary "MCT1 inhibitor AZD3965", PMID 35011413 (systematic review), PMID 40739792 (Br J Pharmacol 2025 review), PMID 32388280 (Eur J Med Chem 2020 review), PMID 34373744 (Theranostics 2021 review), PMID 31058816 (Cancers 2019 review), NCBI Gene SLC16A1 / SLC16A7 |
| 11.8.2 | **Needs review** (Match) | The hypoxia biology checks out, but nothing in the image marks hypoxia, and "single cell resolution", the HER2+ model and the transparent tumor tomography method couldn't be checked against allowed sources. The image also has visual problems: "um" instead of µm, an overlapping "0 0" and no color legend. | NCI Dictionary (hypoxia, hypoxia-inducible factor, HER2 positive, tumor microenvironment), PMID 32751958, PMID 33436044, PMID 37261345 |

Status key for the claim tables: **Shown**, **Not shown** or **Conflicting** compares each caption claim with the blind description. Fact-check verdicts are **Supported**, **Supported (simplified)**, **Contradicted** or **Not found**. "C" means a caption claim, and "D" means something the description says the figure shows that the caption doesn't mention.

---

## Per-figure details

### Figure 11.3.1 — Glycolysis and the NAD⁺ Regeneration Cycle (`11-3-1.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** All caption claims are sourced (some simplified), but the image has layout and logic problems: "NAD⁺" is duplicated, the TCA/OXPHOS text floats with no arrow, the net-gain callout points at pyruvate, "2 Pyruvate" becomes one sphere, and the 2 NADH output goes nowhere.
**Sources (short):** NCI Dict "glycolysis"; NCBI Gene LDHA (3939); PMID 36551514; PMID 27437085; PMID 36984785; PMID 26918353; PMID 34749013

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Glycolysis converts one glucose into two pyruvate | Shown | Section 1: Glucose → Glycolysis → "2 Pyruvate". Section 2 then shows only one "Pyruvate" sphere. |
| 2 | Glycolysis takes place in the cytosol | Shown | "Glycolysis (Cytosol)" header and "Cytosol" box. |
| 3 | Net gain of 2 ATP | Shown | "Net gain: 2 ATP per glucose", plus "2 ATP consumed" and "4 ATP produced". |
| 4 | Produces 2 NADH | Shown | "2 NADH" output. |
| 5 | NAD⁺ must be regenerated from NADH for glycolysis to continue | Shown | Note box and the "NAD⁺ recycled → sustains glycolysis" loop. No NADH → NAD⁺ conversion is drawn. |
| 6 | Under aerobic conditions, NAD⁺ is regenerated in the mitochondria via oxidative phosphorylation | Not shown | The aerobic branch sends pyruvate to the mitochondrion. No NADH or NAD⁺ appears on that branch. |
| 7 | Under anaerobic conditions or in the Warburg effect, NAD⁺ is regenerated in the cytosol as LDH converts pyruvate to lactate | Shown (partly) | "Anaerobic Conditions / Fermentation → Lactate" + NAD⁺ is drawn. LDH is not named, and the Warburg effect is not mentioned. |
| 8 | This allows sustained glycolytic flux independent of oxygen | Shown | "NAD⁺ recycled → sustains glycolysis." |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| 1 | C: One glucose → two pyruvate, in the cytosol | Supported | PMID 27437085 (Toxicol Res 2016, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC4946416/ | "Glycolysis is the primary metabolic pathway in the cytoplasm that converts glucose to two pyruvate molecules." |
| 2 | C: Net gain of 2 ATP and 2 NADH | Supported | PMID 38542116 (Int J Mol Sci 2024, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC10970388/ | "the net yield of the glucose-to-pyruvate oxidation is two ATP and two NADH." |
| 3 | C: NAD⁺ must be regenerated from NADH for glycolysis to continue | Supported | PMID 36551514 (Cancers 2022, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC9776395/ | "For continual glycolysis, NAD + needs to be regenerated, usually by the LDHA reaction, completing a redox-neutral cycle." |
| 4 | C: Under aerobic conditions, NAD⁺ is regenerated "in the mitochondria via oxidative phosphorylation" | Supported (simplified) | PMID 36551514; PMID 27437085 | 36551514: "the outer and inner mitochondrial membranes are impermeable to NAD + and NADH … The indirect transfer of NADH through the mitochondrial membranes depends on the well-known malate-aspartate (MAS) and glycerol-3-phosphate (GPS) shuttles". 27437085: "Increased glycolysis alters the glycerol-3-phosphate and malate-aspartate shuttles … requiring the cancer cells to oxidize NADH to regenerate NAD + in the cytosol by LDH." Cytosolic NADH is reoxidized indirectly through shuttles; it does not enter the mitochondria. |
| 5 | C: Anaerobically or in the Warburg effect, LDH converts pyruvate to lactate and regenerates NAD⁺ in the cytosol | Supported | NCBI Gene LDHA, https://www.ncbi.nlm.nih.gov/gene/3939; PMID 36551514 | Gene: "catalyzes the reversible conversion of pyruvate to lactate with the concomitant oxidation of NADH to NAD in anaerobic glycolysis." 36551514: "It is equally important for the Warburg effect because while converting pyruvate to lactate, it facilitates the continuous glycolytic flow by regenerating NAD + from NADH produced in the preceding glycolytic reactions." |
| 6 | C: Sustained glycolytic flux independent of oxygen | Supported | PMID 36551514 | "they mainly metabolized glucose via pyruvate to lactate by LDH regardless of the presence of oxygen (coined as the Warburg effect by Efraim Racker in 1972 [ 7 ])." |
| 7 | D: "2 ATP consumed", "4 ATP produced" | Supported | PMID 36984785 (Metabolites 2023, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC10051753/; PMID 26918353 (Oncotarget 2016, Review) | 36984785: "2 ATP molecules are consumed in the preparatory phase and 4 ATP molecules are generated in the payoff phase in glycolysis, resulting in a net production of 2 ATP molecules per glucose molecule." |
| 8 | D: Aerobic branch: pyruvate → mitochondria → citric acid cycle → OXPHOS → CO₂ + H₂O | Supported | PMID 34749013 (Mol Metab 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC8637646/; PMID 27437085 | 34749013: "glycolysis is the cytosolic conversion of glucose into two molecules of pyruvate, which are then oxidized in the mitochondria, yielding ≈30 ATP, CO 2 and H 2 O per glucose molecule". |
| 9 | D: "Fermentation regenerates NAD⁺ — not primarily to produce lactate, but to allow glycolysis to continue." | Supported | PMID 36551514 | "the main objective of LDH activity apart from pyruvate/lactate production, i.e., the recycling of NADH/NAD + , and its significance for cancer cell metabolism." |
| 10 | D: Glycolysis does not need oxygen. Linked to oxygen-using reactions, it yields more energy. | Supported | NCI Dictionary "glycolysis", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/glycolysis | "glucose (sugar) is partially broken down by cells in enzyme reactions that do not need oxygen … When glycolysis is linked with other enzyme reactions that use oxygen, more complete breakdown of glucose is possible and more energy is produced." |

#### Description problems (from blind description)
- These drive the verdict:
  - "NAD⁺" appears twice, once in the box and once as a label under it.
  - The "Citric Acid Cycle → Oxidative Phosphorylation → CO₂ + H₂O" text floats with no connecting arrow.
  - The "Net gain: 2 ATP" callout points at "2 Pyruvate", not at the ATP.
  - Section 1 shows "2 Pyruvate", but section 2 shows a single "Pyruvate".
  - The "2 NADH" output goes nowhere. NADH is never shown being consumed, so the NADH → NAD⁺ cycle the caption describes is not drawn.
- Minor issues:
  - The organelle is labeled "Mitochondria" (plural), but only one is drawn.
  - The top quarter of the image is empty.
- No misspellings.

#### Notes
- The caption's aerobic claim (#6) is not illustrated. The figure shows no NADH or NAD⁺ on the aerobic branch. Fix: add an NADH → mitochondria (shuttle) arrow, or soften the caption.
- LDH is named only in the caption. Labeling the pyruvate → lactate arrow "LDH" would align the two.
- Sources differ on the aerobic ATP total (≈30 to 36). This figure states no total, so it is not affected.

---

### Figure 11.3.2 — Mitochondrial Dynamics in Pancreatic Cancer (`11-2-2.jpg`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** Image fits the caption, but the stain and model claims couldn't be checked: the NCI Visuals Online source page no longer resolves. The image also has no scale bar or legend, the caption duplicates 11.7.3's, and the figure sits in the wrong section (Reverse Warburg Effect).
**Sources (short):** NCI RAS Dialogue blog (Kashatus 2019), PMID 34661828, PMID 39736443, NCI Dictionary (mitochondria, pancreatic ductal adenocarcinoma, mouse model)

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Mitochondrial staining shown in red | Shown | The description has a red "fibrous, network-like signal that fills the cytoplasm", which fits a mitochondrial network. The figure has no legend, so the channel's identity isn't stated in the image. |
| 2 | Nuclear staining shown in blue | Shown | "Blue marks oval nuclei", with nucleolus-like spots. |
| 3 | Subject is abnormal pancreatic ducts | Shown (consistent) | The description shows cells "arranged radially around a central dark, irregular, star-shaped space", forming a gland-like ring. That fits a duct, but the image can't show that the duct is pancreatic or abnormal. |
| 4 | Tissue is from a mouse model of human pancreatic ductal carcinoma | Not shown | Provenance only. Nothing in the image indicates species or model. |
| 5 | Mitochondrial shape changes occur throughout pancreatic cancer progression | Not shown | This is a general statement. A single frame can't show progression. |
| 6 | Mitochondrial-dynamics machinery may be a promising therapeutic target | Not shown | This is a general statement, not visual content. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1–C2 | In this image, red = mitochondrial stain and blue = nuclear stain | Not found | The original NCI Visuals Online record (`visualsonline.cancer.gov/details.cfm?imageid=10497`) couldn't be reached: the hostname doesn't resolve (NXDOMAIN). | No fetched text. A search-engine summary attributed this wording to an NIH media record, but search summaries can't be used. |
| C3–C4 | The image shows abnormal pancreatic ducts from a mouse model of human pancreatic ductal carcinoma | Not found (image provenance) | Same unreachable NCI record. As background: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pancreatic-ductal-adenocarcinoma and https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mouse-model | PDAC: "Pancreatic ductal adenocarcinoma forms in exocrine cells of the pancreas. Exocrine pancreas cells make up the glands and ducts…". Mouse model: "The use of special strains of mice to study a human disease or condition…". These define the terms but don't confirm what this image shows. |
| C5 | Mitochondrial shape changes occur throughout the progression of pancreatic cancer | Supported (simplified) | NCI RAS Dialogue blog, D. Kashatus, "The Role of Mitochondrial Dynamics in Ras-driven Cancers", 18 Nov 2019: https://www.cancer.gov/research/key-initiatives/ras/news-events/dialogue-blog/2019/kashatus (redirects; text fetched from https://frederick.cancer.gov/node/7315). Also PMID 39736443 (Review). | Blog: "Observations that mitochondrial shape is different in tumor cells started emerging around 10 years ago… solid evidence emerged that mitochondrial shape changes are direct consequences of oncogene activation"; "…demonstrating the importance of mitochondrial dynamics in KRAS-driven pancreatic cancer and revealing how this morphological shift is fundamental to Ras-driven metabolic reprogramming." PMID 39736443: "…the impact of mitochondrial dynamics alterations, including fission and fusion processes, on PDAC progression and tumorigenesis." Neither source says the changes occur "throughout" progression. |
| C6 | The machinery that regulates mitochondrial dynamics may be a promising new therapeutic target | Supported | Kashatus NCI blog (above). PMID 34661828 (Review). | Blog: "mitochondrial fission and mitophagy may be attractive targets for pancreatic cancer and other Ras-driven malignancies"; "…small molecules capable of selectively targeting the mitochondrial dynamics machinery, as this looks to be a promising new avenue in the fight against cancer." PMID 34661828: "targeting the mitochondrial dynamics regulator could be a potential therapeutic approach for cancer treatment." |
| D1 | (General) mitochondria are cytoplasmic organelles, which fits a cytoplasmic red signal around nuclei | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mitochondria | "Small structures in a cell that are found in the cytoplasm (fluid that surrounds the cell nucleus)." |

#### Description problems (from blind description)
- **No scale bar and no channel legend.** The image doesn't say what red and blue mark. This visual problem drives the verdict.
- No labels for any structure. This also counts toward the verdict.
- The image is slightly soft or blurry at full size. Minor.
- No garbled text, since the image has no text.

#### Notes
- **Duplicate caption:** this caption body and source line are word-for-word the same as Figure 11.7.3's. Only the titles differ ("Dynamics" vs. "Shape").
- **Placement mismatch:** the figure sits in 11.3.2 "The Reverse Warburg Effect", which is about lactate exchange between CAFs and tumor cells. Nothing in the image or caption is about the reverse Warburg effect.
- **Same image as 11.7.3?** The two blind descriptions (11-2-2.jpg vs. 11-6-3.jpg) share a style: red cytoplasmic signal, blue nuclei with spots, and cells ringed around a central dark lumen. The layouts differ, though. 11-2-2 has a band of strongly blue nuclei with little red at the lower left and red structures at the right and bottom-right edges. 11-6-3 has a separate dark empty region at the lower right and dark stroma-like areas at the upper right and bottom left. The files also differ in size (1500² vs. 1000²) and MD5. Together this suggests two different fields from the same NCI set, not a resize of one image. A web search listed two separate NCI Visuals Online records, "Mitochondrial Dynamics in Pancreatic Cancer" (imageid 10497) and "Mitochondrial Shape in Pancreatic Cancer" (imageid 10498), which match the two titles. Neither page could be fetched, so this is only a lead.
- The source line credits "David Kashatus / NIH National Cancer Institute". The fetched NCI blog confirms David Kashatus studies mitochondrial dynamics in Ras-driven and pancreatic cancer, but it doesn't confirm this specific image.

---

### Figure 11.3.3 — Metabolic Crosstalk Between CAFs and Cancer Cells — The Reverse Warburg Effect (`11-3-2.png`)
**Classification:** Conflict
**Verdict:** Needs review
**Reason:** The image draws HIF-1α as an *inhibitor* (T-bar) of the CAF glycolysis box, while the caption and sources say HIF-1α drives glycolysis. It also has the garbled label "Glucosis", places IDH1 (a cytosolic/peroxisomal enzyme) in the CAF mitochondrial TCA cycle, and shows unsupported SIRT3/NDUFA4L2 arrows and confusing O₂/ROS arrows.
**Sources (short):** PMID 29248131 (PMC5737780), PMID 35425996, PMID 34373744 (PMC8343997), PMID 39223656 (PMC11367794), PMID 21300172 (PMC3102770), PMID 24486645, PMID 39682281 (PMC11640239), PMID 36497259 (PMC9741289), PMID 34359884 (PMC8304710), NCBI Gene SLC16A3, SLC16A1, HIF1A, SLC2A1, IDH1, IDH3A, SIRT3, NDUFA4L2 (COXFA4L2), CAV1

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Reverse Warburg effect = metabolic symbiosis in which CAFs shift toward aerobic glycolysis | Shown | CAF box Glucose → "Glucosis" [sic] → Pyruvate → Lactate. |
| 2 | CAFs convert glucose to lactate | Shown | Same box; the pathway label is the garbled "Glucosis". |
| 3 | …via HIF-1α-driven upregulation of glycolytic enzymes | **Conflicting** | HIF-1α is drawn with a T-bar (⊣) onto the glycolysis box, which reads as inhibition. The pointed activating arrow belongs to SIRT3, not HIF-1α. |
| 4 | CAFs export lactate through MCT4 | Shown | Lactate exits through "MCT4" on the CAF membrane. |
| 5 | Tumor cell imports lactate via MCT1 | Shown | Lactate enters through "MCT1" on the tumor membrane. |
| 6 | Tumor cell oxidizes lactate through OXPHOS | Shown | Lactate → joins Pyruvate → "OXPHOS" loop. The loop's arrow logic is odd (see problems). |
| 7 | …to generate large quantities of ATP | Not shown | ATP is not drawn anywhere in the figure. |
| 8 | Additional crosstalk through IL-6 signaling | Shown | IL-6 spheres with arrows to both cells. |
| 9 | …miRNA/lncRNA exchange | Shown | "miRNA / lncRNA" arrow from CAF to tumor cell. The arrow is one-way, not an exchange. The first letter of "lncRNA" is ambiguous (l vs I). |
| 10 | …and ROS production | Shown | "ROS" box between the cells. |
| 11 | …collectively reprogramming the metabolic landscape to support tumor growth | Not shown | General statement. Nothing in the image shows growth. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1 | Reverse Warburg effect: CAFs shift to aerobic glycolysis and metabolically support cancer cells (symbiosis) | Supported | PMID 29248131 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC5737780/) | "The Reverse Warburg Effect describes when glycolysis in the cancer-associated stroma metabolically supports adjacent cancer cells." |
| C1b | (same) | Supported | PMID 35425996 (Review) | "CAFs undergo aerobic glycolysis and produce high levels of energy‑rich 'fuels' (such as pyruvate, ketone bodies, fatty acids, and lactic acid). In turn, these energy‑rich 'fuels' then 'feed' cancer cells." |
| C2/C3 | CAF glucose → lactate via HIF-1α-driven upregulation of glycolytic enzymes | Supported | PMID 29248131 (PMC5737780) | "HIF1A acts as a powerful inducer of glycolysis by increasing the expression and activity of glucose transporters, such as GLUT1 and GLUT3, and glycolytic enzymes, including hexokinase 2 (HK2) and lactate dehydrogenase"; "When HIF1A is activated in breast cancer associated fibroblasts, it has been shown to cause … an increase in lactate production, consistent with a glycolytic phenotype" |
| C4 | CAFs export lactate via MCT4 | Supported | PMID 29248131 (PMC5737780) | "MCT4, on the other hand, is upregulated in lactate exporting, glycolytic cells"; "after co-incubation, MCT4 was selectively expressed on CAFs" |
| C4b | MCT4 is a lactate transporter | Supported | NCBI Gene SLC16A3 https://www.ncbi.nlm.nih.gov/gene/9123 | "Lactic acid and pyruvate transport across plasma membranes is catalyzed by members of the proton-linked monocarboxylate transporter (MCT) family" |
| C5 | Tumor cell imports lactate via MCT1 | Supported | PMID 29248131 (PMC5737780) | "MCT1 has been found to be upregulated in OXPHOS cancer cells that have increased uptake of lactate" |
| C5b | (same) | Supported | NCBI Gene SLC16A1 https://www.ncbi.nlm.nih.gov/gene/6566 | "a proton-linked monocarboxylate transporter that catalyzes the movement of many monocarboxylates, such as lactate and pyruvate, across the plasma membrane" |
| C6/C7 | Tumor cell oxidizes lactate by OXPHOS to make large quantities of ATP | Supported | PMID 35425996 (Review) | "The mitochondrial oxidative phosphorylation system produces a large quantity of ATP, such that tumor cells have a higher proliferation ability." |
| C8 | IL-6 signaling as stromal–tumor crosstalk | Supported (simplified) | PMID 34373744 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC8343997/); PMID 39223656 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC11367794/) | "It is well-established that CAFs are the main source of IL-6 in TME in different types of tumors"; "CAFs release bioactive molecules (IL-6, proteins, and miRNAs) into the ECM". The sources mainly describe IL-6 effects on immune cells and cachexia, not a direct metabolic IL-6 link to tumor cells. |
| C9 | miRNA/lncRNA exchange | Supported | PMID 34373744 (PMC8343997) | "Specific exosomes released from CAFs can be internalized by cancer cells and contribute to the progression and metastasis by transferring various types of substances (e.g., miRNA, proteins, mRNA, and lncRNAs)" |
| C10 | ROS production as part of the crosstalk | Supported | PMID 24486645 (Review); PMID 34373744 (PMC8343997) | "These catabolic phenotypes observed in CAFs are secondary to a ROS-induced metabolic stress response."; "as a key regulator of tumor-CAF metabolic interactions, ROS can strongly influence the behavior and function of CAFs and tumor cells." |
| C11 | Collectively reprograms metabolism to support tumor growth | Supported | PMID 24486645 (Review) | "These catabolic CAFs then create a nutrient-rich microenvironment, to metabolically support tumor growth" |
| D1 | HIF-1α **inhibits** (⊣) CAF glycolysis | **Contradicted** | PMID 29248131 (PMC5737780) | "HIF1A acts as a powerful inducer of glycolysis…" (see C2/C3) |
| D2 | SIRT3 activates (→) CAF glycolysis | Not found | PMID 39682281 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC11640239/); NCBI Gene SIRT3 https://www.ncbi.nlm.nih.gov/gene/23410 | No fetched text says SIRT3 activates glycolysis. The fetched sources point the other way: "SIRT3 acts as a tumor suppressor by destabilizing HIF-1α" (39682281) and "found exclusively in mitochondria, where it can eliminate reactive oxygen species" (Gene). |
| D3 | GLUT1 takes glucose into CAFs | Supported | PMID 34373744 (PMC8343997); NCBI Gene SLC2A1 https://www.ncbi.nlm.nih.gov/gene/6513 | "human prostate cancer (PCa) cells induced a high expression of GLUT1 and MCT4 in CAFs, which increased the glucose uptake and lactate output by the CAFs." |
| D4 | IDH3α acts at citrate→α-ketoglutarate in the CAF TCA cycle | Supported (simplified) | NCBI Gene IDH3A https://www.ncbi.nlm.nih.gov/gene/3419; PMID 34373744 (PMC8343997) | "NAD(+)-dependent isocitrate dehydrogenases catalyze the allosterically regulated rate-limiting step of the tricarboxylic acid cycle"; "a decrease in IDH3α … promotes glycolysis in CAFs". The substrate is isocitrate, and the figure leaves isocitrate out. |
| D5 | IDH1 acts in the CAF mitochondrial TCA cycle (citrate→α-KG) | **Contradicted** (localization) | NCBI Gene IDH1 https://www.ncbi.nlm.nih.gov/gene/3417 | "The protein encoded by this gene is the NADP(+)-dependent isocitrate dehydrogenase found in the cytoplasm and peroxisomes." |
| D6 | IDH1 → ROS (IDH1 produces ROS) | Not found | PMID 36497259 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC9741289/) | The only related text says the opposite direction: "Decreased IDH1 expression leads to a decrease in NADPH in cells, which promotes … the generation of ROS". |
| D7 | NDUFA4L2 → citrate | Not found | NCBI Gene 56901 (now COXFA4L2) https://www.ncbi.nlm.nih.gov/gene/56901; PMID 34359884 (Review; PMC8304710) | The sources describe an electron-transport role, not a role at citrate: "Involved in cellular response to hypoxia and negative regulation of mitochondrial electron transport, NADH to ubiquinone" (Gene); "HIF-1 elicited a switch of ECT complex I subunit … to … NDUFA4L2, a less active subunit, to decelerate electron transfer" (34359884). |
| D8 | TGF-β activates (→) autophagy in CAFs | Supported | PMID 34373744 (PMC8343997) | "activation of TGF-β signaling in CAFs increase oxidative stress, autophagy/mitophagy, and aerobic glycolysis, which may be associated with downregulation of caveolin-1 (Cav-1)" |
| D9 | Cav-1 inhibits (⊣) autophagy | Supported (simplified) | PMID 21300172 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC3102770/) | "a loss of Cav-1 in the tumor microenvironment is indeed sufficient to induce autophagy". This is a loss-of-function finding; the T-bar is a simplification. |
| D10 | Tumor-cell OXPHOS produces α-ketoglutarate; O₂ then leads to ROS | Not found | — | No fetched source describes this arrow sequence. |
| D11 | "Glucosis" (pathway label) | Not found (not a standard term) | — | No allowed source uses "glucosis". It looks like a garbled "Glycolysis". |

#### Description problems (from blind description)
- **"Glucosis"**: a garbled or misspelled pathway name. This alone triggers Needs review.
- **HIF-1α drawn with a T-bar (inhibition) on glycolysis**. It conflicts with the caption and is contradicted by PMID 29248131. This is a key driver of the verdict.
- IDH1 is drawn inside the mitochondrial TCA cycle, but NCBI Gene places it in the cytoplasm and peroxisomes. SIRT3, NDUFA4L2 and IDH1→ROS arrows have no support in the sources. This drives the verdict.
- The tumor-cell OXPHOS loop outputs α-ketoglutarate, and O₂ is drawn both entering and leaving before ROS. The arrow logic is confusing.
- The TCA cycle leaves out isocitrate and the steps between α-KG and succinate (simplification).
- "lncRNA" vs "IncRNA" is ambiguous in the font. The "miRNA / lncRNA" arrow is one-way while the caption says "exchange".
- The glucose sphere inside the CAF is not connected to the pathway box. Both nuclei are cut off. "Autophagy" text overlaps the membrane. ROS sits in the extracellular space. There is no legend for the IL-6 or O₂ spheres.
- ATP is not drawn, although the caption stresses "large quantities of ATP".

#### Notes
- Every caption claim is supported by an allowed review. The problems are in the artwork, not the caption text.
- The figure has no source line. Inventory: redrawn PNG.

---

### Figure 11.4.1 — Mitochondria and ATP Production (`11-3-2-1.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The "15×" ratio in both the caption and the image doesn't match the figure's own numbers (~32 vs 2 ATP is 16×), no source states a fold value, and the "~32 ATP" total is a simplification of a range that sources give as ≈30 to 38.
**Sources (short):** NCI Dict "mitochondria", "glycolysis"; PMID 34749013; PMID 34502416; PMID 38542116; PMID 27437085

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Mitochondria dramatically amplify cellular energy production | Shown | Two panels: "Without" vs "With Mitochondria". |
| 2 | Glycolysis alone yields only 2 ATP per glucose | Shown | "Total yield: 2 ATP per glucose." |
| 3 | Mitochondria import pyruvate | Shown | "Pyruvate imported." |
| 4 | Pyruvate oxidation is completed via the citric acid cycle and oxidative phosphorylation | Shown | Both are drawn inside the mitochondrion. |
| 5 | Total yield is ~32 ATP | Shown | "Total yield: ~32 ATP per glucose" = 2 + "30 ATP". |
| 6 | Roughly 15 times greater than anaerobic glycolysis alone | Shown | "15×" appears twice. Caption and figure agree with each other, but both clash with their own numbers (32 / 2 = 16). |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| 1 | C: Mitochondria dramatically amplify energy production | Supported | NCI Dictionary "mitochondria", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mitochondria; NCI Dictionary "glycolysis", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/glycolysis | "Mitochondria make most of the energy for the cell". "When glycolysis is linked with other enzyme reactions that use oxygen, more complete breakdown of glucose is possible and more energy is produced." |
| 2 | C: Glycolysis alone yields 2 ATP per glucose | Supported | PMID 34502416 (Int J Mol Sci 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC8430985/ | "in the case of metabolism based solely on glycolysis, the gain is only 2 ATP molecules per one glucose molecule" |
| 3 | C: Mitochondria import pyruvate | Supported | PMID 27437085 (Toxicol Res 2016, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC4946416/ | "Pyruvate is then transported to the mitochondria and is converted to an acetyl group that comes along with coenzyme A to form the acetyl-CoA complex. Acetyl-CoA then joins the Krebs cycle in the mitochondrial matrix." |
| 4 | C: Oxidation is completed via the citric acid cycle and OXPHOS | Supported | PMID 27437085 | "The electron transport chains (I, II, III, IV) … transport electrons from NADH and FADH 2 to oxygen … the energy will finally be converted to ATP." |
| 5 | C: Total yield of approximately 32 ATP | Supported (simplified) | PMID 34749013 (Mol Metab 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC8637646/; PMID 34502416; PMID 38542116 (Int J Mol Sci 2024, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC10970388/; PMID 27437085 | 34749013: "yielding ≈30 ATP, CO 2 and H 2 O per glucose molecule". 34502416: "one glucose molecule can then become a source of as many as 32 to 36 ATP molecules". 38542116: "can yield between 31 and 38 ATP molecules, depending on the NADH shuttle employed". 27437085: "one glucose molecule can generate up to 36 ATP molecules." Sources give a range, and ~32 falls within it. |
| 6 | C: "Roughly 15 times greater" than glycolysis alone | Not found | — | No fetched source states a fold value. The ratio from the caption's own figures is ~32 / 2 = 16×. Source totals give 15× (≈30, PMID 34749013) up to 18–19× (36–38). The 15× value is consistent only with a 30-ATP total, which contradicts the caption's "~32". |
| 7 | D: Mitochondrion produces "30 ATP" (plus 2 from glycolysis = 32) | Supported (simplified) | PMID 34749013 | "two molecules of pyruvate, which are then oxidized in the mitochondria, yielding ≈30 ATP, CO 2 and H 2 O per glucose molecule". This passage gives ≈30 as the per-glucose total, so it does not separately confirm "30 from mitochondria + 2 from glycolysis". |
| 8 | D: "O₂ consumed", "CO₂ + H₂O" | Supported | PMID 27437085; PMID 34749013 | 27437085: "oxygen is the final acceptor for conversion to water molecules". 34749013: "yielding ≈30 ATP, CO 2 and H 2 O". |
| 9 | D: Without mitochondria, glycolysis → pyruvate → lactate, 2 ATP | Supported (simplified) | PMID 34749013 | "in the absence of oxygen (anaerobic glycolysis), pyruvate can be enzymatically reduced to lactic acid, generating a net total of 2 ATP." The source describes this as happening without oxygen. The figure frames it as "without mitochondria". |

#### Description problems (from blind description)
- These drive the verdict:
  - **The numbers don't agree.** ~32 / 2 = 16×, but "15×" appears twice in the figure and again in the caption.
  - The bracket connector next to "Mitochondrion" runs away from the organelle, so it's unclear what it labels.
- Minor issues:
  - "→ O₂ consumed" uses the same arrow style as the products.
  - The round body in each cell has no label.
- No misspellings.

#### Notes
- Recommended fix: change "15×" to "~16×" in both the figure and the caption. Or say "~30–32 ATP … roughly 15–16 times". Either way, the ratio should match the stated total.
- Consider noting in the caption that ~32 is an approximate textbook value. Reviews give ≈30 to 38 depending on the shuttle and stoichiometry assumptions (PMID 38542116).

---

### Figure 11.4.2 — Reductive Carboxylation — Glutamine-Derived Lipogenesis Under Hypoxia (`11-4-2.png`)
**Classification:** Conflict
**Verdict:** Needs review
**Reason:** The caption checks out against sources, but the image exports **isocitrate** (not citrate) from the mitochondrion to make cytosolic acetyl-CoA. That conflicts with the caption's "generating citrate for fatty acid synthesis" and with the review literature. The image also has a two-headed green arrow that conflicts with its own legend, plus several unlabeled or ambiguous connectors.
**Sources (short):** PMID 26001655, PMID 38339256 (PMC10854907), PMID 25476909, PMID 27510477, PMID 36497259 (PMC9741289), PMID 31847543 (PMC7533892), PMID 34733852 (PMC8558415), PMID 34359884 (PMC8304710), NCBI Gene PDK1, PDHA1, HIF1A, IDH1, IDH2

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Reductive carboxylation enables lipogenesis under hypoxic conditions | Shown | Legend: green = "Reductive carboxylation direction (active under hypoxia/ nutrient stress)". Path continues to Fatty Acids → Proliferation. |
| 2 | Under nutrient and oxygen stress… | Shown | Legend text "hypoxia/ nutrient stress". Inset: Hypoxia → HIF1α → PDK1. |
| 3 | Glutamine-derived α-ketoglutarate enters the TCA cycle in the reverse (reductive) direction, not the oxidative direction | Shown | Glutamine → α-KG. Green arrows α-KG → (IDH) Isocitrate → Citrate. Gray arrows show the oxidative direction. |
| 4 | …generating citrate for fatty acid synthesis | **Conflicting** | Citrate is produced inside the mitochondrion, but the export arrow to cytosolic Acetyl-CoA → Fatty Acids starts at **Isocitrate**, not Citrate. |
| 5 | …even when impaired ETC function limits oxidative TCA flux | Shown | Inset: "Complex I/III inhibition" → "Altered NAD⁺/NADH ratio", with a dashed line to Citrate. The connector is unlabeled. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1 | Reductive carboxylation enables lipogenesis under hypoxia | Supported | PMID 26001655 (Review) | "Under hypoxia and mutations in the TCA cycle, the reductive carboxylation of glutamine-derived αKG into citrate mainly supports lipogenesis via the ATP citrate lyase that cleaves citrate into oxaloacetate and acetyl-CoA." |
| C2 | Occurs under nutrient and oxygen stress | Supported (simplified) | PMID 26001655 (Review); PMID 34733852 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC8558415/) | "Glutamine and acetate were recently identified as alternatives to glucose for fueling the tricarboxylic acid (TCA) cycle in cancer cells, particularly in the context of hypoxia"; "(e.g., induction of reductive carboxylation versus oxidative decarboxylation), which depend on changes of substrate availability, such as oxygen, glucose, and amino acids". |
| C3 | Glutamine-derived α-KG runs the TCA cycle in reverse (reductive) instead of the oxidative direction | Supported | PMID 38339256 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC10854907/); PMID 36497259 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC9741289/) | "Cancer cells perform this reaction to reverse the citric acid cycle to generate citrate from α-ketoglutarate. Glutamine is the source of this α-ketoglutarate (glutamine → glutamate → α-ketoglutarate)."; "some scholars describe this reaction process as reductive TCA or 'counter-clockwise' TCA" |
| C4 | Generates citrate for fatty acid synthesis | Supported | PMID 38339256 (PMC10854907) | "Citrate is then converted to acetyl-CoA by ATP-citrate lyase and the resulting acetyl-CoA is then used as the carbon source for fatty acid synthesis." |
| C5 | Happens even when impaired ETC function limits oxidative flux | Supported | PMID 25476909 (Review); PMID 27510477 (Review) | "mitochondrial NADH and NADPH, in the presence of a dysfunctional electron transfer chain, promote reductive carboxylation from glutamine"; "adaptive mechanisms induced by ETC inhibition, such as induction of glutamine-dependent reductive carboxylation" |
| D1 | Hypoxia → HIF1α → PDK1 ⊣ PDH (PDH converts pyruvate → acetyl-CoA) | Supported | PMID 34359884 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC8304710/); NCBI Gene PDK1 https://www.ncbi.nlm.nih.gov/gene/5163; NCBI Gene PDHA1 https://www.ncbi.nlm.nih.gov/gene/5160 | "HIF-1 upregulated PDK1 in hypoxic cancer cells"; "PDK1 inactivates (pyruvate dehydrogenase) PDH enzyme complex, thereby inhibiting the conversion of pyruvate to acetyl-CoA"; "Phosphorylation of PDH by a specific pyruvate dehydrogenase kinase (PDK) results in inactivation." |
| D2 | Complex I/III inhibition → altered NAD⁺/NADH ratio, favoring reductive flux | Supported (simplified) | PMID 25476909 (Review) | "mitochondrial NADH and NADPH, in the presence of a dysfunctional electron transfer chain, promote reductive carboxylation from glutamine". The source does not name complexes I/III specifically. |
| D3 | IDH catalyzes α-KG ⇄ isocitrate in both directions | Supported | PMID 36497259 (PMC9741289); NCBI Gene IDH2 https://www.ncbi.nlm.nih.gov/gene/3418 | "Isocitrate dehydrogenase 1 and 2 catalyze the reversible conversion of isocitrate to α-KG." |
| D4 | Citrate:α-KG ratio determines IDH direction (low → reductive, high → oxidative) | Supported (simplified) | PMID 31847543 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC7533892/) | "both enzymes are reversible, changing directions depending on the IC to 2OG and NADP⁺ to NADPH ratios, and presence of Mg²⁺ and CO₂." The source names the isocitrate:2OG ratio plus the NADP⁺/NADPH ratio; the figure reduces this to citrate:α-KG. |
| D5 | **Isocitrate** is the species exported from the mitochondrion to form cytosolic acetyl-CoA | **Contradicted** | PMID 31847543 (PMC7533892); PMID 26001655 | "Complete NADPH-dependent reductive carboxylation by IDH2 leads to IC formation followed by the citrate's export from the mitochondrial matrix."; "the ATP citrate lyase that cleaves citrate into oxaloacetate and acetyl-CoA" |
| D6 | Oxidative direction is active under normoxia / nutrient sufficiency | Supported (simplified) | PMID 38339256 (PMC10854907) | "One of the reactions in the citric acid cycle within mitochondria is the conversion of isocitrate to α-ketoglutarate, which is mediated by isocitrate dehydrogenase-3 (IDH-3) … it is called 'oxidative decarboxylation'." No source text explicitly links it to "normoxia". |

#### Description problems (from blind description)
- **The export arrow starts at Isocitrate instead of Citrate** (contradicted, D5). This drives the verdict.
- **The large green Citrate↔α-KG arc is double-headed**, while the legend defines green as one (reductive) direction. It conflicts with the legend and duplicates the Isocitrate route. This drives the verdict.
- "IDH" is labeled only on the reductive branch, though the gauge says the ratio "determines IDH directionality".
- The first Acetyl-CoA box straddles the mitochondrial membrane and the Glutamine box sits on the membrane, so their compartments are unclear.
- The dashed line from the inset to Citrate is unlabeled. The PDK1 ⊣ PDH line starts at the inset border, not at PDK1.
- No misspellings.

#### Notes
- The caption text itself is accurate. The figure fails because of the artwork.
- Title-repeating opening sentence (inventory flag): "Reductive carboxylation enables lipogenesis…" restates the title in milder form. This is editorial only.

---

### Figure 11.5.1 — De Novo Lipid Synthesis in Cancer Cells (`11-5-1.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The caption claims are supported, but the image draws glucose inside the mitochondrion (glycolysis is cytosolic) and places the CTP transporter mostly outside the membrane. The "Acetyl-CoA cannot cross this membrane" callout is supported only by inference.
**Sources (short):** NCBI Gene ACLY (47), SLC25A1 (6576); NCI Dict "phospholipid"; PMID 29784041; PMID 31819192; PMID 33499062; PMID 33679780; PMID 33425906; PMID 34803494; PMID 30102953; PMID 34749013

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Cancer cells upregulate de novo lipid synthesis (DNLS) | Not shown | The figure has no "cancer" label and nothing indicating upregulation. |
| 2 | DNLS supports membrane production, signaling and energy storage | Shown | Icons: "Phospholipids (cell membranes)", "Lipid signaling molecules", "Triglycerides (energy storage)", and also "Protein lipidation". |
| 3 | Glucose-derived acetyl-CoA forms citrate in the mitochondria | Shown | Glucose → Acetyl-CoA + Oxaloacetate → Citrate, "Citrate formed in mitochondria." Glucose itself is drawn inside the mitochondrion (see problems). |
| 4 | Citrate is exported to the cytosol via the citrate transporter protein (CTP) | Shown | "CTP (Citrate Transporter Protein)". |
| 5 | In the cytosol, ACLY cleaves citrate back into acetyl-CoA | Shown | ACLY → Acetyl-CoA (+ Oxaloacetate). |
| 6 | Acetyl-CoA is the primary carbon source for fatty acid synthesis | Shown (implicit) | Acetyl-CoA → lipid products. The figure doesn't label it as the primary source. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| 1 | C: Cancer cells upregulate DNLS | Supported | PMID 29784041 (Cancer Commun 2018, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC5993136/; PMID 30102953 (Cancer Lett 2018, Review; abstract) | 29784041: "Lipogenesis is strongly up-regulated in human cancers to satisfy the demands of increased membrane biogenesis". 30102953: "Cancer cells undergo metabolic reprogramming such as enhanced aerobic glycolysis … and upregulation of de novo lipid synthesis and glutaminolysis." |
| 2 | C: Lipid synthesis supports membrane production, signaling and energy storage | Supported | PMID 31819192 (Br J Cancer 2020, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC6964678/ | "These include synthesis of biological membranes and the modulation of their fluidity, functioning as secondary messengers in signalling pathways to maintain homoeostasis, and serving as a form of energy storage in animals." |
| 3 | C: Glucose-derived acetyl-CoA forms citrate in the mitochondria | Supported | PMID 33499062 (Biomolecules 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC7912299/ | "When glucose is abundant, the majority of mitochondrial and cytosolic citrate comes from the oxidative decarboxylation of pyruvate to form Ac-CoA via the pyruvate dehydrogenase complex (PDC) and subsequent condensation of Ac-CoA with oxaloacetate to form citrate and Co-A." |
| 4 | C: Citrate is exported to the cytosol via the citrate transporter protein (CTP) | Supported | PMID 33499062; NCBI Gene SLC25A1, https://www.ncbi.nlm.nih.gov/gene/6576 | 33499062: "The mitochondrial citrate carrier SLC25A1, also known as citrate transporter protein (CTP) or citrate/isocitrate carrier (CIC) … The known function of CIC consists of promoting the export of citrate or isocitrate from the mitochondria into the cytosol in exchange for malate". Gene: "This protein regulates the movement of citrate across the inner membranes of the mitochondria." |
| 5 | C: ACLY cleaves citrate back into acetyl-CoA | Supported | NCBI Gene ACLY, https://www.ncbi.nlm.nih.gov/gene/47 | "It catalyzes the formation of acetyl-CoA and oxaloacetate from citrate and CoA with a concomitant hydrolysis of ATP to ADP and phosphate. The product, acetyl-CoA, serves several important biosynthetic pathways, including lipogenesis". |
| 6 | C: Acetyl-CoA is the primary carbon source for fatty acid synthesis | Supported | PMID 31819192 | "The main substrate for FA synthesis is cytoplasmic acetyl-CoA that can either be derived from citrate or acetate." |
| 7 | D: ACLY also yields oxaloacetate | Supported | NCBI Gene ACLY; PMID 33679780 (Front Immunol 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC7930476/ | 33679780: "In the presence of ATP and CoA, ACLY cleaves citrate to acetyl-CoA and oxaloacetate". |
| 8 | D: "Acetyl-CoA cannot cross this membrane — Citrate is the carrier." | Supported (simplified) | PMID 33425906 (Front Cell Dev Biol 2020, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC7793864/; PMID 33679780 | 33425906: "an inner membrane that is impermeable to small molecules … The impermeable nature of the inner membrane necessitates the presence of specific transporters". 33679780: "AcCoA condensation with oxaloacetate in the tricarboxylic acid cycle (TCA) produces citrate, which can be exported from mitochondria through the mitochondrial citrate carrier, SLC25A1." No fetched text names acetyl-CoA as unable to cross. The verdict is inferred from these two passages. |
| 9 | D: Glucose is drawn inside the mitochondrion, turning into acetyl-CoA within the matrix | Contradicted | PMID 34749013 (Mol Metab 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC8637646/; PMID 33499062 | 34749013: "glycolysis is the cytosolic conversion of glucose into two molecules of pyruvate, which are then oxidized in the mitochondria". 33499062: citrate comes from "oxidative decarboxylation of pyruvate to form Ac-CoA via the pyruvate dehydrogenase complex". Glucose is not metabolized inside the mitochondrion. |
| 10 | D: Product "Phospholipids (cell membranes)" | Supported | NCI Dictionary "phospholipid", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/phospholipid | "A lipid (fat) that contains phosphorus. Phospholipids are a major part of cell membranes." |
| 11 | D: Product "Triglycerides (energy storage)" | Supported | PMID 29784041; PMID 31819192 | 29784041: "The mono-unsaturated products of SCD1 are key substrates in the formation of membrane phospholipids, cholesteryl esters and triglycerides". 31819192: "serving as a form of energy storage in animals". |
| 12 | D: Product "Protein lipidation" | Supported | PMID 34803494 (Int J Biol Sci 2021, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC8579454/ | "palmitate, either from exogenous fatty acid uptake or de novo fatty acid synthesis, may serve as the substrate for protein palmitoylation … Palmitoylation, the most-studied protein lipidation". |
| 13 | D: Product "Lipid signaling molecules" | Supported | PMID 29784041 | "Lipids could function as second messengers to transduce signals within cells". |

#### Description problems (from blind description)
- These drive the verdict:
  - **"Glucose" is drawn inside the mitochondrion** and turns directly into acetyl-CoA there. This contradicts cytosolic glycolysis (fact-check #9).
  - The CTP transporter sits mostly outside the mitochondrial boundary, so it doesn't clearly span the membrane.
  - "This membrane" in the callout is ambiguous. Only one boundary is drawn, but the relevant barrier is the inner membrane (Gene SLC25A1: "across the inner membranes").
- Minor issues:
  - "Citrate" is written twice in a row on the cytoplasmic side.
  - ACLY's ATP input is not drawn.
  - Icons are generic.
- No misspellings.

#### Notes
- Recommended fix: start the pathway in the cytosol (Glucose → Pyruvate) and show pyruvate entering the mitochondrion before PDH → acetyl-CoA. Also draw the double membrane, with CTP in the inner membrane.
- The caption never mentions "protein lipidation", which appears only in the figure. It is supported (PMID 34803494).
- The caption's "cancer cells upregulate" claim has no visual counterpart. That's acceptable for a pathway figure.

---

### Figure 11.5.2 — Mitochondrial Fatty Acid Oxidation (FAO) in Cancer Cells (`11-5-2.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The caption claims are supported, several in simplified form. The image has visual and logic problems: one import channel on the outer membrane only (the carnitine shuttle spans both membranes), a dead-end citric acid cycle, and a callout pointing at empty cytoplasm.
**Sources (short):** NCI Dict "fatty acid", "carnitine"; NCBI Gene CPT1A (1374), CPT2 (1376), SLC25A20 (788); PMID 29551309; PMID 31819192; PMID 30102953; PMID 34249411; PMID 29784041; PMID 33072764

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Mitochondrial β-oxidation breaks lipids into acetyl-CoA, NADH and FADH₂ | Shown | β-Oxidation → Acetyl-CoA, NADH, FADH₂, inside the mitochondrion. |
| 2 | These feed the citric acid cycle and OXPHOS to generate ATP | Shown | Acetyl-CoA → Citric Acid Cycle. NADH/FADH₂ → OXPHOS → "ATP — energy production". The citric acid cycle has no outgoing arrow. |
| 3 | Cancer cells upregulate FAO | Shown | Callout: "FAO upregulated in cancer". |
| 4 | Upregulated FAO supplements glycolysis | Not shown | Glycolysis does not appear in the figure. |
| 5 | Cancer cells gain energetic and metabolic flexibility | Shown | "provides energy and metabolic flexibility". |
| 6 | The flexibility helps under varying nutrient conditions | Not shown | Nutrient conditions are not depicted. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| 1 | C: Mitochondrial β-oxidation breaks down lipid molecules into acetyl-CoA, NADH and FADH₂ | Supported (simplified) | PMID 29551309 (Mitochondrion 2019, Review; abstract fetched, no PMC) | "Mitochondrial β-oxidation of fatty acids generates acetyl-coA, NADH and FADH 2 ." The substrate is fatty acids (as acyl-CoA), not "lipid molecules" in general. |
| 2 | C: These feed the citric acid cycle and OXPHOS to generate ATP | Supported | PMID 31819192 (Br J Cancer 2020, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC6964678/; PMID 29551309 | 31819192: "The acetyl-CoA produced from each round of β-oxidation can subsequently enter the tricarboxylic acid (TCA) cycle to generate NADH and FADH2 for the electron transport chain". 29551309: "reducing equivalents that are transferred to the respiratory chain via electron transferring flavoprotein." |
| 3 | C: Cancer cells upregulate FAO | Supported (simplified) | PMID 30102953 (Cancer Lett 2018, Review; abstract); PMID 31819192 | 30102953: "FAO, like other well-defined metabolic pathways involved in cancer, is dysregulated in diverse human malignancies. Cancer cells rely on FAO for proliferation, survival, stemness, drug resistance, and metastatic progression." 31819192: "CPT1B are specifically overexpressed in colorectal, hepatic and prostate cancers, whilst CPT1A is upregulated in breast cancer." Upregulation depends on context and is not universal. |
| 4 | C: FAO supplements glycolysis | Supported (simplified) | PMID 34249411 (Am J Cancer Res 2021, Review; abstract) | "In addition to glycolysis, cancer cells can also perform various metabolic strategies, such as fatty acid oxidation (FAO)." |
| 5 | C: Energetic and metabolic flexibility | Supported (simplified) | PMID 31819192; PMID 33072764 (Front Cell Dev Biol 2020, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC7530336/ | 31819192 section heading: "Exogenous uptake of fatty acids allows for metabolic flexibility in cancer cells". 33072764: "Several human cancers rely on FAO for their development and progression to malignancy." |
| 6 | C: Under varying nutrient conditions | Supported (simplified) | PMID 29784041 (Cancer Commun 2018, Review), https://pmc.ncbi.nlm.nih.gov/articles/PMC5993136/ | "Fatty acids are an important energy source for cell growth and survival when nutrients are limiting." |
| 7 | D: "Fatty acid import into mitochondria" through a single channel on the outer membrane | Supported (simplified) | NCBI Gene CPT1A, https://www.ncbi.nlm.nih.gov/gene/1374; NCBI Gene SLC25A20, https://www.ncbi.nlm.nih.gov/gene/788; PMID 29551309 | CPT1A: "carnitine palmitoyltransferase I (which is located in the outer membrane …) and carnitine palmitoyltransferase II (which is located in the inner membrane …), together with a carnitine-acylcarnitine translocase." SLC25A20: "mediates the transport of acylcarnitines into mitochondrial matrix". Import is a multi-step carnitine shuttle across both membranes. The figure draws one outer-membrane channel. |
| 8 | D: Carnitine-dependent energy from fats (implied by the import step) | Supported | NCI Dictionary "carnitine", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carnitine | "It is used by many cells in the body to make energy from fatty acids." |
| 9 | D: "Fatty Acids (energy-rich lipids)" | Supported | NCI Dictionary "fatty acid", https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fatty-acid | "A major component of fats that is used by the body for energy and tissue development." |
| 10 | D: NADH and FADH₂ → oxidative phosphorylation → ATP | Supported | PMID 33072764 | "NADH and FADH 2 are generated by β-oxidation and TCA." (CPT/OXPHOS context). PMID 31819192 passage in row 2. |

#### Description problems (from blind description)
- These drive the verdict:
  - Only one channel is drawn, on the outer membrane. The import arrow then passes through the inner membrane with no transporter. This misrepresents the CPT1 / CACT / CPT2 shuttle (fact-check #7).
  - The citric acid cycle is a dead end. No arrow shows its NADH/FADH₂ reaching OXPHOS.
  - The "Cancer cell" callout points at empty cytoplasm.
- Minor issues:
  - "FAO" is not spelled out in the figure. The caption does spell it out, which mitigates this.
  - No nucleus is drawn.
- No misspellings.

#### Notes
- Recommended fix: label the import step "carnitine shuttle (CPT1 → CACT → CPT2)" and draw the inner-membrane transporter. Add an arrow from the citric acid cycle to OXPHOS.
- Caption wording: "breaks down lipid molecules" → "breaks down fatty acids (as fatty acyl-CoA)".
- The "supplements glycolysis" and "varying nutrient conditions" claims have no visual counterpart.

---

### Figure 11.5.3 — Cancer-Associated Fibroblast-Derived Lipid Transfer to Cancer Cells (`11-5-3.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The core claims (CAF FASN upregulation, lipid secretion and uptake by cancer cells) are supported by reviews. The "energy demands" framing is simplified. The "nutrient reservoir" and "chemoattractant" claims were not found in an allowed source. The description reports inconsistent lipid icons and an ambiguous loop arrow.
**Sources (short):** PMID 34373744 (Theranostics 2021 review), PMID 41862733 (Oncogene 2026 review), PMID 36046791 (Front Endocrinol 2022 review), PMID 35945203 (Oncogenesis 2022 review), NCBI Gene FASN (2194), NCI Dictionary "tumor microenvironment"

#### Caption claims vs. blind description
| # | Caption claim | Status | Note |
|---|---|---|---|
| 1 | CAFs overexpress fatty acid synthase (FASN) | Shown | A "FASN" body sits inside the CAF. Overexpression itself can't be shown. |
| 2 | CAFs undergo lipidomic reprogramming | Shown | A loop labeled "lipidomic reprogramming". |
| 3 | CAFs synthesize and secrete lipids | Shown | FASN → lipid icon. Lipids labeled "secreted lipids" sit in the extracellular space. |
| 4 | Lipids are taken up by adjacent cancer cells | Shown | A lipid passes through a membrane transporter into the "Cancer Cell". |
| 5 | Uptake serves to meet elevated energy demands | Shown | Arrow → "elevated energy demands" box. |
| 6 | Accumulated TME fatty acids serve as a nutrient reservoir during nutrient deprivation | Not shown | — |
| 7 | Accumulated TME fatty acids act as chemoattractants for metastasizing cancer cells | Not shown | — |

No claim conflicts with the description, so the figure is classified Match. Claims 6–7 appear only in the caption.

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| 1 | C: CAFs overexpress FASN | Supported | PMID 36046791 (review, PMC9421293); PMID 34373744 (review, PMC8343997) | "Fatty acid synthase (FASN), one of the essential enzymes in fatty acid composite, is dramatically increased in CAFs, thus increasing the production of FAs" (36046791). "CAFs undergo a reprogramming of liposome metabolism, which involves an increase in the expression of fatty acid synthase (FASN) in CAFs" (34373744). |
| 2 | C: CAFs undergo lipidomic reprogramming | Supported | PMID 34373744 | "CAFs undergo a reprogramming of liposome metabolism" |
| 3 | C: CAFs synthesize and secrete lipids | Supported | PMID 41862733 (review, PMC13033449); NCBI Gene FASN https://www.ncbi.nlm.nih.gov/gene/2194 | "CAF subtypes … [are] able to produce and secrete lipids" (abstract). FASN's "main function is to catalyze the synthesis of palmitate from acetyl-CoA and malonyl-CoA … into long-chain saturated fatty acids" (Gene). |
| 4 | C: Secreted lipids are taken up by adjacent cancer cells | Supported | PMID 34373744; PMID 41862733 | "This results in the production of more FAs that are then taken up by CRC cells" (34373744). "lipids secreted by FASN-expressing CAFs are taken up by cancer cells via CD36, promoting metastasis" (41862733). |
| 5 | C: Uptake meets elevated energy demands | Supported (simplified) | PMID 35945203 (review, Oncogenesis 2022) | "Cancer-associated fibroblasts (CAFs) take up free fatty acid (FFAs), produce various lipids and together with cancer-associated adipocytes (CAAs) produce extracellular vesicles (EVs) that reach tumor cells to supply them with metabolic intermediates and enzymatic arsenal to activate metabolic pathways, such as fatty acid oxidation (FAO)." The FASN/CAF reviews (34373744, 41862733) frame uptake mainly as promoting migration and metastasis, not energy supply. |
| 6 | C: TME fatty acids act as a nutrient reservoir during nutrient deprivation | Not found | Searched PMIDs 34373744, 41862733, 35945203, 35790992 | Closest passage: "adipocyte-derived FFAs support cancer cell survival upon glucose-starved condition by activation of FAO and autophagy to meet their energy demand" (35945203). That concerns adipocytes, not CAF-derived lipids. |
| 7 | C: TME fatty acids are chemoattractants for metastasizing cancer cells | Not found | Searched PMIDs 34373744, 41862733, 35945203, 35790992 | Related passages: "the FAs then promote the migration of the CRC cells" (34373744); "lipids secreted by FASN-expressing CAFs … promoting metastasis" (41862733). None calls the lipids chemoattractants. In 35945203, "lipid chemoattractants" refers to recruitment of macrophages (TAMs) and neutrophils, not cancer cells. |
| 8 | D: A membrane transporter mediates lipid uptake into the cancer cell | Supported | PMID 41862733 | "taken up by cancer cells via CD36" |
| 9 | D: Setting is the "Tumor Microenvironment" | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-microenvironment | "The normal cells, molecules, and blood vessels that surround and feed a tumor cell." |

#### Description problems (from blind description)
- **Lipid icons are inconsistent** (drives the verdict). Some are bare spheres with no tail, head/tail orientation varies, and the lipid inside the CAF has three tails while the secreted ones have one.
- **The "lipidomic reprogramming" loop has a double-headed right arc**, so its direction is ambiguous (drives the verdict).
- **The lipid in the cancer-cell transporter shows two heads on one chain** (drives the verdict).
- Nothing shows how lipids reach the CAF membrane. Minor.
- No misspellings.

#### Notes
- The caption's first sentence repeats its own title (inventory §5, editorial).
- The figure overlaps in theme with 11.3.3 and 11.7.2 (inventory §5).
- NCI Dictionary has no "fatty acid synthase" entry, so NCBI Gene was used instead.

---

### Figure 11.6.1 — Serine to Glycine Conversion by SHMT (`11-6-2.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The caption claims are supported, some only in simplified form. But the image's "c-MYC regulates SHMT expression" arrow points at THF instead of SHMT, and glycine is drawn with a stereo wedge that implies a stereocenter glycine does not have.
**Sources (short):** NCBI Gene SHMT1, SHMT2, MYC; PMID 34476002 (PMC8408114); PMID 40738465 (PMC12396016)

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | The enzyme SHMT converts serine to glycine | Shown | Serine → Glycine arrow labeled "SHMT (Serine Hydroxymethyltransferase)". |
| 2 | The reaction is regulated by the oncogene c-MYC | Shown | The text "c-MYC regulates SHMT expression" is present, but its block arrow points at the "THF (tetrahydrofolate)" label, not at SHMT or the reaction arrow. |
| 3 | Glycine supports tumor growth by fueling nucleotide biosynthesis | Not shown | Not depicted. |
| 4 | Glycine helps maintain redox balance | Not shown | Not depicted. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1 | SHMT converts serine to glycine | Supported | NCBI Gene SHMT1 https://www.ncbi.nlm.nih.gov/gene/6470; NCBI Gene SHMT2 https://www.ncbi.nlm.nih.gov/gene/6472 | "catalyzes the reversible conversion of serine and tetrahydrofolate to glycine and 5,10-methylene tetrahydrofolate" (SHMT1); "The encoded product is primarily responsible for glycine synthesis." (SHMT2) |
| C2 | The reaction is regulated by c-MYC | Supported (simplified) | PMID 34476002 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC8408114/) | "Transcriptional activation of SHMT2 is regulated by the oncogenic transcription factor c-Myc". The source describes transcriptional regulation of the SHMT2 isoform specifically; the caption generalizes to "SHMT" and "reaction". |
| C2b | c-MYC is an oncogene | Supported | NCBI Gene MYC https://www.ncbi.nlm.nih.gov/gene/4609 | "This gene is a proto-oncogene … Amplification of this gene is frequently observed in numerous human cancers." |
| C3 | Glycine supports tumor growth by fueling nucleotide biosynthesis | Supported (simplified) | PMID 34476002 (PMC8408114); PMID 40738465 (Review; https://pmc.ncbi.nlm.nih.gov/articles/PMC12396016/) | "This enzyme can convert serine into glycine and a tetrahydrofolate-bound one-carbon unit, ultimately supporting thymidine synthesis and purine synthesis and promoting tumour growth."; "5,10-CH₂-THF supports thymidylate and purine biosynthesis". The sources credit the nucleotide support mainly to the one-carbon unit (5,10-methylene-THF), not to glycine alone. |
| C4 | Glycine maintains redox balance | Supported (simplified) | PMID 40738465 (PMC12396016) | "Glycine plays a critical role in various metabolic pathways, including the synthesis of glutathione, a major antioxidant."; "SHMT2 … promotes tumor progression by enhancing nucleotide biosynthesis, redox balance, and metabolic flexibility" |
| D1 | THF is converted to 5,10-methylene-THF during the reaction (cofactor arc) | Supported | NCBI Gene SHMT1 https://www.ncbi.nlm.nih.gov/gene/6470 | "reversible conversion of serine and tetrahydrofolate to glycine and 5,10-methylene tetrahydrofolate" |
| D2 | c-MYC regulates SHMT expression (label text) | Supported (simplified) | PMID 34476002 (PMC8408114) | "Previous studies have proposed that SHMT2 is a transcriptional target of Myc". The label is correct, but the arrow targets THF (see problems). |
| D3 | Glycine drawn with a wedge bond on H (implies a stereocenter) | Not found | — | No allowed source confirming glycine's achirality could be retrieved: NCBI Bookshelf pages (e.g. NBK22379) returned a reCAPTCHA wall. This remains a drawing error to review; no source-based verdict. |
| D4 | Serine structure HO–CH₂–CH(NH₂)–COOH | Not found | — | No allowed source with the structure was fetched. The description reports no garbling. |

#### Description problems (from blind description)
- **The c-MYC arrow points at "THF (tetrahydrofolate)", not SHMT** or the reaction arrow. It visually suggests MYC acts on THF. This drives the verdict.
- **Glycine is drawn with a stereo wedge on an H**, which implies a stereocenter the molecule does not have. This drives the verdict.
- Large empty areas above and below the scheme (layout only).
- No misspellings.

#### Notes
- "SHMT" in the figure and caption doesn't say which isoform. The MYC link in the fetched review is specific to mitochondrial SHMT2. Consider saying "SHMT2" or "SHMT (notably SHMT2)".

---

### Figure 11.7.1 — Fibroblast (`11-6-1.jpg`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The image fits the stain description, but "very metabolically active, as evident from many mitochondria" and the confocal provenance couldn't be supported. The NCI source page doesn't resolve, the image has no scale bar or legend, and it shows a normal fibroblast in the CAF section.
**Sources (short):** NCI Dictionary (fibroblast, collagen, extracellular matrix, mitochondria), PMID 34297930, PMID 9830451, PMID 7961005

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Confocal microscopy image | Not shown | The description shows a fluorescence micrograph. Nothing in the image shows it is confocal. |
| 2 | A (single) fibroblast | Shown (consistent) | One large main cell with one nucleus. Neighboring cells are partly visible at the edges and bottom. The image can't show the cell type. |
| 3 | Nucleus is blue | Shown | "Blue: an oval nucleus in the main cell". |
| 4 | Mitochondria are red | Shown | "Red: small punctate and short rod-shaped particles scattered through the cytoplasm". This fits mitochondria, though the image has no legend. |
| 5 | Actin cytoskeleton is green | Shown | "Green: long filamentous fibers (stress-fiber-like)". |
| 6 | Fibroblasts have a large number of mitochondria, so are very metabolically active | Not shown (inference) | Many red particles are visible, but how metabolically active the cell is can't be read from the image. |
| 7 | Fibroblasts continuously synthesize ECM and collagen | Not shown | This is a general statement. |
| 8 | Fibroblast assays are being studied to predict normal-tissue response to radiation therapy | Not shown | This is a general statement. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1–C5 | This image is a confocal micrograph of a fibroblast with blue nucleus, red mitochondria and green actin, credited to Jones, Dreher and Wood / NCI | Not found | The NCI Visuals Online record "Fibroblast" (`visualsonline.cancer.gov/details.cfm?imageid=9865`, found by web search) couldn't be reached: NXDOMAIN. "confocal" returns no NCI Dictionary entry. | No fetched text. Search summaries aren't used. |
| C2 (term) | What a fibroblast is | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/fibroblast | "A connective tissue cell that makes and secretes collagen proteins." |
| C6 | "As is evident from their large number of mitochondria, fibroblasts are very metabolically active" | Not found | Checked: the NCI Dictionary (fibroblast, mitochondria), PMID 34297930 (Review, PMC full text) and PMID 34937539 (Review abstract). | None states that fibroblasts are "very metabolically active" or have a large number of mitochondria. The closest passage is in PMID 34297930: "TGFβ signaling also impacts myofibroblast formation via metabolic reprogramming of fibroblasts through mitochondrial biogenesis or glycolysis". The mitochondria definition says only "Mitochondria make most of the energy for the cell". |
| C7 | Fibroblasts continuously synthesize elements of the ECM and collagen | Supported (simplified) | NCI Dictionary fibroblast (above). PMID 34297930 (Review; full text https://pmc.ncbi.nlm.nih.gov/articles/PMC8566693/). https://www.cancer.gov/publications/dictionaries/cancer-terms/def/extracellular-matrix | 34297930: "A major shared function of fibroblasts is ECM synthesis to create connective tissue by depositing fiber- and sheet-forming collagens, proteoglycans, elastin, fibronectin…". Caveat from the same review: "fibroblasts must transition from a resting state, when ECM production is minimal, to a contractile myofibroblast state, when they upregulate matrisome synthesis". So "continuously" overstates it. |
| C8 | Fibroblast assays are being studied to predict how normal tissue responds to radiation therapy | Supported (simplified) | PMID 9830451 (Review, Strahlenther Onkol 1998). PMID 7961005 (Review, 1994). | 9830451: "The following review evaluates whether fibroblast or lymphocyte radiation sensitivity measured in vitro correlates with the degree of acute and late radiation induced morbidity… Fibroblast radiation sensitivity does not correlate with acute but generally correlates with late radiation morbidity. The quality of the later correlation is insufficient for a reliable predictive test". 7961005: "Such procedures could include study of patient's cultured normal cells (e.g., fibroblasts…)". These are older reviews. No allowed source confirms the work is "currently" being studied. |
| D1 | Mitochondria are cytoplasmic (red particles in the cytoplasm) | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mitochondria | "Small structures in a cell that are found in the cytoplasm". |

#### Description problems (from blind description)
- **No scale bar and no channel legend.** This visual problem drives the verdict.
- Green fibers overlap the nucleus, so its outline is less distinct. Minor; this is expected from projection.
- No garbled text, since the image has no text.

#### Notes
- **Placement:** the figure sits in 11.7.1 "Cancer-Associated Fibroblasts (CAFs)", but the caption describes an ordinary fibroblast and its radiation-assay use. It doesn't mention CAFs or tumor metabolism. Editors may want to link it to the section topic or replace it.
- The alt text is just "Fibroblast".
- The caption's "As is evident from their large number of mitochondria" infers metabolic activity from the image. That reasoning isn't supported, and the image can't show it.

---

### Figure 11.7.2 — CAF-Derived Exosome-Mediated Mitochondrial and Metabolite Transfer (`11-7-2.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** Reviews support CAF→prostate cancer mitochondrial transfer, CDE uptake by pancreatic and prostate cancer cells, KRAS independence, metabolic reprogramming, and amino-acid delivery to starved cells. Two claims were not found: that the transferred mitochondria are "functional" (one review says function was not studied) and "sustaining rapid division under hypoxic conditions". The description also reports layout problems.
**Sources (short):** PMID 34373744 (Theranostics 2021 review), PMID 31058816 (Cancers 2019 review), PMID 35058933 (Front Immunol 2021 review), PMID 41190394 (Biomol Biomed 2025 review), NCI Dictionary "exosome"

#### Caption claims vs. blind description
| # | Caption claim | Status | Note |
|---|---|---|---|
| 1 | CAFs transfer functional mitochondria directly to prostate cancer cells | Shown | Panel 1: a CAF projection carries a mitochondrion. Caption box: "Functional mitochondria transferred directly to prostate cancer cell". |
| 2 | CAF-derived exosomes (CDEs) are taken up by pancreatic and prostate cancer cells | Shown | Panel 2: "CAF-derived exosomes, CDEs" enter "Pancreatic and prostate cancer cells". |
| 3 | Uptake is by a KRAS-independent mechanism | Shown | "KRAS-independent mechanism" |
| 4 | CDEs reprogram recipient-cell metabolic activity | Shown | Outcome box. |
| 5 | CDEs sustain rapid division under hypoxic conditions | Shown | Outcome box: "sustains proliferation under hypoxia". |
| 6 | CDEs rescue cells from starvation | Shown | Outcome box. |
| 7 | CDEs deliver de novo-synthesized metabolites, including amino acids | Shown | "Delivers cargo: de novo-synthesized metabolites (including amino acids)" |

Every caption claim is shown and none conflicts, so the figure is classified Match.

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| 1a | C: CAFs transfer mitochondria directly to prostate cancer cells | Supported | PMID 34373744 (review, PMC8343997) | "Surprisingly, CAFs may transfer their mitochondria to tumor cells. … observed a unidirectional transfer of mitochondria from CAFs to PCa cells via cytoplasmic bridges" |
| 1b | C: The transferred mitochondria are "functional" | Not found | PMID 34373744 | The same review says: "However, none of these studies elaborated on the functions and effects of the CAF-derived mitochondria within the tumor cells". No allowed source states that the mitochondria transferred to prostate cancer cells are functional. |
| 2 | C: CDEs are taken up by pancreatic and prostate cancer cells | Supported | PMID 31058816 (review, PMC6562905); PMID 34373744 | "CAF-derived exosomes, CDEs, of prostate and pancreatic cancer have been shown to reprogram metabolism of cancer cells" (31058816). "exosomes in both prostate and pancreatic CAFs contain complete metabolites … which are extensively used by cancer cells" (34373744). |
| 3 | C: Uptake is KRAS-independent | Supported (simplified) | PMID 31058816 | "CDE metabolic reprogramming was shown to be independent of oncogenic KRAS in pancreatic cancer". The review states this for pancreatic cancer and for the reprogramming effect. The caption applies it to uptake by both pancreatic and prostate cells. |
| 4 | C: CDEs reprogram recipient-cell metabolic activity | Supported | PMID 34373744; PMID 31058816 | "prostate CAF-derived exosomes could inhibit mitochondrial oxidative phosphorylation, thereby increasing glutamine-dependent reductive carboxylation and glycolysis in cancer cells" (34373744) |
| 5 | C: CDEs sustain rapid division under hypoxic conditions | Not found | Searched PMIDs 34373744, 31058816, 35058933, 41190394, 37217855, 42099594 | The reviews describe proliferation under **nutrient** stress, not hypoxia: "In pancreatic cancer, CDEs rich in amino acids and TCA intermediates sustain cellular proliferation under nutrient stress" (41190394). |
| 6 | C: CDEs rescue cells from starvation | Supported | PMID 34373744 | "exosomes could provide amino acids in nutrition-deficient cancer cells"; "preventing exosomes from smuggling resources to starving cancer cells might be an effective strategy" |
| 7 | C: CDEs deliver de novo-synthesized metabolites, including amino acids | Supported (simplified) | PMID 35058933 (review, PMC8764452); PMID 34373744 | "exosomes contain complete 'ready-made' metabolites, including amino acids such as glutamine, threonine, serine, and valine" (35058933). The reviews say "ready-made"/"complete" metabolites and don't use the term "de novo-synthesized". |
| 8 | D: Exosomes are small vesicles that carry cargo into other cells | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/exosome | "A tiny sac-like structure … They are able to transfer the proteins, DNA, and RNA they contain into other cells." |
| 9 | D: Mitochondria travel through a tube-like projection between the cells | Supported | PMID 34373744 | "via cytoplasmic bridges" |

#### Description problems (from blind description)
- **Panel 1: the mitochondrion is wider than the tube and bulges past its walls**, so it looks like it sits on top of the tube (visual problem; drives the verdict).
- **Panel 1: the transfer arrow doesn't touch the mitochondrion** (drives the verdict).
- Panel 2: the exosomes are much larger than the buds on the CAF, and the outcome arrows start outside the cell boundary (visual problems; drive the verdict).
- The vesicle entry has no uptake or fusion detail. Minor.
- No misspellings.

#### Notes
- The caption's first sentence repeats its own title (inventory §5, editorial).
- The hypoxia claim may be a rewording of "nutrient stress". Suggest changing it to "under nutrient deprivation" unless a review supporting hypoxia is found.
- The reviews describe the supporting studies as cell culture and isotope-tracing work, which supports hedged wording.

---

### Figure 11.7.3 — Mitochondrial Shape in Pancreatic Cancer (`11-6-3.jpg`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The caption is a word-for-word duplicate of 11.3.2's. The stain and model claims couldn't be checked because the NCI source page doesn't resolve, and the image has no scale bar or legend. The figure is also off-topic for 11.7.3 (Alanine Metabolism).
**Sources (short):** NCI RAS Dialogue blog (Kashatus 2019), PMID 34661828, PMID 39736443, NCI Dictionary (mitochondria, pancreatic ductal adenocarcinoma, mouse model)

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Mitochondrial staining shown in red | Shown | Red "fine granular or filamentous cytoplasmic signal". The image has no legend. |
| 2 | Nuclear staining shown in blue | Shown | "Blue: oval nuclei, many with visible internal spots." |
| 3 | Subject is abnormal pancreatic ducts | Shown (consistent) | Cells are "arranged around a central dark lumen-like space, forming a gland-like ring". The image can't show that the tissue is pancreatic or abnormal. |
| 4 | Tissue is from a mouse model of human pancreatic ductal carcinoma | Not shown | Provenance only. |
| 5 | Mitochondrial shape changes occur throughout pancreatic cancer progression | Not shown | This is a general statement. |
| 6 | Mitochondrial-dynamics machinery may be a promising therapeutic target | Not shown | This is a general statement. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C1–C2 | In this image, red = mitochondrial stain and blue = nuclear stain | Not found | The NCI Visuals Online record (`visualsonline.cancer.gov/details.cfm?imageid=10498`, found by web search) couldn't be reached: NXDOMAIN. | No fetched text. |
| C3–C4 | The image shows abnormal pancreatic ducts from a mouse model of human PDAC | Not found (image provenance) | Same unreachable record. As background: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pancreatic-ductal-adenocarcinoma and https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mouse-model | PDAC "forms in exocrine cells of the pancreas… glands and ducts". Mouse model: "The use of special strains of mice to study a human disease or condition". These define the terms only. |
| C5 | Mitochondrial shape changes occur throughout pancreatic cancer progression | Supported (simplified) | Kashatus, NCI RAS Dialogue blog, 2019: https://www.cancer.gov/research/key-initiatives/ras/news-events/dialogue-blog/2019/kashatus (text fetched at https://frederick.cancer.gov/node/7315). PMID 39736443 (Review). | "…the importance of mitochondrial dynamics in KRAS-driven pancreatic cancer and revealing how this morphological shift is fundamental to Ras-driven metabolic reprogramming". PMID 39736443: "…mitochondrial dynamics alterations, including fission and fusion processes, on PDAC progression and tumorigenesis." Neither says "throughout progression". |
| C6 | Mitochondrial-dynamics machinery may be a promising therapeutic target | Supported | Kashatus NCI blog. PMID 34661828 (Review). | "mitochondrial fission and mitophagy may be attractive targets for pancreatic cancer and other Ras-driven malignancies". PMID 34661828: "targeting the mitochondrial dynamics regulator could be a potential therapeutic approach for cancer treatment." |
| D1 | A red cytoplasmic signal fits mitochondria's location | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mitochondria | "Small structures in a cell that are found in the cytoplasm (fluid that surrounds the cell nucleus)." |

#### Description problems (from blind description)
- **No scale bar and no channel legend.** This visual problem drives the verdict.
- No labels. No artifacts or garbled text.

#### Notes
- **Duplicate of 11.3.2:** the caption body and "Source: David Kashatus / NIH National Cancer Institute" are the same as Figure 11.3.2's. Only the title differs ("Shape" vs. "Dynamics"). The same micrograph topic is used twice in one chapter with no new information.
- **Placement mismatch:** the figure sits in 11.7.3 "Alanine Metabolism: A Critical Metabolic Bridge". Neither the caption nor the image mentions alanine or the metabolic bridge.
- **Image comparison with 11-2-2.jpg:** same style, but a different field layout (see the Figure 11.3.2 notes). This is probably a separate image from the same NCI set, not a resize of the same file. Web search returned separate Visuals Online records for the two titles (imageid 10497 and 10498), but neither could be fetched.

---

### Figure 11.8.1 — MCT Inhibition and Lactic Acidosis (`11-8-1.png`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** AZD3965 is described as MCT1-selective with only partial MCT2 activity and no MCT4 activity, yet the figure draws it blocking the "MCT1/MCT4" transporter. "ACCA" is a nonstandard name for CHC, which no allowed source lists as an MCT1/2 inhibitor under that name. H⁺ is drawn crossing membranes without a transporter, although MCTs are proton-linked.
**Sources (short):** NCI Drug Dictionary "MCT1 inhibitor AZD3965", PMID 35011413 (systematic review), PMID 40739792 (Br J Pharmacol 2025 review), PMID 32388280 (Eur J Med Chem 2020 review), PMID 34373744 (Theranostics 2021 review), PMID 31058816 (Cancers 2019 review), NCBI Gene SLC16A1 / SLC16A7

#### Caption claims vs. blind description
| # | Caption claim | Status | Note |
|---|---|---|---|
| 1 | MCT inhibition disrupts lactate transport | Shown | The right panel shows blocked transporters and an "X" on the transport arrows. |
| 2 | MCT1 and MCT2 inhibitors include ACCA and AZD3965 | Shown | The "ACCA AZD3965" box points at "MCT1/MCT4" and "MCT2". The figure also applies the drug to MCT4, which the caption doesn't mention (see fact-check 3). |
| 3 | AZD3965 is in phase I trials for solid tumors | Not shown | — |
| 4 | Inhibitors block influx and efflux of lactate | Shown | Both the exporting (MCT1/MCT4) and importing (MCT2) transporters are blocked. |
| 5 | The lactate is produced by cancer cells and CAFs | Shown | The producing cell is labeled "CAF / GLYCOLYTIC CANCER CELL". |
| 6 | Blockade causes rapid intracellular accumulation of lactate and protons | Shown | The producing cell is crowded with lactate and H⁺ spheres. "Rapid" isn't depicted. |
| 7 | This drives acidification of the producing cell | Shown | "pH ↓ (LACTIC ACIDOSIS)" |

The caption itself doesn't conflict with the description, so the figure is classified Match. The factual error is the figure's MCT4 labeling (fact-check 3).

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| 1 | C: MCT inhibition disrupts lactate transport | Supported | PMID 40739792 (review) | "Disrupting this lactate shuttle through targeted inhibition of MCTs is a promising strategy" |
| 2a | C: AZD3965 is an MCT1 and MCT2 inhibitor | Supported (simplified) | NCI Drug Dictionary https://www.cancer.gov/publications/dictionaries/cancer-drug/def/monocarboxylate-transporter-1-inhibitor-azd3965; PMID 35011413 (systematic review, PMC8746498) | NCI: "An orally available inhibitor of monocarboxylate transporter 1 (MCT1)". 35011413: "an MCT1 specific inhibitor that partially inhibits MCT2 with 6-fold lower affinity". "AZD3965 was also reported to have an affinity for MCT2". |
| 2b | C: "ACCA" is an MCT1/MCT2 inhibitor | Not found | PMID 35011413; NCI Drug Dictionary search for "alpha-cyano" (no entry) | No allowed source uses "ACCA". The compound appears to be α-cyano-4-hydroxycinnamate, which the review calls CHC: "A-cyano-4-hydroxycinnamate (CHC) has been tested for its antitumoral properties and has been shown to reduce lactate exchange … although it is not a specific MCT1 inhibitor". No fetched source gives CHC's MCT2 activity. |
| 3 | D: AZD3965 blocks the "MCT1/MCT4" transporter on the lactate-producing cell | Contradicted | PMID 35011413; PMID 40739792 | AZD3965 has "no inhibitory activity for both MCT3 and MCT4" (35011413). That review also notes "MCT4-induced treatment resistance". 40739792 lists "MCT1 inhibitors (e.g. AZD3965), MCT4 inhibitors" as separate classes. |
| 4 | C: AZD3965 is in phase I trials for solid tumors | Supported (simplified) | PMID 35011413; PMID 40739792 | "has undergone a phase I clinical trial in the UK for advanced solid tumors and lymphomas" (35011413). "Initial clinical trials have demonstrated encouraging outcomes with MCT inhibitors, including AZD3965" (40739792). The sources describe the trial in the past tense and say it also included lymphomas. |
| 5 | C: Inhibitors block both influx and efflux of lactate | Supported | NCI Drug Dictionary (AZD3965 URL above); PMID 35011413 | "binds to MCT1 and prevents the transport of lactate into and out of the cell" (NCI). "AZD3965 in vitro confirmed higher bidirectional lactate transport blockade" (35011413). |
| 6 | C: Lactate is produced and exported by cancer cells and CAFs | Supported | PMID 34373744 (review); PMID 40739792 | "human prostate cancer (PCa) cells induced a high expression of GLUT1 and MCT4 in CAFs, which increased the glucose uptake and lactate output by the CAFs" (34373744). "glycolytic cells, marked by elevated MCT4 expression, secrete lactate into the TME" (40739792). |
| 7 | C: Blockade causes rapid intracellular accumulation of lactate and protons | Supported (simplified) | NCI Drug Dictionary https://www.cancer.gov/publications/dictionaries/cancer-drug/def/monocarboxylate-transporter-1-inhibitor-azd3965; PMID 35011413 | "This leads to an accumulation of lactate, intracellular acidification" (NCI). "AZD3965 successfully … promoted intracellular lactate accumulation" (35011413). "Rapid" was not found. |
| 8 | C/D: This acidifies the producing cell ("pH ↓ (LACTIC ACIDOSIS)") | Supported (simplified) | NCI Drug Dictionary https://www.cancer.gov/publications/dictionaries/cancer-drug/def/monocarboxylate-transporter-1-inhibitor-azd3965 | "accumulation of lactate, intracellular acidification, and eventually cancer cell death". The sources describe "intracellular acidification". No allowed source calls the intracellular effect "lactic acidosis", and the NCI Dictionary has no "lactic acidosis" entry. 35011413 uses "hyperlactaemic acidosis" only for a patient's systemic adverse event. |
| 9 | D: MCT2 is the lactate-import transporter on the lactate-utilizing cancer cell | Not found | PMID 40739792; PMID 31058816 (review) | The sources name MCT1 as the importer: "oxidative cancer cells, expressing MCT1, absorb this lactate" (40739792). "cells in normoxia increasing MCT1 for lactate import" (31058816). NCBI Gene SLC16A7 (MCT2, https://www.ncbi.nlm.nih.gov/gene/9194) says only that it "catalyzes the proton-linked transport of monocarboxylates and has the highest affinity for pyruvate". |
| 10 | D: H⁺ crosses the membranes on its own, with no transporter, while lactate goes through MCTs | Contradicted | NCBI Gene SLC16A1 https://www.ncbi.nlm.nih.gov/gene/6566; PMID 35011413 | "a proton-linked monocarboxylate transporter that catalyzes the movement of many monocarboxylates, such as lactate and pyruvate, across the plasma membrane" (Gene). "lactate is exported from cells via MCTs, by a proton-coupled process" (35011413). Protons move with lactate through the MCT. |
| 11 | D: The neighboring cell's pH stays "NEUTRAL, UNCHANGED" after inhibition | Not found | — | No allowed source addresses the pH of the lactate-utilizing cell after MCT blockade. |

#### Description problems (from blind description)
- **"ACCA" is undefined and nonstandard.** It is stacked with "AZD3965" in one box, so it's ambiguous whether this is one agent or two (drives the verdict).
- **The same drug box is applied to both MCT1/MCT4 and MCT2.** AZD3965 doesn't inhibit MCT4 (fact-check 3; drives the verdict).
- **H⁺ arrows cross membranes with no transporter** (fact-check 10; drives the verdict).
- **The neighboring cell still holds lactate after full blockade**, and the source of that lactate isn't shown (drives the verdict).
- The producing cell's membrane is kinked below MCT1/MCT4, and the lower blocked arrow starts inside the cell (visual problems).

#### Notes
- The caption's first sentence partly repeats its title (inventory §5).
- Suggested fixes:
  - Replace "ACCA" with "α-cyano-4-hydroxycinnamate (CHC)", or drop it.
  - Label AZD3965 as MCT1-selective (weaker MCT2 activity) and remove it from the MCT4 transporter.
  - Draw H⁺ co-transported with lactate through the MCTs.
  - Say AZD3965 "has been tested in a phase I trial (advanced solid tumors and lymphomas)".
  - Consider "intracellular acidification" instead of "lactic acidosis".

---

### Figure 11.8.2 — Tumor Hypoxia (`11-7-4.jpg`)
**Classification:** Match
**Verdict:** Needs review
**Reason:** The hypoxia biology checks out, but nothing in the image marks hypoxia, and "single cell resolution", the HER2+ model and the transparent tumor tomography method couldn't be checked against allowed sources. The image also has visual problems: "um" instead of µm, an overlapping "0 0" and no color legend.
**Sources (short):** NCI Dictionary (hypoxia, hypoxia-inducible factor, HER2 positive, tumor microenvironment), PMID 32751958, PMID 33436044, PMID 37261345

#### Caption claims vs. blind description
| # | Caption claim | Status (Shown / Not shown / Conflicting) | Note |
|---|---|---|---|
| 1 | Title "Tumor Hypoxia": the image depicts hypoxia | Not shown | The description shows blue tissue, cyan or green clusters, magenta networks, red vessel-like tubes and white spots. No channel is identified as a hypoxia marker, and there is no legend. |
| 2 | Tumors outgrow their vascular oxygen supply (hypoxia) | Not shown | This is a general statement. Red "vessel-like structures" are visible, but oxygen levels aren't shown. |
| 3 | Hypoxia triggers metabolic changes that promote growth and spread | Not shown | This is a general statement. |
| 4 | Mouse model of HER2-positive breast cancer | Not shown | Provenance only. |
| 5 | Imaged by transparent tumor tomography (a 3-D method) | Shown (consistent) | A "3-D volume rendering… inside a perspective bounding box" with X/Y/Z axes in µm fits a 3-D cleared-tissue method. The method itself can't be identified from the image. |
| 6 | Visualizes the tumor microenvironment at single cell resolution | Not shown | The rendered volume is about 4000 × 3500 × 1000 µm. The description reports tissue lobes, networks and vessels, but no individually resolved cells. |

#### Fact-check
| # | Claim (C = caption, D = description only) | Verdict | Source (link / PMID) | Supporting passage |
|---|---|---|---|---|
| C2 | As tumors grow they outpace blood vessels' ability to supply oxygen; this is called hypoxia | Supported (simplified) | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hypoxia. PMID 32751958 (Review). | Dictionary: "A condition in which there is a decrease in the oxygen supply to a tissue." 32751958: "Hypoxia in locally advanced solid tumors develops due to uncontrollable cell proliferation, altered metabolism, and the severe structural and functional abnormality of the tumor vasculature, leading to an imbalance between oxygen supply and consumption in the fast-growing tumors". The review also names abnormal vasculature and oxygen consumption, not only outgrowth. |
| C3a | Rather than killing the tumor, hypoxia triggers metabolic changes | Supported (simplified) | PMID 32751958 (Review). https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hypoxia-inducible-factor | 32751958: "hypoxia-inducible factors, guide the cellular adaptation to hypoxia by gene activation… tumor hypoxia also influences the tumor metabolic reprogramming". HIF: "This allows the cells to function and survive even in low oxygen conditions." |
| C3b | These changes actually promote tumor growth and spread | Supported | PMID 32751958. PMID 33436044 (Review). NCI HIF definition. | 32751958: "…resulting in neoangiogenesis, metastasis, and immune evasion". 33436044: "Hypoxic microenvironment has extensive effects on… metabolic reprogramming, cancer stemness, invasion and metastasis". HIF: "This may cause cancer cells to grow and spread to other parts of the body." |
| C4 | The image is of a mouse model of HER2-positive breast cancer | Not found (image provenance) | No NCI source page for this image was found. Background only: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/her2-positive. PMID 37261345 (Review). | HER2 positive: "Cancers that may be HER2 positive include breast…". 37261345: "Tissue clearing has been used to map the expression of immune checkpoint molecule PD-L1 and immune cells throughout tumors such as MMTV-HER2/Neu". These are general context, not this image. |
| C5 | The image uses "transparent tumor tomography" | Not found | Checked: PubMed reviews ("transparent tissue tomography" and tissue-clearing searches) and PMID 37261345 full text. | The method name doesn't appear in any fetched allowed source. Only primary papers and grant records surfaced, and those aren't allowed. 37261345 describes tissue clearing in general: "sample permeabilization and clarification in refractive index matching solutions to render specimens transparent". |
| C6 | It visualizes the tumor microenvironment at single cell resolution | Not found (for this image). The term itself is Supported. | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-microenvironment. PMID 37261345. | TME: "The normal cells, molecules, and blood vessels that surround and feed a tumor cell." 37261345 says cleared-tissue volumes can be imaged "at cellular resolution". This image's resolution isn't confirmed, and the description shows no resolved cells. |
| C1 | The image shows hypoxia | Not found | No allowed source or image legend identifies a hypoxia channel. | — |
| D1 | Red branching "vessel-like" structures (tumor vasculature) | Not found (identity) | No legend. | The description's interpretation only. |

#### Description problems (from blind description)
- **Units are written "um", not "µm".** This is a text error and drives the verdict.
- **No color or channel legend.** Five colors appear (blue, cyan/green, magenta, red, white) with no key, and none is identified as hypoxia. This drives the verdict.
- **Overlapping "0 0" at the origin**, plus crowded, small Z-axis labels. A visual problem; drives the verdict.
- The perspective box makes front and back tick marks hard to match to their labels.

#### Notes
- **Title/content gap:** the title is "Tumor Hypoxia", but the caption's own description of the image ("visualize the tumor microenvironment at single cell resolution") never says hypoxia is what's imaged. Readers will assume one of the colors is hypoxic tissue.
- Source line: "Steve Seung-Young Lee / NIH National Cancer Institute". Web searches found the related work only on non-allowed hosts (a university lab CV, grant databases, primary papers), so the credit couldn't be confirmed from an allowed source. The NCI Visuals Online host (`visualsonline.cancer.gov`) doesn't resolve.
- Placement: 11.8.4 "Challenges in Metabolic Targeting". The link from hypoxia to metabolic-targeting challenges isn't stated in the caption.



---

## Chapter-level notes (from the inventory, with fact-check cross-references)

1. **Duplicate captions: 11.3.2 and 11.7.3.** The two figures have the same caption body and the same source line ("David Kashatus / NIH National Cancer Institute"). Only the titles differ: "Mitochondrial **Dynamics**…" vs "Mitochondrial **Shape**…". The image files are different (`11-2-2.jpg`, 1500×1500; `11-6-3.jpg`, 1000×1000; different MD5 hashes). The blind descriptions also differ in layout: 11-6-3 has an extra dark region at lower right and stroma at the upper right and bottom left. So these look like two fields from one NCI set, not one image at two sizes, though that can't be confirmed because the NCI Visuals Online records are unreachable.
2. **Placement mismatches.**
   - Figure 11.3.2 (pancreatic duct mitochondria) sits in **11.3.2 The Reverse Warburg Effect**, which is about CAF-to-tumor lactate exchange.
   - Figure 11.7.3 sits in **11.7.3 Alanine Metabolism**, which mentions pancreatic cancer but not mitochondrial shape.
   - Figure 11.7.1 shows a normal fibroblast in the section on **cancer-associated** fibroblasts, and its caption talks about radiation response, not CAF metabolism.
3. **No figure is cited in the chapter text.** None of the 14 figures is cited, and the chapter text never mentions "Figure" or a figure number.
4. **No numbering gaps or duplicate numbers.** Sections 11.1 (Introduction), 11.2 (The Warburg Effect) and 11.9 (Summary) have no figures. The chapter's core topic, the Warburg effect, has no figure on `main`. Figure 11.2.1, "Aerobic Glycolysis versus Normal Oxidative Metabolism", exists only on unmerged branches, for example `origin/development`.
5. **Captions that open by repeating their own title.**
   - 11.5.3 and 11.7.2 repeat the title word for word as their first sentence.
   - 11.4.2 and 11.8.1 do the same in a milder form.
   - This is editorial only.
6. **Theme overlap.** 11.3.3, 11.5.3 and 11.7.2 all cover CAF-to-cancer-cell metabolic transfer: lactate, lipids, and exosomes or mitochondria. The 11.8.1 artwork also groups "CAF / glycolytic cancer cell" as the lactate producer.
7. **Image filenames don't match figure numbers** for 7 of 14 figures. This report heads each figure with its figure number and image file to avoid mix-ups:
   - 11.3.2 → `11-2-2.jpg`
   - 11.3.3 → `11-3-2.png`
   - 11.4.1 → `11-3-2-1.png`
   - 11.6.1 → `11-6-2.png`
   - 11.7.1 → `11-6-1.jpg`
   - 11.7.3 → `11-6-3.jpg`
   - 11.8.2 → `11-7-4.jpg`
8. **Missing source lines.** None of the 10 redrawn PNG figures has a source line. Only the 4 NCI JPEGs have a "Source:" line, and those NCI source records (Visuals Online) can no longer be reached (see Method limits).
9. **Alt text and caption title differ.**
   - 11.3.1: the alt text has "NAD+", the caption "NAD⁺".
   - 11.5.2: the alt text leaves out "(FAO)".
   - 11.7.3: the alt text differs from 11.3.2's alt text, although the two captions are identical.
10. **Merge dba47eb.** No figures were lost. The 9 redrawn PNGs were added after the merge, and a duplicate "Figure 11.1" from that period was later fixed by renumbering (commit `dd05398`).
11. **Patterns across the fact-check.**
    - **The caption text is the stronger part.** Most caption claims are Supported or Supported (simplified). Most Needs-review verdicts come from the artwork: arrows that point at the wrong thing, wrong compartments, garbled labels, and legends that contradict the drawing.
    - **Artwork contradicts the caption or the sources in four places:**
      - 11.3.3: HIF-1α is drawn as an inhibitor of glycolysis.
      - 11.4.2: isocitrate, not citrate, is drawn as the exported species.
      - 11.5.1: glucose is drawn inside the mitochondrion.
      - 11.8.1: AZD3965 is drawn blocking MCT4.
    - **Arithmetic error repeated in caption and image:** 11.4.1 says "15×" for ~32 vs 2 ATP, which is 16×.
    - **Garbled text:** "Glucosis" in 11.3.3.



---

## Method limits

### How the check was done
- Each caption was broken into separate claims and compared with the blind description, not the image, so this report inherits any errors in the blind descriptions. The images were not re-examined.
- **How sources were fetched.** All source text came from allowed domains, mostly through a logging helper script:
  - NCI glossary API: `webapis.cancer.gov/glossary/v1/…`, which serves the NCI Dictionary of Cancer Terms and the NCI Drug Dictionary. Citations give the public `/def/` URL.
  - NCBI E-utilities (`eutils.ncbi.nlm.nih.gov`), used for PubMed review abstracts, PMC full text of those reviews, NCBI Gene summaries and Bookshelf search.
  - Direct cancer.gov URLs.
- **Web searches** were used only to find candidate sources. No verdict rests on a search summary or on background knowledge. Where no fetched text supported a claim, it is marked **Not found**.
- **Final verification.** Every cited PMID was re-checked for the "Review" publication type, and every cited PMC ID was checked against its PMID (request V in the log). Two quotations from PMID 35425996 were re-checked against its fetched abstract and match verbatim.

### What couldn't be reached or used
- **NCBI Bookshelf chapter pages could not be read.** Pages tried: NBK546695 (StatPearls, Anaerobic Glycolysis), NBK22379 (Berg, Biochemistry) and NBK541065 (StatPearls, Histology, Fibroblast). Each returned an NCBI reCAPTCHA "Checking your browser" page, through both the script and WebFetch. The script log records them as HTTP "ok" because the request succeeded, but no content came back. Bookshelf **search** worked, but no Bookshelf text could be used, so there are **no Bookshelf citations in this report**. One consequence: the glycine-is-achiral point in 11.6.1 is "Not found", although it is a drawing error to fix anyway.
- **`visualsonline.cancer.gov` no longer resolves (NXDOMAIN).** Its records were the original NCI pages for all four micrographs: imageid 10497, 10498, 9865 and 10500 (search lead). Stain-colour, model, method and credit claims for 11.3.2, 11.7.1, 11.7.3 and 11.8.2 are therefore Not found.
- **The Kashatus blog URL redirects.** `https://www.cancer.gov/research/key-initiatives/ras/news-events/dialogue-blog/2019/kashatus` 301-redirects to a listing page. The article was read at `https://frederick.cancer.gov/node/7315`, which is also on cancer.gov.
- **Some Dictionary searches found no entry.**
  - NCI Dictionary of Cancer Terms: "confocal", "confocal microscopy", "AZD3965", "monocarboxylate transporter", "MCT1 inhibitor", "monocarboxylate", "lactic acidosis", "acidosis" and "fatty acid synthase".
  - NCI Drug Dictionary: no entry for α-cyano-4-hydroxycinnamic acid. A search for "alpha-cyano" returned only an unrelated steroid.
- **Some reviews were read from the abstract only:**
  - PMIDs 24486645, 26001655, 27510477, 29551309, 32388280, 34661828, 34937539, 40739792, 7961005 and 9830451 have no PMC open-access full text.
  - PMID 41046345 has a PMC record but no open-access body.
- **Excluded results.**
  - Primary research turned up by searches was not used, for example PMID 26920219 (eLife 2016, CAF exosomes) and PMIDs 24857658 and 22106302 (reductive carboxylation).
  - Non-allowed hosts were not used: Unsplash, Flickr, Wikimedia, news-medical, UVA newsroom, ScienceDaily, grant and CV sites, and publisher sites.
- **Rate limits and helper fixes.**
  - E-utilities returned HTTP 429 or empty bodies several times because the four parallel workers shared one connection. All were retried successfully; 21 failed requests appear in the log below.
  - Looking up "PDK1" by gene symbol returned PDPK1 (Gene 5170, a different gene). That result was discarded and PDK1 was fetched by Gene ID 5163.
  - The helper's PMC full-text command at first took the wrong E-utilities link set and returned an unrelated article for PMID 35425996. It was patched to use the `pubmed_pmc` link. The wrong text was discarded; PMID 35425996 is cited from its abstract only. All PMC IDs cited in this report were re-checked against their PMIDs.

### Web searches run (WebSearch, standard mode; candidate-finding only)
| # | Worker | Query | Outcome |
|---|---|---|---|
| 1 | A | `review cancer metabolism "approximately 32 ATP" OR "30-32 ATP" glucose oxidative phosphorylation glycolysis 2 ATP site:pmc.ncbi.nlm.nih.gov` | PMC candidates, fetched through E-utilities |
| 2 | A | `review glycolysis "two ATP" consumed "four ATP" produced net cancer site:pmc.ncbi.nlm.nih.gov` | PMC candidates and NBK482303, fetched through E-utilities (Bookshelf blocked) |
| 3 | A | `acetyl-CoA cannot cross the inner mitochondrial membrane citrate exported ACLY review cancer lipogenesis pmc` | Found PMID 33679780 |
| 4 | B | `review reductive carboxylation citrate alpha-ketoglutarate ratio electron transport chain defect hypoxia lipogenesis` (PubMed, PMC and NCBI domains) | Mostly primary research; none used |
| 5 | C | `review cancer-associated fibroblasts metabolism "CAF-derived exosomes" KRAS-independent mitochondria transfer prostate lipids FASN chemoattractant` | Found PMIDs 41190394 and 37217855 |
| 6 | C | `review "cancer-associated fibroblasts" exosomes "KRAS-independent" macropinocytosis prostate pancreatic metabolites starvation hypoxia` | Primary study only; not used |
| 7 | C | `review cancer-associated fibroblasts lipids "chemoattractant" fatty acids tumor microenvironment nutrient deprivation reservoir metastasizing cancer cells` | Found PMIDs 35945203 and 35790992 |
| 8 | C | `review exosomes "independent of oncogenic Kras" OR "Kras-independent" cancer-associated fibroblast exosomes metabolites nutrient-deprived cancer cells` (NCBI domains) | Found PMIDs 31058816 and 35058933 |
| 9 | D | `David Kashatus mitochondria pancreatic cancer image NCI` | Led to the cancer.gov RAS blog |
| 10 | D | `fibroblast confocal Guy Jones Matthew Dreher Brad Wood NCI image` | No NCI page |
| 11 | D | `Steve Seung-Young Lee transparent tumor tomography HER2 breast cancer mouse NCI hypoxia image` | Non-allowed hosts only |
| 12 | D | `Kashatus mitochondrial fission RAS pancreatic cancer RAS dialogue blog` (cancer.gov, frederick.cancer.gov) | Found frederick.cancer.gov/node/7315 and Visuals Online records 10497, 10498 and 10500 |
| 13 | D | `"abnormal pancreatic ducts" mitochondria red nuclei blue mouse model` (cancer.gov, nih.gov) | Nothing usable |
| 14 | D | `"fibroblasts are very metabolically active" radiation therapy fibroblast assays NCI` | Nothing usable |
| 15 | D | `"transparent tumor tomography" hypoxia "HER2" NCI image tumor microenvironment single cell resolution` | Primary papers and grants only |
| 16 | D | `tumor hypoxia image Seung-Young Lee mouse HER2 breast cancer transparent tumor tomography` (cancer.gov) | No match |
| 17 | D | `fibroblast confocal image nucleus mitochondria actin radiation therapy normal tissue Jones Dreher Wood` (cancer.gov) | Found Visuals Online record 9865 "Fibroblast" |

### WebFetch calls (outside the scripted log)
| URL | Result |
|---|---|
| https://www.ncbi.nlm.nih.gov/books/NBK546695/ | Blocked (reCAPTCHA). WebFetch's background summary was discarded. |
| https://www.ncbi.nlm.nih.gov/books/NBK22379/ | Blocked (reCAPTCHA) |
| https://www.ncbi.nlm.nih.gov/books/NBK541065/ | Blocked (reCAPTCHA) |
| https://visualsonline.cancer.gov/details.cfm?imageid=10497 | Failed: ENOTFOUND |
| https://visualsonline.cancer.gov/details.cfm?imageid=10498 | Failed: ENOTFOUND |
| https://visualsonline.cancer.gov/details.cfm?imageid=9865 | Failed: ENOTFOUND |
| https://frederick.cancer.gov/node/7315 | OK. Used to locate passages; quotes were taken from the scripted fetch of the same URL. |

### Access log


#### A. Sites and endpoints queried (count of requests)

| Host | Endpoint | Requests |
|---|---|---|
| eutils.ncbi.nlm.nih.gov | /entrez/eutils/efetch.fcgi | 74 |
| eutils.ncbi.nlm.nih.gov | /entrez/eutils/elink.fcgi | 54 |
| eutils.ncbi.nlm.nih.gov | /entrez/eutils/esearch.fcgi | 125 |
| eutils.ncbi.nlm.nih.gov | /entrez/eutils/esummary.fcgi | 104 |
| frederick.cancer.gov | — | 1 |
| visualsonline.cancer.gov | — | 4 |
| webapis.cancer.gov | — | 58 |
| www.cancer.gov | — | 3 |
| www.ncbi.nlm.nih.gov | — | 3 |

#### B. Full scripted access log (every request, in time order; worker A to D, V = final verification)

The status is the HTTP outcome. ⚠ marks a request that returned HTTP 200 but delivered an NCBI reCAPTCHA page instead of content.

```
2026-11-11T19:26:52 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=StatPearls%20glycolysis%20biochemistry&retmax=15&retmode=json
2026-11-11T19:26:53 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5726182,5725666,5403922,5017486,4837204,4804336,4765966,4735914,4537960,4537660,4505514,4480260,4476504,4403668&retmode=json
2026-11-11T19:26:54 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=StatPearls%20oxidative%20phosphorylation&retmax=15&retmode=json
2026-11-11T19:26:54 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5801464,5726182,5725666,5676036,5631004,5623208,5556054,5530520,5529140,5508040,5485958,5379126,5375742,5328708,5328700&retmode=json
2026-11-11T19:26:54 [B] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29248131,24486645&retmode=xml
2026-11-11T19:26:54 [B] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reverse%20Warburg%20effect%20cancer-associated%20fibroblasts%20lactate%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:26:55 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=StatPearls%20fatty%20acid%20oxidation&retmax=15&retmode=json
2026-11-11T19:26:55 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5919404,5909818,5909816,5909812,5909810,5879254,5817488,5769050,5754182,5725666,5703366,5655208,5632820,5624620,5623208&retmode=json
2026-11-11T19:26:55 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/hypoxia?matchType=Begins&size=5
2026-11-11T19:26:56 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=StatPearls%20fatty%20acid%20synthesis&retmax=15&retmode=json
2026-11-11T19:26:56 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/fibroblast?matchType=Begins&size=5
2026-11-11T19:26:57 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5919778,5919474,5919404,5919174,5918930,5909818,5909816,5909812,5909810,5879254,5872968,5847802,5839260,5817552,5817488&retmode=json
2026-11-11T19:26:57 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=StatPearls%20citric%20acid%20cycle&retmax=15&retmode=json
2026-11-11T19:26:57 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/confocal%20microscopy?matchType=Begins&size=5
2026-11-11T19:26:57 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/HER2-positive?matchType=Begins&size=5
2026-11-11T19:26:58 [A] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5111780,5047204,5042974,5018998,5017484,5015078,4983630,4965054,4964666,4964664,4964662,4964660,4964658,4961372,4961368&retmode=json
2026-11-11T19:26:58 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/pancreatic%20ductal?matchType=Begins&size=5
2026-11-11T19:26:59 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/mitochondria?matchType=Begins&size=5
2026-11-11T19:26:59 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/extracellular%20matrix?matchType=Begins&size=5
2026-11-11T19:27:00 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/collagen?matchType=Begins&size=5
2026-11-11T19:27:01 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/radiation%20therapy?matchType=Begins&size=5
2026-11-11T19:27:01 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/tumor%20microenvironment?matchType=Begins&size=5
2026-11-11T19:27:02 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reverse%20Warburg%20cancer-associated%20fibroblasts%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:02 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20lipid%20metabolism%20fatty%20acid%20synthase%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:02 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=40586825,42760790&retmode=json
2026-11-11T19:27:02 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/nucleus?matchType=Begins&size=5
2026-11-11T19:27:03 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35425996,29946782,25197670,38873945,30899183,24486645,29248131,41407008,34552932,41931960,38481689,25248710&retmode=json
2026-11-11T19:27:03 [C] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20mitochondria%20transfer%20exosomes%20metabolism%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:03 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/actin?matchType=Begins&size=5
2026-11-11T19:27:04 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=IDH3%20cancer-associated%20fibroblasts%20metabolism%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:04 [B] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20metabolic%20reprogramming%20NDUFA4L2%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:04 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=AZD3965%20MCT1%20inhibitor%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:04 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35011413,40739792,42793282,32388280&retmode=json
2026-11-11T19:27:05 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20caveolin-1%20autophagy%20glycolysis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:05 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/AZD3965?matchType=Begins&size=5
2026-11-11T19:27:06 [A] book      ok     https://www.ncbi.nlm.nih.gov/books/NBK546695/ ⚠ reCAPTCHA page, no content
2026-11-11T19:27:06 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=24486645,21300172,24787293&retmode=json
2026-11-11T19:27:06 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20metabolism%20exosomes%20IL-6%20lactate%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:06 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/monocarboxylate%20transporter?matchType=Begins&size=5
2026-11-11T19:27:10 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/confocal?matchType=Begins&size=5
2026-11-11T19:27:13 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/AZD3965?matchType=Begins&size=5
2026-11-11T19:27:13 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/MCT1%20inhibitor?matchType=Begins&size=5
2026-11-11T19:27:14 [B] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35425996,29946782,21300172&retmode=xml
2026-11-11T19:27:14 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/monocarboxylate?matchType=Begins&size=5
2026-11-11T19:27:15 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=35425996&retmode=json
2026-11-11T19:27:15 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20mitochondrial%20transfer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:15 [C] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=24486645,41046345,26437417,42317316,34858421,29248131,23860382,42825382&retmode=json
2026-11-11T19:27:16 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13717309&retmode=xml
2026-11-11T19:27:16 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblast%20exosomes%20metabolic%20reprogramming%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:27:16 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/confocal?matchType=Begins&size=5
2026-11-11T19:27:17 [B] pmc       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=29946782&retmode=json
2026-11-11T19:27:17 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41413569,41190394,34270953,42293745,42637735,26546872,42864691,34846643,42099594,40693233,42429073,41135858&retmode=json
2026-11-11T19:27:17 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/HER2?matchType=Begins&size=5
2026-11-11T19:27:18 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/mouse%20model?matchType=Begins&size=5
2026-11-11T19:27:18 [D] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/angiogenesis?matchType=Begins&size=5
2026-11-11T19:28:44 [C] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26546872,34846643,32388280,40739792,35011413,41190394&retmode=xml
2026-11-11T19:28:48 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=29248131&retmode=json
2026-11-11T19:28:49 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5737780&retmode=xml
2026-11-11T19:28:49 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=21300172&retmode=json
2026-11-11T19:28:50 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3102770&retmode=xml
2026-11-11T19:28:53 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=35011413&retmode=json
2026-11-11T19:28:53 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8746498&retmode=xml
2026-11-11T19:29:09 [D] url       ok     https://www.cancer.gov/research/key-initiatives/ras/news-events/dialogue-blog/2019/kashatus
2026-11-11T19:29:10 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/glycolysis?matchType=Begins&size=5
2026-11-11T19:29:11 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/aerobic%20glycolysis?matchType=Begins&size=5
2026-11-11T19:29:12 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/Warburg?matchType=Begins&size=5
2026-11-11T19:29:12 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/mitochondria?matchType=Begins&size=5
2026-11-11T19:29:13 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/oxidative%20phosphorylation?matchType=Begins&size=5
2026-11-11T19:29:14 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/ATP?matchType=Begins&size=5
2026-11-11T19:29:14 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/lactate?matchType=Begins&size=5
2026-11-11T19:29:15 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/lactic%20acid?matchType=Begins&size=5
2026-11-11T19:29:16 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/NAD?matchType=Begins&size=5
2026-11-11T19:29:16 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/pyruvate?matchType=Begins&size=5
2026-11-11T19:29:16 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=ACCA%20monocarboxylate%20transporter%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:17 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/citric%20acid?matchType=Begins&size=5
2026-11-11T19:29:17 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=alpha-cyano-4-hydroxycinnamate%20MCT%20inhibitor%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:18 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/Krebs?matchType=Begins&size=5
2026-11-11T19:29:18 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/fatty%20acid?matchType=Begins&size=5
2026-11-11T19:29:18 [D] url       ok     https://www.cancer.gov/research/key-initiatives/ras/news-events/dialogue-blog/2019/kashatus
2026-11-11T19:29:19 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/fatty%20acid%20oxidation?matchType=Begins&size=5
2026-11-11T19:29:19 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20metabolic%20crosstalk%20IL-6%20microRNA%20lncRNA%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:20 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20IDH3alpha%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:21 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/lipogenesis?matchType=Begins&size=5
2026-11-11T19:29:21 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/acetyl?matchType=Begins&size=5
2026-11-11T19:29:21 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20SIRT3%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:21 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=NDUFA4L2%20HIF-1%20mitochondria%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:22 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/triglyceride?matchType=Begins&size=5
2026-11-11T19:29:22 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20metabolism%20tumor%20cells%20crosstalk%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:23 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/phospholipid?matchType=Begins&size=5
2026-11-11T19:29:23 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/cytoplasm?matchType=Begins&size=5
2026-11-11T19:29:23 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=34635121,40156055,39223656,31980749,40729489,34108441,32393771,34373744,41413569,39311702,39674792,39251836&retmode=json
2026-11-11T19:29:24 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/cytosol?matchType=Begins&size=5
2026-11-11T19:29:24 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cyano-4-hydroxycinnamic%20acid%20lactate%20tumor%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:25 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/anaerobic?matchType=Begins&size=5
2026-11-11T19:29:25 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/aerobic?matchType=Begins&size=5
2026-11-11T19:29:25 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=MCT1%20MCT4%20lactate%20shuttle%20cancer%20inhibition%20acidosis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:26 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/fatty%20acid%20synthase?matchType=Begins&size=5
2026-11-11T19:29:26 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/beta%20oxidation?matchType=Begins&size=5
2026-11-11T19:29:26 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=22360558&retmode=json
2026-11-11T19:29:26 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=lactate%20shuttle%20cancer-associated%20fibroblasts%20MCT1%20inhibition%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:27 [A] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/carnitine?matchType=Begins&size=5
2026-11-11T19:29:27 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=42258085&retmode=json
2026-11-11T19:29:30 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=39223656&retmode=json
2026-11-11T19:29:31 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11367794&retmode=xml
2026-11-11T19:29:32 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34373744&retmode=json
2026-11-11T19:29:33 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8343997&retmode=xml
2026-11-11T19:29:37 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=LDHA%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:37 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3939&retmode=json
2026-11-11T19:29:38 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC25A1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:38 [D] url       FAILED: <urlopen error [Errno 8] nodename nor servname provided, or not known> https://visualsonline.cancer.gov/details.cfm?imageid=10497
2026-11-11T19:29:39 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6576&retmode=json
2026-11-11T19:29:39 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=ACLY%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:39 [D] url       FAILED: <urlopen error [Errno 8] nodename nor servname provided, or not known> https://visualsonline.cancer.gov/details.cfm?imageid=10498
2026-11-11T19:29:39 [D] url       FAILED: <urlopen error [Errno 8] nodename nor servname provided, or not known> https://visualsonline.cancer.gov/details.cfm?imageid=10500
2026-11-11T19:29:40 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=47&retmode=json
2026-11-11T19:29:40 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=CPT1A%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:41 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1374&retmode=json
2026-11-11T19:29:42 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=CPT2%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:42 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1376&retmode=json
2026-11-11T19:29:43 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC25A20%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:43 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=788&retmode=json
2026-11-11T19:29:44 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=FASN%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:45 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=2194&retmode=json
2026-11-11T19:29:45 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=PDHA1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:46 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=5160&retmode=json
2026-11-11T19:29:46 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC16A1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:47 [A] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6566&retmode=json
2026-11-11T19:29:50 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=41190394&retmode=json
2026-11-11T19:29:51 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12834316&retmode=xml
2026-11-11T19:29:52 [C] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10201773
2026-11-11T19:29:55 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Warburg%20effect%20glycolysis%20NAD%2B%20regeneration%20lactate%20dehydrogenase%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:55 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=36551514,19604589,23615669,41977425,33722515&retmode=json
2026-11-11T19:29:56 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Warburg%20effect%2036%20ATP%202%20ATP%20per%20glucose%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:56 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SIRT3%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:56 [B] gene      FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=23410&retmode=json
2026-11-11T19:29:57 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32523242&retmode=json
2026-11-11T19:29:57 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycolysis%20net%202%20ATP%20NADH%20pyruvate%20lactate%20Warburg%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:29:57 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=NDUFA4L2%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:58 [B] gene      FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=56901&retmode=json
2026-11-11T19:29:58 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=IDH1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:29:59 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3417&retmode=json
2026-11-11T19:29:59 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=IDH3A%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:00 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3419&retmode=json
2026-11-11T19:30:01 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=IDH2%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:01 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3418&retmode=json
2026-11-11T19:30:02 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=HIF1A%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:03 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3091&retmode=json
2026-11-11T19:30:03 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC16A1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:04 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6566&retmode=json
2026-11-11T19:30:05 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC16A3%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:05 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=9123&retmode=json
2026-11-11T19:30:06 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC2A1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:06 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6513&retmode=json
2026-11-11T19:30:07 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=CAV1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:08 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=857&retmode=json
2026-11-11T19:30:08 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=PDK1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:09 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=5170&retmode=json
2026-11-11T19:30:09 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=PDHA1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:30:10 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=5160&retmode=json
2026-11-11T19:30:13 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36551514&retmode=json
2026-11-11T19:30:14 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9776395&retmode=xml
2026-11-11T19:30:14 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=intercellular%20mitochondrial%20transfer%20cancer%20tunneling%20nanotubes%20fibroblasts%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:14 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41046345,42317316&retmode=json
2026-11-11T19:30:15 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=exosomes%20cancer%20metabolism%20tumor%20microenvironment%20metabolite%20cargo%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:16 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=30925935,32473240,36100193,31369918,33743101,32201202,41912733,40534881,41610920,36851868,31233837,35961620&retmode=json
2026-11-11T19:30:17 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=cancer-associated%20fibroblasts%20metabolic%20reprogramming%20lipid%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:17 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=34373744,40754534,40980146,40598593,40878935,36046791,40517100,33740247,40861078,40586825,41862733,36991275&retmode=json
2026-11-11T19:30:18 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=23410&retmode=json
2026-11-11T19:30:19 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=56901&retmode=json
2026-11-11T19:30:21 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=5163&retmode=json
2026-11-11T19:30:23 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=4609&retmode=json
2026-11-11T19:30:24 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6472&retmode=json
2026-11-11T19:30:26 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6470&retmode=json
2026-11-11T19:30:28 [B] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7048&retmode=json
2026-11-11T19:30:30 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycolysis%20two%20molecules%20of%20pyruvate%20NADH%20ATP%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:30 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=37254569&retmode=json
2026-11-11T19:30:31 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%2232%20ATP%22%20glucose%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:31 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34373744&retmode=json
2026-11-11T19:30:32 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=20110790,35436171,25645910,29587220,27437085,19234868,38346909,22876922,40983641,37619907,21602835,6400673&retmode=json
2026-11-11T19:30:32 [A] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%2230-32%20ATP%22%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:32 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8343997&retmode=xml
2026-11-11T19:30:32 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36046791&retmode=json
2026-11-11T19:30:33 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycolysis%20%22two%20pyruvate%22%20%22two%20ATP%22%20cancer%20metabolism%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:33 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9421293&retmode=xml
2026-11-11T19:30:33 [D] url       ok     https://frederick.cancer.gov/node/7315
2026-11-11T19:30:34 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=41046345&retmode=json
2026-11-11T19:30:35 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12591325&retmode=xml
2026-11-11T19:30:35 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=42317316&retmode=json
2026-11-11T19:30:36 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13272364&retmode=xml
2026-11-11T19:30:37 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SIRT3%20Warburg%20effect%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:37 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=22123234,40122433,28512002&retmode=json
2026-11-11T19:30:37 [C] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34373744,33740247&retmode=xml
2026-11-11T19:30:39 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SIRT3%20HIF-1alpha%20glycolysis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:40 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27437085,25645910,40983641&retmode=xml
2026-11-11T19:30:40 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=40122433,39682281,42746169&retmode=json
2026-11-11T19:30:41 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=NDUFA4L2%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:42 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=30983433&retmode=json
2026-11-11T19:30:44 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20glutamine%20hypoxia%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:44 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35651282,26001655,27418963,37805102&retmode=json
2026-11-11T19:30:46 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20glutamine%20metabolism%20IDH%20lipogenesis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:48 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=27437085&retmode=json
2026-11-11T19:30:48 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4946416&retmode=xml
2026-11-11T19:30:48 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=serine%20glycine%20one-carbon%20metabolism%20cancer%20MYC%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:49 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=40983641&retmode=json
2026-11-11T19:30:49 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=27358718&retmode=json
2026-11-11T19:30:50 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12454651&retmode=xml
2026-11-11T19:30:50 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SHMT2%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:51 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33860190,34476002,26975021,40738465,23317180,28259896,33316375,34215932,19706844,33664451,41463377,40617370&retmode=json
2026-11-11T19:30:58 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glucose%20oxidation%20yields%20approximately%2030%20ATP%20glycolysis%202%20ATP%20Warburg%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:59 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Warburg%20effect%20ATP%20yield%20per%20glucose%20oxidative%20phosphorylation%2030%20or%2032%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:30:59 [B] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34476002,40738465,22123234&retmode=xml
2026-11-11T19:31:00 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Warburg%20effect%20inefficient%20ATP%2018-fold%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:00 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34476002&retmode=json
2026-11-11T19:31:01 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8408114&retmode=xml
2026-11-11T19:31:02 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=40738465&retmode=json
2026-11-11T19:31:02 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12396016&retmode=xml
2026-11-11T19:31:03 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=39682281&retmode=json
2026-11-11T19:31:04 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11640239&retmode=xml
2026-11-11T19:31:09 [C] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33740247,41862733&retmode=xml
2026-11-11T19:31:10 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=41862733&retmode=json
2026-11-11T19:31:10 [D] url       FAILED: <urlopen error [Errno 8] nodename nor servname provided, or not known> http://visualsonline.cancer.gov/details.cfm?imageid=9865
2026-11-11T19:31:11 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13033449&retmode=xml
2026-11-11T19:31:22 [A] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pmc&id=7677709,8637646,8430985&retmode=json
2026-11-11T19:31:23 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:23 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=11772135,30000269,32951829,31847543,39000443,379485,36497259,38313527,37928841,36959101,31451211,38611709&retmode=json
2026-11-11T19:31:25 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20glutamine%20metabolism%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:25 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=tumor%20hypoxia%20metabolic%20reprogramming%20metastasis%20progression%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:25 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33436044,32751958,41106222,41183723,40878935,40580187,34331036,32737751,42833478,41890742,39391242,35348849&retmode=json
2026-11-11T19:31:26 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32649885,40805153,29212306,31451211,36959101,34083056,26001655,41193448,25476909,28192215,38929183,31416801&retmode=json
2026-11-11T19:31:26 [D] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblast%20radiosensitivity%20predict%20normal%20tissue%20reaction%20radiotherapy%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:27 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20dynamics%20Drp1%20pancreatic%20cancer%20therapeutic%20target%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:27 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblasts%20extracellular%20matrix%20collagen%20synthesis%20mitochondria%20metabolism%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:28 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glutamine%20metabolism%20cancer%20citrate%20lipid%20synthesis%20hypoxia%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:29 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33251492,34749013,34502416&retmode=xml
2026-11-11T19:31:29 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35256934,40311711,26001655,23615669&retmode=json
2026-11-11T19:31:29 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32234292,8769666,30343604,41824483,26204504,42650863,42695233,2272430,11694951&retmode=json
2026-11-11T19:31:30 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33251492&retmode=json
2026-11-11T19:31:30 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=PDK1%20HIF-1%20pyruvate%20dehydrogenase%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:31 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7677709&retmode=xml
2026-11-11T19:31:31 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32401642,34359884,18811052,20404562&retmode=json
2026-11-11T19:31:32 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34749013&retmode=json
2026-11-11T19:31:32 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8637646&retmode=xml
2026-11-11T19:31:33 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34502416&retmode=json
2026-11-11T19:31:34 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8430985&retmode=xml
2026-11-11T19:31:36 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblast%20radiosensitivity%20normal%20tissue%20radiotherapy%20predictive%20assay%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:36 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=34953704,27936985,8635110,7961005,9830451,8940748,11054518,33339312,23999252&retmode=json
2026-11-11T19:31:37 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20fission%20pancreatic%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:39 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=40250411,37580393,26799652,40048984,39736443,33634751,38269510,32587855,42530162,33457401,39941048,32087062&retmode=json
2026-11-11T19:31:39 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20dynamics%20cancer%20therapeutic%20target%20fission%20fusion%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:40 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Vasseur%20Guillaumond%20lipids%20metastatic%20Oncogenesis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:40 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=34360946,29886796,40536597,34661828,28655520,34868997,41935920,33058754,33580834,41146909,41340078,37470214&retmode=json
2026-11-11T19:31:41 [B] abs       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36497259&retmode=xml
2026-11-11T19:31:41 [B] pmc       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36497259&retmode=json
2026-11-11T19:31:41 [C] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35945203&retmode=json
2026-11-11T19:31:41 [C] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9254539
2026-11-11T19:31:41 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblast%20biology%20extracellular%20matrix%20production%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:42 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=38217034,32716007,38233872,38615928,41196605,41369338,40697404,33242128,11988769,41226695,41680464,19352177&retmode=json
2026-11-11T19:31:46 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycolysis%20investment%20phase%20payoff%20phase%20four%20ATP%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:46 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glycolysis%20%22preparatory%20phase%22%20%22payoff%20phase%22%20ATP%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:31:49 [D] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32751958,33436044,9830451,7961005,39736443,34661828,40048984&retmode=xml
2026-11-11T19:31:50 [B] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36497259&retmode=xml
2026-11-11T19:31:50 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=35945203&retmode=json
2026-11-11T19:31:51 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9363460&retmode=xml
2026-11-11T19:31:53 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36497259&retmode=json
2026-11-11T19:31:54 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9741289&retmode=xml
2026-11-11T19:31:59 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=histology%20connective%20tissue%20fibroblast&retmax=15&retmode=json
2026-11-11T19:31:59 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5874778,5872644,5792124,5780690,5753468,5721738,5556140,5539844,5539542,5471904,5450992,5442828,5389538,5378574,5374968&retmode=json
2026-11-11T19:32:00 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=fibroblasts%20extracellular%20matrix%20collagen&retmax=15&retmode=json
2026-11-11T19:32:01 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5901450,5901448,5879320,5867808,5867796,5867558,5867544,5851212,5849916,5835496,5779108,5762310,5760874,5758140,5758130&retmode=json
2026-11-11T19:32:18 [A] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pmc&id=10051753,5122440,8091952,9741285,10970388,11199735&retmode=json
2026-11-11T19:32:19 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=%22Histology%2C%20Fibroblast%22&retmax=15&retmode=json
2026-11-11T19:32:20 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=4765504&retmode=json
2026-11-11T19:32:20 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=%22The%20Family%20of%20Connective-Tissue%20Cells%22&retmax=15&retmode=json
2026-11-11T19:32:21 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=25476909&retmode=json
2026-11-11T19:32:21 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/lactic%20acidosis?matchType=Begins&size=5
2026-11-11T19:32:21 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5933288,5933164,5933160,5933156,5902360,5883012,5881040,5880610,5876794,5865016,5863786,5861778,5851212,5850898,5819488&retmode=json
2026-11-11T19:32:21 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=fibroblast%5Btitle%5D&retmax=15&retmode=json
2026-11-11T19:32:22 [B] pmc       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4454159&retmode=xml
2026-11-11T19:32:22 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/exosome?matchType=Begins&size=5
2026-11-11T19:32:22 [D] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5203260,4765504,4626864,4542628,4542584,4542572,4492104,4182268,4182242,4182240,4182238,4182236,4182234,3449464,3036310&retmode=json
2026-11-11T19:32:23 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=39000443&retmode=json
2026-11-11T19:32:23 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/fatty%20acid%20synthase?matchType=Begins&size=5
2026-11-11T19:32:23 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/tumor%20microenvironment?matchType=Begins&size=5
2026-11-11T19:32:24 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11242572&retmode=xml
2026-11-11T19:32:24 [C] url       ok     https://webapis.cancer.gov/drugdictionary/v1/Drugs/search?query=AZD3965&matchType=Begins
2026-11-11T19:32:25 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36984785,26918353,33941515,36497394,38542116,38933335&retmode=xml
2026-11-11T19:32:25 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC16A1%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:32:25 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6566&retmode=json
2026-11-11T19:32:26 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=29212306&retmode=json
2026-11-11T19:32:26 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=SLC16A7%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:32:27 [B] pmc       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5746037&retmode=xml
2026-11-11T19:32:27 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=9194&retmode=json
2026-11-11T19:32:27 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=FASN%5Bsym%5D%20AND%20human%5Borgn%5D&retmode=json
2026-11-11T19:32:28 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34359884&retmode=json
2026-11-11T19:32:28 [C] gene      ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=2194&retmode=json
2026-11-11T19:32:29 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8304710&retmode=xml
2026-11-11T19:32:30 [D] book      ok     https://www.ncbi.nlm.nih.gov/books/NBK541065/ ⚠ reCAPTCHA page, no content
2026-11-11T19:32:32 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33941515&retmode=json
2026-11-11T19:32:33 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8091952&retmode=xml
2026-11-11T19:32:34 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36984785&retmode=json
2026-11-11T19:32:34 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10051753&retmode=xml
2026-11-11T19:32:35 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=38542116&retmode=json
2026-11-11T19:32:36 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10970388&retmode=xml
2026-11-11T19:32:37 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=26918353&retmode=json
2026-11-11T19:32:37 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glutamine%20metabolism%20cancer%20reductive%20carboxylation%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:38 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5122440&retmode=xml
2026-11-11T19:32:38 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=36959101,31451211,26001655,38929183,25476909,37805102,24513530,27418963,27510477,38339256,34868982&retmode=json
2026-11-11T19:32:39 [C] url       ok     https://webapis.cancer.gov/drugdictionary/v1/Drugs/search?query=AZD3965&matchType=Begins
2026-11-11T19:32:40 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=glutaminolysis%20cancer%20reductive%20carboxylation%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:40 [C] url       ok     https://webapis.cancer.gov/drugdictionary/v1/Drugs/search?query=alpha-cyano&matchType=Contains
2026-11-11T19:32:41 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=31847543,38929183,38339256,34733852&retmode=json
2026-11-11T19:32:41 [C] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/acidosis?matchType=Begins&size=5
2026-11-11T19:32:41 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=42099594&retmode=json
2026-11-11T19:32:42 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13144163&retmode=xml
2026-11-11T19:32:43 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=41413569&retmode=json
2026-11-11T19:32:44 [C] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12853664&retmode=xml
2026-11-11T19:32:49 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=36959101&retmode=json
2026-11-11T19:32:50 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11983434&retmode=xml
2026-11-11T19:32:52 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=27418963&retmode=json
2026-11-11T19:32:52 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4944519&retmode=xml
2026-11-11T19:32:54 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=27510477&retmode=json
2026-11-11T19:32:54 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblast%20metabolism%20collagen%20synthesis%20energy%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:54 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=31036793,27804847,38803289,39501429,34937539,26144973,41504047,29186898,40652722,40916994,41098539,31175491&retmode=json
2026-11-11T19:32:55 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblasts%20extracellular%20matrix%20synthesis%20heterogeneity%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:56 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=de%20novo%20lipogenesis%20cancer%20ACLY%20citrate%20carrier%20SLC25A1%20acetyl-CoA%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:56 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=31451211&retmode=json
2026-11-11T19:32:56 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33135058,34297930,27550820,39665319,40156055,34635121,40146800,35481621,34489603,35563692,39289568,34108441&retmode=json
2026-11-11T19:32:57 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20oxidation%20cancer%20metabolic%20flexibility%20FADH2%20NADH%20acetyl-CoA%20CPT1%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:57 [B] pmc       FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6996644&retmode=xml
2026-11-11T19:32:57 [D] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fibroblast%20mitochondria%20collagen%20production%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:58 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=de%20novo%20lipid%20synthesis%20cancer%20membranes%20signaling%20energy%20storage%20protein%20palmitoylation%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:32:58 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=38339256&retmode=json
2026-11-11T19:32:59 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10854907&retmode=xml
2026-11-11T19:33:03 [D] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34297930,27550820,34937539&retmode=xml
2026-11-11T19:33:05 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=ATP%20citrate%20lyase%20cancer%20lipogenesis%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:05 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35256934,35469167,37585218,34044180,28059952,42476347,22339355,31858156,33679780,42875375,28979238,35634242&retmode=json
2026-11-11T19:33:06 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20oxidation%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:06 [C] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6562905
2026-11-11T19:33:07 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41357193,41801209,37612403,39638744,26694970,35941408,27141887,32808658,36148775,38252923,36192502,35710135&retmode=json
2026-11-11T19:33:07 [C] url       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8764452
2026-11-11T19:33:08 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=de%20novo%20lipogenesis%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:08 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=40032040,24814684,33794741,35256934,29784041,36148775,30379616,40955659,31819192,35469167,38036934,40985048&retmode=json
2026-11-11T19:33:09 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20citrate%20carrier%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:10 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41102706,33499062,37209873,35357238,25045044,32814170,27871965,40722961,42758364,28362337&retmode=json
2026-11-11T19:33:12 [D] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34297930&retmode=json
2026-11-11T19:33:13 [D] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8566693&retmode=xml
2026-11-11T19:33:14 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20mitochondrial%20defects%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:15 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32916028&retmode=json
2026-11-11T19:33:15 [C] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31058816,35058933&retmode=xml
2026-11-11T19:33:17 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20electron%20transport%20chain%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:18 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=31819192&retmode=json
2026-11-11T19:33:18 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=27510477,35651282,34733852&retmode=json
2026-11-11T19:33:19 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6964678&retmode=xml
2026-11-11T19:33:19 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=alpha-ketoglutarate%20citrate%20ratio%20reductive%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:20 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=29784041&retmode=json
2026-11-11T19:33:20 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41717224&retmode=json
2026-11-11T19:33:21 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5993136&retmode=xml
2026-11-11T19:33:21 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33499062&retmode=json
2026-11-11T19:33:22 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7912299&retmode=xml
2026-11-11T19:33:22 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20metabolism%20cancer%20TCA%20cycle%20reductive%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:22 [B] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=39796781,42150423,34733852,17168740&retmode=json
2026-11-11T19:33:26 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=transparent%20tissue%20tomography%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:27 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=39865461,41864542,29655273,17334603,31213194,29604391,41271017,33537072,28663869,37338745,41991878,30769149&retmode=json
2026-11-11T19:33:27 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=tissue%20clearing%20tumor%20three-dimensional%20imaging%20tumor%20microenvironment%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:28 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=34342351,37261345,37023472,42311028,38212641&retmode=json
2026-11-11T19:33:29 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=BALB-neuT%20mouse%20model%20HER2%20mammary%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:29 [D] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=25136593,11860223&retmode=json
2026-11-11T19:33:33 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34733852&retmode=json
2026-11-11T19:33:34 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8558415&retmode=xml
2026-11-11T19:33:36 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=35651282&retmode=json
2026-11-11T19:33:37 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9885546&retmode=xml
2026-11-11T19:33:38 [D] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=37261345&retmode=json
2026-11-11T19:33:39 [D] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10228654&retmode=xml
2026-11-11T19:33:46 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20oxidation%20cancer%20cells%20metabolic%20flexibility%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:47 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=27141887,23999440,33931119,28491867,42144524,41459507,31370337,41975495,33072764,29664569,28110019,34603046&retmode=json
2026-11-11T19:33:47 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=mitochondrial%20fatty%20acid%20beta-oxidation%20FADH2%20NADH%20acetyl-CoA%20review%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:48 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=29551309,193739&retmode=json
2026-11-11T19:33:49 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=acetyl-CoA%20impermeable%20mitochondrial%20membrane%20citrate%20lipogenesis%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:33:56 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29551309&retmode=xml
2026-11-11T19:33:57 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33072764&retmode=json
2026-11-11T19:33:58 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7530336&retmode=xml
2026-11-11T19:33:59 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=28110019&retmode=json
2026-11-11T19:34:03 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20AND%20cancer%20AND%20%28hypoxia%20OR%20mitochondrial%29%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:34:04 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=31847543,36959101,39000443,34800193,26001655,25476909,37805102,34733852,38339256,27510477,27418963,32916028&retmode=json
2026-11-11T19:34:07 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=reductive%20carboxylation%20AND%20glutamine%20AND%20lipid%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:34:07 [B] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=31451211,26001655,36582692,25476909,26358909&retmode=json
2026-11-11T19:34:08 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20oxidation%20emerging%20facet%20metabolic%20transformation%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:34:09 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=30102953&retmode=json
2026-11-11T19:34:09 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20oxidation%20tumor%20cells%20energy%20survival%20targeting%20FAO%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:34:10 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41075849,41110618,34249411,42290140,42053892,39664426,41324766,42652095,42650872,42000693&retmode=json
2026-11-11T19:34:15 [B] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25476909,26001655,27510477,31847543&retmode=xml
2026-11-11T19:34:18 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30102953,34249411&retmode=xml
2026-11-11T19:34:19 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34249411&retmode=json
2026-11-11T19:34:19 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8263643&retmode=xml
2026-11-11T19:34:26 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=31847543&retmode=json
2026-11-11T19:34:27 [B] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7533892&retmode=xml
2026-11-11T19:35:56 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33679780&retmode=json
2026-11-11T19:35:56 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7930476&retmode=xml
2026-11-11T19:35:57 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=10.3389/fcell.2020.602476%5Bdoi%5D%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:35:58 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33425906&retmode=json
2026-11-11T19:35:58 [A] pmsearch  FAILED: HTTP Error 429: Too Many Requests https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=10.1007/s00018-022-04466-0%5Bdoi%5D%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:35:58 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=glycine%20achiral%20amino%20acid&retmax=15&retmode=json
2026-11-11T19:35:58 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=1426746&retmode=json
2026-11-11T19:35:58 [C] url       ok     https://www.cancer.gov/publications/dictionaries/cancer-drug/def/monocarboxylate-transporter-1-inhibitor-azd3965
2026-11-11T19:36:00 [B] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/glycine?matchType=Begins&size=5
2026-11-11T19:36:02 [B] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/c-myc?matchType=Begins&size=5
2026-11-11T19:36:25 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=33425906&retmode=json
2026-11-11T19:36:26 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7793864&retmode=xml
2026-11-11T19:36:27 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=glycine%20chiral&retmax=15&retmode=json
2026-11-11T19:36:28 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5508044,5436788,4971004,4920096,4842814,4842808,4129140,4122896,3405424,3405418,3025952,2358052,1520358,1442548,1397156&retmode=json
2026-11-11T19:36:30 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books&term=biochemistry%20glycine%20physiology&retmax=15&retmode=json
2026-11-11T19:36:30 [B] bookshelf ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=books&id=5783830,5780362,5753736,5752952,5715196,5705698,5705414,5575516,5574986,5574126,5562732,5556010,5550636,5539844,5539542&retmode=json
2026-11-11T19:36:35 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=acetyl-CoA%20impermeable%20mitochondrial%20membrane%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:36:35 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33499062&retmode=json
2026-11-11T19:36:36 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=acetyl-CoA%20compartmentalization%20nucleocytosolic%20mitochondrial%20cancer%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:36:40 [B] book      ok     https://www.ncbi.nlm.nih.gov/books/NBK22379/ ⚠ reCAPTCHA page, no content
2026-11-11T19:36:44 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33499062&retmode=xml
2026-11-11T19:37:08 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=fatty%20acid%20synthase%20cancer%20protein%20palmitoylation%20lipid%20rafts%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:37:08 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=de%20novo%20fatty%20acid%20synthesis%20cancer%20protein%20palmitoylation%20AND%20review%5Bpt%5D&retmax=12&retmode=json&sort=relevance
2026-11-11T19:37:09 [A] pmsearch  ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=35256934,34803494,24259967&retmode=json
2026-11-11T19:37:17 [A] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34803494&retmode=xml
2026-11-11T19:37:17 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pmc&id=34803494&retmode=json
2026-11-11T19:37:18 [A] pmc       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8579454&retmode=xml
2026-11-11T19:40:14 [V] verify    ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=21300172,24486645,25476909,2600165...
2026-11-11T19:40:43 [V] abs       ok     https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35425996&retmode=xml
2026-11-11T19:40:44 [V] nci       ok     https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/collagen?matchType=Begins&size=5
```

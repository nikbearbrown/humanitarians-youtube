# Chapter 5 Figures: Caption vs. Description Comparison and Fact-Check Report

**Inputs:** `Chapter_5_figures_inventory.md` (captions, consistency findings) and `Chapter_5_figures_blind_descriptions.md` (descriptions written without seeing captions). Neither file was edited.
**Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles. Each PubMed source below was checked to carry the "Review" publication type in PubMed.
**Date of checks:** 2026-11-06

**Abbreviations used in source columns**
- NCI-D = NCI Dictionary of Cancer Terms, `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/<slug>`. The /def/ pages load their definition text with JavaScript, so the text was read from cancer.gov's own glossary API, which serves the same entry (`https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<slug>`). See Method limits.
- PMID = PubMed review abstract, `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`, read through NCBI E-utilities efetch.
- Gene = NCBI Gene RefSeq summary, `https://www.ncbi.nlm.nih.gov/gene/<ID>`, read through E-utilities esummary.

---

## Summary

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 5.2.1 Oncogenes (`5-1-1.jpg`) | **Needs review** (low priority) | All claims are Supported or Supported (simplified), and caption and image match. The description notes minor drawing problems: the virus and chemical icons have no arrows, the frame circle is broken, and the DNA labeling is inconsistent. Under the strict rule, these block a Pass. The figure is also placed in a history section. | NCI-D oncogene, proto-oncogene, carcinogen, mutation, ionizing-radiation; cancer.gov What Is Cancer; cancer.gov Infectious Agents |
| 5.2.2 Electron Micrographs of HTLV Family (`5-1-1-1.jpg`) | **Needs review** | The hairy cell leukemia claim is **Contradicted**: HTLV-2 has not been definitively linked to it. Including HIV in an "HTLV Family" reflects an outdated grouping (**Contradicted**). The caption writes "t-lymphocytes/t-cell" in lowercase. The panels have no scale bars. | PMID 31391116, 16155606, 11746999, 15682876, 15473846; NCI-D htlv-1, adult-t-cell-leukemia-lymphoma, hairy-cell-leukemia, retrovirus, electron-microscope |
| 5.4.1 Ras-Driven Cancer (`5-3-1.jpg`) | **Needs review** | The RAS frequency and effect claims are Supported. The claims about the image itself (staining, cell type, engineered Ras) are **Not found** because NCI Visuals Online could not be reached. The scale bar has no length label, and the image has no channel legend. | frederick.cancer.gov RAS Initiative; NCI-D kras-gene, mitochondria |
| 5.4.2 Oncogene Amplification (`5-4-2.png`) | **Needs review** | The caption is too brief to compare. The drawing shows the "2 normal copies" on the two sister chromatids of one chromosome, which is **Contradicted** (the two copies sit on homologous chromosomes). The "10–100+ copies" figure is **Not found**. The figure has no credit line. | NCI-D gene-amplification, aneuploidy; PMID 16787682, 6398390, 20093194, 19556783 |
| 5.4.3 Translocation Illustration (`5-3-3.jpg`) | **Needs review** | The image has a misspelled label, "(A) ademome", where the correct word is adenine. The "Gene" label is placed on a coiling level, which is **Contradicted** because genes are segments of DNA. In the translocation drawing, the swapped segment lengths are inconsistent. | NCI-D dna, gene, chromosome, translocation, philadelphia-chromosome; PMID 17361217 |
| 5.5.1 RAS Signaling Pathway (`5-5-1.png`) | **Needs review** | The caption and image conflict on the left panel: the caption says no signal is propagated, but the image's blocked line still ends in an arrowhead at the nucleus. The image has redundant callouts, no RTK→RAS connector, and rendering artifacts. The "GTPase activity lost" label is simplified. The caption says "cascade" twice. There is no credit line. | NCI-D receptor-tyrosine-kinase, growth-factor, signal-transduction; Gene 3265, 4893, 5894; PMID 7893993, 21115922, 25566993, 28666118; frederick.cancer.gov |
| 5.7.1 How Cancer Starts (`5-6-1.jpg`) | **Needs review** | The centrosome science is Supported or Supported (simplified). "Human epithelial cell" is **Not found** and can't be confirmed from the image. There is no scale bar or legend, and an object at one corner is unidentified. The title overstates the evidence. The figure is off-topic for the chapter. | PMID 22043171, 25047621, 26645976, 31506331, 21376230, 12214246 |

**No figure reaches Pass or Pass (simplified).** 5.2.1 comes closest. Its science is sound and its problems are cosmetic drawing ambiguities, so a reviewer may decide to clear it.

---

## Per-figure details

### Figure 5.2.1: Oncogenes (`5-1-1.jpg`)

**Duplicate image:** byte-identical to `4-2-2-1.jpg` (**Figure 4.3.1**, same caption word for word) and `9-5-1.jpg` (**Figure 9.6.1**, same first sentence plus a proto-oncogene sentence). The findings below apply to all three figures.

**Caption vs. description**

| Caption claim | Status |
|---|---|
| Graphic shows the stages by which a normal cell becomes a cancer cell | Shown (Normal cell → DNA/proto-oncogene → activated oncogene → Cancer cell, linked by arrows) |
| The conversion happens when an oncogene becomes activated | Shown ("Proto-oncogene" in DNA box → "Activated oncogene") |

**Classification: Match.**

**Fact-check** (the caption is brief, so the description's content is checked as well)

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| A proto-oncogene in a normal cell's DNA can be changed into an activated oncogene (caption + description) | Supported | NCI-D [proto-oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/proto-oncogene) | "A gene involved in normal cell growth. Mutations (changes) in a proto-oncogene may cause it to become an oncogene, which can cause the growth of cancer cells." |
| Activated oncogene converts a normal cell into a cancer cell | Supported (simplified) | NCI-D [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene); cancer.gov [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer) | "Oncogenes may cause normal cells to become cancer cells…"; cancer cells "accumulate multiple changes in their chromosomes". The image shows a single step, while real cancers need several changes. |
| "Cancer-causing agents" act on the DNA (description) | Supported | NCI-D [carcinogen](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carcinogen); NCI-D [mutation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mutation) | "Any substance that causes cancer."; mutations "may be caused by exposure to DNA-damaging agents in the environment." |
| Agents include radiation (wavy rays) (description) | Supported | NCI-D [ionizing radiation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ionizing-radiation) | "Ionizing radiation can cause chemical changes in cells and damage DNA." |
| Agents include chemicals (polycyclic ring icon) (description) | Supported | cancer.gov [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer) | "damage to DNA caused by harmful substances in the environment, such as the chemicals in tobacco smoke" |
| Agents include viruses (virus particle icon) (description) | Supported | cancer.gov [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents) | "Certain infectious agents, including viruses, bacteria, and parasites, can cause cancer"; "Some viruses can disrupt signaling that normally keeps cell growth and proliferation in check." |

**Text/visual problems (from description):** no misspellings. The virus and chemical icons have no arrows, and only the rays point to the DNA. The frame circle is broken and the icons sit on its line. The first strand has a "DNA" box and label, but the activated strand has neither.

**Figure verdict: Needs review (low priority).** No conflict, and all claims are Supported or Supported (simplified). The figure would be **Pass (simplified)** except that the description notes these drawing inconsistencies. They are minor, so a reviewer may decide to accept them. Separately, the inventory notes that the figure sits in the "Discovery" (history) section while its subject is covered on page 5.4.

---

### Figure 5.2.2: Electron Micrographs of HTLV Family (`5-1-1-1.jpg`)

**Duplicate image:** byte-identical to `8-3-1.jpg` (**Figure 8.4.1**, same title and first sentence, and the same hairy cell leukemia claim per the inventory). The findings apply to 8.4.1 too.

**Caption vs. description**

| Caption claim | Status |
|---|---|
| These are electron micrographs | Shown (grainy EM-style panels; no scale bars) |
| They show a family of retroviruses | Shown (title "HTLV Family"; columns I, II, HIV-I) |
| These viruses reproduce in T-lymphocytes | Not shown (the image doesn't show host cells) |
| Retroviruses cause naturally occurring cancers in many animal species | Not shown (general statement) |
| Retroviruses cause human cancers, including adult T-cell leukemia and hairy cell leukemia | Not shown (general statement) |

**Classification: Match.** No claim conflicts with the image. Most of the caption is background text that the image doesn't illustrate.

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Electron micrographs (caption) | Supported (as a description of image type; source of the micrographs not verifiable) | NCI-D [electron microscope](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/electron-microscope) | "A microscope… that uses electrons (instead of light) to produce an enlarged image." The description matches EM-style images. Provenance could not be checked because NCI Visuals Online was unreachable. |
| All three viruses are retroviruses (caption "family of retroviruses") | Supported | NCI-D [retrovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/retrovirus); PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/) | "The virus that causes AIDS, the human immunodeficiency virus (HIV), is a type of retrovirus."; HTLV-1 and HTLV-2 are "the two oldest human retroviruses". |
| HIV ("HIV-I") belongs to the "HTLV Family" (image title over the HIV-I column) | **Contradicted** (outdated) | PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) (Karpas 2004, review) | HIV was isolated as "a lentivirus"; Gallo's "isolate of the AIDS virus, termed HTLV-III, was closely related to HTLV-I… the relationship was eventually disproved"; "the AIDS virus (now termed HIV by international agreement)". |
| The viruses reproduce in T-lymphocytes (caption) | Supported | NCI-D [HTLV-1](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/htlv-1); PMID [16155606](https://pubmed.ncbi.nlm.nih.gov/16155606/); PMID 15682876 | "A type of virus that infects T cells"; "Both HTLV-1 and HTLV-2 can efficiently immortalize and transform T lymphocytes"; "LAV killed CD4+ T-cells". |
| Retroviruses cause naturally occurring cancers in many animal species (caption) | Supported (simplified) | PMID [11746999](https://pubmed.ncbi.nlm.nih.gov/11746999/) (Burmeister 2001) | "an overview of the known and well-characterised exogenous oncogenic animal retroviruses… and malignant diseases caused by retroviruses." |
| Retroviruses cause adult T-cell leukemia in humans (caption) | Supported | NCI-D [adult T-cell leukemia/lymphoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adult-t-cell-leukemia-lymphoma); cancer.gov [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents) | "…caused by the human T-cell leukemia virus type 1 (HTLV-1)"; "HTLV-1 can cause an aggressive type of non-Hodgkin lymphoma called adult T-cell leukemia/lymphoma (ATLL)." |
| Retroviruses cause hairy cell leukemia in humans (caption) | **Contradicted** | PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/); PMID [16155606](https://pubmed.ncbi.nlm.nih.gov/16155606/); PMID 11746999; NCI-D [hairy cell leukemia](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hairy-cell-leukemia) | "HTLV-2 was isolated from a patient with hairy cell leukemia… HTLV-2 has not been definitively associated with lymphoproliferative disease"; "reports of only a few cases of variant hairy cell leukemia… precluded convincing epidemiological demonstration of a definitive etiologic role"; HTLV-1 is "the only human oncoretrovirus discovered thus far". Hairy cell leukemia is a B-lymphocyte leukemia ("abnormal B-lymphocytes"). |
| Row a shows "Budding process", row b "Mature particles" (description) | Supported | PMID [15473846](https://pubmed.ncbi.nlm.nih.gov/15473846/) (Morita & Sundquist 2004) | "HIV and other retroviruses acquire their envelopes and spread infection by budding through the limiting membranes of producer cells." |

**Text/visual problems:** in the caption, "t-lymphocytes" and "t-cell" should be capitalized (T-lymphocytes, T-cell). In the image, "HIV-I" uses a Roman numeral where current usage is HIV-1 (PMID 15682876 writes "HIV-1"). The panels have no scale bars and appear to be at different magnifications. There is dust on the background. HTLV is not mentioned in the Chapter 5 text.

**Figure verdict: Needs review.** Two claims are Contradicted (the hairy cell leukemia link and HIV in the "HTLV Family"), and the caption has a capitalization error. Suggested fix: change the caption to "including adult T-cell leukemia/lymphoma (caused by HTLV-1)", drop hairy cell leukemia, and note that HIV-1 was first called HTLV-III but is a lentivirus.

---

### Figure 5.4.1: Ras-Driven Cancer (`5-3-1.jpg`)

**Duplicate image:** byte-identical to `31-3-2.jpg` (**Figure 31.4.1**, nearly the same caption, plus "Ras mutations also make cells resistant to some therapies."). The findings apply to 31.4.1 too.

**Caption vs. description**

| Caption claim | Status |
|---|---|
| About a third of human cancers are driven by RAS mutations, including a high share of pancreatic, lung and colorectal cancers | Not shown (background) |
| Mutated Ras makes cells grow uncontrollably and evade death signals | Not shown (background) |
| Mitochondrial staining in green | Shown, consistent (green dots, rods and threads in the cytoplasm, not inside nuclei) |
| Nuclear staining in blue | Shown (blue round-to-oval nuclei) |
| The cells are human epithelial cells engineered to express oncogenic Ras | Not shown (the image can't reveal cell type or genotype) |

**Classification: Match.**

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| About a third of all human cancers are driven by RAS mutations | Supported | [frederick.cancer.gov RAS Initiative](https://frederick.cancer.gov/initiatives/ras-initiative) (reached by redirect from cancer.gov/research/key-initiatives/ras) | "About one-third of all human cancers are driven by mutations of the RAS family of genes." |
| A high percentage of pancreatic, lung and colorectal cancers | Supported | same page; NCI-D [KRAS gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/kras-gene) | "95% of pancreatic cancers, 45% of colorectal cancers, 35% of lung cancers"; KRAS mutations "found in… non-small cell lung cancer, colorectal cancer, and pancreatic cancer." |
| When mutated, Ras makes cells grow uncontrollably and evade death signals | Supported | frederick.cancer.gov RAS Initiative | "When RAS genes are mutated, cells grow uncontrollably and evade death signals." |
| Green = mitochondria (consistent with cytoplasmic location in the image) | Supported (general biology only) | NCI-D [mitochondria](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/mitochondria) | "Small structures in a cell that are found in the cytoplasm (fluid that surrounds the cell nucleus)." The staining itself could not be confirmed. |
| Image-specific: mitochondrial (green) and nuclear (blue) stains; human epithelial cells; engineered to express oncogenic Ras | **Not found** | NCI Visuals Online record (imageid=10500) could not be reached (DNS failure) | No fetched text from an allowed source confirms these details about this specific image. |

**Text/visual problems:** the scale bar has no length label, and the image has no channel legend. Some nuclei are cut off at the edges, which is normal for a micrograph.

**Figure verdict: Needs review.** The image-specific claims are Not found, and the scale bar can't be read. The RAS science is Supported.

---

### Figure 5.4.2: Oncogene Amplification (`5-4-2.png`)

**Duplicate image:** none (unique file). The caption repeats body text at L31.

**Caption vs. description**

| Caption claim | Status |
|---|---|
| Oncogene amplification is an expansion in the copy number of a gene within the genome | Shown (the image's own label: "Amplified region – expansion of gene copy number within genome") |

**Classification: Caption too brief to compare.** The caption only defines the term. The image adds copy numbers, gene dosage, protein levels and signaling outcomes, so the description is the main thing checked.

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Amplification = expansion in a gene's copy number within the genome (caption) | Supported | NCI-D [gene amplification](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gene-amplification); PMID [16787682](https://pubmed.ncbi.nlm.nih.gov/16787682/) | "An increase in the number of copies of a gene."; "Gene amplification is a copy number increase of a restricted region of a chromosome arm." |
| A normal cell has 2 copies of the gene (description) | Supported | NCI-D [aneuploidy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/aneuploidy) | "Human cells, except for egg and sperm cells, normally contain 23 pairs of chromosomes". This means one copy per homologous chromosome. |
| The 2 normal copies are drawn as one band on each sister chromatid of a single X-shaped chromosome (description) | **Contradicted** (drawing) | NCI-D aneuploidy (above) | The two normal copies sit on two homologous chromosomes, one in each pair. Sister chromatids are replicated duplicates of one chromosome, so one X-shaped chromosome holds only one allele, duplicated. |
| Amplified state = 10–100+ copies (description) | **Not found** | PMID [20093194](https://pubmed.ncbi.nlm.nih.gov/20093194/) gives only a qualitative statement | "…a single DSB can trigger a cascade of events leading to a large number of copies of a region of the genome." No allowed source fetched gives the 10–100+ range. NCBI Bookshelf textbooks were blocked. |
| Amplified copies sit as a tandem block at one chromosomal locus (description: stacked stripes) | Supported | PMID 16787682; PMID [19556783](https://pubmed.ncbi.nlm.nih.gov/19556783/) | "Amplified DNA can be organized as extrachromosomal elements, as repeated units at a single locus or scattered throughout the genome"; "the chromosomal homogeneously staining region (HSR)". |
| Increased gene dosage → overexpressed protein (description) | Supported | NCI-D gene amplification; PMID [6398390](https://pubmed.ncbi.nlm.nih.gov/6398390/); PMID 16787682 | "There may also be an increase in the RNA and protein made from that gene."; "Increased dosage of an amplified oncogene may contribute to the multistep progression…"; "associated with overexpression of the amplified gene(s)". |
| Overexpression → uncontrolled signaling → cancer (description) | Supported (simplified) | NCI-D gene amplification; PMID 20093194 | "some amplified genes may cause cancer cells to grow"; "Gene amplification plays an important role in cancer, being one of the mechanisms of oncogene activation". |

**Text/visual problems:** the 2 normal copies are drawn on sister chromatids (see above). The "Oncogene" leader line points to only one chromatid, and the "2 copies" text isn't linked to any band. About 10 stripes are drawn next to a "10–100+" label. Dash styles are mixed. The figure has no credit line.

**Figure verdict: Needs review.** One drawing claim is Contradicted, one number is Not found, and the description notes several visual problems.

---

### Figure 5.4.3: Translocation Illustration (`5-3-3.jpg`)

**Duplicate image:** none (unique file and caption).

**Caption vs. description**

| Caption claim | Status |
|---|---|
| Explains the components of a chromosome | Shown (DNA → "Gene" → "Chromosome" packaging series) |
| Explains the components of a gene | Partly shown. "Gene" labels a coiled fiber, not a DNA segment, so the label doesn't fit what's drawn. |
| Illustrates translocation | Shown (four banded chromosomes with exchanged arm segments, labeled "Translocation") |
| Translocation causes some types of cancer | Not shown (background) |

**Classification: Match.** The image covers all the caption's topics. The "Gene" mislabel is an error in the image, not a disagreement with the caption.

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| DNA is a double helix of two strands with bases A, T, C, G (description) | Supported | NCI-D [DNA](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dna) | "DNA is made up of two strands that twist into the shape of a spiral ladder called a double helix… four bases: adenine (A), thymine (T), guanine (G), and cytosine (C)." |
| Image key label "(A) ademome" | **Contradicted** (misspelling) | NCI-D DNA | The base is "adenine (A)". |
| Rungs pair A–T and G–C (description: colors don't visibly follow consistent pairs, uncertain) | Supported as biology. The drawing can't be checked at this resolution. | NCI-D DNA | "The bases pair up with one another (A with T, and G with C)". |
| A "Gene" is the coiled level between the DNA helix and the chromosome (as drawn) | **Contradicted** | NCI-D [gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gene) | "Genes are pieces of DNA, and most genes contain the information for making a specific protein." A gene is a segment along the DNA, not a level of packaging. |
| DNA is packaged into chromosomes, which carry genetic information (description + caption) | Supported (simplified) | NCI-D [chromosome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/chromosome) | "Part of a cell that contains genetic information." |
| In a translocation, segments of two chromosomes break off and trade places (description) | Supported | NCI-D [translocation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/translocation) | "a piece of one chromosome breaks off and attaches to another chromosome. Sometimes pieces from two different chromosomes will trade places with each other." |
| Translocation causes some types of cancer (caption) | Supported | NCI-D translocation; NCI-D [Philadelphia chromosome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/philadelphia-chromosome); PMID [17361217](https://pubmed.ncbi.nlm.nih.gov/17361217/) | "Translocations may lead to medical problems such as leukemia, breast cancer…"; "part of the ABL1 gene on chromosome 9 breaks off and attaches to the BCR gene on chromosome 22"; translocations and gene fusions "have an important role in the initial steps of tumorigenesis". |

**Text/visual problems:** the label "(A) ademome" is misspelled. The "Gene" label is placed on the wrong structure. The translocation curves have no arrowheads, and nothing marks which chromosomes are before and which are after. The swapped segment lengths don't match the gaps left by the breaks. The chromosome arms cross with no drawn centromere.

**Figure verdict: Needs review.** The image has a misspelling and a Contradicted label, plus several visual problems.

---

### Figure 5.5.1: The RAS Signaling Pathway in Normal and Oncogenic Contexts (`5-5-1.png`)

**Duplicate image:** none (unique file).

**Caption vs. description**

| Caption claim | Status |
|---|---|
| Three states of RAS signaling | Shown (panels OFF / ON / MUTANT) |
| Left: no growth factor, RTK unstimulated | Shown ("RAS OFF — No Growth Factor", "RTK — unstimulated") |
| Left: RAS held in its inactive GDP-bound form | Shown ("RAS-GDP — — inactive") |
| Left: no downstream signal is propagated | **Conflicting (partly).** The red X and "No proliferation signal" agree with the caption, but the dashed line continues as a solid arrow into the nucleus. |
| Center: growth factor binds RTK | Shown ("Growth factor binds RTK.", four "P" groups) |
| Center: RAS exchanges GDP for GTP | Shown (RAS-GTP "active"). The exchange step itself isn't drawn, and no arrow links the RTK to RAS. |
| Center: RAS is *transiently* active | Not shown |
| Center: kinase cascade through RAF and the protein kinase cascade | Shown (RAF → "Protein kinase cascade") |
| Center: normal, regulated gene expression and appropriate growth | Shown (bent arrow on DNA, "Normal cell growth.") |
| Right: activating point mutations at codons 12, 13 or 61 | Shown ("Activating mutation (Codon 12, 13, or 61)") |
| Right: mutations impair RAS GTPase activity | Shown, worded more strongly in the image ("GTPase activity lost.") |
| Right: RAS locked in the GTP-bound "on" state | Shown ("RAS-GTP — — locked ON") |
| Right: active regardless of upstream signaling | Shown (RTK unstimulated while RAS is active) |
| Right: continuous RAF signaling → uncontrolled gene expression → proliferation / malignant transformation | Shown ("Uncontrolled gene expression → uncontrolled cell proliferation → cancer") |

**Classification: Conflict** (left-panel connector). The rest matches closely.

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| RTK is a cell-surface receptor that relays growth signals | Supported | NCI-D [receptor tyrosine kinase](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/receptor-tyrosine-kinase); NCI-D [signal transduction](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/signal-transduction) | "proteins called tyrosine kinases that are found on the surface of cells"; growth factors "bind to a specific protein receptor… The signals are then passed from one molecule to another inside the cell". |
| Growth factor (ligand) regulates cell division | Supported | NCI-D [growth factor](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/growth-factor) | "A substance made by the body that functions to regulate cell division and cell survival." |
| Ligand binding → receptor phosphorylation (the "P" groups in the description) | Supported | PMID [7893993](https://pubmed.ncbi.nlm.nih.gov/7893993/) (Margolis & Skolnik 1994) | "the EGF receptor tyrosine kinase is activated, leading to receptor autophosphorylation on multiple tyrosine residues." |
| Without stimulus RAS is GDP-bound/inactive. With growth factor it exchanges GDP for GTP and becomes active. | Supported | PMID 7893993; Gene [HRAS 3265](https://www.ncbi.nlm.nih.gov/gene/3265) | "growth factors such as… EGF induces Ras to move from an inactive GDP-bound state to an active GTP-bound state"; Sos "can catalyze Ras GTP/GDP exchange"; "These proteins can bind GTP and GDP, and they have intrinsic GTPase activity." |
| Normal activation is transient (switched off again) | Supported (simplified) | Gene [NRAS 4893](https://www.ncbi.nlm.nih.gov/gene/4893); PMID [28666118](https://pubmed.ncbi.nlm.nih.gov/28666118/) | "activated by a guanine nucleotide-exchange factor and inactivated by a GTPase activating protein"; "RAS proteins are binary switches, cycling between ON and OFF states… normally tightly controlled". |
| RAS → RAF → protein kinase cascade → gene expression | Supported | Gene [RAF1 5894](https://www.ncbi.nlm.nih.gov/gene/5894); PMID 7893993 | RAF1 "functions downstream of the Ras family… phosphorylate[s] to activate… MEK1 and MEK2, which in turn… activate… ERK1 and ERK2… important role in the control of gene expression"; Ras "proceeds to stimulate a cascade of protein kinases". |
| Mutations at codons 12, 13, 61 impair GTPase activity → constitutive activation | Supported | PMID [21115922](https://pubmed.ncbi.nlm.nih.gov/21115922/) (Dempke & Heinemann 2010); PMID [25566993](https://pubmed.ncbi.nlm.nih.gov/25566993/) | "Ras mutations in codons 12, 13 and 61… result in inhibition of GTPase activity, thus leading to the constitutive activation of the ras proteins"; "mutated… primarily at active site amino acid residues G12, G13, and Q61… impairment of GTP hydrolysis by oncogenic mutants". |
| Image label "GTPase activity **lost**" | Supported (simplified) | same | Sources say "inhibition" and "impairment", not complete loss. The caption's "impair" is the accurate wording. |
| Mutant RAS is locked ON regardless of upstream signals and drives transformation | Supported | [frederick.cancer.gov RAS Initiative](https://frederick.cancer.gov/initiatives/ras-initiative); PMID 28666118 | "freezing them in the 'on' (GTP-bound) state"; "Mutated RAS* is stuck in the active state, ignores signals to the contrary, and drives cells to become cancerous"; mutations "render RAS proteins persistently active". |

**Text/visual problems:** in the left panel, the "blocked" line still ends in an arrowhead at the nucleus. The "Protein kinase cascade" and "RAF" callouts just repeat their box labels. The separators "RAS-GDP — —" and "RAS-GTP — —" are doubled. Punctuation is inconsistent. No connector links the RTK to RAS. There is an unexplained knob on the receptor arm. The image has blurry compression artifacts and wobbly lettering, which suggests an AI-generated or heavily processed image. The caption says "cascade" twice. The figure has no credit line.

**Figure verdict: Needs review.** The left-panel connector conflicts with the caption, and the description notes several visual problems. All science claims are Supported or Supported (simplified).

---

### Figure 5.7.1: How Cancer Starts (`5-6-1.jpg`)

**Duplicate image:** none (unique file and caption).

**Caption vs. description**

| Caption claim | Status |
|---|---|
| A human epithelial cell | Not shown. The image can't show cell type, and the description reports elongated, spindle-shaped neighbors. |
| The cell has increased numbers of centrosomes | Shown, consistent (central round cell with four bright yellow foci, each with fibers radiating out) |
| It sits amid a sea of normal cells | Shown (surrounding cells each have one yellow dot) |
| Centrosome amplification → chromosomal instability and an abnormal chromosome number | Not shown (background). The condensed blue mass with several poles is consistent with this. |
| These are hallmarks of cancer and potential targets for new therapies | Not shown (background) |
| Title "How Cancer Starts" | Not shown (interpretive) |

**Classification: Match.**

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Normal cells have one centrosome, duplicated once per cycle (description: one dot per cell) | Supported | PMID [12214246](https://pubmed.ncbi.nlm.nih.gov/12214246/) (Okuda 2002) | "Upon cytokinesis, each daughter cell receives one centrosome… limiting duplication once per cell cycle." |
| Fibers radiate from the centrosomes (description) | Supported | PMID [26645976](https://pubmed.ncbi.nlm.nih.gov/26645976/) (Cosenza & Krämer 2016) | "Centrosomes, the main microtubule-organizing centers in most animal cells, are of crucial importance for the assembly of a bipolar mitotic spindle". |
| A cell with extra centrosomes (four foci around a condensed DNA mass) | Supported | PMID [22043171](https://pubmed.ncbi.nlm.nih.gov/22043171/) (Chan 2011) | Centrosome amplification works "via the formation of multipolar spindles and chromosomal missegregation." |
| Centrosome amplification → chromosomal instability and an abnormal number of chromosomes | Supported | PMID 22043171; PMID 26645976 | "CA constitutes the major mechanism leading to chromosomal instability and aneuploidy"; abnormalities "have been linked to chromosomal instability (CIN) and tumorigenesis". |
| These are "hallmarks of cancer" | Supported (simplified) | PMID [25047621](https://pubmed.ncbi.nlm.nih.gov/25047621/); PMID [21376230](https://pubmed.ncbi.nlm.nih.gov/21376230/) | "Centrosome amplification is a hallmark of cancer."; Hanahan & Weinberg treat genome instability as *underlying* the hallmarks ("Underlying these hallmarks are genome instability…"), not as a hallmark itself. Chan 2011 calls CA a "candidate 'hallmark'". |
| Potential targets for new therapies | Supported | PMID [31506331](https://pubmed.ncbi.nlm.nih.gov/31506331/); PMID 22043171 | "For certain targets therapeutically relevant interventions are being investigated… although none are yet in clinical trials"; "the centrosome has emerged as a novel candidate target for cancer treatment". |
| Title: this is "How Cancer Starts" | Supported (simplified; overstated) | PMID 25047621; PMID 31506331; PMID 22043171 | "we are still far from understanding how centrosome amplification affects tumorigenesis"; CA "can cause cancer in flies and mammals"; CA is "found in pre-neoplastic lesions". |
| The cell shown is a human epithelial cell | **Not found** | NCI Visuals Online record (imageid=10611) unreachable | No fetched text from an allowed source confirms this detail about this image. |

**Text/visual problems:** the image has no scale bar and no channel legend. An orange-red blob in the bottom-right corner is unidentified. Some nuclei are cut off at the edges. The neighboring cells are spindle-shaped, which doesn't obviously match "epithelial". The title doesn't describe the image, and the inventory notes that centrosomes appear nowhere in the chapter text.

**Figure verdict: Needs review.** One claim is Not found, the description notes visual problems, the title overstates, and the figure is off-topic for the chapter.

---

## Duplicate images (cross-reference)

| Ch. 5 figure | File | Shares file with | Consequence |
|---|---|---|---|
| 5.2.1 | `5-1-1.jpg` | `4-2-2-1.jpg` (Fig. 4.3.1), `9-5-1.jpg` (Fig. 9.6.1) | Same drawing issues apply. Same caption as 4.3.1. Fig. 9.6.1's added proto-oncogene sentence was not checked here. |
| 5.2.2 | `5-1-1-1.jpg` | `8-3-1.jpg` (Fig. 8.4.1) | Hairy cell leukemia claim (Contradicted) and HIV-in-HTLV-family grouping (Contradicted) also apply to 8.4.1. Its HTLV-III naming should be checked against PMID 15682876. |
| 5.4.1 | `5-3-1.jpg` | `31-3-2.jpg` (Fig. 31.4.1) | Same Not found image claims and unlabeled scale bar. Fig. 31.4.1's extra sentence was not checked here. The RAS Initiative page has a similar sentence ("RAS mutations also make cells resistant to most available cancer therapies"), which says "most" where the caption says "some". |

All three duplicates were checked in full above, the same as unique figures.

---

## Chapter-level notes (from the inventory, plus findings from this check)

1. None of the 7 figures or 2 videos is mentioned in the text.
2. Three images are byte-identical reuses from other chapters (see table above). The captions of 5.2.1 and 4.3.1 are identical.
3. The caption of Fig. 5.4.2 repeats the body text at `4_Mechanisms_of_Oncogene_Activation.mdx` L31 almost word for word.
4. Fig. 5.7.1 (centrosome amplification) is off-topic for an oncogene Summary, and its title doesn't describe the image.
5. Fig. 5.2.2 names HTLV, which the chapter text never mentions, and writes "t-lymphocytes/t-cell" in lowercase. **This check found its hairy cell leukemia claim Contradicted.**
6. The chapter gives RAS mutation frequency inconsistently: "one in four" (5.2 L84) vs. "about a third" / "about 30%" (5.4, 5.5, Fig. 5.4.1). **This check found that NCI's own sources also differ:** the RAS Initiative page says "about one-third" and "more than 30%", a 2015 Cancer Currents post says "22 percent of all cancers", and review PMID 25566993 says "about 20%". Suggest using one figure with one citation, e.g. "about one-third (NCI RAS Initiative)".
7. Figs. 5.4.2 and 5.5.1 have no source or credit line, and both appear to be redrawn graphics added in `4f5a246`.
8. For all 7 figures the alt text is just the title, so it doesn't describe the image.
9. Image file names (`5-1-x`, `5-3-x`, `5-6-1`) don't match page or figure numbers.
10. Figure 5.5.1 and Video 5.5.1 share a number on the same page.
11. No figures were lost in merge `dba47eb`. The figure count rose from 5 to 7 later, in `4f5a246`.
12. *(New)* The codon 12/13/61 detail appears only in Fig. 5.5.1. The body text could add it. It is Supported (PMID 21115922, 25566993).

---

## Method limits

- **Image-specific provenance could not be checked.** NCI Visuals Online (`visualsonline.cancer.gov`), the original source of the NCI credited images, failed DNS lookup through both WebFetch and curl. Search-result snippets described its records for imageid 10500 and 10611, but by rule those snippets were not used as evidence. As a result, the staining, cell-type and engineered-Ras details for 5.4.1 and "epithelial" for 5.7.1 are marked Not found.
- **NCBI Bookshelf was unreachable.** Every NBK page returned a "Checking your browser – reCAPTCHA" page. No attempt was made to get around it. Textbook-level support, for example for amplification copy-number ranges, had to come from cancer.gov and PubMed review abstracts, and the "10–100+ copies" range remains Not found.
- **PubMed evidence is abstract-only.** Passages come from abstracts fetched with efetch. Full texts were not read, so claims stated only in the body of a review could be missed.
- **NCI Dictionary /def/ pages render their definitions with JavaScript.** WebFetch and curl got only the page shell: navigation and a site-wide banner, with no definition text. Definitions were read from cancer.gov's glossary API, which serves the same dictionary entries. /def/ URLs are cited with slugs confirmed from the API's `prettyUrlName` field.
- **RAS Initiative page:** `cancer.gov/research/key-initiatives/ras` returns a 301 redirect to `frederick.cancer.gov/initiatives/ras-initiative`, a cancer.gov subdomain, which was treated as cancer.gov. WebFetch read the first 100,000 of 113,662 characters.
- The descriptions are the only evidence of what the images show. The images were not re-examined for this report.
- Verdicts on "visual problems" follow the strict rule in the brief: any problem the description notes blocks Pass. Some of those problems, especially in 5.2.1, are minor.

### Access log

**Web searches (3, all limited to cancer.gov; used only to find candidate pages):**
1. "NCI RAS Initiative RAS mutations 30 percent of human cancers pancreatic lung colorectal" → found cancer.gov RAS Initiative and Cancer Currents pages.
2. "Kashatus mitochondria oncogenic Ras human epithelial cells image" → found the NCI Visuals Online imageid=10500 record (unreachable).
3. "centrosome amplification Denu image human epithelial cell" → found the NCI Visuals Online imageid=10611 record (unreachable).

**cancer.gov**

| URL | Tool | Result |
|---|---|---|
| cancer.gov/publications/dictionaries/cancer-terms/def/{oncogene, proto-oncogene, carcinogen, translocation, gene-amplification, retrovirus} | WebFetch | 200, page shell only, no definition text |
| …/def/oncogene | curl | 200, 29,258 B, no definition text in the HTML |
| webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/{term} | curl | Found: oncogene, proto-oncogene, carcinogen, translocation, gene-amplification, retrovirus, adult-t-cell-leukemia-lymphoma, hairy-cell-leukemia, htlv-1, human-t-cell-leukemia-virus-type-1, kras-gene, hras-gene, egfr-gene, receptor-tyrosine-kinase, tyrosine-kinase-inhibitor, growth-factor, aneuploidy, chromosome, gene, dna, mitochondria, philadelphia-chromosome, signal-transduction, mutation, ionizing-radiation, radiation, virus, carcinogenesis, t-cell, epithelium, mitosis, hiv, human-immunodeficiency-virus, electron-microscope. Not found: ras-gene, centrosome, chromosomal-instability, epithelial-cell, bcr-abl-fusion-gene, oncogenic-virus, aneuploid, tyrosine-kinase, ras-pathway, mapk-pathway, brca1, nras-gene, htlv-2, double-minute, homogeneously-staining-region |
| webapis.cancer.gov/glossary/v1/Terms/search/… (centrosome, epithelial, tyrosine kinase, ras, chromosomal, oncogenic virus, ionizing radiation, GTP, MAPK, hras, carcinogenesis, human T-cell) | curl | 0 results for all, probably wrong query form. Not relied on. |
| cancer.gov/research/key-initiatives/ras | WebFetch | 301 → frederick.cancer.gov/initiatives/ras-initiative |
| frederick.cancer.gov/initiatives/ras-initiative | WebFetch | 200. Read 100,000 of 113,662 characters. Used. |
| cancer.gov/news-events/cancer-currents-blog/2015/turning-off-broken-switch | WebFetch ×2 | 200. Used for the "22 percent" note. |
| cancer.gov/about-cancer/causes-prevention/risk/infectious-agents | WebFetch | 200. Used. |
| cancer.gov/about-cancer/understanding/what-is-cancer | WebFetch | 200. Used. |
| cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq | WebFetch (first 100k chars) + curl and text search | 200. No copy-number threshold found. Not used. |
| visualsonline.cancer.gov/details.cfm?imageid=10500 | WebFetch, curl | **DNS failure (ENOTFOUND, curl exit 6)** |
| visualsonline.cancer.gov/details.cfm?imageid=10611 | WebFetch | **DNS failure (ENOTFOUND)** |

**NCBI**

| Endpoint | Result |
|---|---|
| E-utilities esummary, db=gene, IDs 3845 (KRAS), 3265 (HRAS), 4893 (NRAS), 5894 (RAF1) | 200. RefSeq summaries used (KRAS not cited in the final tables). |
| E-utilities esearch, db=books (6 queries) | 200. Returned IDs, but the chapters could not be opened (see next row). |
| ncbi.nlm.nih.gov/books/NBK{9963, 9909, 9894, 9840, 9854, 9900, 9839, 21662, 26816, 21471, 21454, 9919} (curl), NBK9963 (WebFetch) | **Blocked: reCAPTCHA page** |
| E-utilities esearch, db=pubmed (about 35 queries, mostly with review[pt]) | 200 |
| E-utilities esummary, db=pubmed (publication types checked) | 200 |
| E-utilities efetch, db=pubmed abstracts: 31391116, 16155606, 20970064, 11746999, 16787682, 26645976, 25047621, 21376230, 28666118, 17361217, 22898541, 31506331, 7893993, 22043171, 35022204, 21115922, 24219000, 9404480, 25566993, 19556783, 1720337, 1374520, 7749145, 33357318, 3001956, 15473846, 33092109, 12214246, 9511435, 15682876, 42567898, 20093194, 6398390 | 200. All PMIDs cited in this report are tagged "Review" in PubMed. PMID 22589270 (Prior 2012) was considered and rejected because it is not tagged Review. |

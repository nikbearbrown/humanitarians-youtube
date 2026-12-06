# Chapter 6 Figures: Caption vs. Description Comparison and Fact-Check Report

- **Inputs:** `Chapter_6_figures_inventory.md` (captions and consistency findings) and `Chapter_6_figures_blind_descriptions.md` (descriptions written without the captions). Neither file was edited.
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles (not primary research).
- **Date:** 2026-11-06

## Summary

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| **6.2.1** What Are Tumor Suppressor Genes? (`6-1-2.jpg`) | **Needs review** | Both content claims are supported, but the "Source: NCI" credit couldn't be checked because NCI Visuals Online was unreachable. The description also flags unlabeled DNA-change symbols, and no gene is marked in either DNA view. | NCI Dict [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-suppressor-gene); NCI Genetics Dict [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/genetics-dictionary/def/tumor-suppressor-gene) |
| **6.3.1** DNA Methylation and Epigenetic Silencing (`6-3-3a.png`) | **Needs review** | Caption matches the image, and every claim is supported (p16 and the "normal CpG islands are unmethylated" point are simplified). The description finds several visual problems: one red hexagon stands for two different things, the DNMT arrows point both ways, "TSG (p16)" has no leader line, and the right panel is missing its labels. | PMID 17290816, 12154405, 10802937, 25949795, 15000147; NCBI Gene 1786 (DNMT1), 1029 (CDKN2A); NCI Dict [/def/methylation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/methylation), [/def/epigenetic-alteration](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/epigenetic-alteration) |
| **6.3.2** Epigenetic Silencing Mechanisms (`6-3-3b.png`) | **Needs review** | **Conflict.** The image puts CH3 on G as well as C, but the caption says "hypermethylation of cytosine residues." The image labels a "Histone-Octamer" but draws only 6 histones (an octamer has 2 copies each of H2A, H2B, H3 and H4). The H3K27me3 mark sits on a tail that isn't H3. The image title differs from the caption title. The four mechanisms and their wording follow review PMID 27085853, but the figure gives no credit. | PMID 27085853, 25949795, 11525835, 38331087, 24912396, 35910215; NCBI Gene 2146 (EZH2), 10664 (CTCF), 1786 (DNMT1) |
| **6.4.1** TP53 Tumor Suppressor Function (`6-4-1.png`) | **Needs review** | All claims are supported, but several are overstated or simplified. "Present in most human cancers" conflicts with reviews that say about 50–60%. "Abolish DNA binding" is stronger than the review's "reduced capacity to bind." The description flags visual problems: a Panel 2 → Panel 3 arrow implies a sequence, and cdk2 is drawn twice. | NCBI Gene 7157 (TP53), 1026 (CDKN1A); PMID 36859359, 35563397, 28279624, 29099487, 27617148, 21837677; NCI Dict [/def/li-fraumeni-syndrome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/li-fraumeni-syndrome), [/def/tp53-gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tp53-gene) |
| **6.4.2** Mechanisms of Rb Inactivation (`6-4-2.png`) | **Needs review** | Caption matches the image, and every claim is supported, mostly simplified. The description finds visual problems: the red X "hits" don't sit on the labeled RB1 segment, an "absent" Rb protein is still drawn, all three viral proteins sit on one Rb at once, and E2F release isn't drawn. | NCBI Gene 5925 (RB1); PMID 32946743, 10072353, 11420729, 11921304, 41009976, 2663385, 393614; NCI PDQ [Retinoblastoma Treatment (HP)](https://www.cancer.gov/types/retinoblastoma/hp/retinoblastoma-treatment-pdq) |
| **6.4.3** Irregular Cell Division in BRCA1-Depleted Cells (`6-3-3.jpg`) | **Needs review** | **Contradicted claim:** BRCA1 is not "responsible for most cases of familial breast cancer." NCBI Gene puts it at about 40% of inherited breast cancers. The "Thomas Ried / NCI" credit couldn't be checked. The image has no labels, stain key or scale bar, so reading the green dots as centrosomes depends on the caption. | NCBI Gene 672 (BRCA1); PMID 12214252, 16253756, 36468211, 28450088 |

**Totals:** 0 Pass, 0 Pass (simplified), 6 Needs review. Comparison results: 5 Match, 1 Conflict (6.3.2), 0 Caption too brief to compare.

---

## How to read the per-figure sections

- **Comparison** marks each caption claim as **Shown**, **Not shown**, or **Conflicting** against the blind description.
- **Fact-check** gives each caption claim, plus anything the description shows that the caption doesn't mention, one of these verdicts:
  - **Supported**
  - **Supported (simplified)**: simplified for a textbook but not wrong
  - **Contradicted**
  - **Not found**

  Each verdict comes with a source and a short quoted passage. The figure's own text is never used as a source for its own claims.
- **Figure verdict** rules:
  - **Pass:** no conflict, no garbled or misspelled text, no visual problem in the description, and every claim Supported.
  - **Pass (simplified):** the same, except some claims are Supported (simplified).
  - **Needs review:** anything else, and any case in doubt.

---

## Figure 6.2.1: What Are Tumor Suppressor Genes?

**Image:** `6-1-2.jpg` · **Section:** §6.2.2 · **Credit line:** *Source: National Cancer Institute (NCI)*

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| 1 | In normal cells, tumor suppressor genes prevent cancer | Shown | Top row: "NORMAL CELL" and "Tumor suppressor genes in normal cells prevent cancer"; intact DNA helices |
| 2 | They do this by slowing or stopping cell growth | Not shown | The image text says only "prevent cancer." It doesn't mention slowing or stopping growth. |
| 3 | DNA changes that inactivate tumor suppressor genes can lead to uncontrolled cell growth | Shown | Bottom row: "CANCER CELL" and "DNA changes that inactivate tumor suppressor genes can lead to uncontrolled cell growth"; striped rungs and a loose strand on the DNA |
| 4 | … and cancer | Shown | The bottom row is labeled "CANCER CELL" and shows an irregular, spiky cell |
| 5 | Source: NCI | Not shown | The image has no credit line |

**Classification: Match.** The caption repeats the image text and adds only "slowing or stopping" and the credit line.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1–2 | Tumor suppressor genes in normal cells prevent cancer by slowing or stopping cell growth | Supported (simplified) | NCI Dictionary of Cancer Terms, [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-suppressor-gene); NCI Dictionary of Genetics Terms, [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/genetics-dictionary/def/tumor-suppressor-gene) | "makes a protein called a tumor suppressor protein that helps control cell growth" / "A type of gene that regulates cell growth." |
| 3–4 | DNA changes that inactivate tumor suppressor genes can lead to uncontrolled cell growth and cancer | Supported | NCI Dictionary of Cancer Terms, [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tumor-suppressor-gene); NCI Dictionary of Genetics Terms, [/def/tumor-suppressor-gene](https://www.cancer.gov/publications/dictionaries/genetics-dictionary/def/tumor-suppressor-gene) | "Mutations (changes in DNA) in tumor suppressor genes may lead to cancer." / "When a tumor suppressor gene is mutated, uncontrolled cell growth may occur. This may contribute to the development of cancer." |
| 5 | Source: NCI | Not found | NCI Visuals Online (visualsonline.cancer.gov) | A web search pointed to an NCI Visuals Online record titled "What Are Tumor Suppressor Genes?" (imageid=12495). The site couldn't be reached (DNS failure from both curl and WebFetch), so the credit is unverified. No verdict rests on the search summary. |
| D1 | *(Description only)* The cancer-cell nucleus is smaller and differently shaped than the normal-cell nucleus | Not found | none | No allowed source was found that addresses nucleus appearance in this context. This is a stylistic point about the drawing, not a factual claim. |

### Figure verdict: **Needs review**
- The NCI credit is Not found (unverified).
- The description notes visual issues. None of them is a spelling or text error:
  - Nothing explains the striped rungs or the loose black strand that stand for "DNA changes."
  - No gene is marked in either magnified DNA view, so nothing shows which part is the "tumor suppressor gene."
- If the NCI Visuals Online record confirms the credit, this figure would likely move to Pass (simplified), provided the editor accepts the unlabeled symbols as stylization.

---

## Figure 6.3.1: DNA Methylation and Epigenetic Silencing of Tumor Suppressor Genes

**Image:** `6-3-3a.png` · **Section:** §6.3.3 → DNA Methylation · **Credit line:** none

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| 1 | In normal cells, CpG islands in gene promoters stay unmethylated | Shown | Left panel: "Promoter" and "CpG Island" brackets, open circles labeled "CpG (unmethylated)" |
| 2 | This lets tumor suppressor genes such as p16 be actively transcribed | Shown | "TSG (p16)" and DNA → "mRNA" → "Protein" arrows |
| 3 | In cancer cells, these CpG sites are hypermethylated | Shown | Right panel: red hexagons labeled "CpG (methylated)" and "CH3 (methyl group)" |
| 4 | DNMTs carry out the hypermethylation | Shown | Enzyme labeled "DNMT (DNA methyltransferase)" with curved arrows to the DNA |
| 5 | This silences gene expression | Shown | "Cancer: Gene Silenced"; red X over the arrow; faded mRNA and protein |
| 6 | The DNA sequence itself isn't changed | Not shown | Not depicted |
| 7 | This is an epigenetic alternative to mutation-based inactivation | Not shown | Not depicted |

**Classification: Match.** Every depictable claim is shown. Claims 6–7 are conceptual and appear only in the caption. Nothing in the description conflicts with the caption.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Promoter CpG islands are unmethylated in normal cells | Supported (simplified) | PMID 17290816 (review) | "CpG islands, which are located in promoter regions of more than 70% of all known human genes. In normal cells, CpG islands are unmethylated, reflecting an transcriptionally active state of the respective gene." The simplification: the caption implies all promoters have CpG islands, but the review says it's over 70% of genes. |
| 2 | This allows TSGs such as p16 to be transcribed; p16 is a tumor suppressor | Supported | PMID 17290816; NCBI Gene [1029 (CDKN2A)](https://www.ncbi.nlm.nih.gov/gene/1029); PMID 12154405 (review) | "reflecting an transcriptionally active state" / CDKN2A "is known to be an important tumor suppressor gene" / hypermethylation inactivates "cell cycle (p16(INK4a), p15(INK4b), p14(ARF))" |
| 3–4 | In cancer, DNMTs hypermethylate these CpG sites | Supported | PMID 25949795 (review); NCBI Gene [1786 (DNMT1)](https://www.ncbi.nlm.nih.gov/gene/1786) | "Aberrant promoter hypermethylation of CpG islands associated with tumor suppressor genes … DNA methyltransferases (DNMTs) are the enzymes responsible for DNA methylation" / DNMT1 "transfers methyl groups to cytosine nucleotides of genomic DNA" |
| 5 | This silences gene expression | Supported | PMID 25949795; NCI Dictionary, [/def/methylation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/methylation) | "can lead to transcriptional silencing" / "methylation of the DNA sequence of a gene may turn the gene off so it does not make a protein" |
| 6 | The DNA sequence isn't altered | Supported | NCI Dictionary, [/def/epigenetic-alteration](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/epigenetic-alteration); PMID 15000147 (review) | "A change in the chemical structure of DNA that does not change the DNA coding sequence." / "can affect gene function without genetic changes" |
| 7 | This is an epigenetic alternative to mutation-based inactivation | Supported | PMID 10802937 (review); PMID 15000147 | "can frequently serve as alternative mechanisms for coding-region mutations for loss of key gene function" / "Epigenetic silencing is now recognized as a 'third pathway' in Knudson's model of tumor-suppressor gene inactivation" |
| D1 | *(Description only)* CH3 is a methyl group added to DNA | Supported | NCI Dictionary, [/def/methylation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/methylation) | "a small molecule called a methyl group gets added to DNA" |
| D2 | *(Description only)* Promoter and CpG island drawn as exactly the same span | Supported (simplified) | PMID 17290816 | The review places CpG islands "in promoter regions." Showing them as the same span is a simplification, and no allowed source was found that requires it. |

### Figure verdict: **Needs review**
Every claim is supported, but the description lists visual problems that rule out Pass:
- The red hexagon means "CpG (methylated)" in one place and "CH3 (methyl group)" in another.
- One DNMT arrow points from the DNA to the enzyme, so the methyl transfer appears to go both ways.
- "TSG (p16)" floats with no leader line, so it's unclear what it labels.
- The right panel has no "Promoter," "TSG (p16)" or "mRNA" labels.
- The CpG symbols sit between the DNA strands, and the stalked and in-helix hexagons are placed inconsistently.
- The figure has no credit line.

---

## Figure 6.3.2: Epigenetic Silencing Mechanisms of Tumor Suppressor Genes in Cancer

**Image:** `6-3-3b.png` · **Section:** §6.3.3 → Histone Modifications · **Credit line:** none

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| T | Title: "Epigenetic Silencing Mechanisms of Tumor Suppressor Genes in Cancer" | **Conflicting** (minor) | The image title is "Histone Modifications and Epigenetic Silencing of Tumor Suppressor Genes in Cancer" |
| 1 | Schematic of a nucleosome | Shown | "Nucleosome (Histone-Octamer)" at the center, but drawn with only 6 histone subunits (see fact-check) |
| 2 | (1) Ablation of transcription factor binding at gene promoters | Shown | Box 1: "Transcription factor unable to bind promoter" |
| 3 | (2) DNMT overexpression causes hypermethylation of **cytosine** residues | **Conflicting** | Box 2's text says "Methylation of cytosines in CpG sites," but the drawing puts CH3 on C, G, G and C, so both G's carry methyl groups |
| 4 | (3) Disruption of CTCF insulator binding | Shown | Box 3: "CTCF unable to bind insulator sequence." Its arrow points to the same DNA spot as Box 1's promoter arrow. |
| 5 | (4) Higher EZH2 histone methyltransferase activity deposits repressive H3K27me3 on histone tails | Shown (with a visual problem) | Box 4 shows EZH2 and "H3K27me3," and a red arrow points to "me3" on a nucleosome tail. That tail isn't attached to the labeled H3. |
| 6 | Together, these silence tumor suppressor gene transcription | Shown | Outcome box: "Transcriptional Silencing of Tumor Suppressor Genes," with a padlock and a blocked transcription-start arrow |
| 7 | This silencing is an early and critical event in oncogenesis | Not shown | Not depicted |

**Classification: Conflict.** The drawing contradicts the caption's "hypermethylation of cytosine residues" (and the image's own Box 2 text) by putting methyl groups on guanines. The image title also differs from the caption title.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Nucleosome = histone octamer *(and the image's "Histone-Octamer" label)* | Supported for the caption; **Contradicted** for the drawing | PMID 35910215 (review) | "nucleosome, consists of ∼147 bp of DNA wrapped around a histone octamer composed of the core histones, H2A, H2B, H3, and H4, in two copies each." The image draws 6 subunits, with one copy each of H3 and H4. |
| 2 | Mechanism (1): ablation of TF binding | Supported | PMID 27085853 (review, Kazanets et al. 2016) | Lists "1) ablation of transcription factor binding" among "the five most logical molecular mechanisms" of TSG silencing |
| 3 | Mechanism (2): DNMT overexpression leads to hypermethylation of cytosines | Supported | PMID 27085853; PMID 25949795 (review); NCBI Gene [1786 (DNMT1)](https://www.ncbi.nlm.nih.gov/gene/1786) | "2) overexpression of DNA methyltransferases" / DNMTs "have been reported to be over-expressed in various cancers" / DNMT1 "transfers methyl groups to cytosine nucleotides." This also **contradicts the drawing**, which shows CH3 on G. |
| 4 | Mechanism (3): disruption of CTCF insulator binding | Supported | PMID 27085853; NCBI Gene [10664 (CTCF)](https://www.ncbi.nlm.nih.gov/gene/10664); PMID 11525835 (review) | "3) disruption of CTCF binding" / "If the protein is bound to a transcriptional insulator element, it can block communication between enhancers and upstream promoters" / "Disrupting the spectrum of target specificities by ZF mutations or by abnormal selective methylation of targets is associated with cancer." |
| 5 | Mechanism (4): EZH2 histone methyltransferase deposits H3K27me3 | Supported | PMID 27085853; PMID 38331087 (review); PMID 24912396 (review) | "4) elevation of EZH2 activity" / "EZH2 catalyzes trimethylation of lysine 27 of histone H3 (H3K27me3) … This mechanism silences various tumor suppressor genes" / "This highly conserved histone methyltransferase is found to be overexpressed in many different types of cancers." The mark belongs on histone **H3**, but the image puts it on a tail that isn't tied to H3. |
| 6 | Together these mechanisms silence TSGs | Supported | PMID 27085853 | Describes these as mechanisms "that may account for this widely observed phenomenon" of TSG silencing |
| 7 | An early and critical event in oncogenesis | Supported (simplified) | PMID 27085853; PMID 17290816 | "The silencing of TSGs is thought to be an early, driving event in the oncogenic process." / "a very early and stable characteristic of tumorigenesis." The caption drops the review's hedge ("thought to be"), and the review calls these "proposed" mechanisms. |
| D1 | *(Description only)* "Insulator (CTCF site)" and "Promoter" shown at the same DNA spot | Not found | none | No allowed source places a CTCF insulator at the promoter itself. NCBI Gene says insulators block "communication between enhancers and upstream promoters," which suggests separate elements. This is treated as a visual problem. |

### Figure verdict: **Needs review**
- **Conflict:** CH3 groups are drawn on guanines, which contradicts the caption and the image's own Box 2 text.
- **Contradicted drawing:** the "Histone-Octamer" is drawn with 6 subunits instead of 8 (2 each of H2A, H2B, H3 and H4).
- **Further visual problems from the description:**
  - The H3K27me3 mark sits on a tail that isn't attached to H3.
  - The DNA wrapping is impossible, with helices crossing over and through each other.
  - Boxes 1 and 3 point to the same DNA spot.
  - There's a stray mark above "TF."
  - The red X's sit above the arrows instead of on the factor/DNA contact.
- **Title mismatch:** the image is titled "Histone Modifications and …" while the caption title is "Epigenetic Silencing Mechanisms …".
- **Attribution:** the four mechanisms, their numbering and their wording ("ablation of transcription factor binding," "overexpression of DNA methyltransferases," "disruption of CTCF binding," "elevation of EZH2 activity," "an early, driving event") closely follow the abstract of PMID 27085853. The figure has no credit line. Check whether it was adapted from that review and needs a citation.

---

## Figure 6.4.1: TP53 Tumor Suppressor Function

**Image:** `6-4-1.png` · **Section:** §6.4.1 · **Credit line:** none

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| 1 | p53 is a critical guardian of the genome | Not shown | The phrase isn't in the image |
| 2 | p53 responds to DNA damage | Shown | Panel 1: "DNA damage," then "p53 activated (posttranslational modification)" |
| 3 | p53 activates p21 | Shown | Panel 2: "p53 binds DNA" at the "p21 promoter," then "p21 produced" |
| 4 | p21 inhibits cdk2 and halts the cell cycle | Shown | "p21 inhibits cdk2" (T-bar), then STOP / "Cell cycle arrest" |
| 5 | Normal p53 coordinates DNA repair | Shown | "DNA repair" box |
| 6 | p53 triggers apoptosis or senescence when damage is irreparable | Shown (partly) | "Apoptosis / senescence" box. "When irreparable" isn't shown. |
| 7 | TP53 mutations are present in most human cancers | Not shown | Not depicted |
| 8 | Mutations abolish DNA binding | Shown | Panel 3: "Mutant p53 cannot bind DNA effectively," with a red X |
| 9 | This eliminates all three defense functions and allows uncontrolled division | Shown | "p21 not produced," then "cdk2 active — cell cycle continues," then "Uncontrolled division." Panel 3 doesn't explicitly show the loss of repair or apoptosis. |
| 10 | Germline TP53 mutations cause Li-Fraumeni syndrome | Shown | "Li-Fraumeni syndrome — inherited TP53 mutation" |
| 11 | LFS brings a high lifetime risk of breast cancer, soft-tissue and bone sarcomas, and brain tumors | Shown (simplified) | The image says "breast cancer, sarcomas, brain tumors." It doesn't split sarcomas into soft-tissue and bone. |

**Classification: Match.** There's a small wording gap: the caption says "abolish," the image says "cannot bind … effectively." It's noted below but isn't treated as a conflict.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | p53 is the "guardian of the genome" | Supported | PMID 36859359 (review); PMID 35563397 (review) | "p53 … is widely regarded as the 'guardian of the genome'" / "Named as the guardian of the genome, p53 is a tumor suppressor" |
| 2–3 | p53 responds to DNA damage by activating p21 | Supported | PMID 28279624 (review); NCBI Gene [1026 (CDKN1A)](https://www.ncbi.nlm.nih.gov/gene/1026) | "Upon DNA damage or other stressors, the tumor suppressor p53 is activated, leading to transient expression of the cyclin-dependent kinase inhibitor (CKI) p21." / "The expression of this gene is tightly controlled by the tumor suppressor protein p53" |
| 4 | p21 inhibits cdk2 and halts the cell cycle | Supported | NCBI Gene [1026 (CDKN1A)](https://www.ncbi.nlm.nih.gov/gene/1026) | "binds to and inhibits the activity of cyclin-cyclin-dependent kinase2 or -cyclin-dependent kinase4 complexes … mediates the p53-dependent cell cycle G1 phase arrest" |
| 5–6 | p53 coordinates DNA repair and triggers apoptosis or senescence when damage is irreparable | Supported (simplified) | NCBI Gene [7157 (TP53)](https://www.ncbi.nlm.nih.gov/gene/7157); PMID 28279624 | "inducing cell cycle arrest, apoptosis, senescence, DNA repair, or changes in metabolism" / "either triggers momentary G1 cell cycle arrest or leads to a chronic state of senescence or apoptosis." No fetched source states the "irreparable damage" condition explicitly. |
| 7 | TP53 mutations are present in most human cancers | Supported (simplified), with conflicting sources | PMID 29099487 (review); PMID 35563397; PMID 36859359 | "The p53 gene contains homozygous mutations in ~50-60% of human cancers." / "As 50% of human cancers inactivate p53 by mutation" / "p53 is mutated and inactivated in most malignant tumors." The reviews disagree. "About half" would match more sources, as the inventory also suggests. |
| 8 | Mutations abolish DNA binding | Supported (simplified), overstated | PMID 29099487 | "About 90% of these mutations encode missense mutant proteins … localized in the DNA-binding domain … These mutations produce a protein with a reduced capacity to bind to a specific DNA sequence." The source says "reduced," not "abolished," and about 10% of mutations fall outside this pattern. The image's "cannot bind DNA effectively" is closer to the source. |
| 9 | Mutation eliminates all three defense functions and allows uncontrolled division | Supported (simplified) | PMID 27617148 (review); PMID 29099487 | "TP53 gene mutations cause the loss of function of p53, leading to downstream events permissive for development of various malignancies" / "loss of function (DNA binding and transcription), some mutant proteins have an allele-specific gain of function." The caption leaves out gain of function. |
| 10 | Germline TP53 mutations cause Li-Fraumeni syndrome | Supported | NCI Dictionary, [/def/li-fraumeni-syndrome](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/li-fraumeni-syndrome); PMID 27617148 | "A rare, inherited disorder that is caused by mutations (changes) in the TP53 gene." / "caused by a germline mutation of the TP53 gene" |
| 11 | High lifetime risk of breast cancer, soft-tissue and bone sarcomas, and brain tumors | Supported | PMID 27617148; PMID 21837677 (review) | "very high lifetime cumulative risk of developing multiple malignancies … The LFS component tumors include soft tissue sarcomas, osteosarcoma, premenopausal breast cancer, brain tumors, and adrenal cortical carcinomas." The caption leaves out adrenocortical carcinoma, but the list isn't presented as complete. |
| D1 | *(Description only)* p53 is activated by posttranslational modification (the "P" circles) | Supported | PMID 35563397 | "modifying p53 with phosphorylation" |
| D2 | *(Description only)* p53 binds DNA at the p21 promoter | Supported (simplified) | NCBI Gene [7157](https://www.ncbi.nlm.nih.gov/gene/7157); [1026](https://www.ncbi.nlm.nih.gov/gene/1026) | TP53 has "transcriptional activation, DNA binding … domains"; p21 expression "is tightly controlled by the tumor suppressor protein p53." Neither source explicitly says p53 binds the p21 promoter. |

### Figure verdict: **Needs review**
- Several claims are overstated:
  - "Most human cancers": the sources disagree, and two reviews say about 50–60%.
  - "Abolish DNA binding": the review says "reduced capacity."
  - "Eliminating all three": leaves out gain of function.
- The description lists visual problems:
  - The thick arrow from Panel 2 to Panel 3 implies the normal response *leads to* the mutant state.
  - cdk2 is drawn twice, once in the p21 complex and once as a separate inhibited target.
  - All three outcomes branch only from the p21/cdk2 step.
  - The "P" circles are explained only by the phrase "posttranslational modification."

---

## Figure 6.4.2: Mechanisms of Rb Tumor Suppressor Inactivation

**Image:** `6-4-2.png` · **Section:** §6.4.2 · **Credit line:** none

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| 1 | Rb is a critical brake on cell cycle progression | Shown | Panel 1 STOP sign |
| 2 | (Left) Rb sequesters E2F, preventing entry into S phase | Shown | "Rb sequesters E2F." with Rb partly enclosing E2F |
| 3 | … arresting the cell cycle at the G1 checkpoint | Shown (with a visual problem) | "G1 checkpoint — cell cycle arrested." The STOP sign sits on the G1 arc, not at the G1/S boundary. |
| 4 | (Center) Loss of Rb can occur through two mutational hits to RB1 (Knudson two-hit hypothesis) | Shown (with a visual problem) | "Knudson Two-Hit Hypothesis," with two alleles per case. The red X's sit beside the RB1 label, not on it. |
| 5 | In hereditary retinoblastoma, one defective allele is inherited and a single somatic mutation suffices | Shown | "Hit 1 — inherited," "Hit 2 — somatic" |
| 6 | … to eliminate Rb protein entirely | Shown (with a visual problem) | "Both alleles lost — Rb protein absent," but a faded Rb is still drawn. The box sits only under the sporadic case. |
| 7 | In sporadic cases, both hits are somatic and occur in the same cell | Shown (partly) | "Hit 1 — somatic," "Hit 2 — somatic." "Same cell" isn't shown. |
| 8 | Statistically less likely, which explains later onset and typically unilateral disease | Not shown | Not depicted |
| 9 | (Right) Rb can be inactivated without genetic mutation, by DNA tumor virus oncoproteins (SV40 Large T, adenovirus E1A, HPV E7) that bind Rb | Shown (partly) | SV40, Adenovirus and HPV icons with claw-shaped proteins bound to Rb: "Viral oncoprotein binds Rb — inhibits activity." The proteins aren't named (no "Large T," "E1A" or "E7"). |
| 10 | … and displace E2F, mimicking loss of function | Shown (partly) | Free, active E2F appears below a divider, but the release step isn't drawn |
| 11 | In all three scenarios, unrestrained E2F drives cell cycle progression and malignant transformation | Shown (partly) | Panel 3: "E2F active → cell cycle progression," then "Transformation — uncontrolled proliferation." Only Panel 3 shows this outcome, and nothing links it to Panels 1–2. |

**Classification: Match.** The image depicts the caption's main claims. The gaps are visual-accuracy problems, not contradictions.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Rb is a brake on the cell cycle | Supported | NCBI Gene [5925 (RB1)](https://www.ncbi.nlm.nih.gov/gene/5925) | "The protein encoded by this gene is a negative regulator of the cell cycle and was the first tumor suppressor gene found." |
| 2–3 | Rb sequesters E2F, preventing S-phase entry; arrest at the G1 checkpoint | Supported (simplified) | PMID 10072353 (review); PMID 32946743 (review); PMID 11420729 (review); NCBI Gene [5925](https://www.ncbi.nlm.nih.gov/gene/5925) | "RB negatively regulates expression of genes required for S phase by binding to and inhibiting E2F-1" / "Cdks inactivate … Rb through phosphorylation, which releases E2F transcription factors to drive cell-cycle progression from G1 to S" / "Rb represses E2F mainly by recruiting chromatin remodeling factors." "Sequesters" leaves out Rb's active repression and the fact that it's the hypophosphorylated form ("The active, hypophosphorylated form of the protein binds transcription factor E2F1"). |
| 4 | Two hits to RB1 (Knudson) | Supported | PMID 37667345 (review); PMID 41009976 (review) | "According to the Knudson hypothesis, also known as the two hit hypothesis, two hits on the retinoblastoma susceptibility (RB) gene is often considered as the initiating event" / "It arises from biallelic mutations in the RB1 tumor suppressor gene" |
| 5–6 | Hereditary: one allele inherited, one somatic hit suffices to eliminate Rb | Supported (simplified) | PMID 41009976; NCI PDQ [Retinoblastoma Treatment (HP)](https://www.cancer.gov/types/retinoblastoma/hp/retinoblastoma-treatment-pdq) | "heritable forms (30-40% of cases) involve a germline RB1 mutation (M1) and a somatic second hit (M2)" / "This germline pathogenic variant may have been inherited from an affected progenitor (25% of cases) or may have occurred in a germ cell before conception or in utero … (75% of cases)." Two simplifications: most heritable cases are new germline mutations rather than inherited from a parent, and "eliminate Rb protein entirely" equates loss of function with no protein at all. |
| 7 | Sporadic: both hits somatic in the same cell | Supported (simplified) | NCI PDQ [Retinoblastoma Treatment (HP)](https://www.cancer.gov/types/retinoblastoma/hp/retinoblastoma-treatment-pdq); PMID 2663385 (review) | "Nonheritable Retinoblastoma … driven by alterations in RB1 that lead to biallelic inactivation" / "suggests that two somatic events occur in non-hereditary cases." The caption's "sporadic" (no family history) is used to mean nonheritable. PDQ shows these aren't the same thing: 75% of germline cases are new mutations in children with sporadic disease. |
| 8 | Less likely, which explains later onset and typically unilateral disease | Supported (simplified) | NCI PDQ [Retinoblastoma Treatment (HP)](https://www.cancer.gov/types/retinoblastoma/hp/retinoblastoma-treatment-pdq); PMID 2663385; PMID 393614 (review) | "Children with heritable retinoblastoma tend to be diagnosed at a younger age than children with the nonheritable form" / "All children with bilateral disease and approximately 15% of patients with unilateral disease are presumed to have the heritable form" / "Tumour formation is clearly a rare event at the cellular level … The difference in ages at diagnosis between unilateral and bilateral cases also suggests that two somatic events occur in non-hereditary cases." One systematic review (PMID 19043380) disputes the age difference. |
| 9 | SV40 Large T, adenovirus E1A and HPV E7 bind Rb | Supported | PMID 11921304 (review) | "Simian virus 40 large T antigen, human papilloma virus E7 and adenovirus E1A are all potent oncoproteins … One of the major functions of these oncoproteins is to interact with the retinoblastoma tumour suppressor protein, Rb … and to inactivate its function." |
| 10 | … and displace E2F | Supported | PMID 11921304 | "The binding of viral oncoproteins to Rb disrupts the Rb-E2F complex … how viral proteins dissociate E2F from Rb and thus how they deregulate the cell cycle." |
| 11 | Unrestrained E2F drives progression and transformation in all three scenarios | Supported (simplified) | PMID 32946743; PMID 24889531 (review); PMID 11921304 | "releases E2F transcription factors to drive cell-cycle progression from G1 to S" / "Rb is inactivated in almost all tumors" / viral oncoproteins "can induce several types of tumours" |

### Figure verdict: **Needs review**
Every claim is supported, mostly with simplifications. The description lists visual problems that rule out Pass:
- The red X "hits" sit beside the labeled RB1 segment, not on it.
- The box says "Rb protein absent" but still draws an Rb protein.
- The outcome box sits only under the sporadic case and isn't linked to either case.
- All three viral oncoproteins are bound to one Rb at once, while the text says "Viral oncoprotein" (singular).
- E2F is never drawn bound to Rb in Panel 3, so the release step isn't shown.
- The viral proteins aren't named (no "Large T," "E1A" or "E7").
- The STOP sign sits on the G1 arc, not at the G1/S boundary.
- "G1" has a subscript in the wheel but not in the "G1 checkpoint" text.
- The figure has no credit line.

---

## Figure 6.4.3: Irregular Cell Division in BRCA1-Depleted Cells

**Image:** `6-3-3.jpg` · **Section:** §6.4.3 → Cell Cycle Regulation · **Credit line:** *Source: Thomas Ried / NIH National Cancer Institute*

### Caption vs. description

| # | Caption claim | Status | Notes from the description |
|---|---|---|---|
| 1 | The image shows centrosome amplification caused by loss of BRCA1 | Shown (by inference) | Right panel: three bright-green dots around an irregular red mass. The image has no labels or stain key. |
| 2 | BRCA1 is a tumor suppressor gene | Not shown | No text in the image |
| 3 | BRCA1 is responsible for most cases of familial breast cancer | Not shown | No text in the image |
| 4 | Left panel: normal cell division with two centrosomes | Shown | Two green dots on either side of a band-shaped red mass, consistent with a metaphase plate |
| 5 | Right panel: BRCA1-depleted cell about to divide irregularly | Shown | Three green dots around an irregular, lobed red mass |
| 6 | Source: Thomas Ried / NCI | Not shown | No credit in the image |

**Classification: Match.** The description's two-dot vs. three-dot contrast matches the caption. The image itself never says what the red and green signals are, so reading them as chromosomes and centrosomes depends on the caption.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Loss of BRCA1 causes centrosome amplification | Supported | PMID 12214252 (review); PMID 16253756 (review) | "targeted disruption of murine BRCA1 results in centrosome amplification, suggesting that BRCA1 serves as a negative regulator for centrosome duplication" / "centrosome amplification occurs, which is frequently seen in cells harboring mutations in some tumor suppressor proteins such as p53 and BRCA1" |
| 2 | BRCA1 is a tumor suppressor gene | Supported | NCBI Gene [672 (BRCA1)](https://www.ncbi.nlm.nih.gov/gene/672) | "plays a role in maintaining genomic stability, and it also acts as a tumor suppressor" |
| 3 | BRCA1 is responsible for most cases of familial breast cancer | **Contradicted** | NCBI Gene [672 (BRCA1)](https://www.ncbi.nlm.nih.gov/gene/672); PMID 36468211 (review); PMID 28450088 (review) | "Mutations in this gene are responsible for approximately 40% of inherited breast cancers and more than 80% of inherited breast and ovarian cancers." / "Approximately 20% of hereditary breast cancers are attributable to pathogenic variants in the highly penetrant BRCA1 and BRCA2 genes." / "The majority of women evaluated for a clinical concern of possible hereditary breast cancer syndromes have no identified pathogenic variants." A 1997 review (PMID 9005288) gives about 80% for BRCA1 and BRCA2 *combined*. That estimate is outdated and still covers both genes. Suggested fix: "a major cause of hereditary breast and ovarian cancer." |
| 4 | Normal division has two centrosomes | Supported | PMID 16253756 | "During mitosis, two centrosomes form spindle poles and direct the formation of bipolar mitotic spindles" |
| 5 | More than two centrosomes lead to irregular division | Supported | PMID 16253756 | "The presence of more than two centrosomes (centrosome amplification), severely disturbs mitotic process and cytokinesis via formation of more than two spindle poles, resulting in an increased frequency of chromosome segregation errors" |
| 6 | Source: Thomas Ried / NCI | Not found | NCI Visuals Online | The site couldn't be reached (DNS failure). No allowed source confirms the credit. |
| D1 | *(Description only)* Green dots are centrosomes and the red mass is chromosomes | Not found | none | The image has no stain or channel key, and no allowed source describing this specific image could be fetched. |

### Figure verdict: **Needs review**
- **Contradicted claim:** "responsible for most cases of familial breast cancer." NCBI Gene says about 40% of inherited breast cancers, and a 2023 review says about 20% for BRCA1 and BRCA2 combined.
- The credit line is unverified.
- The description notes visual problems:
  - There are no panel labels, scale bar or stain/channel key.
  - The right-panel cell looks cut off.
  - The image is slightly blurred and low-resolution.

---

## Chapter-level notes (from the inventory)

1. **No figure is mentioned in the body text.** All six figures are unreferenced in Chapter 6.
2. **Per-page numbering doesn't match subsections.** The third part of a figure number is a per-page counter. Fig 6.2.1 sits in §6.2.2, and Figs 6.3.1 and 6.3.2 both sit in §6.3.3. Only 6.4.1–6.4.3 match their subsections. There are no gaps or duplicate numbers.
3. **Figs 6.3.1 and 6.3.2 are near-duplicates** in title, alt text and partly in content: both cover DNMT-driven hypermethylation. The inventory suggests making 6.3.2 explicitly about histone/chromatin mechanisms. Its own image title already is ("Histone Modifications and …"), so changing the caption title to match would fix both this note and the title mismatch above.
4. **Missing credit lines:** Figs 6.3.1, 6.3.2, 6.4.1 and 6.4.2 have no source or attribution. For 6.3.2, the content closely follows review PMID 27085853 (see above).
5. **Fig 6.2.1's title punctuation:** "What Are Tumor Suppressor Genes?:" has a question mark followed by a colon.
6. **Image filenames reflect old numbering:** 6.2.1 uses `6-1-2.jpg`, and 6.4.3 uses `6-3-3.jpg`, which looks related to `6-3-3a/b.png` but isn't.
7. **Inventory fact-check candidate confirmed:** Fig 6.4.1's "most human cancers" is disputed. Two reviews say about 50–60% (see the 6.4.1 fact-check).
8. **Three figures were lost in merge `dba47eb`:** APC/Wnt (§6.4.4), PTEN/PI3K (§6.4.5) and Drug Resistance (§6.5.5). Their image files are still in `public/images/` (`6-3-4-1.png`, `6-3-5-1.png`, `6-5-6.jpg`). The old blocks pointed to `.jpg` for APC and PTEN, but those files are `.png`. If restored, they would be Fig 6.4.4, 6.4.5 and 6.5.1. These lost figures were **not** fact-checked in this report.

---

## Method limits

### General limits
- **NCBI Bookshelf could not be reached.** Every Bookshelf page returned a reCAPTCHA "Checking your browser" page instead of content, through both curl and WebFetch. Planned sources that were therefore not used:
  - Cooper, *The Cell*, NBK9894
  - Alberts, *Molecular Biology of the Cell*, NBK26834
  - GeneReviews Li-Fraumeni, NBK1311
  - GeneReviews Retinoblastoma, NBK1452

  PubMed review abstracts and the NCI PDQ were used instead.
- **NCI Visuals Online (visualsonline.cancer.gov) could not be reached.** DNS lookups failed from both curl and WebFetch. As a result:
  - The credit lines for Figs 6.2.1 and 6.4.3 are unverified.
  - The original NCI descriptions of those images couldn't be read.
  - A web search found a candidate record (imageid=12495, "What Are Tumor Suppressor Genes?"). Per the rules, nothing in this report relies on that search summary.
- **NCI Dictionary text came from its API.** The `/def/` pages are built in the browser by JavaScript, so their raw HTML doesn't contain the definition text. Definitions were read from the glossary API that feeds those pages (`webapis.cancer.gov/glossary/v1/...`). Every cited `/def/` URL was confirmed to return HTTP 200.
- **PubMed evidence is from abstracts only.** No full texts were read. The two NEJM reviews (PMID 14627790, 18337604) have no abstract in PubMed and weren't used as evidence.
- **Excluded or noted PubMed records:**
  - PMID 33406487 is an NCCN practice guideline, not a review, so it was excluded.
  - PMID 36859359 and 19043380 are indexed as "Systematic Review" and were kept as reviews.
  - Some reviews used are old (PMID 393614 from 1979, 2663385 from 1989, 9005288 from 1997). They were used only for points that newer sources also support, or noted as outdated.
- **Description-based limits:** visual findings come only from the blind descriptions. The images weren't re-examined for this report.

### Access log

**NCBI Gene** (E-utilities `esummary`, db=gene). All returned 200 and were used.

| Gene ID | Gene |
|---|---|
| 7157 | TP53 |
| 1026 | CDKN1A |
| 5925 | RB1 |
| 672 | BRCA1 |
| 2146 | EZH2 |
| 10664 | CTCF |
| 1786 | DNMT1 |
| 1029 | CDKN2A |

**NCI Dictionary of Cancer Terms** (glossary API, Cancer.gov/Patient/en):

| Result | Terms |
|---|---|
| 200 | tumor-suppressor-gene, methylation, epigenetic-alteration, li-fraumeni-syndrome, p53-gene, tp53-gene, retinoblastoma, brca1-gene, histone, apoptosis, senescence |
| 404 | dna-methylation, epigenetic, rb1-gene, brca1, centrosome, cpg-island, hypermethylation, dna-methyltransferase-inhibitor, ezh2 |

**NCI Dictionary of Genetics Terms** (glossary API, Genetics/HealthProfessional/en):

| Result | Terms |
|---|---|
| 200 | tumor-suppressor-gene, loss-of-heterozygosity (fetched, not cited) |
| 404 | cpg-island, dna-methylation, centrosome, histone-octamer, nucleosome, insulator, knudson-hypothesis, two-hit-hypothesis, hypermethylation |

**`/def/` URL checks** (HTTP 200 for each; the raw HTML has no definition text because the pages render in the browser):
- Cancer terms (`cancer.gov/publications/dictionaries/cancer-terms/def/…`): tumor-suppressor-gene, methylation, epigenetic-alteration, li-fraumeni-syndrome, tp53-gene, p53-gene, brca1-gene, histone, apoptosis, senescence, retinoblastoma
- Genetics terms: `cancer.gov/publications/dictionaries/genetics-dictionary/def/tumor-suppressor-gene`

**Other cancer.gov pages:**

| Page | Result | How it was used |
|---|---|---|
| `/types/retinoblastoma/hp/retinoblastoma-treatment-pdq` | 200 | Used |
| `/about-cancer/causes-prevention/genetics/brca-fact-sheet` | 200 | No passage on BRCA1's share of familial breast cancer; not cited |
| `/about-cancer/causes-prevention/genetics` | 200 | No tumor-suppressor text; not cited |

**NCI Visuals Online:** not reached.

| Attempt | Result |
|---|---|
| curl `visualsonline.cancer.gov/searchaction.cfm?q=BRCA1` | Could not resolve host |
| curl `visualsonline.cancer.gov/searchaction.cfm?q=tumor+suppressor` | Could not resolve host |
| curl `visualsonline.cancer.gov/` | Could not resolve host |
| WebFetch `visualsonline.cancer.gov/details.cfm?imageid=12495` | ENOTFOUND |

**NCBI Bookshelf:** not reached. Every attempt returned the reCAPTCHA page.

| Attempt | Pages |
|---|---|
| curl | NBK9894, NBK26834, NBK1311, NBK1452 |
| WebFetch | NBK9894, NBK26834 |

**PubMed `esearch` queries** (each with `AND review[pt]`, sorted by relevance):
1. promoter hypermethylation tumor suppressor gene silencing CpG island
2. EZH2 H3K27me3 tumor suppressor silencing cancer
3. CTCF insulator cancer epigenetic silencing
4. p53 guardian of the genome p21 cell cycle arrest apoptosis
5. TP53 mutations human cancers DNA-binding domain missense frequency
6. BRCA1 centrosome amplification
7. retinoblastoma protein E2F viral oncoproteins E7 E1A large T antigen
8. Knudson two-hit hypothesis retinoblastoma
9. CpG island hypermethylation early event tumorigenesis
10. "guardian of the genome" p53[ti]
11. CTCF boundary p16 tumor suppressor methylation cancer (0 results)
12. DNA methyltransferase overexpression cancer tumor suppressor hypermethylation
13. CpG islands unmethylated normal cells promoter cancer hypermethylation silencing
14. Li-Fraumeni syndrome lifetime cancer risk
15. epigenetic silencing tumor suppressor genes early event cancer
16. CTCF cancer tumor suppressor silencing
17. nucleosome histone octamer H2A H2B H3 H4 two copies 147 bp
18. retinoblastoma protein E2F G1 S transition restriction point hypophosphorylated (0 results)
19. retinoblastoma bilateral hereditary unilateral sporadic two-hit earlier onset (0 results)
20. BRCA1 BRCA2 proportion hereditary breast cancer familial
21. RB E2F G1/S transition
22. retinoblastoma unilateral bilateral Knudson
23. nucleosome structure histone octamer

**PubMed `efetch`** (abstracts, 3 batches):
- **Cited:** 10072353, 10802937, 11420729, 11525835, 11921304, 12154405, 12214252, 15000147, 16253756, 17290816, 19043380, 21837677, 24889531, 24912396, 25949795, 27085853, 27617148, 28279624, 28450088, 29099487, 2663385, 32946743, 35563397, 35910215, 36468211, 36859359, 37667345, 38331087, 393614, 41009976, 9005288
- **Fetched, not cited:** 1097980, 10805949, 11250679, 11257100, 12191639, 1364580, 14627790 (no abstract), 16362978, 16706806, 18337604 (no abstract), 18841041, 19015066, 19879420, 19886812, 21941284, 22332659, 23150269, 23351455, 24471965, 25379618, 25541331, 26517537, 27639385, 27862655, 29233217, 29783720, 31331108, 31712935, 31790919, 32244804, 32461152, 32722046, 34843916, 36359771, 394592
- **Excluded:** 33406487 (practice guideline)

**Web searches** (used only to find candidate sources; no verdict rests on them):
1. `cancer.gov "tumor suppressor genes" infographic normal cell cancer cell "DNA changes that inactivate tumor suppressor genes"`: no usable cancer.gov hit.
2. `visualsonline.cancer.gov BRCA1 centrosome amplification Thomas Ried irregular cell division`: no Visuals Online hit.
3. `"What Are Tumor Suppressor Genes" NCI image normal cell cancer cell` (limited to cancer.gov): found the Visuals Online record imageid=12495, which couldn't be fetched.

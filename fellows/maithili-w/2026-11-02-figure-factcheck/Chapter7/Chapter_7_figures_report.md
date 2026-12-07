# Chapter 7 (Epigenetics in Cancer): Figure Fact-Check Report

- **Inputs:** `Chapter_7_figures_inventory.md` (captions, consistency findings) and `Chapter_7_figures_blind_descriptions.md` (descriptions made without the captions). Neither file was edited.
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles.
- **Date:** 2026-11-07

## Summary

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 7.3.1 Nucleosome Structure | **Needs review** | **Conflict:** the caption says two copies of each histone, but the figure draws one of each. H1 is drawn in the middle of the linker, away from the nucleosome, while sources say it binds the nucleosome *and* the linker DNA. The second nucleosome is cut off. All claims are Supported or Supported (simplified). | PMID 16836980, 35952957, 39983411, 26455956, 10651241; NCI /def/chromatin, /def/histone |
| 7.7.1 DNMTi mechanism | **Needs review** | Match. "N-5 replaces C-5" is **Not found** in any allowed source, and the ring drawings don't show it (no N at position 5, no second ring N, no NH₂). Azacitidine goes mainly into RNA, but the caption says both drugs go into DNA (simplified). Several unlabeled arrows and icons. | PMID 18425818, 25566693, 42925407, 16015507, 19645665; NCI /def/azacitidine, /def/decitabine, /def/dna-methyltransferase |
| 7.7.2 EZH2 / Tazemetostat | **Needs review** | Match. **Not found:** EZH2 silencing *tumor suppressor* genes specifically, tazemetostat "restoring expression of silenced genes", and the EPZ-6438 synonym. The FL approval is narrower than the caption implies. DNA drawn as an impossible knot, "HMT Writer" label duplicated, mRNA drawn under a blocked arrow. | PMID 38520556, 32166598, 32723346, 26845405; NCBI Gene 2146; NCI /def/tazemetostat-hydrobromide, /def/ezh2-gene |
| 7.8.1 BRD4 / JQ1 | **Needs review** | Match. All claims are Supported or Supported (simplified). However, there is an unlabeled purple disc on BRD4, Ac balls in seven colors that the legend doesn't explain, a double-headed arrow with no clear meaning, and mRNA/protein labels that are ambiguous. | PMID 32693114, 27290915, 27250788, 25452384, 37554207, 41083022, 34439792, 30223929; NCBI Gene 23476, 4609; NCI /def/myc-gene-family, /def/oncogene |
| 7.8.2 BET inhibition / PD-L1 | **Needs review** | Match, but the main claim (JQ1 lowers PD-L1) is barely shown: 8 vs 7 receptors, and the transcription arrow doesn't change. Lower PD-L1 **on macrophages and dendritic cells** is **Not found** and not shown. In the figure, DNA sits in the cytoplasm, the tumor cell has no label, and "T cell activated" appears twice. | PMID 41083022, 41583469, 42787872; NCBI Gene 29126, 5133; NCI /def/pd-l1, /def/pd-1, /def/cytotoxic-t-cell |
| 7.8.3 PROTAC infographic (NCI) | **Needs review** | **Caption too brief to compare.** Provenance confirmed on cancer.gov. Most of what the infographic shows is supported, but "misfolded, mutated" proteins is Not found, and the title's "kill … proteins" is loose wording. Section 3 steps are out of reading order, the proteasome arrow is ambiguous, and the JPG is low resolution. | cancer.gov PROTAC infographic page; PMID 32404196, 31955850, 34131295; NCBI Gene 7314; NCI /def/proteasome-inhibitor, /def/oncogene |

No figure gets Pass or Pass (simplified). Every blind description lists at least one visual problem, and five of the six figures also have at least one claim marked Not found or Conflicting.

---

## Verdict key

- **Claim vs. description:** *Shown*, *Not shown*, or *Conflicting*.
- **Fact-check:** *Supported*, *Supported (simplified)* (simplified for a textbook but not wrong), *Contradicted*, or *Not found* (no allowed source fetched in this session states it).
- **Figure:** *Pass* (no conflict, no visual problems, every claim Supported), *Pass (simplified)* (the same, but some claims Supported (simplified)), otherwise *Needs review*.
- NCI Dictionary links have the form `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/<term>`. The definition text was read through NCI's glossary API, which serves those pages (see Method limits).

---

## Figure 7.3.1: Nucleosome Structure

**Image:** `7-3-1.png` · **Page:** `3_Histone_Modifications_in_Cancer.mdx` · **Credit line:** none

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | The nucleosome is the fundamental repeating unit of chromatin | **Shown** ("Nucleosome — basic unit of chromatin") |
| 2 | DNA is wrapped around an octamer of histones | **Shown**: DNA wraps around the histone cluster |
| 3 | The octamer has **two copies each** of H2A, H2B, H3, H4 | **Conflicting**: only four blobs, one per type. "Nothing shows more than one copy of any histone." |
| 4 | Negatively charged DNA is stabilized by the positively charged histone core | **Shown**: labels "Negatively charged DNA" and "Positively charged histones" |
| 5 | Adjacent nucleosomes are connected by linker DNA | **Shown**: "Linker DNA" leads to a second, partial nucleosome |
| 6 | H1 binds at the linker region and further stabilizes chromatin | **Shown**: "H1 — stabilizes complex" on the linker |

**Classification: Conflict** (claim 3).

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Nucleosome is the fundamental repeating unit of chromatin | Supported | PMID 16836980 (review); PMID 35952957 (review) | "The basic unit of the chromatin is the nucleosome" (16836980); "The basic structural unit of chromatin is the nucleosome core particle" (35952957) |
| 1a | (Chromatin is DNA wrapped around histones as "beads on a string") | Supported | NCI Dictionary, [chromatin](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/chromatin) | "long strands of DNA molecules wrap around spool-like complexes of proteins called histones to form structures that resemble beads on a string called nucleosomes" |
| 2–3 | DNA wraps an octamer, two copies each of H2A, H2B, H3, H4 | Supported | PMID 35952957; PMID 16836980 | "wrapped around a histone octamer containing two copies each of four histones, H2A, H2B, H3, and H4" (35952957); "an octamer of core histones (made of two molecules of each H2A, H2B, H3, and H4 histones)" (16836980) |
| 4 | Negatively charged DNA interacts with positively charged histone core | Supported | PMID 39983411 (review) | "Negatively charged genomic DNA wraps around positively charged core histone octamers to form nucleosomes" |
| 5 | Adjacent nucleosomes connected by linker DNA | Supported | PMID 16836980; PMID 35952957 | "Each nucleosome is linked to the next by small segments of linker DNA" (16836980) |
| 6 | H1 binds at the linker region and stabilizes chromatin | Supported (simplified) | PMID 16836980; PMID 26455956 (review); PMID 10651241 (review) | "may be stabilized through the binding of histone H1 to each nucleosome and to the linker DNA" (16836980); "H1 function in DNA and chromatin structure stabilization is well studied" (26455956); "the linker histone forms a bridge between one terminus of the chromatosomal DNA and a point close to the dyad axis" (10651241). **Note:** H1 binds the nucleosome as well as the linker. "At the linker region" is a simplification. |
| D1 | (Description only) Histones are proteins that bind DNA | Supported | NCI Dictionary, [histone](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/histone) | "Histones bind to DNA, help give chromosomes their shape, and help control the activity of genes." |

### Visual problems reported in the description
- One copy of each histone drawn, where the caption says two copies. This is the conflict above.
- H1 is drawn in the middle of the linker and does not touch either nucleosome's DNA entry or exit point. Sources place H1 on the nucleosome and linker (PMID 16836980, 10651241), so this placement is misleading.
- The second nucleosome is cut off at the right edge.
- It is unclear which parts of the DNA pass in front of the histones and which pass behind.

**Figure verdict: Needs review.**

---

## Figure 7.7.1: Mechanism of DNA Methyltransferase Inhibitors (DNMTi)

**Image:** `7-7-2-1.png` · **Page:** `7_Epigenetic_Therapy.mdx` · **Credit line:** none

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | Azacitidine and decitabine are cytosine-analogue DNMTi | **Shown** (panel 2 title: "Cytosine Analogue Incorporation (Azacitidine / Decitabine)") |
| 2 | They incorporate into DNA in place of cytosine | **Shown** (analogue ring attached to the DNA at the CpG site) |
| 3 | Substituting N-5 for C-5 | **Shown as text only** ("N-5 replaces C-5 — N-5"). The ring drawing has no N at position 5 |
| 4 | This traps DNMT | **Shown** ("DNMT trapped") |
| 5 | …and degrades DNMT | **Shown** ("DNMT degraded", broken blob) |
| 6 | Disrupting methylation at CpG sites | **Shown** ("Methylation disrupted", "CpG site") |
| 7 | Reactivating silenced tumor suppressor genes | **Shown** ("Tumor suppressor gene … reactivated") |
| 8 | Through hypomethylation | **Shown** (panel 3: "Result — Hypomethylation") |

**Classification: Match.** No caption claim conflicts with the description. The N-5 problem is inside the figure, between its label and its drawing.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Azacitidine and decitabine are cytosine analogues that inhibit DNMTs | Supported | PMID 18425818 (review) | "The cytosine analogues 5-azacytosine (azacytidine) and 2'-deoxy-5-azacytidine (decitabine) … function as DNA methyltransferase inhibitors" |
| 2 | Both incorporate into DNA in place of cytosine | Supported (simplified) | PMID 25566693 (review); PMID 16015507 (review) | "DAC is incorporated 100% into DNA, whereas AZA is incorporated into RNA (80-90%) as well as DNA (10-20%)" (25566693); decitabine triphosphate "incorporates very readily into DNA to produce an inhibition of DNA methyltransferase" (16015507). **Note:** most azacitidine goes into RNA. |
| 3 | Nitrogen at position 5 (N-5) replaces C-5 | **Not found** | (none) | No allowed source fetched in this session states the ring-position chemistry. The "5-aza" in the drug names (PMID 18425818) points to it but doesn't state it. The figure's own label can't count as a source. |
| 4 | DNMT is trapped | Supported (simplified) | PMID 42925407 (review) | "DAC acts primarily through incorporation into DNA, forming DNMT1-DNA protein crosslinks (DNMT1-DPCs)". The source says this for decitabine and DNMT1 specifically. |
| 5 | DNMT is degraded | Supported (simplified) | PMID 42925407 | "Proteolytic processing of these adducts depletes DNMT1 and causes DNA hypomethylation"; "ubiquitylation by RNF4 and TOPORS, followed by clearance through the proteasome and SPRTN". The source says this for decitabine. |
| 6 | Methylation at CpG sites is disrupted | Supported | PMID 19645665 (review); NCI Dictionary, [DNA methyltransferase](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dna-methyltransferase) | azanucleosides produce "re-expression of certain genes, which otherwise were repressed in association with hypermethylated CpG-rich promoters" (19645665); DNMT is "An enzyme … that attaches methyl groups to DNA" (NCI) |
| 7 | Silenced tumor suppressor genes are reactivated | Supported | PMID 18425818; PMID 25566693 | "substantial potency in reactivating epigenetically silenced tumor suppressor genes in vitro" (18425818); "resulting in the re-expression of tumor-suppressor genes" (25566693) |
| 8 | …through hypomethylation | Supported (simplified) | PMID 42925407; PMID 19645665 | "causes DNA hypomethylation, which can reactivate repressed gene programs" (42925407). **Nuance:** 19645665 says azadC "can only prevent replication coupled maintenance as well as de novo methylations", so hypomethylation is passive. 18425818 adds that clinical responses are "influenced both by epigenetic alterations and by apoptosis induction". |
| D1 | (Description) Azacitidine and decitabine are approved cancer drugs | Supported | NCI Dictionary, [azacitidine](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/azacitidine); [decitabine](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/decitabine) | azacitidine: "used under the brand names Onureg … and Vidaza"; decitabine: "used to treat adults with myelodysplastic syndromes" |
| D2 | (Description, panel 1) DNA hypermethylation causes gene silencing | Supported | NCI Dictionary, [methylation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/methylation) | "methylation of the DNA sequence of a gene may turn the gene off so it does not make a protein" |
| D3 | (Description, panel 1) CH₃ sits at C-5 of cytosine | Not found | (none) | No fetched allowed source names the C-5 position. NCI /def/dna-methyltransferase says only that DNMT "attaches methyl groups to DNA". The title of PMID 19645665, "DNA-(cytosine-5-carbon) modifications", agrees, but its abstract doesn't state the C-5 site of methylation directly. |

### Visual problems reported in the description
- The rings show only one ring nitrogen and no NH₂, so they may be structurally incomplete for cytosine or 5-azacytosine.
- "N-5" appears only as outside text. The panel 2 ring is drawn the same as the panel 1 ring apart from color and the missing CH₃.
- The label "N-5 replaces C-5 — N-5" repeats "N-5".
- The "DNMT trapped" drawing is a thin line, and nothing shows a covalent bond.
- The black arrow on the left of each panel has no label. The panel 1 green-circle/red-slash icon has no label or legend.
- In panel 3, nothing shows which DNA region is the tumor suppressor gene.

**Figure verdict: Needs review** (claim 3 Not found; visual problems).

---

## Figure 7.7.2: EZH2 Activity and Its Inhibition by Tazemetostat

**Image:** `7-7-2-3.png` · **Page:** `7_Epigenetic_Therapy.mdx` · **Credit line:** none

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | EZH2 is a histone methyltransferase | **Shown** ("EZH2 HMT Writer") |
| 2 | Uses SAM as a cofactor | **Shown** (SAM enters the pocket, CH₃ transferred) |
| 3 | Deposits the repressive H3K27me3 mark | **Shown** ("H3K27me3" on the H3 tail) |
| 4 | Silencing tumor suppressor gene expression | **Partly shown**: "Gene Silenced" with transcription blocked. The gene is not identified as a tumor suppressor |
| 5 | Tazemetostat (FDA approved, 2020) | Tazemetostat **shown** (legend only). FDA/2020 **not shown** |
| 6 | Competitively inhibits EZH2 by occupying the SAM pocket | **Shown** (purple inhibitor in the pocket, SAM displaced) |
| 7 | Blocks methyl transfer | **Shown** (tail has no CH₃ in panel B) |
| 8 | Restores expression of silenced genes | **Shown** ("Gene Reactivated", mRNA → protein) |
| 9 | In cancers such as follicular lymphoma and epithelioid sarcoma | **Not shown** |

**Classification: Match.** There are no conflicts. Claims 5 (FDA/2020) and 9 are not shown.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | EZH2 is a histone methyltransferase | Supported | PMID 26845405 (review); NCBI Gene [2146](https://www.ncbi.nlm.nih.gov/gene/2146) | "EZH2, a histone methyl transferase subunit of a Polycomb repressor complex" (26845405); Polycomb proteins are "involved in maintaining the transcriptional repressive state of genes" (NCBI Gene) |
| 2 | Uses SAM as a cofactor | Supported | PMID 38520556 (review) | "Tazemetostat competes with S-adenosylmethionine (SAM) cofactor to inhibit EZH2" |
| 3 | Deposits the repressive H3K27me3 mark | Supported | PMID 32723346 (review); NCBI Gene 2146 | EZH2 "can alter downstream target genes expression by trimethylation of Lys-27 in histone 3 (H3K27me3)" (32723346). Repressive role: "maintaining the transcriptional repressive state of genes" (NCBI Gene) |
| 4 | …silencing **tumor suppressor** gene expression | **Not found** | (none specific to EZH2) | Fetched sources describe EZH2 repressing "downstream target genes" (32723346) and "controlling the activity of certain genes" ([NCI /def/ezh2-gene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ezh2-gene)). None names tumor suppressor genes as EZH2 targets. PMID 26845405 also notes that "both gain-of-function and loss-of-function mutations occur in cancers", so EZH2's role depends on context. |
| 5 | Tazemetostat FDA approved, 2020 | Supported | PMID 32166598 (review); PMID 38520556 | "received accelerated approval in January 2020 in the USA" for epithelioid sarcoma (32166598); "approved by the Food and Drug Administration (FDA) in 2020" (38520556) |
| 6 | Competitively inhibits EZH2 by occupying the SAM pocket | Supported (simplified) | PMID 38520556 | "competes with S-adenosylmethionine (SAM) cofactor to inhibit EZH2". The source supports SAM competition. "Occupying the binding pocket" is a structural gloss on that. |
| 7 | Blocks methyl transfer | Supported | PMID 38520556 | "reducing the levels of trimethylated lysine 27 of histone 3 (H3K27me3)" |
| 8 | Restores expression of silenced genes | **Not found** | (none) | Fetched sources report less H3K27me3 (38520556) and that HMT inhibitors "may help keep cancer cells from growing" ([NCI /def/histone-methyltransferase-inhibitor](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/histone-methyltransferase-inhibitor)). None states that gene expression is restored. |
| 9 | Used in follicular lymphoma and epithelioid sarcoma | Supported (simplified) | NCI Dictionary, [tazemetostat hydrobromide](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/tazemetostat-hydrobromide); PMID 38520556 | "used to treat adults and children aged 16 years and older with … epithelioid sarcoma and adults with certain types of follicular lymphoma" (NCI); "relapsed/refractory (R/R) EZH2-mutated follicular lymphoma" (38520556). **Note:** the FL indication is narrower than "follicular lymphoma". |
| D1 | (Description, legend) Tazemetostat = EPZ-6438 | **Not found** | (none) | Fetched sources don't give this synonym. The NCI Dictionary entry lists only "Tazverik". The NCI Drug Dictionary was not queried. |
| D2 | (Description) EZH2 is an HMT "writer" | Supported | PMID 25452384 (review) | "chromatin-modifying enzymes that 'write' and 'erase' histone posttranslational modifications" |

### Visual problems reported in the description
- "HMT Writer" appears twice in each panel, and the difference between the blue and orange parts is not explained.
- "Histone H3" points to the whole nucleosome.
- The panel A DNA is drawn as a looped, knotted, physically impossible shape.
- DNA leaving the nucleosome switches suddenly from a single line to a double helix.
- mRNA is still drawn under the X-crossed (blocked) arrow.
- The inhibitor is identified only in the legend. Panel A shows two SAMs at once, and one arrow has no label.

**Figure verdict: Needs review** (claims 4, 8 and D1 Not found; visual problems).

---

## Figure 7.8.1: BET Protein Function and Inhibition by JQ1

**Image:** `7-7-4-2a.png` · **Page:** `8_Clinical_Applications_of_Epigenetic_Therapy.mdx` · **Credit line:** none

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | BRD4 is a BET family member | **Shown** ("BRD4 = BET Protein") |
| 2 | BRD4 is an epigenetic reader that binds acetylated lysines on histone tails | **Shown** (BRD4 pocket on Ac-tipped tails; "Ac = Acetylated Lysine") |
| 3 | …through its bromodomain | **Not shown** (the word "bromodomain" doesn't appear) |
| 4 | Drives transcription of oncogenes such as MYC | **Shown** (transcription arrow to "MYC mRNA / Oncogene Protein") |
| 5 | JQ1 is a first-generation BET inhibitor | "JQ1 = BET Inhibitor" **shown**. "First-generation" **not shown** |
| 6 | JQ1 competitively occupies the binding pocket | **Shown** (JQ1 in the BRD4 pocket) |
| 7 | …displacing BRD4 | **Shown** (BRD4 lifted away from tails) |
| 8 | Suppressing oncogene transcription in cancer cells | **Shown** (X on transcription arrow; "Oncogene Silenced"; "Reduced cancer cell proliferation") |

**Classification: Match.**

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | BRD4 is a BET family member | Supported | PMID 32693114 (review) | "BRD2, BRD3, BRD4 and BRDT, part of the BET family" |
| 2 | Epigenetic reader binding acetylated lysine on histones | Supported | PMID 27290915 (review); PMID 41583469 (review) | "BRD4, an epigenetic regulator that recognizes and binds the acetylated lysine residues in histone" (27290915); BET proteins "are key epigenetic readers that recognize and bind acetylated lysine residues on histones" (41583469) |
| 3 | …through its bromodomain | Supported | PMID 27250788 (review); NCBI Gene [23476](https://www.ncbi.nlm.nih.gov/gene/23476) | "The bromodomain structure … serves as a 'reader' that recognizes acetylated lysine in histones" (27250788); "Each of these proteins contains two bromodomains" (NCBI Gene) |
| 4 | Drives transcription of oncogenes such as MYC | Supported | PMID 41083022 (review); PMID 37554207 (review); PMID 25452384 (review) | "BRD4 promotes the transcription of oncogenes" (41083022); "BET protein is associated with transcriptional elongation of genes such as c-MYC" (37554207); "BETi down-regulates the MYC … transcriptional programs" (25452384) |
| 5 | JQ1 is a first-generation BET inhibitor | Supported (simplified) | PMID 25452384; PMID 27290915; PMID 41083022 | "JQ1 has proven to be a first-in-class, drug-like inhibitor" (25452384); "the first BRD4 inhibitor JQ1 developed in 2010" (27290915); "the classic inhibitor (+)-JQ1" (41083022). **Note:** JQ1 is a research tool compound. 41083022 notes "their clinical translation has faced numerous challenges". |
| 6–7 | Competitively occupies the pocket, displacing BRD4 | Supported (simplified) | PMID 34439792 (review); PMID 25452384 | "drugs mimicking acetyl groups, and thereby able to displace BET proteins from chromatin" (34439792); JQ1 was designed "to disrupt the protein-protein interactions between a PTM and reader" (25452384). The sources describe the BET-inhibitor class, not JQ1's binding specifically. |
| 8 | Suppresses oncogene transcription in cancer cells | Supported | PMID 25452384 | "BETi down-regulates the MYC, IL-7R, and E2F transcriptional programs" |
| D1 | (Description) MYC = oncogene | Supported (simplified) | NCBI Gene [4609](https://www.ncbi.nlm.nih.gov/gene/4609); NCI Dictionary, [MYC gene family](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/myc-gene-family); [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene) | "This gene is a proto-oncogene … Amplification of this gene is frequently observed in numerous human cancers" (NCBI Gene). An oncogene is "A mutated (changed) form of … a proto-oncogene" (NCI). Calling MYC simply an "oncogene" simplifies this. |
| D2 | (Description) BET inhibition reduces cancer cell proliferation | Supported | PMID 30223929 (review) | "JQ1 could potently reduce cancer cell viability in vitro and in vivo … cell cycle arrest in the G1 phase" |

### Visual problems reported in the description
- An unlabeled purple disc that looks like a cell sits on top of BRD4.
- The Ac balls come in seven colors, but the legend shows one orange Ac. Panel A has 7 Ac balls and panel B has 6.
- The double-headed curved arrow has no clear meaning.
- "MYC mRNA" and "Oncogene Protein" aren't clearly tied to the blob or the wavy line. In panel B, only the blob is drawn.
- The outcome arrow starts at the DNA, not at the crossed-out product. The DNA style is inconsistent, and JQ1 is drawn as a generic three-ring cartoon.

**Figure verdict: Needs review.** All claims are Supported or Supported (simplified), but the visual problems rule out a Pass.

---

## Figure 7.8.2: BET Inhibition Enhances Anti-Tumor Immune Response via PD-L1 Suppression

**Image:** `7-7-4-2b.png` · **Page:** `8_Clinical_Applications_of_Epigenetic_Therapy.mdx` · **Credit line:** none

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | BRD4-mediated transcription drives PD-L1 surface expression on tumor cells | **Shown** (BRD4 on DNA, transcription arrow, PD-L1 on the cell). The large cell is **not labeled** as a tumor cell |
| 2 | PD-L1 suppresses cytotoxic T cell activity (immune evasion) | **Shown** (PD-L1–PD-1 binding; "T cell suppressed"; "Immune Evasion") |
| 3 | JQ1 reduces PD-L1 on tumor cells | **Weakly shown**: JQ1 is bound to BRD4, but PD-L1 goes only from 8 to 7 and the transcription arrow doesn't change |
| 4 | …and on macrophages and dendritic cells | **Not shown** |
| 5 | Restores cytotoxic T cell activity and enhances anti-tumor immunity | **Shown** ("T cell activated"; "Immune Activation") |

**Classification: Match.** There are no conflicts, but claim 3, the figure's main point, is barely drawn, and claim 4 is not shown.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | BRD4 drives PD-L1 expression | Supported | PMID 41083022 (review); PMID 41583469 (review) | BRD4 "fosters tumor immunosuppression via PD-L1 upregulation" (41083022); BET proteins shape immunity "by modulating the expression of key immune checkpoint molecules such as PD-L1" (41583469) |
| 2 | Tumor-cell PD-L1 suppresses cytotoxic T cells, enabling immune evasion | Supported | NCI Dictionary, [PD-L1](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pd-l1); NCBI Gene [29126](https://www.ncbi.nlm.nih.gov/gene/29126) (CD274) | "When PD-L1 binds to another protein called PD-1 … it keeps T cells from killing the PD-L1-containing cells, including the cancer cells" (NCI); "this interaction provides an immune escape for tumor cells through cytotoxic T-cell inactivation" (NCBI Gene) |
| 3 | JQ1 (BET inhibitor) reduces PD-L1 on tumor cells | Supported (simplified) | PMID 42787872 (review) | "BET blockade reshapes tumor chromatin architecture, suppresses PD-L1 expression". The source says this for BET blockade in general, not JQ1 by name. |
| 4 | …and on macrophages and dendritic cells | **Not found** | (none) | No fetched review abstract says BET inhibition lowers PD-L1 on macrophages or dendritic cells. The nearest statements are "suppressing the immunosuppressive functions of tumor-associated macrophages" (41583469) and "JQ1 could alter cytokines expressions … in dendritic cells (DCs)" (PMID 30223929). Neither is about PD-L1. |
| 5 | Restores cytotoxic T cell activity, enhances anti-tumor immunity | Supported | PMID 41583469; PMID 42787872 | "BET inhibition enhances T cell infiltration and activation" (41583469); "thereby increasing tumor susceptibility to immune-mediated attack" (42787872) |
| D1 | (Description) PD-1 is on T cells and binds PD-L1 | Supported | NCI Dictionary, [PD-1](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pd-1); NCBI Gene [5133](https://www.ncbi.nlm.nih.gov/gene/5133) | "A protein found on T cells … When PD-1 is bound to another protein called PD-L1, it helps keep T cells from killing other cells, including cancer cells" (NCI) |
| D2 | (Description) Cytotoxic T cells kill cancer cells | Supported | NCI Dictionary, [cytotoxic T cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytotoxic-t-cell) | "A type of immune cell that can kill certain cells, including foreign cells, cancer cells" |

### Visual problems reported in the description
- DNA, BRD4 and the transcription arrow are drawn in the cytoplasm, not the nucleus.
- With JQ1 bound in panel B, the transcription arrow is unchanged, and the only sign of lower PD-L1 is one missing receptor.
- "T cell activated" appears twice. The large (tumor) cell is labeled nowhere, legend included.
- The bottom PD-L1 is drawn in a different shape from the legend's PD-L1. The red and green arrows start and end at empty space.

**Figure verdict: Needs review** (claim 4 Not found; the main claim is barely drawn; visual problems).

---

## Figure 7.8.3: How PROTACs Use Our Cells' Natural Disposal System to Kill Cancer-Causing Proteins

**Image:** `7-7-6-1.jpg` · **Page:** `8_Clinical_Applications_of_Epigenetic_Therapy.mdx` · **Credit line:** "Source: National Cancer Institute (NCI)"

### Caption vs. description

| # | Caption claim | In description? |
|---|---|---|
| 1 | Degrading cancer-driving proteins is an emerging research area | **Shown** (intro text: "An emerging cancer treatment strategy supported by NCI…") |
| 2 | PROTAC is one example | **Shown** |
| 3 | PROTAC molecules tag a specific protein for degradation by the cell's normal machinery | **Shown** (Section 3, steps 1–3; proteasome; "Degraded protein") |
| 4 | Source: NCI | **Shown** ("cancer.gov" footer) |

**Classification: Caption too brief to compare.** The caption restates the infographic's intro and leaves out the whole mechanism shown in Sections 1–3. As instructed, the description is the main thing checked below.

### Fact-check

| # | Claim | Verdict | Source | Passage |
|---|---|---|---|---|
| 1 | Degrading cancer-driving proteins is an emerging/supported area | Supported | cancer.gov, [PROTAC infographic page](https://www.cancer.gov/research/leading-progress/scientific-topics/protac-infographic) | "NCI supports many approaches to degrade proteins that drive cancer cell growth. One example is proteolysis targeting chimera (PROTAC)." |
| 2–3 | PROTAC tags a specific protein for degradation by normal cell machinery | Supported | PMID 32404196 (review); PMID 31955850 (review) | "Upon binding to the POI, the PROTAC can recruit E3 for POI ubiquitination, which is subjected to proteasome-mediated degradation" (32404196); PROTACs work "by co-opting the ubiquitin-proteasome system" (31955850) |
| 4 | Source is NCI | Supported (provenance) | cancer.gov PROTAC infographic page | Page titled "How PROTACS Use Our Cells' Natural Disposal System to Kill Cancer-Causing Proteins", "Posted: August 31, 2020", with the reuse note "please credit the National Cancer Institute as the source". The page links `protac-infographic-desktop.jpg`. |
| T | (Title) PROTACs "kill" cancer-causing proteins | Supported (simplified) | PMID 32404196 | The source says "targeted protein degradation". "Kill" is loose wording for degrading a protein, and the infographic's own body text says "degrade". |
| D1 | (Description, §1) Cells dispose of proteins that are misfolded, mutated, or no longer needed | Supported (simplified) | NCI Dictionary, [proteasome inhibitor](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/proteasome-inhibitor) | "A proteasome is a large protein complex that helps destroy other cellular proteins when they are no longer needed." **"Misfolded, mutated" is Not found** in fetched sources. |
| D2 | (§1) E3 ubiquitin ligases tag proteins with ubiquitin | Supported | PMID 34131295 (review); PMID 32404196 | "PROTACs form a ternary complex with a hijacked E3 ubiquitin ligase and a target protein, leading to polyubiquitination" (34131295) |
| D3 | (§1) A chain of ubiquitin tags directs the protein to the proteasome | Supported | NCBI Gene [7314](https://www.ncbi.nlm.nih.gov/gene/7314) (UBB); PMID 34131295 | "Ubiquitin has a major role in targeting cellular proteins for degradation by the 26S proteosome" (NCBI Gene); "polyubiquitination and degradation of the target protein" (34131295) |
| D4 | (§2) Abnormal proteins can drive uncontrolled growth, leading to cancer | Supported (simplified) | NCI Dictionary, [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene) | an oncogene arises when a proto-oncogene "becomes more active than normal … Oncogenes may cause normal cells to become cancer cells". The source frames this in terms of genes, not proteins. |
| D5 | (§3) A PROTAC is a small-molecule drug with two binding regions | Supported | PMID 32404196 | "A bifunctional PROTAC molecule consists of a ligand (mostly small-molecule inhibitor) of the protein of interest (POI) and a covalently linked ligand of an E3 ubiquitin ligase" |
| D6 | (§3) One end binds the cancer protein, the other binds E3 and starts tagging | Supported | PMID 32404196; PMID 34131295 | as D2 and D5 |
| D7 | (§3) The proteasome degrades the tagged protein | Supported | PMID 32404196 | "subjected to proteasome-mediated degradation" |

### Visual problems reported in the description
- Section 3 steps are out of reading order (3, then 1, then 2).
- The large gray arrow from Section 1 crosses into Section 3, so it's unclear which process the proteasome belongs to.
- The ligase is called "E3 ubiquitin ligase" in one place and "E3 ligase" in another. The singular label "Ubiquitin tag" points to four blobs.
- The faded structures hide the PROTAC contact points. The proteasome is drawn as a solid mass with no chamber, and the "Human cell" is cut off.
- The image is a low-resolution JPG (870 × 1166), and its fine print is blurred.
- The title says "kill", while the body says "degrade" or "disposal".

**Figure verdict: Needs review** (caption too brief to compare; one sub-claim Not found; visual and layout problems). Because this is NCI's own image, changes to the artwork may be limited by the reuse terms. Fixes would mainly go in the caption, for example by summarizing the mechanism, or by using a higher-resolution version from the cancer.gov page.

---

## Chapter-level notes (from the inventory)

- **No figure is referred to in the text.** All 6 figures are unreferenced, and the only "Figure" strings in the chapter are the caption labels.
- **Figure numbers can be mistaken for section numbers.** Figure 7.8.1 sits in section 7.8.1.2, and Figure 7.8.3 sits in 7.8.3.1.
- **Image filenames don't match figure numbers** (`7-7-4-2a/b`, `7-7-6-1` are left over from an older layout). This doesn't affect rendering.
- **There is no `7-7-2-2` file**, and section 7.7.2.2 (HDACi) has no figure. No such file was ever committed. Worth asking the authors whether one was planned.
- **Only Figure 7.8.3 has a source line (NCI).** Figures 7.3.1, 7.7.1, 7.7.2, 7.8.1 and 7.8.2 have no credit or source, so their provenance and licensing are unknown. This report checked their content, not their origin.
- **Alt text for 7.8.3** is a shortened caption title.
- **Merge `dba47eb` lost no figures.** The PROTAC figure moved from page 7 to page 8. The other five figures were added later, in commit `8a6603d` (2026-08-09).
- **Cross-figure (this report):** Figures 7.7.2, 7.8.1 and 7.8.2 all draw DNA that switches from a single line to a double helix, and their legends and labels follow similar conventions. They likely come from one source or tool, so a single redraw pass could fix the common problems.

---

## Method limits

### General limits
- **Abstracts only for PubMed.** Every PubMed verdict rests on the abstract text returned by NCBI E-utilities `efetch`. No full texts were read, so claims that a review supports only in its body (for example, the N-5 chemistry or PD-L1 on macrophages and DCs) show as **Not found**, not Contradicted.
- **Review status** is based on PubMed's Publication Type field ("Review"). Every PubMed search added `AND review[pt]`.
- **NCI Dictionary pages render through JavaScript.** Fetching the `/def/` pages directly returned HTTP 200 but only a page shell with no definition text. Definitions were read from NCI's public glossary API (`webapis.cancer.gov/glossary/v1/…`, Cancer.gov/Patient/en), which serves the same Dictionary of Cancer Terms, and each is cited with its `/def/<prettyUrlName>` URL. The NCI Dictionary has **no entries** for nucleosome, linker DNA, BET, bromodomain, BRD4, PROTAC, ubiquitin, E3 ligase, or S-adenosylmethionine.
- **NCBI Bookshelf could not be reached.** All attempts returned a reCAPTCHA "Checking your browser" page instead of the content, so no Bookshelf source was used. The planned source, Alberts *Molecular Biology of the Cell*, NBK26834 (chromatin), was replaced by PubMed reviews.
- **NCI Visuals Online** (`visualsonline.cancer.gov`, the image's catalog entry) could not be reached (curl exit 6: host could not be resolved).
- **The NCI Drug Dictionary** was not queried, so the synonym EPZ-6438 stayed Not found.
- **The one web search** was used only to find the cancer.gov PROTAC page URL. Its summary text was not used for any verdict.
- Images were not re-examined. All statements about what a figure shows come from the blind descriptions.

### Access log

**Local files read**
- `Chapter_7_figures_inventory.md`, `Chapter_7_figures_blind_descriptions.md` (read only, not edited)

**Web search (1)**
1. `cancer.gov PROTAC infographic "How PROTACs Use Our Cells' Natural Disposal System"`, limited to cancer.gov. Returned the URLs for the cancer.gov infographic page and its Visuals Online entry.

**cancer.gov: fetched**
- `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/{nucleosome, histone, chromatin, linker-dna, azacitidine, decitabine, dna-methyltransferase-inhibitor, hypomethylation, tumor-suppressor-gene, tazemetostat-hydrobromide, tazemetostat, ezh2, histone-methyltransferase-inhibitor, bet-inhibitor, bromodomain, brd4, myc-gene, pd-l1, pd-1, cytotoxic-t-cell, protac, proteasome, ubiquitin, e3-ubiquitin-ligase, s-adenosylmethionine, epigenetic-reader}`: all HTTP 200, but 25 of the 26 were identical JavaScript page shells with no definition text.
- `https://webapis.cancer.gov/glossary/v1/Terms/search/Cancer.gov/Patient/en/<term>?matchType=Begins|Contains`, queried for: nucleosome, histone, chromatin, azacitidine (Begins); then histone, chromatin, linker, nucleosome, azacitidine, decitabine, DNA methyltransferase, hypomethyl, tumor suppressor, tazemetostat, EZH2, histone methyltransferase, BET, bromodomain, BRD4, MYC, PD-L1, PD-1, cytotoxic T, PROTAC, proteolysis, proteasome, ubiquitin, E3, epigenetic, methylation, S-adenosyl, follicular lymphoma, epithelioid sarcoma, macrophage, dendritic cell, oncogene, immune checkpoint (Contains).
- `https://www.cancer.gov/research/leading-progress/scientific-topics/protac-infographic`: HTTP 200, text read.

**cancer.gov: could not reach**
- `https://visualsonline.cancer.gov/details.cfm?imageid=12593`: host not resolved (two attempts).

**NCBI Gene (E-utilities)**
- `esearch db=gene term=EZH2[sym] AND human[orgn]` gave ID 2146.
- `esummary db=gene id=2146,23476,4609,1786,29126,5133,7314` returned summaries for EZH2, BRD4, MYC, DNMT1, CD274, PDCD1 and UBB.

**NCBI Bookshelf: could not reach**
- `https://www.ncbi.nlm.nih.gov/books/NBK26834/` (curl, plus `?report=reader` and `?report=printable` with a browser user agent) returned a reCAPTCHA page each time.
- The same URL fetched through WebFetch also returned the reCAPTCHA page.

**PubMed `esearch` queries** (all with `AND review[pt]`, sorted by relevance; "0" = no results)
1. nucleosome core particle histone octamer linker histone H1 structure
2. azacitidine decitabine mechanism of action DNMT trapping (0)
3. tazemetostat EZH2 inhibitor
4. JQ1 BRD4 bromodomain MYC
5. BET inhibitor PD-L1 immunotherapy
6. PROTAC proteolysis targeting chimera E3 ligase ubiquitin proteasome
7. azacitidine decitabine DNA methyltransferase mechanism
8. 5-azacytidine nitrogen position 5 covalent DNMT (0)
9. nucleosome histone octamer H2A H2B H3 H4 147 base pairs
10. BET bromodomain inhibitors PD-L1 macrophages dendritic cells (0)
11. BRD4 PD-L1 CD274 transcription BET inhibition antitumor immunity (0)
12. BET inhibitors acetylated lysine bromodomain competitive displacement chromatin (0)
13. histones positively charged lysine arginine DNA phosphate backbone nucleosome (0)
14. linker histone H1 chromatosome nucleosome entry exit (0)
15. azacitidine DNMT1 covalent trapping degradation (0)
16. azacitidine RNA incorporation decitabine DNA
17. JQ1 displaces BRD4 from chromatin acetyl-lysine (0)
18. BET inhibitors tumor immunity PD-L1
19. BRD4 PD-L1
20. JQ1 PD-L1
21. BET bromodomain inhibitor immune checkpoint
22. histone tails positively charged DNA nucleosome review
23. linker histone H1 chromatin compaction
24. decitabine DNMT1 covalent adduct degradation (0)
25. 5-azacytidine mechanism DNA methyltransferase covalent complex (0)
26. BET bromodomain inhibitors mechanism acetylated lysine pocket (0)
27. BRD4 bromodomain acetylated histone transcription elongation P-TEFb
28. PROTAC ternary complex ubiquitination
29. JQ1 bromodomain acetyl-lysine binding pocket competitive (0)
30. BET proteins PD-L1 transcription tumor macrophages dendritic cells (0)
31. histone basic proteins DNA electrostatic nucleosome
32. core histones lysine arginine DNA binding (0)
33. azanucleosides nitrogen position 5 pyrimidine ring methyltransferase covalent (0)
34. azacytosine ring nitrogen C5 DNMT covalently trapped (0)
35. BET inhibitors displace BRD4 chromatin
36. JQ1 acetyl-lysine mimetic bromodomain (0)
37. negatively charged DNA positively charged histones
38. BET inhibition PD-L1 expression tumor-associated macrophages dendritic cells (0)

Each query that returned results was followed by an `esummary` call for titles and publication types.

**PubMed `efetch` (abstracts read)**
- Batch 1: 18425818, 16015507, 19645665, 39694694, 16836980, 35952957, 10651241, 32166598, 38520556, 26845405, 32723346, 25452384, 32693114, 32404196, 31955850
- Batch 2: 37345219, 42925407, 25566693, 28838216, 41583469, 30223929, 37554207, 41083022, 41335282, 41074426, 42787872
- Batch 3: 30710748, 36659983, 26455956, 27250788, 33462181, 27290915, 34131295, 18058245, 14643295, 16506092
- Batch 4: 19273263, 20095972, 39983411, 34439792

**PubMed reviews cited in this report:** 10651241, 16015507, 16836980, 18425818, 19645665, 25452384, 25566693, 26455956, 26845405, 27250788, 27290915, 30223929, 31955850, 32166598, 32404196, 32693114, 32723346, 34131295, 34439792, 35952957, 37554207, 38520556, 39983411, 41083022, 41583469, 42787872, 42925407.

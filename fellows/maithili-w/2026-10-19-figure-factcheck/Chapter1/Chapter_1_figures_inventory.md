Chapter 1 has **7 figures**, all in sections 1.1–1.4. All 7 image files exist under `public/`. No other chapter uses these paths. The biggest finding is that **the chapter text never refers to any of its figures**. I didn't change any files.

## Figure inventory

**Figure 1.1.1** — [1_Introduction_to_Cells.mdx:18](content/docs/Chapter1/1_Introduction_to_Cells.mdx#L18), section "Introduction" (end of page)
- Path: `/images/1-1.png` → `public/images/1-1.png` ✅ (6.5 MB)
- Caption: *"Structural Comparison of Prokaryotic and Eukaryotic Cells: Prokaryotic cells lack a membrane-bound nucleus and cytoplasmic organelles; genetic material is located in a nucleoid region. Eukaryotic cells contain a membrane-bound nucleus, cytoplasmic organelles (including mitochondria and endoplasmic reticulum), and a cytoskeleton. All cancer biology discussed in subsequent sections occurs within the eukaryotic cellular architecture shown at right."*
- Text references: none

**Figure 1.2.1** — [2_Cellular_Organelles_and_Their_Functions.mdx:9](content/docs/Chapter1/2_Cellular_Organelles_and_Their_Functions.mdx#L9), page intro, before 1.2.1 Nucleus
- Path: `/images/1-2.jpg` → `public/images/1-2.jpg` ✅
- Caption: *"A generalized cell structure: consisting of three parts: the cell membrane, the nucleus, and, between the two, the cytoplasm. Within the cytoplasm lie intricate arrangements of fine fibers and hundreds or even thousands of miniscule but distinct structures called organelles. Source: NIH NCI SEER training modules"*
- Text references: none

**Figure 1.2.2** — [2_Cellular_Organelles_and_Their_Functions.mdx:20](content/docs/Chapter1/2_Cellular_Organelles_and_Their_Functions.mdx#L20), section 1.2.1 Nucleus
- Path: `/images/1-2-2.jpg` → `public/images/1-2-2.jpg` ✅
- Caption: *"Normal Cell: A histological slide of a normal cell. The cell membrane, nucleus and the nucleolus are all distinguishable. Source: National Cancer Institute"*
- Text references: none

**Figure 1.3.1** — [3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx:10](content/docs/Chapter1/3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx#L10), page intro, before 1.3.1 Phases of the Cell Cycle
- Path: `/images/1-3.png` → `public/images/1-3.png` ✅ (4.9 MB)
- Caption: *"The Four Phases of the Eukaryotic Cell Cycle: The four phases of the eukaryotic cell cycle in a representative rapidly-proliferating human cell (total cycle time: 24 hours). G1 (gap 1, ~11 hours): cell growth and metabolic activity; no DNA replication. S phase (synthesis, ~8 hours): DNA replication. G2 (gap 2, ~4 hours): continued cell growth and protein synthesis in preparation for division. M phase (mitosis, ~1 hour): chromosome separation and cytokinesis. Interphase (G1 + S + G2) accounts for approximately 95% of total cycle time. Checkpoints at the G1/S and G2/M transitions are major regulatory control points discussed in section 1.3.2."*
- Text references: none

**Figure 1.3.2** — [3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx:31](content/docs/Chapter1/3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx#L31), section 1.3.2 Regulation of the Cell Cycle
- Path: `/images/1-3-2.png` → `public/images/1-3-2.png` ✅ (3.2 MB)
- Caption: *"The G1 DNA Damage Checkpoint: DNA damage activates p53, a transcription factor that upregulates expression of p21, a cyclin-dependent kinase inhibitor (CKI). p21 binds and inhibits G1/S-Cdk and S-Cdk complexes, blocking entry into S phase and halting cell cycle progression until damage is repaired. Loss-of-function mutations in p53 — present in approximately half of human cancers — disable this checkpoint, allowing cells with damaged DNA to continue dividing."*
- Text references: none

**Figure 1.4.1** — [4_DNA_RNA_and_Protein_Synthesis.mdx:8](content/docs/Chapter1/4_DNA_RNA_and_Protein_Synthesis.mdx#L8), top of page, before 1.4.1 DNA Structure and Organization
- Path: `/images/1-4.jpg` → `public/images/1-4.jpg` ✅
- Caption: *"Protein synthesis: Genes contain information to make proteins, and proteins control many important functions like cell growth. Genetic mutations can change how proteins function. Some types of genetic mutations change proteins in ways that cause healthy cells to become cancerous. Soruce: National Cancer Institute (NCI)"*
- Text references: none

**Figure 1.4.2** — [4_DNA_RNA_and_Protein_Synthesis.mdx:20](content/docs/Chapter1/4_DNA_RNA_and_Protein_Synthesis.mdx#L20), section 1.4.1 DNA Structure and Organization
- Path: `/images/1-4-1.png` → `public/images/1-4-1.png` ✅ (4.1 MB)
- Caption: *"DNA Packaging — From Double Helix to Chromosome: Hierarchical packaging of DNA in eukaryotic cells. The DNA double helix (diameter: ~2 nm) wraps around octamers of histone proteins to form nucleosomes, each incorporating 146–147 base pairs of DNA. Nucleosome arrays coil into chromatin fibers, which are further condensed into the compact chromosomes visible during mitosis. This packaging reduces the total 2-meter length of genomic DNA per cell to fit within the ~6 μm nucleus. Acetylation and methylation of histone tails regulate chromatin accessibility and gene expression; dysregulation of these marks is a common epigenetic mechanism in cancer."*
- Text references: none

Sections 1.5–1.9 have no figures. The chapter also has two videos and two tables that aren't figures:
- **Video 1.4.1**: `/videos/1-4-4.mp4` and `.vtt`, both exist ([line 50](content/docs/Chapter1/4_DNA_RNA_and_Protein_Synthesis.mdx#L50)).
- **Video 1.7.1**: `/videos/1-7-1.mp4` and `.vtt`, both exist ([line 29](content/docs/Chapter1/7_Cell_Death_Apoptosis_and_Necrosis.mdx#L29)).
- **Tables 1.2.1 and 1.7.1.**

None of these four is referred to in the text either.

## Flags

**Numbering gaps:** none. Each section that has figures numbers them 1, 2 in order.

**Duplicate figure numbers:** none.

**Text references to figures that don't exist:** none. The text only cross-references sections ("Section 1.8", "section 1.3.2"), never figures.

**Figures never referred to in the text:** all 7. Every figure, both videos and both tables are unreferenced.

**Repeated or near-duplicate captions:** no two captions match each other. Three captions mostly repeat the body text next to them:
- **1.3.1** repeats the phase timings (11/8/4/1 h) and the "95% in interphase" figure from [lines 14–18](content/docs/Chapter1/3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx#L14-L18).
- **1.3.2** restates the p53 → p21 → CDK inhibition paragraph at [line 26](content/docs/Chapter1/3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx#L26).
- **1.4.2** repeats the 2 nm diameter, 146–147 bp and 2 m length from [lines 13–15](content/docs/Chapter1/4_DNA_RNA_and_Protein_Synthesis.mdx#L13-L15).

**Other issues:**
- **File names don't match figure numbers.** Figure 1.4.2 uses `1-4-1.png`, while Figure 1.4.1 uses `1-4.jpg`. First figures alternate between `1-N` and `1-N-1` naming, and Video 1.4.1 is named `1-4-4.mp4` after its section number.
- **Typos:** "Soruce" in 1.4.1, and "miniscule" (should be "minuscule") in 1.2.1.
- **Formatting:**
  - 1.2.2 is missing a space ("1.2.2:Normal Cell").
  - 1.2.1, 1.2.2 and 1.4.1 have a stray leading space inside `<strong>`.
  - 1.2.1's description starts in lowercase ("consisting of…").
- **Sources:** 1.1.1, 1.3.1, 1.3.2 and 1.4.2 have no source line. The other three do.
- **Inconsistent numbers:** caption 1.3.2 says p53 is mutated in "approximately half" of cancers, but the text at [line 41](content/docs/Chapter1/3_The_Cell_Cycle_Growth_Division_and_Regulation.mdx#L41) says "more than 50%".
- **"Shown at right":** caption 1.1.1 assumes a left/right layout. I didn't open the image to confirm it has one.
- **Alt text:** Figure 1.4.2's alt text ("Hierarchical Packaging of DNA…") differs from its caption title.

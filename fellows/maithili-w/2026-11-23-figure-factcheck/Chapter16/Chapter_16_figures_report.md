# Chapter 16 — Figure Fact-Check Report

- **Date:** 2026-11-22
- **Inputs:** `Chapter_16_figures_inventory.md` (captions, consistency findings) and `Chapter_16_figures_blind_descriptions.md` (image descriptions written without seeing the captions). Neither file was edited.
- **Repo checked:** `medhavi-cancer`, `main` @ `c88475d`. The 19 image files in `figures/Chapter16/images/` were confirmed by SHA-1 to be byte-identical to `public/images/` in that commit, so the blind descriptions describe the files the site actually serves.
- **Sources allowed:** cancer.gov (incl. the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles. See **Method limits** for what was reachable and what was not.

## Headline finding

**Four captions are attached to the wrong image file.** The inventory could not catch this, because it read only the `.mdx` source. Comparing the blind descriptions to the captions shows that four figures in sections 16.4–16.6 are cross-wired: each caption's correct image is present in the repo, but wired to a different caption.

| Figure | Caption | Image it points to | What that image actually shows | Image the caption describes |
|---|---|---|---|---|
| 16.4.3 | Dendritic Cell Engulfing T Cell | `16-3-3.jpg` | CAR T-cell therapy infographic | `16-5-2.jpg` |
| 16.5.3 | Spheroids Cultured Under Hypoxia | `16-4-3.jpg` | A monoclonal antibody bridging a cancer cell and a T cell | `16-5-3.jpg` |
| 16.6.1 | Monoclonal Antibodies (2nd of 2 images) | `16-5-2.jpg` | A 3-D render of a ruffled cell with an open protrusion | `16-4-3.jpg` |
| 16.6.3 | CAR T-Cell Therapy | `16-5-3.jpg` | A fluorescence spheroid, blue nuclei, green rim | `16-3-3.jpg` |

The four files form a single closed rotation, so re-pointing the four `<img>` tags fixes all four figures with no new images needed. The assignment of `16-5-2.jpg` to the dendritic-cell caption is the one inference in the set: the render matches "artist's model of a dendritic cell engulfing an HIV-infected T cell," but no allowed source could be reached to confirm it (NCI Visuals Online no longer exists — see Method limits). The other three are unambiguous from their printed text.

Together with the already-known broken link at Figure 16.4.2, **5 of the chapter's 18 figures currently display the wrong image or no image at all.**

---

## Summary table

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 16.1.1 How Does the Immune System Interact with Cancer? | **Pass** | Caption text is verbatim NCI; ATTACK/EVADE panels match. Only 1 of 2 immune cells is labeled per panel (minor). | cancer.gov What Is Cancer |
| 16.2.1 Anti-Tumor Immune Response | **Needs review** | Caption lists CD31 as a cytotoxic T-cell marker; CD31 is an endothelial marker, and the image's blue channel is a vessel mesh. Provenance unverifiable. | NCBI Gene 5175 (PECAM1), 925, 916; NCI /def/cytotoxic-t-cell |
| 16.2.2 Cancer Immunotherapy | **Needs review** | Science supported, but credit line and subject ID could not be verified from any allowed source; nanovaccine claims only partly matched in reviews. | PMID 42999844; NCI /def/neoantigen |
| 16.2.3 MHC Class I Loss / NK "Missing Self" | **Needs review** | Image legend contradicts panel 3 (legend says allele B lost; drawing loses allele A). "MHC downregulation escape" is not the literature's term; the "retains enough MHC to avoid NK" rationale not found in any review. | PMC5138279; PMID 32335915; PMID 12039519; PMID 39766811; PMID 28040849 |
| 16.2.4 T-Cell Trafficking Impairment | **Needs review** | FasL is expressed by tumor *endothelial* cells, not shown as such; image draws FasL unattached to any cell. Protease source overstated as tumor-derived. | PMID 39325128; PMID 31482487; PMID 32547545; NCBI Gene 2833 |
| 16.2.5 T-Cell Exhaustion | **Needs review** | All claims supported or simplified, but the receptor key shows 5 unlabeled icons for 6 named receptors — the legend cannot be read. | PMID 26205583; PMID 42220497 |
| 16.4.1 Killer T Cells Surround a Cancer Cell | **Needs review** | Mechanism supported and image matches caption; the NCI credit line could not be verified from any reachable allowed source. | PMID 17975553; PMID 25998963 |
| 16.4.2 T-Cell Activation — Two-Signal Model | **Needs review** | **Broken image link** (`/images/16-4-3.png` does not exist). Intended image `16-4-2.png` matches the caption; "MHC Class I" label fits only a CD8 T cell. | PMID 11375068; PMID 21603204; PMID 31927332; NCBI Gene 940/941/942 |
| 16.4.3 Dendritic Cell Engulfing T Cell | **Needs review** | **Wrong image**: points to the CAR T-cell therapy infographic. Caption science is supported. | NCI /def/dendritic-cell; PMID 41236866; PMID 20109736 |
| 16.5.1 AICD and the "Fas Counter-Attack" | **Needs review** | Tumor "Fas counter-attack" is contested in the reviews; image colors and arrow symbols are internally inconsistent. | PMID 15251123; PMID 15889255; PMID 30406374; PMID 27729910; PMID 35401556 |
| 16.5.2 TRAIL Pathway and Resistance | **Needs review** | DcR1 is drawn with a full intracellular segment; no source gives it a cytoplasmic domain. Grammar error in figure text. | NCBI Gene 8794/8793/8797/8795/8743; PMID 42653075; PMID 31083589 |
| 16.5.3 Spheroids Cultured Under Hypoxia | **Needs review** | **Wrong image**: points to a monoclonal-antibody diagram. Caption science supported (simplified); credit unverifiable. | PMID 35158804; PMID 32751958; NCI /def/hypoxia |
| 16.5.4 Immune Checkpoint Inhibitor (PD-1) | **Needs review** | Caption is verbatim NCI but carries no source line; both antibodies in the image bind by the Fc stem instead of their arms. | cancer.gov checkpoint-inhibitors; NCI /def/pd-l1; PMID 27784777; PMID 38740967 |
| 16.5.5 Immune Checkpoint Inhibitor (CTLA-4) | **Needs review** | "anti-CTLA antibody" should read "anti-CTLA-4"; no source line; CD28–B7-1 shown bound in the *inactive* panel and separated in the *active* one. | NCI /def/ctla-4; /def/b7-1; PMID 26870040 |
| 16.6.1 Monoclonal Antibodies (2 images) | **Needs review** | **Wrong second image**: `16-5-2.jpg` shows no antibody. `16-5-1.gif` matches the caption and NCI text exactly. | cancer.gov monoclonal-antibodies; NCI /def/monoclonal-antibody; /def/antigen |
| 16.6.2 Anatomy of a CAR | **Needs review** | "(Visual 12)" is a leftover internal cross-reference in the figure; hinge/transmembrane label sits on the extracellular bead chain; scFv drawn as two chains. | PMID 27163336; PMID 38740967; NCI /def/chimeric-antigen-receptor |
| 16.6.3 CAR T-Cell Therapy | **Needs review** | **Wrong image**: points to a fluorescence spheroid. Caption science is fully supported by NCI. | NCI /def/car-t-cell-therapy; cancer.gov car-t-cells; cancer.gov t-cell-transfer-therapy |
| 16.6.4 Bispecific T-Cell Engager (BiTE) | **Needs review** | Two contradicted claims: a BiTE is a targeted-therapy protein, not a *cellular* immunotherapy; and CD19 is tumor-*associated*, not tumor-specific. | NCI /def/bispecific-t-cell-engager; /def/blinatumomab; PMID 25367186; PMID 28182247; PMID 34039409 |

**Totals:** Pass 1 · Pass (simplified) 0 · Needs review 17.

Most "Needs review" verdicts are not science errors. Nine rest wholly or partly on unverifiable NCI credit lines and on internal drawing problems. The genuinely substantive corrections are in 16.2.1, 16.2.3, 16.2.4, 16.5.2 and 16.6.4, plus the five broken or mis-wired images.

---

## Per-figure detail

Each entry lists the caption's claims against the blind description, then the fact-check. "Shown / not shown / conflicting" refers only to whether the description contains the claim — a caption may legitimately say more than its image depicts.

### Figure 16.1.1 — How Does the Immune System Interact with Cancer? (`16-0-1.jpg`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Immune cells can detect and attack cancer cells | **Shown** — ATTACK panel; blue immune cells on the cancer cell, contact points darkened |
| Some cancer cells avoid detection or thwart an attack | **Shown** — EVADE panel; immune cells float apart, touching nothing |
| Some treatments help the immune system detect and kill cancer | **Not shown** — no treatment element in the image (caption extends past the figure; acceptable) |
| Source: NCI | **Not shown** — the description records no credit line in the image |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Detect and attack | Supported | https://www.cancer.gov/about-cancer/understanding/what-is-cancer | "Immune system cells can detect and attack cancer cells." |
| Avoid/thwart | Supported | same | "But some cancer cells can avoid detection or thwart an attack." |
| Treatments help | Supported | same | "Some cancer treatments can help the immune system better detect and kill cancer cells." |
| NCI provenance | Supported | same page; image file `.../2025-07/6%20what%20is%20cancer.jpg` | The infographic on that page carries the same title and ATTACK/EVADE panels. |

The caption is NCI's own wording, copied from the **"What Is Cancer?"** page, not from the immunotherapy page (which does not carry this infographic). If a page citation is wanted, that is the one.

**Verdict: Pass.** Only blemish: in each panel one of the two immune cells is unlabeled. Cosmetic, not an error.

---

### Figure 16.2.1 — Anti-Tumor Immune Response (`16-1-0.jpg`)

**Caption vs description — Conflict.**

| Claim | In description |
|---|---|
| 3-D visualization of the tumor microenvironment | **Shown** — 3-D rendered fluorescence volume with perspective grid and axis ticks |
| Transparent tumor tomography, single-cell resolution | **Not shown** — no way to tell the technique from the image |
| Mouse model of HER2-positive breast cancer | **Not shown** — no annotation |
| Cytotoxic T cells: CD3 yellow, CD8 red, CD31 blue | **Conflicting** — no legend in the image; the blue channel is "a dense mesh of blue, branching, vessel-like strands," which reads as vasculature, not T cells |
| Attacking the tumor after radiation + PD-L1 blockade | **Not shown** — no treatment or time information |
| Credit: Steve Seung-Young Lee / NCI | **Not shown** |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| CD31 is a cytotoxic T-cell marker (as the caption's grouping implies) | **Contradicted** | NCBI Gene 5175 (PECAM1), https://www.ncbi.nlm.nih.gov/gene/5175 | The protein "makes up a large portion of endothelial cell intercellular junctions." (Aliases include CD31.) |
| CD8 marks cytotoxic T cells | Supported | NCBI Gene 925 (CD8A), https://www.ncbi.nlm.nih.gov/gene/925 | "a cell surface glycoprotein found on most cytotoxic T lymphocytes" |
| CD3 is a T-cell marker | Supported | NCBI Gene 916 (CD3E), https://www.ncbi.nlm.nih.gov/gene/916 | "forms the T-cell receptor-CD3 complex" |
| Cytotoxic T cells kill tumor cells | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytotoxic-t-cell | "A type of immune cell that can kill certain cells, including foreign cells, cancer cells…" |
| Technique, HER2 model, treatment, credit | **Not found** | — | No reachable allowed source carries this image's page. |

**The substantive error:** the caption reads "cytotoxic T cells (CD3 in yellow; CD8 in red; CD31 in blue)", which places CD31 inside the parenthetical list of T-cell markers. CD31/PECAM1 is an endothelial junction protein, and the blue channel in the image is a branching vessel network — exactly what CD31 would stain. Suggested fix: "cytotoxic T cells (CD3 in yellow, CD8 in red) attacking the tumor, with blood vessels (CD31) in blue." (NCBI notes CD31 also appears on platelets, monocytes, neutrophils and some T cells, so the marker is not purely endothelial — but it is not a cytotoxic T-cell marker, and the image's blue is clearly vasculature.)

**Verdict: Needs review.** A marker is mis-assigned; provenance is unverifiable; the image has no legend and its axis title is cut off at the edge.

---

### Figure 16.2.2 — Cancer Immunotherapy (`16-1-1.jpg`)

**Caption vs description — Match (with a color wording difference).**

| Claim | In description |
|---|---|
| Pseudo-colored scanning electron micrograph | **Shown** — "false-colored scanning-electron-micrograph-style image" |
| Oral squamous cancer cell (white) | **Shown as grey** — "a large grey cell with a rough, folded surface." Grey vs white is a rendering/description difference, not a conflict. The cell type is not identifiable from the image. |
| Two cytotoxic T cells (red) attacking it | **Shown** — "two small, round, red-colored cells … sit stacked against the right side … touching it" |
| Nanomedicine, personalized vaccines, neoantigens in nanoparticles, T-cell expansion | **Not shown** — none of this is in the image |
| Credit: Rita Elena Serda / NCI | **Not shown** — image has no text at all |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Neoantigen definition | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/neoantigen | "A new protein that forms on cancer cells when certain mutations occur in tumor DNA." |
| Nanoparticle cancer vaccines with immune stimulants expand cytotoxic T cells | Supported (simplified) | PMID 42999844 (Int J Nanomedicine 2026, review) | Nanoparticle platforms "co-deliver immunostimulatory adjuvants"; names "neoantigen- and autologous cell-based nanovaccines" and "cytotoxic T-cell activation." |
| Credit, cell type, specific nanomedicine program | **Not found** | — | No cancer.gov page naming Serda or this micrograph was reachable. |

The nanovaccine sentence is a reasonable textbook compression; the fetched review does not lay out the exact sequence (load patient-derived neoantigens → add stimulants → expand tumor-specific CTLs) in one place.

**Verdict: Needs review** — provenance unverified. Caption and image agree; no visual problems beyond the absence of a scale bar and labels.

---

### Figure 16.2.3 — MHC Class I Loss and the NK "Missing Self" Paradox (`16-2-3.png`)

**Caption vs description — Conflict (internal to the image).**

| Claim | In description |
|---|---|
| Normal MHC I → recognized and killed by CD8+ CTLs | **Shown** — panel 1: CTL engages a blue MHC molecule; blue arrow to a fragmented cell |
| Complete MHC I loss → invisible to CTLs, killed by NK via "missing self" | **Shown** — panel 2: bare tumor cell, unbound CTL receptor, NK cell connected, green arrow to a fragmented cell |
| Selective allele loss → evades allele-restricted CTL clones | **Shown** — panel 3: six dashed boxes with red X on stalks; CTL contacts nothing |
| …while retaining enough MHC I to avoid NK recognition; cell survives | **Shown** — panel 3: NK cell unbound; yellow arrow to an intact cell |
| Termed "MHC downregulation escape" | **Shown** — printed in the panel 3 header |
| — | **Conflicting (image-internal):** the legend defines the red-X symbol as "MHC Class I Allele B (lost)", but panel 3 keeps the grey (allele B) receptors and drops all the blue (allele A) ones. As drawn, allele A is the one lost. |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Normal MHC I → CTL recognition and killing | Supported | PMC5138279, Garrido et al., *Curr Opin Immunol* 2016 (review) | "MHC-I expression on cancer cells is required for detection and destruction by T-cells." |
| Complete loss → NK killing via missing self | Supported (simplified) | PMID 32335915, *Br J Pharmacol* 2020 (IUPHAR Review 28) | NK cells act "by sensing the absence of major histocompatibility complex class I (MHC-I) on target cells"; tumor cells losing HLA-I become "susceptible to NK-mediated cell lysis." |
| Selective allele loss evades allele-restricted CTLs | Supported | PMID 12039519, *Hum Immunol* 2002 (review) | "loss of expression of one locus or one haplotype, or even one specific allele"; "Tumor cells that loose their HLA Class I antigens become less susceptible to lysis by specific T cells." |
| Partial loss retains enough MHC I to avoid NK; **more effective** escape | **Not found** | PMID 32335915 (counter-point) | "the whole NK cell pool to detect the loss of even a single allele on self-cell." No fetched review states the retained-MHC/NK-avoidance rationale or ranks it as more effective. |
| Term "MHC downregulation escape" | **Not found** | PMID 28040849 (*Cancer Immunol Immunother* 2017, review); PMID 39766811 (*Genes* 2024, review) | The literature says "total or partial MHC-I downregulation" and "LOH at chromosome 6, which involves HLA genes (LOH-HLA), leads to the loss of an HLA haplotype"; also "the loss of a particular HLA allele is a factor driving tumor evolution and escape". |

Two corrections follow. First, the panel-3 phenomenon is normally called **HLA class I haplotype or allele loss (LOH-HLA)**; "downregulation" in this literature denotes the *reversible* ("soft") regulatory phenotype, a different mechanism from LOH-driven allele loss. Second, the NK-avoidance rationale should be presented as a proposed advantage, or "more effective" dropped — one review states NK cells can detect loss of even a single allele.

The NK/CTL killing machinery the panels depict is itself supported: PMID 26567364 (*Clin Cancer Res* 2015, review) — "cytotoxic T cells (Tc) and natural killer (NK) cells, are ultimately responsible for killing the cancer cells" by "granule exocytosis (perforin and granzymes)".

**Verdict: Needs review.** Legend contradicts panel 3; terminology does not match the literature; one rationale unsupported. Lesser drawing issues: the unexplained green tether from a receptor-free cell to the NK cell, the merged CTL–MHC structure in panel 1, and the unlabeled red diamond and granule ring.

---

### Figure 16.2.4 — Mechanisms of T-Cell Trafficking Impairment (`16-2-4.png`)

**Caption vs description — Match (with one mechanistic divergence).**

| Claim | In description |
|---|---|
| Tumors downregulate CXCL9/10/11 needed to recruit CD8+ T cells | **Shown** — panel 1, "CXCL9, CXCL10, CXCL11 (reduced)" |
| Chemokines cleaved into fragments acting as receptor antagonists | **Shown** — panel 2, protease + scissors → fragments; "Fragments act as receptor antagonists, blocking T-cell recruitment"; CXCR3 blocked |
| VEGF reduces adhesion molecules on tumor endothelium, impairing extravasation | **Shown** — panel 3, reduced adhesion molecules, blocked T cell at the vessel wall |
| IL-10 and PGE2 induce FasL-mediated apoptosis of infiltrating CD8+ T cells | **Shown** — panel 4; but **the FasL molecule floats free, attached to no cell**, so the figure names no source for FasL |
| These produce the "cold", non-inflamed phenotype of poor checkpoint response | **Partly shown** — central box reads "Poor T-Cell Infiltration → 'Cold' Tumor Phenotype"; the checkpoint-response link is not in the image |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| CXCL9/10/11 are the CXCR3 ligands that recruit CD8+ T cells | Supported | NCBI Gene 2833 (CXCR3), https://www.ncbi.nlm.nih.gov/gene/2833; PMID 32547545, *Front Immunol* 2020 (review) | Gene: "selectivity for three chemokines, termed CXCL9/Mig", "CXCL10/IP10", "CXCL11/I-TAC". Review: "CXCL10 directs the accumulation of CXCR3+ effector T cells, in particular effector CD8+ T cells to the tumor site". |
| Cleavage yields antagonist fragments that block recruitment | Supported (simplified) | PMID 31482487, *Cancer Metastasis Rev* 2019 (review) | "DPP4 removes N-terminal amino acids from all classical CXCR3 ligands"; CXCL10 3–77: "Reduced CXCR3 binding … CXCR3 antagonist"; "Proteolytic inactivation of chemokines leading to an impaired infiltration of immune effector cells". |
| …performed by tumor cells | **Not found** | same review | The review attributes cleavage to proteases of the tumor microenvironment (DPP4/CD26, MMPs, cathepsins) and does not identify tumor cells as the source. |
| VEGF reduces endothelial adhesion molecules, impairing extravasation | Supported | PMID 39325128, *Clin Exp Med* 2024 (review) | VEGF/FGF2 "induce tumor endothelial cells anergy by inhibiting the upregulation of ICAM-1, VCAM-1, and selectins", "not allowing adhesion of immune cells to the endothelium". |
| IL-10 and PGE2 induce FasL-mediated apoptosis of infiltrating CD8+ T cells | Supported, **with the FasL source corrected** | same review | "Tumor endothelial cells express Fas ligand (FasL) involved in T cell apoptosis reducing CD8+ T cells in tumors."; "Pharmacological inhibition of VEGFA, IL-10, and PGE2 results in lower FasL expression on endothelial cells". |
| Cold/non-inflamed tumors respond poorly to checkpoint blockade | Supported | PMID 42549060, *MedComm* 2026 (review) | "Cold tumors … are defined by limited T-cell infiltration, low intrinsic immunogenicity"; "Noninflamed tumors, in contrast, typically require active reprogramming before checkpoint blockade or other T-cell-dependent strategies can yield meaningful responses" |

The mechanism in panel 4 is specific and worth drawing correctly: VEGF-A together with IL-10 and PGE2 induces **FasL on tumor vascular endothelium**, which kills CD8+ T cells as they attempt to enter. The free-floating FasL in the figure leaves this out; attaching it to the vessel endothelium of panel 3 would make panels 3 and 4 one coherent story. Likewise, "tumor cells … enzymatically cleave these chemokines" should become "proteases in the tumor microenvironment (DPP4/CD26, MMPs)". Note also that not every truncation yields an antagonist — the same review records CXCL10 1–73 as retaining chemotactic activity — so "cleave … into fragments that act as receptor antagonists" is a simplification.

**Verdict: Needs review.** Two attributions need correcting, and panel 4 has no grey arrow to the central tumor while panels 1–3 do.

---

### Figure 16.2.5 — T-Cell Exhaustion: Differentiation States (`16-2-5.png`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Exhaustion as a differentiation continuum | **Shown** — four cells left to right joined by arrows |
| Chronic antigen stimulation drives it | **Shown** — italic label on the first arrow |
| Progressive co-expression of PD-1, LAG-3, TIM-3, 2B4, CD160, TIGIT | **Shown** — receptors accumulate across cells 2–4; band 1 lists all six |
| Altered program driven by NFAT, TOX, NR4A1, IRF4 | **Shown** — band 2 |
| Tpex: stem-like self-renewal, residual effector function, primary subset reinvigorated by checkpoint blockade | **Shown** — cell 2 plus green check |
| Intermediate: partial cytolytic capacity | **Shown** — cell 3 plus yellow minus |
| Ttex: most severe impairment, responds poorly to blockade | **Shown** — cell 4 plus red X |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Progressive co-expression of inhibitory receptors | Supported | PMID 26205583, Wherry & Kurachi, *Nat Rev Immunol* 2015 (review) | "co-expression of multiple inhibitory receptors is a cardinal feature"; "the higher the number of inhibitory receptors co-expressed by exhausted T cells, the more severe the exhaustion". TIGIT confirmed in PMID 42220497. |
| NFAT, TOX, NR4A1, IRF4 drive the program | Supported (simplified) | PMID 42220497, *Front Immunol* 2026 (review) | NFAT "preferentially induces exhaustion-associated regulators such as TOX and members of the NR4A family"; "BATF, IRF4, and Blimp-1, further strengthen this differentiated dysfunctional state." |
| Tpex stem-like, primary responders to PD-1 blockade | Supported (simplified) | same | Tpex "are the principal population sustaining responsiveness to PD-1 pathway blockade". |
| Intermediate retains cytolytic capacity | Supported (simplified) | same | "some dysfunctional or intermediate exhausted subsets can still retain residual cytotoxic programs under specific conditions." |
| Ttex most impaired, poor blockade response | Supported | same | "Texterm cells represent the most differentiated end of the exhaustion spectrum"; "PD-1 blockade alone is often insufficient to restore durable antitumor immunity." |
| Continuum framing; effector cells show robust function | Supported | same; PMID 26205583 | "a hierarchically organized and epigenetically constrained developmental continuum"; exhaustion entails "progressive and hierarchical loss of effector functions". |

IRF4 is described as reinforcing the dysfunctional state alongside BATF and Blimp-1 rather than as a core driver on a par with NFAT/TOX/NR4A, and the "intermediate" state is treated as transitional rather than a fixed subset — both are fair textbook compressions.

**Verdict: Needs review** (minor). Every claim holds; the problem is the legend. The receptor key shows five unlabeled icons in four or five colors for six named receptors, so no reader can map a color to a receptor. Either label the icons or drop the key. Arrows 2 and 3 are also unlabeled, and the canvas has large empty margins.

---

### Figure 16.4.1 — Killer T Cells Surround a Cancer Cell (`16-3-2.jpg`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Superresolution image | **Not shown** — resolution is not inferable |
| Killer T cells (green and red) surrounding a cancer cell (blue, center) | **Shown** — central blue cell; three surrounding cells with green ruffled edges, blue interiors, red dot clusters |
| Killer cell attaches and spreads over the target | **Partly shown** — the surrounding cells are irregular and closely apposed; "spreading" cannot be judged from one frame |
| Killing chemicals housed in vesicles (red) | **Shown** — "clusters of red dots … concentrated on the side facing the central cell" |
| Credit: Ritter, Lippincott-Schwartz, Griffiths / NCI | **Not shown** — no text in the image |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Cytotoxic T cells kill via granule contents delivered to the target | Supported | PMID 17975553, *Cell Death Differ* 2008 (review) | "several proteolytic enzymes called granzymes are delivered to the target cell" |
| Vesicles/granules contain the killing machinery | Supported | PMID 25998963, *Nat Rev Immunol* 2015 (review) | "the pore-forming protein perforin and serine protease granzymes" |
| Image credit and superresolution technique | **Not found** | — | NCI Visuals Online (the host of this image's page) no longer resolves; no other allowed page carries the credit. |

**Verdict: Needs review** — solely because the credit line could not be verified from an allowed source. The caption's biology is sound and matches the image. The image has no scale bar or channel legend.

---

### Figure 16.4.2 — T-Cell Activation: The Two-Signal Model (⚠️ broken link; intended file `16-4-2.png`)

**Separate issue — broken image link.** The page points to `/images/16-4-3.png`, which does not exist in `public/images/`, so this figure currently renders nothing. `public/images/16-4-2.png` exists, is referenced nowhere in `content/`, and matches this caption closely (see below), confirming the inventory's reading of the commit timing: the `<img>` src is off by one. Note the collision hazard — `16-4-3.jpg` exists and is a different image (and is itself mis-wired; see Figure 16.5.3). Checked below as the intended image.

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Signal 1: peptide–MHC on an APC engages the TCR complex | **Shown** — "MHC Class I (with peptide)" ↔ "TCR Complex"; box "Signal 1: Peptide-MHC — TCR Engagement" |
| Signal 2: B7 (CD80, CD86) on the APC engages CD28 | **Shown** — "B7 (CD80/CD86)" ↔ "CD28"; box "Signal 2: B7 — CD28 Co-Stimulation" |
| Both required for full proliferation and effector differentiation | **Shown** — left outcome box |
| Signal 1 without Signal 2 induces anergy | **Shown** — right outcome box, B7 greyed, red X on the interaction |
| Anergy helps prevent autoimmune attack by self-reactive T cells | **Not shown** — no autoimmunity element in the image |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Signal 1 = TCR ligation; Signal 2 = co-stimulation from the APC | Supported | PMID 11375068, *Philos Trans R Soc Lond B Biol Sci* 2001 (review) | "requires a first signal provided by T-cell receptor (TCR) ligation and a second signal provided by engagement of co-stimulatory molecules with their respective ligands on antigen-presenting cells." |
| B7 = CD80/CD86 binding CD28 is costimulatory | Supported | NCBI Gene 942 (CD86), https://www.ncbi.nlm.nih.gov/gene/942; Gene 941; Gene 940 | CD86 "is the ligand for two proteins at the cell surface of T cells, CD28 antigen and cytotoxic T-lymphocyte-associated protein 4. Binding of this protein with CD28 antigen is a costimulatory signal." |
| Both signals needed for full activation | Supported | PMID 11375068 | "The coordinated triggering of these two independent signalling systems ensures the full T-cell activation, including proliferation and acquisition of effector function." |
| Signal 1 alone → anergy | Supported | PMID 11375068 | "TCR occupancy in the absence of co-stimulatory signals leads to a sustained loss of antigen responsiveness called clonal anergy". |
| Anergy prevents autoimmunity | Supported | PMID 21603204, *Mechanisms That Regulate Peripheral Immune Responses to Control Organ-Specific Autoimmunity* (review) | "Ligation of TCR on T cells in the absence of CD28 costimulation leads to the development of clonal anergy"; anergy is listed among mechanisms that "control the fate of autoreactive T cells". |
| Image label "MHC Class I (with peptide)" on the APC | Supported (simplified) | PMID 31927332, review on cross-presentation | "specialized antigen presenting cells, such as DCs and macrophages, can present exogenous antigen on MHC-I in a process called cross-presentation." |

The MHC class I label is defensible only if the T cell shown is a CD8 T cell, via cross-presentation. For a generic or helper T cell it should read MHC class II, or "MHC I/II". The figure labels its T cell only "T Cell". The figure also omits that B7 binds CTLA-4 as well — a simplification, not an error.

**Verdict: Needs review** — broken image link (recorded separately above), plus the ambiguous MHC-class label. The intended image otherwise matches the caption well. Minor drawing issue: both outcome arrows emerge from the "Signal 2" box, including the branch labeled "Signal 1 without Signal 2".

---

### Figure 16.4.3 — Dendritic Cell Engulfing T Cell (points to `16-3-3.jpg`)

**Caption vs description — Conflict. The image is not the one the caption describes.** `16-3-3.jpg` is the NCI **"CAR T-CELL THERAPY"** infographic: a five-step circular workflow around a human figure, with the steps "Remove blood from patient to get T cells", "Make CAR T cells in the lab", "Grow millions of CAR T cells", "Infuse CAR T cells into patient", "CAR T cells bind to cancer cells and kill them". It contains no dendritic cell, no engulfment and no FIB-SEM render. Every caption claim is **conflicting** with the displayed image.

The image this caption describes is almost certainly `16-5-2.jpg` (currently wired to Figure 16.6.1): a photorealistic 3-D render of an oblong cell with dense ruffled membrane folds and a bulb-like protrusion whose open tip exposes pink-purple granular material — consistent with an artist's model of a dendritic cell engulfing a T cell. This identification could not be confirmed against an allowed source.

**Fact-check (caption text)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Dendritic cells are antigen-presenting cells | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dendritic-cell | "a type of antigen-presenting cell (APC)" that "boosts immune responses by showing antigens on its surface" |
| They bridge innate and adaptive immunity | Supported | PMID 41236866, *Oncoimmunology* 2025 (review); PMID 20109736, *J Allergy Clin Immunol* 2010 (review) | "serving as a bridge between innate and adaptive immunity" |
| "Essential" antigen-presenting cells | Supported (simplified) | same | The sources do not use "essential"; the emphasis is otherwise consistent. |
| Artist's model from FIB-SEM data; HIV-infected T cell; credit Bliss / Subramaniam | **Not found** | — | No allowed source reachable. The NCI-Frederick library record requires an NIH login; the underlying 2010 PNAS paper is primary research and outside the allowed list. |

**Verdict: Needs review.** Wrong image displayed; credit and subject unverifiable. The inventory's separate observation also stands: an HIV-infected T cell is an odd illustration for a tumor-immunology chapter, and if the image is re-pointed, the caption may deserve a cancer-relevant replacement instead.

---

### Figure 16.5.1 — AICD and the "Fas Counter-Attack" (`16-5-2a.png`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Repeated TCR engagement upregulates FasL on activated T cells | **Partly shown** — left panel labels the cell "Activated T cell (FasL^high)"; the TCR trigger itself is not drawn |
| FasL engages Fas on the same or neighboring T cells | **Shown** — FasL↔Fas binding between two T cells, plus a curved dashed return arrow |
| Caspase-8 activated via the DISC, triggering apoptosis | **Shown** — "Caspase-8 / DISC Activation" (×3) → blebbing, fragmented cells |
| A physiological mechanism to limit T-cell responses | **Shown** — panel header "Normal AICD — T Cell Self-Limitation" |
| Th1 express substantially more FasL than Th2 | **Shown** — info box |
| Many tumors express FasL constitutively and kill Fas+ TILs | **Shown** — right panel, "Tumor cell (FasL^high) / Constitutive expression" → TIL apoptosis |
| Tumor cells resist Fas death via Bcl-2 family proteins | **Shown** — shield and padlock, "Protected by anti-apoptotic Bcl-2 family proteins" |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| AICD via repeated TCR stimulation and FasL | Supported | PMID 27729910, *Fas-Fas Ligand: Checkpoint of T Cell Functions in Multiple Sclerosis* (review) | "activation-induced cell death, a form of apoptosis induced by repeated TCR stimulation, responsible for the peripheral deletion of activated T cells." |
| FasL induced on the activated T cells themselves | Supported | PMID 30406374 (review, abstract) | "triggered by induction of Fas ligand (FasL) expression on T cells themselves and qualifies as an immune checkpoint mechanism" |
| Caspase-8 via DISC | Supported | PMID 27729910; NCBI Gene 355 (FAS), https://www.ncbi.nlm.nih.gov/gene/355 | "recruitment of the adaptor protein Fas-associated death domain (FADD) and binding of procaspase-8, resulting in the formation of the death-inducing signaling complex (DISC)". |
| Physiological limit on T-cell responses | Supported | PMID 30406374 | "a mechanism allowing the contraction of T-cell responses to prevent immunopathology" |
| Th1 express more FasL / are more Fas-sensitive than Th2 | Supported (simplified) | PMID 20156755, *T lymphocyte apoptosis in asthma* (review) | "Th1 lymphocytes are more sensitive to Fas-mediated programed cell death than Th2 cells"; "increased expression of Fas and Fas ligand within Th1 lymphocytes in comparison with Th2 subpopulation." No source quantifies "substantially". |
| Tumor "Fas counter-attack" | Supported (simplified) — **but contested** | PMID 15251123 (review); PMID 15889255, *Tumor counterattack: fact or fiction?* (review, abstract); PMID 30406374 (review, abstract) | Pro: "Tumor cells frequently exhibit de novo expression of Fas ligand"; "preliminary evidence of tumor counterattack in human tumors exists, and CD95L expression can prevent T-cell responses in vitro". Contra: "On the other hand, CD95L-expressing tumors are rapidly rejected and induce inflammation in mice"; and FasL is attributed elsewhere: "Recent evidence indicates that other cells in the tumor microenvironment can express FasL and trigger apoptosis of tumor-infiltrating lymphocytes (TIL), including endothelial cells and myeloid-derived suppressor cells." |
| Tumors resist Fas death via Bcl-2 family proteins | Supported | PMID 35401556, *Escaping Death* (review) | "Overexpression of anti-apoptotic proteins, such as Bcl-2 or Bcl-XL, reduces apoptosis induced by both granule-mediated cytotoxicity and death receptor-mediated cytotoxicity". |

The caption states the Fas counter-attack as settled fact ("Many tumor types exploit this same pathway"). Reviews from 2005 and 2019 describe it as contested — one is titled "Tumor counterattack: fact or fiction?" and sets the in-vitro evidence against the rapid rejection of CD95L-expressing tumors in mice — and the later one attributes FasL in the tumor microenvironment to endothelial cells and myeloid-derived suppressor cells rather than to tumor cells. A hedge ("has been proposed", "reported in many tumor types but debated") would be more accurate. No source supports "constitutive" as a general property. Note also that resistance is not only Bcl-2-mediated: the same review names c-FLIP and death-receptor downregulation.

**Verdict: Needs review.** Overstated certainty on a contested mechanism, plus three drawing inconsistencies: the FasL-high blue cell undergoes DISC activation and dies although no Fas receptor is drawn on it; its death product is colored purple rather than blue; and the protection connector in the right panel mixes an inhibition T-bar with an activation arrowhead.

---

### Figure 16.5.2 — TRAIL Pathway and Tumor Resistance (`16-5-2b.png`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| TRAIL binding DR4 or DR5 triggers the extrinsic apoptotic cascade | **Shown** — TRAIL cluster, curved arrows to DR4/DR5, blue arrow to "Extrinsic Apoptotic Cascade" |
| Resistance 1: Bcl-2/Bcl-xL block the intrinsic mitochondrial pathway downstream | **Shown** — pink box, mitochondrion with a red X, "Blocks intrinsic mitochondrial pathway downstream of death receptor activation" |
| Resistance 2: decoy receptors DcR1/DcR2 bind TRAIL without transducing a signal, sequestering the ligand | **Shown** — green brace, "Decoy Receptors … Binds TRAIL without transducing an apoptotic signal" |
| Resistance 3: the same Bcl-2 proteins also confer Fas resistance, creating a selective asymmetry | **Not shown** — no Fas element in this image |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| DR4/DR5 transduce TRAIL death signals | Supported | NCBI Gene 8797 (TNFRSF10A), https://www.ncbi.nlm.nih.gov/gene/8797; Gene 8795 (TNFRSF10B) | "activated by … TNFSF10/TRAIL, and thus transduces cell death signal and induces cell apoptosis"; DR5 "contains an intracellular death domain". |
| DcR1/DcR2 bind TRAIL without apoptotic signaling | Supported | NCBI Gene 8794 (TNFRSF10C), https://www.ncbi.nlm.nih.gov/gene/8794; Gene 8793 (TNFRSF10D) | DcR1: "no cytoplasmic death domain. This receptor is not capable of inducing apoptosis … antagonistic receptor that protects cells from TRAIL-induced apoptosis." DcR2: "a truncated cytoplamic death domain. This receptor does not induce apoptosis" (typo in source). |
| Decoys sequester TRAIL away from signaling receptors | Supported | PMID 42653075 (2026 review) | "DcR1 and DcR2 attenuate TRAIL-induced apoptosis by sequestering TRAIL away from DR4/DR5 or by integrating into non-productive mixed receptor complexes". |
| Bcl-2/Bcl-xL block the intrinsic pathway downstream of death-receptor activation | Supported | PMID 31083589, *Countering TRAIL Resistance in Melanoma* (review) | "Caspase-8 can also activate a mitochondrial amplification loop via cleavage and activation of Bid to truncated Bid (tBid)"; TRAIL resistance explained by "high levels of antiapoptotic Bcl-2 proteins". |
| The same Bcl-2 proteins also resist Fas death | Supported (simplified) | PMID 35401556 (review); PMID 14563117 (review) | Bcl-2/Bcl-XL "reduces apoptosis induced by … death receptor-mediated cytotoxicity"; protection applies mainly to type II cells, in which "CD95-mediated death relies mostly on the intrinsic pathway". |
| Image: DcR1 drawn with transmembrane + full intracellular segment | **Contradicted** | PMID 42653075; PMID 31083589; cf. NCBI Gene 8794 | "DcR1 … GPI-anchored; lacks transmembrane and intracellular domains"; decoys characterized "by lacking an intracellular domain (DcR-1)". NCBI Gene says DcR1 "contains … a transmembrane domain, but no cytoplasmic death domain" — so sources differ on the anchor, but **none** gives DcR1 a cytoplasmic segment. |
| Image: TRAIL drawn as a multi-subunit cluster | Supported | PMID 42653075 | "extracellular region assembles into a bell-shaped homotrimer … TRAIL homotrimer binds to trimerized receptor molecules." The figure's clusters vary between 4 and 5 spheres; they should be consistent trimers. |

**Verdict: Needs review.** DcR1 is drawn with an intracellular region that no source supports — and since the whole point of the panel is that decoys cannot transduce a signal, drawing them identically to DR4/DR5 undercuts the figure's message. Drawing DcR1 GPI-anchored with no intracellular part, and DcR2 with a visibly truncated death domain, would fix it. Also: the figure text reads "Decoy Receptors … Binds TRAIL" (plural subject, singular verb); the TRAIL subunit count is inconsistent; the nucleus is cut off at the lower edge; a white halo artifact traces the cell outline; and the arrow to "Extrinsic Apoptotic Cascade" starts in the gap between DR4 and DR5 rather than from either receptor.

---

### Figure 16.5.3 — Spheroids Cultured Under Hypoxia (points to `16-4-3.jpg`)

**Caption vs description — Conflict. The image is not the one the caption describes.** `16-4-3.jpg` is a flat vector illustration of a **monoclonal antibody bridging a cancer cell and a T cell**, labeled "Cancer cell", "T cell", "Monoclonal antibody", credited "cancer.gov". It contains no spheroid, no hypoxia staining and no microscopy. Every caption claim is **conflicting** with the displayed image.

The image this caption describes is `16-5-3.jpg` (currently wired to Figure 16.6.3): a fluorescence micrograph of a single dense cell cluster with blue nuclei and green staining brightest at the outer rim.

**Fact-check (caption text)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Growing tumors outpace the blood supply, producing hypoxia | Supported (simplified) | PMID 35158804, *Cancers* 2022 (review); https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hypoxia | "Most solid tumors contain a hypoxic core due to rapid cellular proliferation that outgrows the blood supply." Dictionary: hypoxia is "a decrease in the oxygen supply to a tissue." |
| Hypoxia triggers metabolic changes enabling continued growth and local spread | Supported (simplified) | PMID 32751958, *Int J Mol Sci* 2020 (review); PMID 35158804 | "tumor hypoxia also influences the tumor metabolic reprogramming, resulting in neoangiogenesis, metastasis"; HIF signaling can "enhance tumor growth and metastatic potential". |
| Rather than killing the tumor | Supported (simplified) | same | Neither review states the contrast directly; it follows from the growth/metastasis findings. |
| 1% oxygen, green hypoxia stain, DAPI blue, credit Lei Jiang / NCI | **Not found** | — | The image's NCI Visuals Online page no longer resolves; no other allowed source carries these details. |

**Verdict: Needs review.** Wrong image displayed; experimental details and credit unverifiable. The caption's biology is sound, and the intended image (`16-5-3.jpg`) matches it — blue nuclei throughout, green concentrated at the rim.

---

### Figure 16.5.4 — Immune Checkpoint Inhibitor, PD-1 (`16-5-4-1.png`)

**Caption vs description — Match** (allowing that the image is stacked vertically while the caption says "left panel"/"right panel").

| Claim | In description |
|---|---|
| PD-L1 on tumor cells, PD-1 on T cells, keeping immune responses in check | **Shown** — panel 1, "PD-1" on the T cell locking into "PD-L1" on the tumor cell |
| PD-L1/PD-1 binding keeps T cells from killing tumor cells | **Shown** — panel 1 header "Tumor Immune Evasion"; intact tumor cell |
| Blocking with anti-PD-L1 or anti-PD-1 lets T cells kill tumor cells | **Shown** — panel 2, both antibodies present, tumor cell fragmenting |
| "left panel" / "right panel" | **Conflicting (layout only)** — the panels are stacked top and bottom, numbered 1 and 2 |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Checkpoint proteins keep immune responses in check | Supported | https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/checkpoint-inhibitors; figure under https://www.cancer.gov/publications/dictionaries/cancer-terms/def/immune-checkpoint-inhibitor | "Checkpoint proteins, such as PD-L1 on tumor cells and PD-1 on T cells, help keep immune responses in check." |
| PD-L1/PD-1 binding blocks killing | Supported | same figure caption; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/pd-l1 | "The binding of PD-L1 to PD-1 keeps T cells from killing tumor cells in the body (left panel)."; "it keeps T cells from killing the PD-L1-containing cells, including the cancer cells." |
| Blockade restores killing | Supported | same figure caption | "Blocking the binding of PD-L1 to PD-1 with an immune checkpoint inhibitor (anti-PD-L1 or anti-PD-1) allows the T cells to kill tumor cells (right panel)." |
| Image: antibodies bind via their stems | **Contradicted** | PMID 27784777, *The immune system*, *Essays Biochem* 2016 (review); PMID 38740967, *Cancer therapy with antibodies*, *Nat Rev Cancer* 2024 (review) | "The top of the Y (called the Fab region) contains two variable regions that each bind the same antigen"; "at the other is a tail (called the Fc fragment)". "Each light and heavy chain contains a variable (VL and VH) domain responsible for antigen binding…" |

**The caption is NCI's, word for word**, matching NCI Dictionary figure CDR0000774646. As the inventory notes, this figure carries no source line while the chapter's other NCI figures do. Add one. Note also that the illustration on NCI's checkpoint-inhibitors page is credited "© Terese Winslow", so reuse permissions should be checked before publication.

**Verdict: Needs review.** Both antibodies are drawn attached by the Fc stem with their binding arms pointing away — backwards, and worth fixing in a figure whose subject is antibody blockade. Also: the "left/right panel" wording does not match the stacked layout; panel 2 shows the tumor cell disintegrating with nothing depicting the T cell attacking it; and the extra purple molecules on the panel-1 tumor cell are unlabeled.

---

### Figure 16.5.5 — Immune Checkpoint Inhibitor, CTLA-4 (`16-5-4-2.png`)

**Caption vs description — Match** (same left/right vs stacked layout difference).

| Claim | In description |
|---|---|
| TCR binds antigen and MHC proteins on the APC | **Shown** — "TCR" facing "MHC II" with an orange peptide-like blob |
| CD28 on the T cell binds B7-1/B7-2 on the APC | **Shown** — panel 1, "CD28" bound to "B7-1 (CD80)" |
| B7-1/B7-2 binding CTLA-4 keeps T cells inactive | **Shown** — panel 1, "CTLA-4" bound to "B7-2 (CD86)"; cell labeled "Inactive T cell" |
| Anti-CTLA antibody blocks B7/CTLA-4, allowing activation and tumor killing | **Partly shown** — panel 2 shows "anti-CTLA-4 antibody" bound to CTLA-4 and an "Active T cell"; no tumor cell or killing appears in the image |
| — | **Conflicting (image-internal):** CD28–B7-1 is drawn *bound* in the inactive panel but *separated by a gap* in the active panel — the reverse of the activating interaction's expected state |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| TCR–antigen/MHC and CD28–B7 engagement activate the T cell | Supported | NCI Dictionary figure CDR0000776560, shown at https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ctla-4 | "When the T-cell receptor (TCR) binds to antigen and major histocompatibility complex (MHC) proteins on the APC and CD28 binds to B7-1/B7-2 on the APC, the T cell can be activated." |
| B7 binding CTLA-4 keeps T cells inactive | Supported | same | "the binding of B7-1/B7-2 to CTLA-4 keeps the T cells in the inactive state so they are not able to kill tumor cells in the body (left panel)." |
| Anti-CTLA-4 blockade allows activation and tumor killing | Supported | same | "Blocking the binding of B7-1/B7-2 to CTLA-4 with an immune checkpoint inhibitor (anti-CTLA-4 antibody) allows the T cells to be active and to kill tumor cells." |
| B7-1 = CD80 | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/b7-1 | "Also called CD80." |
| Image label "MHC II" on a dendritic cell | **Not found** | NCI figure CDR0000776560 | The source says only "major histocompatibility complex (MHC) proteins on the APC" — it names no class and no cell type. MHC II is reasonable for CD4 priming but is the textbook's addition. |
| CTLA-4 outcompetes CD28 for B7 | Supported | PMID 26870040, *Front Immunol* 2016 (review) | "As CTLA-4 binds to B7 proteins with significantly higher affinity than CD28, B7 ligand recognition by cells expressing both receptors leads to displacement of CD28…" |

As the inventory flagged, the caption reads **"anti-CTLA antibody"**; it should be "anti-CTLA-4 antibody". NCI's own alt text contains the same slip, which is likely where it came from — NCI's caption text itself reads "anti-CTLA-4 antibody". The caption is otherwise NCI's wording verbatim and, like 16.5.4, carries no source line. The lowercase sentence opening ("the panel on the left…") also needs fixing.

**Verdict: Needs review.** Wording error, missing source line, an "MHC II"/dendritic-cell specification not in the source, and the CD28–B7-1 state reversal between panels. Lesser issues: CTLA-4 in panel 2 is a bare stalk with no head domain, so the antibody's binding is unclear; the peptide in the MHC II groove is unlabeled.

---

### Figure 16.6.1 — Monoclonal Antibodies (two images: `16-5-1.gif` ✓ and `16-5-2.jpg` ✗)

**Caption vs description — Conflict for the second image.**

`16-5-1.gif` **matches**: a cancer cell with triangular antigen spikes, three monoclonal antibodies, one bound to an antigen, with printed text that itself explains the mechanism.

`16-5-2.jpg` **does not match**: a photorealistic 3-D render of an oblong cell with dense ruffled membrane folds and an open bulb-like protrusion exposing granular material. No antibody, no target, no text. This is very likely the dendritic-cell model belonging to Figure 16.4.3.

| Claim | In description (`16-5-1.gif`) |
|---|---|
| Monoclonal antibodies are lab-made immune proteins recognizing specific targets | **Shown** — "Monoclonal antibody" label; antibody locking onto the antigen |
| Used to treat cancer as targeted therapy | **Not shown** |
| Some are also immunotherapy, turning the immune system against cancer | **Shown** — printed text: "This can cause the immune system to attack the cancer cell." |
| Source: NCI | **Shown** — "cancer.gov" credit in the image |

**Fact-check** — all from https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/monoclonal-antibodies unless noted.

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Lab-created immune system proteins recognizing specific targets | Supported | above; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/monoclonal-antibody | "Monoclonal antibodies are immune system proteins that are created in the lab."; "each monoclonal antibody is made so that it binds to only one antigen." |
| Many treat cancer as targeted therapy | Supported | above | "They are a type of targeted cancer therapy". |
| Some are immunotherapy, turning the immune system against cancer | Supported | above | Some are also immunotherapy because they "help turn the immune system against cancer." |
| Antigen definition used in the image text | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/antigen | "Any substance that causes the body to make an immune response against that substance." |
| Image text itself ("Antigen—protein on the cell…", "The monoclonal antibody locks onto the antigen…") | **Provenance only, not evidence** | NCI's copy of this image, `Monoclonal-antibodies-illustration.gif` (credit National Cancer Institute) | These sentences appear only inside the image, not in the page's text. They confirm `16-5-1.gif` is NCI's unaltered illustration, but a figure's own text cannot source its own claims, so no verdict rests on them. |
| An antibody bridging a cancer cell and a T cell (the image in `16-4-3.jpg`) | Supported | above; page `alt` attributes | Body text: "Some monoclonal antibodies bring t cells close to cancer cells, helping them kill cancer cells." Blinatumomab "binds to both CD19 … and CD3, a protein on the surface of T cells." The page's two illustrations carry the alt texts "cancer cell showing a monoclonal antibody locking onto an antigen on the cell's surface" and "a monoclonal antibody brings a t cell close to the cancer cell" — matching `16-5-1.gif` and `16-4-3.jpg` respectively. |

The last row matters for the fix: NCI's monoclonal-antibodies page carries **both** illustrations — the antigen-binding one (`16-5-1.gif`) and the T-cell-bridging one, which is the file currently sitting at `16-4-3.jpg` under the hypoxia caption. Re-pointing the second `<img>` from `16-5-2.jpg` to `16-4-3.jpg` restores the intended pair, and the caption should then say which panel is which (the inventory notes both images also share one alt text).

**Verdict: Needs review.** Second image is wrong. The caption text itself is fully supported NCI wording.

---

### Figure 16.6.2 — Anatomy of a Chimeric Antigen Receptor (`16-6-car.png`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| Extracellular scFv derived from an antibody provides antigen specificity | **Shown** — "scFv (Antigen-Recognition Domain)", "Derived from an antibody" |
| Binds target antigen directly on the tumor cell, independent of MHC | **Shown** — binding arrows to "Target Antigen" on the tumor cell; "independent of MHC" |
| Fused via hinge and transmembrane region to intracellular signaling domains | **Shown** — "Hinge and Transmembrane Region"; bracket labels for the three compartments |
| CD3ζ paired with CD28 and/or 4-1BB | **Shown** — "CD3ζ Primary activation domain"; "CD28 and/or 4-1BB Co-stimulatory domain" |
| Triggers activation, proliferation, cytotoxicity on antigen engagement | **Shown** — printed verbatim in the figure |
| Combines Signal 1 and Signal 2 in one synthetic receptor | **Shown** — dashed box, which also contains the stray text "(Visual 12)" |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| scFv from antibody variable regions; MHC-independent binding | Supported | PMID 27163336, *How Chimeric Antigen Receptor Design Affects Adoptive T Cell Therapy*, *J Cell Physiol* 2016 (review) | "Most CARs use an scFv as their extracellular binding region, constructed by joining the variable (VH and VL) regions of an antibody."; "Introduction of a CAR into a T cell allows that cell to bypass the requirements for MHC restriction…" |
| Hinge/spacer, transmembrane, intracellular signaling architecture | Supported | same | "(1) an extracellular binding domain(s), (2) a hinge or spacer region, (3) a transmembrane region, and (4) a cytoplasmic signaling region" |
| CD3ζ + CD28 and/or 4-1BB costimulatory domain | Supported | same | "Second generation CARs … combined the cytoplasmic domain of a secondary costimulating signaling protein with the CD3ζ primary signal region."; "4-1BB (CD137) … acts as a costimulatory receptor." |
| Signal 1 + Signal 2 in a single receptor | Supported (simplified) | same | "The CD28 costimulatory receptor is most widely known as the signal 2 in T cell activation."; CD3ζ is the "primary signal region". The one-receptor framing is the textbook's synthesis. |
| CAR binds proteins on cancer cells | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/chimeric-antigen-receptor | "designed to bind to certain proteins on cancer cells." |
| Image: scFv drawn as two chains on two stalks | **Contradicted** | PMID 27163336; PMID 38740967 (review) | "variable heavy and variable light chains fused together with a flexible linker."; "Manufactured Fv fragments are joined together by a flexible peptide linker to form a single chain named single-chain variable fragment (scFv)." |
| Image: hinge is extracellular | Supported | PMID 27163336 | "The hinge/spacer region consists of a CAR's non-antigen binding extracellular region." |

**Verdict: Needs review.** Three figure-level problems: **"(Visual 12)" is a leftover internal cross-reference** that must be removed before publication; the "Hinge and Transmembrane Region" label sits on the extracellular bead chain while the segment actually inside the membrane goes unlabeled; and the scFv — a *single-chain* fragment by definition — is drawn as two separate chains forming a Y. Also noted: the "Extracellular" bracket spans the tumor cell's antigen, which belongs to the other cell; and the T cell is never labeled, only its membrane.

---

### Figure 16.6.3 — CAR T-Cell Therapy (points to `16-5-3.jpg`)

**Caption vs description — Conflict. The image is not the one the caption describes.** `16-5-3.jpg` is a fluorescence micrograph of a dense cell cluster with blue nuclei and a green rim — the hypoxia spheroid belonging to Figure 16.5.3. It shows no workflow, no patient, no T cells. Every caption claim is **conflicting** with the displayed image.

The image this caption describes is `16-3-3.jpg` (currently wired to Figure 16.4.3): NCI's five-step "CAR T-CELL THERAPY" infographic, whose printed steps match the caption nearly sentence for sentence.

**Fact-check (caption text, and the intended infographic's own text)**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| CAR T-cell therapy changes a patient's T cells in the lab so they attack cancer | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/car-t-cell-therapy | "A type of treatment in which a patient's T cells (a type of immune system cell) are changed in the laboratory so they will attack cancer cells." |
| Collected from blood, modified to express CARs, expanded, infused back | Supported | https://www.cancer.gov/about-cancer/treatment/research/car-t-cells | "begins with collecting blood from the patient and separating out the T cells"; "genetically engineered to produce … chimeric antigen receptors"; "grown, or 'expanded,' until there are hundreds of millions of them". |
| The five infographic steps, incl. "Grow millions of CAR T cells" | Supported | https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy (hosts this infographic) | "blood removal from a patient to isolate T cells"; "a gene for a Chimeric Antigen Receptor (CAR) is inserted"; "grown in the millions"; "infused back into the patient, where they bind to cancer cell antigens and kill the cancer cells." |

NCI's CAR T research page says "hundreds of millions" where the infographic says "millions" — a difference within NCI's own materials, not an error in the chapter.

**Verdict: Needs review.** Wrong image displayed. The caption text is fully supported, and the intended image is already in the repo.

---

### Figure 16.6.4 — Bispecific T-Cell Engager Mechanism (`16-6-bite.png`)

**Caption vs description — Match.**

| Claim | In description |
|---|---|
| A single antibody-derived construct with two distinct antigen-binding domains | **Shown** — "Single antibody-derived construct with two distinct antigen-binding domains"; though the drawing renders the anti-CD3 side as two separate blue blocks, so three blocks appear |
| One binds a tumor-specific surface antigen | **Shown** — "Anti-Tumor Antigen Domain", "Binds tumor-specific surface antigen", "Tumor-Specific Antigen" |
| The other binds CD3 on any nearby T cell | **Shown** — "Anti-CD3 Domain", "Binds CD3 on any nearby T cell" |
| Bridges T cell to tumor cell; triggers TCR signaling independent of native specificity or MHC restriction | **Shown** — construct spans both cells; box "TCR Signaling Triggered — Independent of Native Antigen Specificity or MHC Restriction" |
| Redirects cytotoxic killing to the tumor cell | **Shown** — "Redirected Cytotoxic Killing"; tumor cell fragmenting |
| Without genetic modification of patient T cells | **Shown** — "No Genetic Modification of T Cells Required" |
| Enabling an "off-the-shelf" **cellular** immunotherapy | **Conflicting** — the image says "Off-the-shelf, **non-engineered** therapeutic approach", not a cellular therapy |

**Fact-check**

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| Single construct, two scFv domains, anti-CD3 + anti-tumor antigen | Supported | PMID 25367186, *Bispecific T-cell engagers for cancer immunotherapy*, *Immunol Cell Biol* 2015 (review) | "BiTEs are constructed of two single-chain variable fragments (scFv) connected in tandem by a flexible linker. One scFv binds to a T-cell-specific molecule, usually CD3, whereas the second scFv binds to a tumor-associated antigen." |
| Binds CD3 on T cells (example: blinatumomab) | Supported | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/blinatumomab | "Blinatumomab binds to CD19 … It also binds to a protein called CD3, which is found on T cells" |
| Activation independent of native TCR specificity and MHC restriction | Supported | PMID 28182247, *Clin Pharmacol Ther* 2017 (review); PMID 34039409, *Biomark Res* 2021 (review) | "bypassing the narrow specificities of T-cell receptors and the need for antigen presentation through the major histocompatibility complex pathways."; "BiTE can crosslink cytotoxic T cells and cancer cells independently from MHC restriction" |
| No genetic modification of patient T cells; ready-made | Supported | PMID 34039409, Table 1 | BiTE: "Genetically engineered and purified from mammalian cell lines, pervasive for all patients" vs CAR-T: "Genetically engineering patient's T cells outside of body, individualized for each patient". ("Off-the-shelf" as a phrase was not found in fetched text.) |
| A BiTE is a **cellular** immunotherapy | **Contradicted** | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/bispecific-t-cell-engager; https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/monoclonal-antibodies; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adoptive-cell-transfer | Dictionary: "A substance made in the laboratory that can bind to two target proteins…"; "They are a type of targeted therapy." NCI files blinatumomab under monoclonal antibodies, and lists T-cell transfer therapy (CAR T, TIL) as a separate category. |
| The target is a **tumor-specific** antigen | **Contradicted** (for the canonical example) | PMID 34039409; https://www.cancer.gov/publications/dictionaries/cancer-terms/def/blinatumomab | "expression of CD19 is restricted to malignant and normal B-lineage cells"; CD19 "is found on most B cells … and some types of leukemia cells". Reviews consistently say "tumor-associated antigen". |

The inventory's flag is confirmed and sharpened. A BiTE is an antibody-derived protein drug that redirects the patient's existing T cells; NCI classes it as targeted therapy, under monoclonal antibodies, and keeps cell therapy as a separate category. The phrase **"enabling an 'off-the-shelf' cellular immunotherapy approach" should be rewritten** — for example, "an off-the-shelf, antibody-based alternative to engineered cell therapy." Separately, "tumor-specific antigen" should become "tumor-associated antigen" in both the caption and the figure's labels, since the archetypal target, CD19, is expressed on normal B cells too (the cause of the B-cell aplasia these drugs produce).

**Verdict: Needs review.** Two contradicted claims. Drawing issues: the anti-CD3 side is rendered as two blocks though the text says two domains; both ends attach through multiple thin tethers rather than domain-to-antigen contact; no TCR is drawn although the box announces "TCR Signaling Triggered"; the killing outcome is labeled twice; and the T cell is cut off at the left edge.

---

## Chapter-level notes from the inventory

Carried forward from `Chapter_16_figures_inventory.md`, with this report's findings added where they bear on them.

1. **Four captions point to the wrong image file (new in this report).** Figures 16.4.3, 16.5.3, 16.6.1 (second image) and 16.6.3 form a single closed rotation: each caption's correct image exists in the repo but is wired to a different caption. `16-3-3.jpg` is the CAR T-cell infographic (belongs to 16.6.3); `16-4-3.jpg` is a monoclonal antibody bridging a cancer cell and a T cell (belongs to 16.6.1); `16-5-3.jpg` is the hypoxia spheroid (belongs to 16.5.3); `16-5-2.jpg` is a 3-D cell render, most likely the dendritic-cell model (belongs to 16.4.3). Three of the four are unambiguous from the images' own printed text; the fourth is an inference. NCI's monoclonal-antibodies page independently confirms the 16.6.1 pairing through its two illustrations' alt texts. The inventory could not detect this, because it read only the `.mdx` source and opened no images. **Fix: re-point four `<img>` tags; no new images are needed.**
2. **Five of 18 figures currently display the wrong image or none.** The four above, plus Figure 16.4.2, whose `<img>` points to `/images/16-4-3.png` — a file that does not exist, so the figure renders nothing. The orphan `public/images/16-4-2.png` is the intended image and matches the caption. Note the collision hazard behind both faults: `16-4-3.png` (missing) and `16-4-3.jpg` (present, and itself mis-wired) differ only by extension.
3. **Numbering.** No gaps and no duplicates. Each section numbers consecutively from 1: 16.1.1; 16.2.1–16.2.5; 16.4.1–16.4.3; 16.5.1–16.5.5; 16.6.1–16.6.4. Section 16.3 (Tumor Antigens and Neoantigens) has no figures, so there is no 16.3.x series — a consequence of per-section numbering, not a skipped number, though a chapter on neoantigens with no figure may be worth revisiting.
4. **No figure is referenced anywhere in the body text.** All 18 figures stand on placement alone. This is the chapter's largest structural issue after the broken images: the prose never says "see Figure 16.x.x", so a reader has no cue when to look, and a mis-wired image (four of them, as found here) produces no textual contradiction to catch it.
5. **Image filenames do not track figure numbers.** `16-5-x` files appear in section 16.6, `16-3-x` files in section 16.4. The inventory attributes this to an older numbering scheme that survived renumbering. **This report shows the cost:** the four-way image mix-up in sections 16.4–16.6 is exactly the kind of error this naming drift invites, and `16-4-3.png` (broken, 16.4.2) versus `16-4-3.jpg` (real, different image) is a live collision. Renaming the files to match current figure numbers would prevent recurrence.
6. **Broken image.** Figure 16.4.2 points to `/images/16-4-3.png`, which does not exist; `16-4-2.png` is an orphan file that matches the caption. Confirmed in this report: the orphan's content is the two-signal model. Separate issue, recorded above under 16.4.2.
7. **Near-duplicate captions.** 16.5.4 and 16.5.5 share the title template "Immune Checkpoint Inhibitor (X)", naming the receptor rather than the pathway, and both differ from their alt text. 16.5.1, 16.5.2 and 16.2.4 overlap on Bcl-2-mediated resistance and FasL-mediated T-cell apoptosis. The overlap is defensible — but see 16.2.4, where the FasL source needs correcting to endothelium, which would also differentiate it from 16.5.1.
8. **Title restated as the first sentence** in 8 captions (16.2.3, 16.2.4, 16.2.5, 16.4.2, 16.5.1, 16.5.2, 16.6.2, 16.6.4). Style issue only.
9. **Missing source lines.** 16.5.4 and 16.5.5 have none, unlike the chapter's other NCI figures. This report confirms both captions are NCI text verbatim (Dictionary figures CDR0000774646 and CDR0000776560) and that NCI's version of the illustration is credited "© Terese Winslow" — so both a citation and a permissions check are needed.
10. **16.6.1 presentation.** Two images share one caption and one alt text, and the caption does not say which panel is which. With the second image corrected to `16-4-3.jpg`, the caption should distinguish them: antigen binding versus bringing a T cell to the tumor cell.
11. **16.4.3 subject.** The caption describes an HIV-infected T cell in a tumor-immunology chapter. Since this figure needs re-pointing anyway, it is a natural moment to consider a cancer-context image instead.
12. **Merge `dba47eb` lost no figures.** The inventory verified that the merge changed no figure, image or caption line; all nine images present at the merge survive. The broken 16.4.2 link comes from a later commit (`224191e`, 2026-08-18) and is unrelated to the merge. Nothing in this report contradicts that. The four-way mix-up involves images that predate the merge but captions added after it, so it most likely arose during the 16.N → 16.S.N renumbering rather than in the merge itself.

---

## Method limits

### What was checked, and how

**Models used.** This session switched models partway through. **Claude Opus 5.5** read the inventory and blind descriptions, verified the image files against the repo, wrote the four research-agent briefs, received their findings, performed the caption-vs-description comparison that uncovered the four-way image swap, and wrote the first version of this report. **Claude Opus 5** took over afterwards and performed the verification pass described under "Quote verification" below, applied the resulting corrections to this report, added the chapter notes on the image swap and broken link, and built `Chapter_16_figures_data.json`. The four research agents ran on their own configured models, not on either of these. No verdict was changed by the model switch; the corrections below came from re-checking sources, not from re-judging claims.

**Audit pass (2026-11-23, Claude Opus 5.5).** A later session re-fetched raw text for all 37 cited PMIDs (PubMed and PMC XML via E-utilities), the 14 NCBI Gene records, 15 NCI glossary terms and the 5 cancer.gov pages. It re-confirmed every cited PMID as `Review` and re-matched every quoted passage word for word. All quotes matched, including the abstract quotes from PMIDs 30406374 and 15889255, apart from inline citation markers, subscript spacing and quote-mark normalization. One quote was corrected: the PMID 42549060 passage under Figure 16.2.4 had been cut mid-sentence and closed with a period, and it now gives the full sentence. No verdict changed. That session could not independently confirm the Opus 5.5 / Opus 5 split described above, which is recorded as the earlier session reported it.

Captions came from the inventory, image content from the blind descriptions; neither file was edited. The 19 image files in this folder were verified by SHA-1 against `public/images/` at `c88475d`, so the descriptions describe what the site serves. Claims were fact-checked by four parallel research agents, each restricted to cancer.gov, NCBI Gene, NCBI Bookshelf and PubMed review articles. Web searches were used only to locate candidate URLs; no verdict rests on a search snippet.

### Quote verification

Every quote in this report was re-checked word for word against raw source text — not against a summarizing fetch tool's extraction. Raw text means: the article XML from NCBI E-utilities, the NCI glossary service's JSON, or the page HTML fetched directly, including `alt` attributes. Comparison ignored only whitespace, hyphen and quote-character normalization, since XML and HTML introduce those artifacts.

**Verified verbatim:** all 3 quotes from the cancer.gov "What Is Cancer?" page; all 5 from the monoclonal-antibodies page; all 3 from the CAR T-cells page; all 4 from the T-cell-transfer-therapy page (these live in an image's `alt` attribute, which is why a text-only read misses them); both checkpoint-inhibitors quotes; all 21 NCI Dictionary/glossary quotes, including the two figure captions CDR0000774646 and CDR0000776560; and 56 of 58 PubMed quote fragments.

**Corrected after failing verification:**
- **PMID 39766811** — "LOH affecting the HLA genetic region (LOH HLA)" was a stitch of the article's title and body and appears nowhere as written. Replaced with the verbatim "LOH at chromosome 6, which involves HLA genes (LOH-HLA), leads to the loss of an HLA haplotype". The claim is unaffected, and is in fact better supported: the abbreviation "(LOH-HLA)" appears verbatim.
- **PMID 30406374 and PMID 15889255** — both articles are **not open access** in PMC (`pmc-prop-open-access no`), so only their abstracts are retrievable and the body text cannot be checked at all. Three quotes the earlier draft drew from their bodies could not be verified and have been removed as evidence: "inducing suicidal or fratricidal apoptosis…", "the role of FasL expression by tumor cells themselves in tumoral immune resistance remains controversial", and "the initial idea of tumor counterattack was over-simplified". Each was replaced with verified abstract text that carries the same point — notably "triggered by induction of Fas ligand (FasL) expression on T cells themselves", "On the other hand, CD95L-expressing tumors are rapidly rejected and induce inflammation in mice", and "Recent evidence indicates that other cells in the tumor microenvironment can express FasL and trigger apoptosis of tumor-infiltrating lymphocytes (TIL), including endothelial cells and myeloid-derived suppressor cells."
- **No claim's verdict changed as a result.** Both affected claims (Figure 16.5.1: AICD mechanism, and the contested status of the tumor Fas counter-attack) remain supported by verified text, so neither became Not found. One clause was dropped outright rather than re-sourced: the earlier draft's statement that reviews warn antibody staining artifacts inflated early counter-attack reports rested solely on an unverifiable body quote and is gone.
- **PMID 11375068** was mis-described as a *Transpl Immunol*-era review; it is *Philos Trans R Soc Lond B Biol Sci* 2001. Corrected.

**Reclassified, not corrected:** the two sentences printed inside NCI's monoclonal-antibodies GIF ("Antigen—protein on the cell…" and "The monoclonal antibody locks onto the antigen…") are in the image only, not in the page's text. They are now recorded as provenance for Figure 16.6.1 — they confirm `16-5-1.gif` is NCI's unaltered illustration — and not as evidence, since a figure's own text cannot source its own claims. The antigen definition behind that claim rests on the NCI Dictionary entry instead.

**Source type.** All 37 PubMed articles cited in the body were confirmed as `Review` in their PubMed publication-type field; the check was run over every cited PMID, not a sample. Two carry an additional journal-specific label — PMID 30406374 is a "Focussed Research Review" and PMID 15889255 a "Symposium Paper" — but both are tagged Review by PubMed. No primary research article, editorial or commentary is cited as evidence anywhere in this report.

**No verdict or note rests on a web search result or on unaided model knowledge.** Searches were used only to find candidate URLs; every verdict and every note traces to text fetched from an allowed source and re-verified as described above. Where no allowed source could be reached, the claim is marked **Not found** rather than filled in from background knowledge — this applies to the five photographic figures' credit lines, the "retains enough MHC to avoid NK" rationale in 16.2.3, and the "MHC downregulation escape" terminology.

### Access problems that affected the results

**1. NCI Visuals Online no longer exists.** `visualsonline.cancer.gov` returns NXDOMAIN. It hosted the image-detail pages for five photographic figures, which is where their credit lines, subjects and staining details live. As a result, provenance for **16.2.1, 16.2.2, 16.4.1, 16.4.3 and 16.5.3** is marked **Not found** rather than verified or refuted. Those images do appear on nih.gov, hhmi.org and eurekalert.org, which are outside the allowed source list, so they were not used. Five "Needs review" verdicts rest substantially on this gap; if the source list can be widened, or if NCI has migrated these pages, those five should be re-checked before anyone treats them as content problems.

**2. NCI Dictionary `/def/` pages do not render their definitions to a fetcher.** The pages return only the site frame and navigation; the definition text is loaded by script. Definition text was therefore read from NCI's own glossary data service (`webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`), which is what those pages display. Every dictionary citation in this report gives the required `/def/` URL. One agent was blocked from that service by the permission system and cited no dictionary entries at all; its verdicts rest on NCBI and PubMed reviews instead.

**3. NCBI web pages are behind a CAPTCHA.** NCBI Gene, NCBI Bookshelf and PubMed article pages returned reCAPTCHA interstitials or cookie walls to every fetch attempt, by both methods tried. Gene records, PubMed abstracts and PMC full text were therefore retrieved through NCBI's E-utilities service (`eutils.ncbi.nlm.nih.gov`), which serves the same records from the same database. **This is a deviation worth your judgment:** the content is NCBI's, but the host is not the `ncbi.nlm.nih.gov` web page named in the source rules. If you require the web pages themselves, every NCBI-sourced verdict here needs re-confirmation by hand.

**4. No NCBI Bookshelf content was reached at all.** Every Bookshelf attempt (Janeway's *Immunobiology* NBK27101, NBK27100, NBK27144; Alberts NBK26827, NBK26884) hit a CAPTCHA. Claims that would naturally cite a textbook — cytotoxic granule mechanics, antibody structure, two-signal activation — were sourced from PubMed reviews instead. No verdict depends on Bookshelf.

**5. Two cited articles are paywalled, so their body text is unverifiable.** PMID 30406374 (PMC11028327) and PMID 15889255 (PMC11034178) are not open access in PMC; only abstracts can be retrieved. The earlier draft quoted their body text via a page reader. Those quotes are now removed and replaced with verified abstract text — see **Quote verification** above. The Fas counter-attack discussion in Figure 16.5.1 now rests only on verified text, but anyone rewriting that caption should read both full articles, since the bodies may qualify the abstracts.

**6. Review status.** Every PubMed item cited was confirmed as a review via its PubMed publication type or its abstract. Several candidate articles were rejected for type and underpin no verdict: PMC12625831 (commentary), PMC9655702 and PMC8594683 (editorials), PMC11030175 and PMC7160308 (primary research). PMID 29045511 (Lanitis et al., *Ann Oncol* 2017) is a review but is not in PMC, so no full text was available.

**7. One search failed outright** — a CXCR3-ligand query returned an API error and was not retried in that wording. The claim it was meant to support (B1) was verified from other sources.

**8. Not independently verified:** that `16-5-2.jpg` is the dendritic-cell model belonging to Figure 16.4.3. The other three legs of the image rotation are certain from the images' own printed text; this one is an inference from visual content, unconfirmable while Visuals Online is down. It does not affect the finding that `16-5-2.jpg` is wrong under the monoclonal-antibodies caption.

### Access log

**cancer.gov — fetched successfully**
- `/about-cancer/understanding/what-is-cancer` (×2)
- `/about-cancer/treatment/types/immunotherapy` (×2)
- `/about-cancer/treatment/types/immunotherapy/monoclonal-antibodies` (×3)
- `/about-cancer/treatment/types/immunotherapy/checkpoint-inhibitors` (×2)
- `/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy`
- `/about-cancer/treatment/research/car-t-cells`
- `/research/help-immune-system-fight-cancer-infographic` (×2 — a different infographic; not used)
- Image files downloaded and viewed directly: `6 what is cancer.jpg`, `Monoclonal-antibodies-illustration.gif`, `finding-new-ways-to-help-immune-system-fight-cancer.jpg`

**NCI Dictionary — `/def/` pages fetched, no definition text returned** (text obtained from the glossary service instead; see limit 2): antigen, antigen-presenting-cell, antibody, anergy, b7-1, bispecific-t-cell-engager, blinatumomab, car-t-cell-therapy, chimeric-antigen-receptor, costimulatory-molecule, ctla-4, cytotoxic-t-cell, dendritic-cell, fas-ligand, hypoxia, immune-checkpoint-inhibitor, major-histocompatibility-complex, mhc-class-ii-molecule, monoclonal-antibody, natural-killer-cell, neoantigen, pd-1, pd-l1, trail, cd28.
Terms with no dictionary entry: single-chain-variable-fragment, scfv, cd28, cd19, cellular-immunotherapy, fab, fab-fragment, antigen-binding-fragment, variable-region, fc-region.
`webapis.cancer.gov/glossary/v1/terms?...` and `/Terms/search?...` returned HTTP 404; the per-term endpoint worked.

**NCI Visuals Online — unreachable (NXDOMAIN, confirmed against 8.8.8.8)**
- `visualsonline.cancer.gov/details.cfm?imageid=11852` (Killer T Cells Surround a Cancer Cell)
- `visualsonline.cancer.gov/details.cfm?imageid=10503` (Spheroids Cultured Under Hypoxia)
- `ncifrederick.cancer.gov/scientificlibrary/publication/Approved.aspx?Id=9363` — NIH login required

**NCBI — web pages blocked (reCAPTCHA or cookie wall)**
- Gene: 5175, 925, 916, 2833, 8794, 8793, 8743, 8797, 8795
- Bookshelf: NBK27101, NBK27100, NBK27144, NBK26827, NBK26884
- PubMed article pages: 41236866, 33077678
- PMC article pages: PMC13215844, PMC10687312, PMC3521346, PMC6562618, PMC7343603, PMC8157659, PMC4932896

**NCBI — retrieved via E-utilities (`eutils.ncbi.nlm.nih.gov`)**
- Gene records: 940 (CD28), 941 (CD80), 942 (CD86), 355 (FAS), 356 (FASLG), 916 (CD3E), 925 (CD8A), 2833 (CXCR3), 5175 (PECAM1), 8743 (TNFSF10), 8793 (TNFRSF10D), 8794 (TNFRSF10C), 8795 (TNFRSF10B), 8797 (TNFRSF10A)
- PubMed abstracts and publication types: 11375068, 12039519, 14563117, 15251123, 15889255, 17172650, 17975553, 19117685, 19426212, 20109736, 20156755, 21603204, 22847331, 25367186, 25511743, 25998963, 26205583, 26567364, 26744452, 26870040, 27163336, 27192564, 27240347, 27247755, 27729910, 27784777, 28040849, 28182247, 28240761, 28871566, 28888619, 29045511, 29707158, 30406374, 30825214, 31083589, 31482487, 31927332, 32086255, 32335915, 32547545, 32751958, 32980358, 33151595, 33996408, 34039409, 35158804, 35401556, 35568716, 35712510, 36776862, 38740967, 39325128, 39766811, 40781552, 41135412, 41236866, 42220497, 42549060, 42653075, 42755912, 42766065, 42999844
- PMC full text retrieved: PMC3095406, PMC3521346, PMC4445461, PMC4740375, PMC4889009, PMC4993661, PMC5037862, PMC5086583, PMC5091071, PMC5138279, PMC5371743, PMC5763312, PMC5855670, PMC6562618, PMC6850391, PMC6890590, PMC7160308, PMC7274023, PMC7279970, PMC7343603, PMC7816273, PMC7985340, PMC8043250, PMC8984481, PMC9107479, PMC10095295, PMC11180426, PMC11245162, PMC11427519, PMC11675875, PMC13215844, PMC13430506, PMC13512678
- Abstract or front matter only: PMC8027055 (not open access), PMC11028748, PMC11030175, PMC1088452, PMC3087899, PMC4872177
- Retrieved through a page reader, truncated at ~100k characters: PMC11028327, PMC11034178
- PMC ID converter (`ncbi.nlm.nih.gov/pmc/utils/idconv`) — failed, non-JSON response

**Web searches run** (used only to locate candidate URLs)

Provenance and NCI materials: `"How Does the Immune System Interact with Cancer" cancer.gov infographic`; `cancer.gov immune system cancer infographic attack evade "thwart" immune cells detect cancer`; `transparent tumor tomography Steve Seung-Young Lee NCI image cytotoxic T cells HER2 breast cancer`; `Rita Elena Serda oral squamous cancer cell cytotoxic T cells SEM NCI image`; `cytotoxic T cells attacking cancer cell oral squamous Serda` (cancer.gov only); `killer T cells surrounding cancer cell superresolution Ritter Lippincott-Schwartz Griffiths` (cancer.gov only); `tumor spheroid hypoxia 1% oxygen Lei Jiang image` (cancer.gov only); `"Killer T Cells Surround a Cancer Cell" cancer.gov`; `"transparent tumor tomography" cancer.gov image`; `"dendritic cell" "HIV-infected T cell" Bliss Subramaniam FIB-SEM model image`; `site:cancer.gov "Rita Elena Serda"`; `site:cancer.gov "Steve Seung-Young Lee"`; `site:cancer.gov Ritter Lippincott-Schwartz killer T cell superresolution`; `NCI Visuals Online retired moved new location images cancer.gov 2025`; `cancer.gov "oral squamous cancer cell" "cytotoxic T cells" nanomedicine personalized cancer vaccines neoantigens nanoparticles`; `cancer.gov hypoxia tumors outpace blood vessels oxygen "metabolic changes" spheroid image`; `"Donald Bliss" dendritic cell HIV T cell illustration NLM Subramaniam NCI`; `cancer.gov "Cancer Close Up" images cytotoxic T cells Serda Lee Jiang`; `ccr.cancer.gov OR cancer.gov "Alex Ritter" killer T cells image credit`

Science: `HLA haplotype loss LOH tumor immune escape review NK missing self`; `T cell exhaustion review TOX NFAT TCF1 progenitor exhausted terminally exhausted PD-1 blockade`; `review chemokines cancer microenvironment CXCL9 CXCL10 nitration DPP4 cleavage T cell trafficking Nagarsheth`; `review tumor endothelium FasL death barrier VEGF IL-10 PGE2 CD8 T cell apoptosis endothelial anergy ICAM-1`; `Aptsiauri Garrido challenges of HLA class I loss in cancer immunotherapy facts and hopes review`; `review partial HLA class I loss retains some alleles escape CTL while avoiding NK cell lysis advantage tumor`; `review "endothelial cell anergy" tumor VEGF downregulation ICAM-1 leukocyte adhesion immune exclusion PMC`; `review cold tumors immune excluded CXCL9 CXCL10 epigenetic silencing EZH2 DNMT reduced T cell infiltration checkpoint blockade response`; `Wherry Kurachi molecular and cellular insights into T cell exhaustion review PMC PD-1 LAG-3 2B4 CD160 TIM-3`; `CTLA-4 higher affinity B7 than CD28 review pubmed`; `chimeric antigen receptor structure scFv hinge transmembrane CD3ζ costimulatory domain review`; `bispecific T-cell engager BiTE review two scFv linker MHC-independent off-the-shelf blinatumomab`; `review antibody structure Y-shaped antigen-binding sites tips of arms Fab Fc stem pmc`; `dendritic cells bridge innate adaptive immunity review`; `perforin granzyme cytotoxic T lymphocyte killing mechanism`; `tumor hypoxia metabolic reprogramming progression metastasis`
- **Failed:** `review CXCR3 ligands CXCL9 CXCL10 CXCL11 downregulation tumor CD8 T cell recruitment post-translational modification nitration DPP4 antagonist` — API error; not retried in that wording.

PubMed searches were also run through E-utilities with explicit `review[pt]` filters; those query strings are recorded in the agent transcripts and in the scratch directory.

**Verification pass (Opus 5), all fetched directly as raw text**
- cancer.gov pages re-fetched as raw HTML and searched including `alt` attributes: what-is-cancer, monoclonal-antibodies, car-t-cells, t-cell-transfer-therapy, checkpoint-inhibitors — all 5 succeeded.
- NCI glossary service, 15 terms re-fetched as raw JSON: neoantigen, cytotoxic-t-cell, dendritic-cell, hypoxia, monoclonal-antibody, antigen, car-t-cell-therapy, chimeric-antigen-receptor, bispecific-t-cell-engager, blinatumomab, adoptive-cell-transfer, pd-l1, ctla-4, b7-1, immune-checkpoint-inhibitor — all succeeded.
- E-utilities `efetch db=pubmed` for all 37 cited PMIDs in one call, to read publication types — succeeded.
- E-utilities `elink pubmed→pmc` per PMID for all 35 PMIDs with quoted text: 28 mapped to a PMC record; 7 have no PMC record (12039519, 14563117, 15251123, 17975553, 20109736, 25998963, 26567364) and were verified against their abstracts.
- E-utilities `efetch db=pmc` for those 28 records: 24 returned full text; 4 returned front matter or abstract only (PMC1088452/11375068, PMC3521346/20156755, PMC11028748/28040849, and the two paywalled articles above).
- No web searches were run during the verification pass.

**Unreachable, summarized:** all NCBI Bookshelf pages; all NCI Visuals Online image pages; NCI Dictionary pages as rendered HTML; NCBI Gene/PubMed/PMC as rendered web pages; the NCI-Frederick scientific library record; the full text of PMID 29045511.

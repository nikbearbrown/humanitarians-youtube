# Chapter 28 — Figures Fact-Check Report

- **Chapter:** 28. Nanotechnology in Cancer
- **Inputs (read only, not edited):** `Chapter_28_figures_inventory.md` (captions and consistency findings), `Chapter_28_figures_blind_descriptions.md` (image descriptions written without seeing the captions)
- **Date:** 2026-11-22
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles. Every verdict below rests on text fetched from one of these sources. See **Method limits** for how the text was retrieved.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 28.2.1 EPR effect (`27-1-1.svg`) | **Needs review** | The caption matches the description and all caption claims are supported. However, the description lists text and visual problems: double spaces, "Tum or"/"form ed" letter-spacing, a possibly clipped "cell", unlabeled particles and arrow, and vessels running past the tumor outlines. | PMID 24795633; PMID 25385142; PMID 35597441; PMID 27547843; NCI /def/angiogenesis, /def/endothelial-cell, /def/lymphatic-vessel |
| 28.2.2 Liposome types (`27-1-2.jpg`) | **Needs review** | The caption is too brief to compare. Most of what the description shows is supported, but the "Small molecule" ligand and the ligand attached through a PEG linker were not found in the allowed sources. The description also reports visual problems: A/D/B/C quadrant order, irregular PEG loops, crowded head groups, low resolution. | PMID 26648870; PMID 27375783; NCI /def/liposome, /def/polyethylene-glycol, /def/monoclonal-antibody |
| 28.2.3 Micelle formation (`27-1-2-2.svg`) | **Needs review** | The caption matches the description and all claims are supported. However, the image has a misspelling ("Hydrophiliic block"), double spaces, and drug dots that appear only in the product. The caption also has a stray space ("self -assembly"). | PMID 24795633; NCI /def/micelle |
| 28.2.4 Gold nanoparticles (`27-1-2-3.jpg`) | **Needs review** | Conflict. The caption's "yellow dots" in the cytosol are not clearly seen: the description reports speckles across the whole field, including cell-free background, plus a yellow fibrous network. "Nontoxic" is **Contradicted** by a toxicity review. The image-specific claims could not be checked. The image has no scale bar or labels and has overexposed areas. | PMID 33912692; PMID 31057102; PMID 33928072; PMID 24445488; NCI /def/nanoparticle, /def/cytoplasm |
| 28.3.1 Blood-brain barrier (`27-1-4.jpg`) | **Needs review** | The caption matches the description and the general BBB claims are supported (some simplified). The image-specific claims (mouse brain, optically cleared, red = vessels / blue = nuclei, imaged before nanoparticle exposure) were not found in any allowed source, because NCI Visuals Online could not be reached. The image has no labels, scale bar or channel legend. | NCI /def/blood-brain-barrier; PMID 15717053; PMID 22929442; PMID 26186186; PMID 38615157; PMID 37415556 |
| 28.5.1 FeCo theranostics (`27-3-2.jpg`) | **Needs review** | Conflict. The caption says the images are for magnetic hyperthermia, but the top half shows NIR (photothermal) heating, and half the rows are PBS controls. No tumor is marked. The photothermal property of FeCo was not found in an allowed review; the source paper is primary research and cannot be used. The image uses "oC" instead of "°C", has two different colour scales, and has a possibly clipped label. The figure is also placed beside text that never mentions FeCo. | PMID 35846005 (PMC9285659); PMID 38606627; PMID 39395441 (PMC11539342); PMID 32042345 (PMC6993224); NCI /def/hyperthermia-therapy |

**Summary:** 0 Pass · 0 Pass (simplified) · 6 Needs review. Two figures (28.2.4 and 28.5.1) have caption/description conflicts, and one caption claim is Contradicted ("nontoxic", 28.2.4). Every figure's description reports at least one text or visual problem, so none can pass under the stated rule.

---

## How to read the per-figure sections

- **Caption vs description:** each caption claim is marked **Shown**, **Not shown** (the image doesn't show it, without contradicting it), or **Conflicting**.
- **Fact-check verdicts:** Supported · Supported (simplified) · Contradicted · Not found.
- **Rule on figure text:** a figure's own text cannot support its own claims. Two consequences:
  - The legends of Figures 1 and 2 in Jhaveri & Torchilin 2014 are word for word the captions of 28.2.3 and 28.2.1, so they were **not** used. Only that paper's body text was cited.
  - The panel legend of Sercombe et al. 2015 Figure 1 (the original legend of 28.2.2) was also excluded.
- **NCI Dictionary text:** the `cancer.gov/.../def/` pages are rendered with JavaScript. Their definition text was retrieved from NCI's own glossary API (`webapis.cancer.gov/glossary/v1/...`), which serves the same dictionary entry. Each citation gives the /def/ URL.

---

## Figure 28.2.1 — Enhanced permeability and retention effect

**Caption:** "Nanocarriers can extravasate into the tumors through the gaps between endothelial cells and accumulate there due to poor lymphatic drainage." Source: Jhaveri & Torchilin, *Front. Pharmacol.* 2014 (doi:10.3389/fphar.2014.00077), via Wikimedia Commons.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| C1 | The figure shows the EPR effect | The labels read "...enter tumors passively via the EPR effect" and "Extravasation and retention of micelles in the tumors" | Shown |
| C2 | Nanocarriers extravasate into tumors | Black star particles sit in the gaps of the leaky wall and inside both tumors. The label says "Micelles injected in blood can enter tumors…" | Shown |
| C3 | …through gaps between endothelial cells | The left-side endothelial blocks are "irregularly spaced, with visible gaps", labeled "Defective or 'leaky' vasculature in tumors" | Shown |
| C4 | They accumulate in tumors | Particles appear inside both tumor masses; the label says "retention of micelles in the tumors" | Shown |
| C5 | …due to poor lymphatic drainage | The "Lymphatic drainage" wedge is thin under the tumor side and tall under the normal side | Shown |

**Classification: Match.** The caption says "nanocarriers" and the figure labels say "micelles". This is consistent, because micelles are a kind of nanocarrier.

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C2/C3 | Nanocarriers leave tumor vessels through gaps between endothelial cells | Supported | PMID 24795633 (Jhaveri & Torchilin 2014, Review; body text, PMC4007015) | "Tumor vasculature grows aberrantly … which leaves the endothelial cells poorly aligned with large fenestrations between them" |
| C2/C3 | (independent) | Supported | PMID 25385142 (Review, abstract) | "nanosized agents with long circulation times leak preferentially into tumor tissue through permeable tumor vessels" |
| C4/C5 | They accumulate and are retained because of poor lymphatic drainage | Supported | PMID 24795633 (body) | "The growing tumor cells also compress the lymph vessels … resulting in poor lymphatic drainage from tumors" … "the increased vascular permeability and the defective lymphatic drainage not only allow leakage of … nanoparticles (e.g., micelles) into tumor tissues, but also allow them to be retained there" |
| C4/C5 | (independent) | Supported | PMID 35597441 (Review, abstract) | "exploits the leaky blood vasculature and the defective lymphatic drainage system … resulting in enhanced preferential accumulation of the nanoparticles within the tumor tissues" |
| C1 | This process is the EPR effect | Supported | PMID 25385142 (abstract) | "…retained in the tumor bed due to reduced lymphatic drainage. This process is known as the enhanced permeability and retention (EPR) effect." |
| D1 (description only) | Micelles injected into blood can enter tumors passively via EPR | Supported | PMID 24795633 (body) | "allows the micelles to accumulate to a greater extent in areas with a defective or leaky vasculature such as tumors; via the enhanced permeability and retention (EPR) effect, which is the basis of passive targeting" |
| D2 (description only) | Tumors have angiogenic blood vessels | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/angiogenesis | "Tumor angiogenesis is the growth of new blood vessels that tumors need to grow." |
| D3 (description only) | Normal vasculature has continuous, well-formed endothelial junctions | Supported (simplified) | PMID 25385142 (abstract) | "the leaky nature of the tumor vasculature compared with healthy vessels in normal organs". The source contrasts leaky tumor vessels with healthy ones but does not say "continuous junctions" outright. |
| D4 (description only) | The vessel wall is made of endothelial cells | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/endothelial-cell | "The main type of cell found in the inside lining of blood vessels, lymph vessels, and the heart." |
| D5 (description only) | Lymphatic drainage carries fluid away from tissue (shown smaller on the tumor side) | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/lymphatic-vessel, together with PMID 24795633 above | "A thin tube that collects lymph (clear watery fluid) from tissues … and returns it to the bloodstream." |

**Context note (does not change any verdict):** PMID 27547843 (Review, abstract) cautions that EPR "offers less than a 2-fold increase in nanodrug delivery compared with critical normal organs". The caption does not overstate EPR, but the chapter text may want this nuance.

**Text and visual problems from the description:**
- Double spaces: "injected in  blood" and "Continuous  and well"
- Letter-spacing gaps after "m": "Tum or", "tum ors", "form ed"
- "cell" may be clipped at the right edge
- No legend for the black particles
- An unlabeled arrow in the lumen
- Tumor vessels end abruptly or extend past the tumor outlines
- About half the canvas is empty

**Figure verdict: Needs review.** All claims are Supported or Supported (simplified), but the description reports text and visual problems.

---

## Figure 28.2.2 — Types of liposomal drug delivery systems

**Caption:** "Schematic representation of the different types of liposomal drug delivery systems." Source: Sercombe et al., *Front. Pharmacol.* 2015 (doi:10.3389/fphar.2015.00286), via Wikimedia Commons.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| C1 | A schematic of liposomes | A bilayer vesicle with head groups, tails and an aqueous lumen | Shown |
| C2 | Shows different types of liposomal systems | Four labeled quadrants: Conventional, PEGylated, Ligand-targeted, Theranostic | Shown |

**Classification: Caption too brief to compare.** The caption has a title only and no descriptive sentence. The description is therefore the main thing checked.

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | Liposomes are drug-carrying lipid particles | Supported (simplified) | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liposome | "A very tiny, fat-like particle that is made in the laboratory. In medicine, liposomes containing drugs or other substances are used in the treatment of cancer and other diseases." |
| C2 | There are different types of liposomal systems (four are shown) | Supported | PMID 26648870 (Sercombe et al. 2015, Review; body text, PMC4664963) | "there are four key types of liposomal delivery systems—conventional liposomes, sterically-stabilized liposomes, ligand-targeted liposomes, and a combination of the above" |
| D1 | (A) A conventional liposome is a lipid bilayer that can contain positively and negatively charged lipids | Supported | PMID 26648870 (body) | "They consist of a lipid bilayer that can be composed of cationic, anionic, or neutral (phospho)lipids and cholesterol, which encloses an aqueous volume" |
| D2 | (A) The hydrophobic drug sits in the bilayer and the hydrophilic drug in the aqueous lumen | Supported | PMID 26648870 (body) | "Hydrophobic molecules are inserted into the bilayer membrane, and hydrophilic molecules can be entrapped in the aqueous center" |
| D3 | (B) A PEGylated liposome has PEG on its surface | Supported | PMID 26648870 (body) | "The hydrophilic polymer, polyethylene glycol (PEG), has been shown to be the optimal choice for obtaining sterically-stabilized liposomes" |
| D3b | PEG prolongs circulation | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/polyethylene-glycol | "forms of polyethylene glycol can be used … in drugs or substances to make them stay in the body longer" |
| D4 | (C) Ligand-targeted liposomes use antibody, peptide, protein and carbohydrate ligands | Supported | PMID 26648870 (body) | "Many types of ligands are available, such as antibodies, peptides/proteins and carbohydrates" |
| D5 | (C) "Small molecule" as a targeting ligand | **Not found** | Searched PMID 26648870, PMID 27375783 (PMC4924503), PMID 31382369 (PMC6722551), PMID 37919282 (PMC10622502) | These list folic acid, transferrin, aptamers, antibodies and peptides as ligands, but none of the fetched text calls a liposome ligand a "small molecule". Folate is probably what the label means, but no allowed source text was found that says folate is a small molecule. |
| D6 | (C) A ligand (antibody) is tethered to the surface by a PEG linker | **Not found** | PMID 26648870 | The only statement is in the source figure's own panel legend ("…or to the terminal end of the attached PEG chains"), which is excluded under the figure-text rule. It does not appear in the body text. |
| D7 | (D) A theranostic liposome combines a targeting ligand, an imaging agent and therapy | Supported | PMID 27375783 (Review; body text, PMC4924503) | "they can be further engineered to be able to co-deliver different imaging agents and therapeutic drugs" … "This theranostic liposome … demonstrated the ability to combine tumor-specific targeted therapy with diagnosis through optoacoustic tomography." |
| D7b | Antibodies can carry substances to cancer cells (the Y-shaped ligand) | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/monoclonal-antibody | "They can be used alone or to carry drugs, toxins, or radioactive substances directly to cancer cells." |

**Text and visual problems from the description:**
- Low resolution (569 × 407 px)
- Quadrants read A, D, B, C in reading order
- Mid-label capitals: "Imaging", "Glycol"
- Quadrant C has no arrows, so which label goes with which shape is only implied
- The same ligand symbols are labeled differently in C and D
- Irregular PEG chains (a closed loop and a hook)
- Crowded, overlapping head groups
- The dashed lines cut through the bilayer

**Figure verdict: Needs review.** Two description claims (D5, D6) are Not found, and the description reports visual problems.

---

## Figure 28.2.3 — Micelle formation

**Caption:** "Drug-loaded polymeric micelle formed from self -assembly of amphiphilic block copolymers in aqueous media." Source: Jhaveri & Torchilin 2014.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| C1 | Amphiphilic block copolymers are the starting material | "Amphiphilic  block copolymers": wavy hydrophilic block joined to a black hydrophobic bar | Shown |
| C2 | Self-assembly | The arrow is labeled "Self-assembly" | Shown |
| C3 | …in aqueous media | "in aqueous media above CMC" | Shown |
| C4 | Result is a polymeric micelle | Radial structure with a "hydrophobic core" and a "hydrophilic corona" | Shown |
| C5 | The micelle is drug-loaded | Blue "Hydrophobic drug" dots at the centre | Shown |

**Classification: Match.**

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1–C4 | Polymeric micelles form by self-assembly of amphiphilic block copolymers in an aqueous environment | Supported | PMID 24795633 (Review; body text) | "Polymeric micelles are spherical, colloidal, supramolecular nano-constructs (10–100 nm) usually formed from the self-assembly of amphiphilic block copolymers which consist of both hydrophilic and hydrophobic units in an aqueous environment" |
| D1 (description only) | Self-assembly happens above the CMC | Supported | PMID 24795633 (body) | "This self-assembly of amphiphilic monomers is entropically favored, and occurs above their critical micelle concentration (CMC) to result in the formation of micelles with a core-shell structure" |
| D2 (description only) | Hydrophobic block forms the core; hydrophilic block forms the corona | Supported | PMID 24795633 (body) | "The hydrophobic portion of the block copolymer forms the core of micelles, while the hydrophilic portion forms the shell or the corona" |
| C5 / D3 | Hydrophobic drug is loaded in the core | Supported | PMID 24795633 (body) | "The most important advantage of polymeric micelles is their ability to solubilize poorly water soluble or hydrophobic drugs within their core" |
| (general) | Micelles are ball-shaped carriers that hold other substances | Supported (simplified) | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/micelle | "A tiny particle made of substances that are soluble in water and that come together to form a ball-like shape. These particles can carry other substances inside them." This lay definition simplifies amphiphilicity and is used only as general support. |

**Text and visual problems:**
- In the image (from the description):
  - **Misspelling "Hydrophiliic block"**
  - Double spaces: "Amphiphilic  block", "hydrophobic  core"
  - Inconsistent capitalization
  - The drug appears only in the product, not as an input
  - Corona chains are not attached to the core bars, and the counts don't match (about 14–16 chains vs about 12 bars)
  - The two connectors are styled differently
  - The legend is crowded
- In the caption (from the inventory): the stray space in "self -assembly".

**Figure verdict: Needs review.** All claims are Supported, but there is a misspelling in the image and other visual problems.

---

## Figure 28.2.4 — Gold nanoparticles (dark-field image)

**Caption (whole caption in bold):** "Gold nanoparticles have many properties that make them exciting objects of study in cancer research. For example, they are nontoxic, can carry a variety of therapeutic and diagnostic agents, and are small enough to reach targets in the body that other delivery systems can't. This dark-field image shows the delivery of gold nanoparticles (yellow dots) into the cytosol of cells." Source: Sapozhnikova, Sokolov, Richards-Kortum (M.D. Anderson; Rice University), NIH Image Gallery, via Wikimedia Commons.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| C1 | AuNPs are exciting objects of cancer research | Not an image claim | n/a |
| C2 | AuNPs are nontoxic | Not an image claim | n/a |
| C3 | AuNPs carry therapeutic and diagnostic agents | Not an image claim | n/a |
| C4 | AuNPs are small enough to reach targets other systems can't | Not an image claim | n/a |
| C5 | The image is a dark-field image | "consistent with a dark-field or similar illumination" | Shown |
| C6 | Gold nanoparticles appear as yellow dots | Tiny bright speckles "white, gold and some coloured" over the whole field, including the black cell-free background, which "look like debris, dust or noise". The yellow appears mainly as a "fine yellow-olive network of thin fibres". | **Conflicting** (only partly shown) |
| C7 | The particles are delivered into the cytosol of cells | The speckles are spread over both cells and empty background. Nothing marks them as intracellular. | **Conflicting** |
| C8 | The image shows cells | "A dense field of cultured cells", most with one nucleus | Shown |

**Classification: Conflict.** The description does not clearly show yellow dots confined to cells. Speckles that also cover the empty background, and yellow that appears as a fibrous network, do not fit "delivery … into the cytosol". This may be a resolution or interpretation issue rather than a wrong caption, but it needs a human check against the original image record.

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1 | AuNPs are actively studied for cancer | Supported | PMID 33928072 (Review, *Front Bioeng Biotechnol* 2021, abstract) | "gold nanoparticles … have been engineered to serve as targeted delivery vehicles, molecular probes, sensors, and so on" |
| C2 | AuNPs are nontoxic | **Contradicted** | PMID 33912692 (Review, "Toxicity of gold nanoparticles (AuNPs): A review", 2021; abstract and body, PMC8063742) | "Some studies have shown that AuNPs are not toxic, though many other studies contradict this statement." … "the primary toxicity and its extent is collectively determined by the characteristics, preparations and physicochemical properties of the NPs." |
| C2 (counter-evidence noted) | | | PMID 24445488 (Review, *Nanoscale* 2014, abstract) | "Due to their ease of synthesis, straightforward surface functionalization, and non-toxicity…". Some reviews do call AuNPs non-toxic. The blanket "nontoxic" is still contradicted by a dedicated toxicity review, and PMID 31057102 notes in vivo "bioaccumulation and cytotoxicity" data. Suggested wording: "generally considered biocompatible, although toxicity depends on size, surface and dose". |
| C3 | AuNPs can carry various therapeutic and diagnostic agents | Supported | PMID 31057102 (Review, *Curr Med Chem* 2019, abstract) | "gold nanoparticles as versatile therapeutic agents playing many roles, such as targeted delivery systems (anticancer agents, nucleic acids, biological proteins, vaccines), theranostics … bioimaging" |
| C3 (general) | | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nanoparticle | "In medicine, nanoparticles can be used to carry antibodies, drugs, imaging agents, or other substances to certain parts of the body." |
| C4a | AuNPs are small enough to reach targets in the body (such as the tumor microenvironment) | Supported (simplified) | PMID 33928072 (abstract) | "Their small size and surface characteristics enable them to extravasate and access the tumor microenvironment (TME)" |
| C4b | …targets "that other delivery systems can't" reach | **Not found** | Searched the reviews above | No fetched review claims AuNPs reach targets that other nanocarriers cannot. Liposomes and micelles in the same size range also extravasate (see 28.2.1, 28.2.2). |
| C5 | AuNPs are imaged by dark-field microscopy | Supported | PMID 33928072 (body, PMC8076689) | "dark-field microscopy (DFM) and two-photon luminescence (TPL) primarily use the light scattering property of GNPs" |
| C6/C7 | This specific image shows AuNPs (yellow dots) delivered into the cytosol | **Not found** | The credited source (NIH Image Gallery via Wikimedia Commons) is not an allowed domain. NCI Visuals Online was unreachable. | No allowed source text describes this image. |
| D1 (description only) | The image shows cultured cells with one nucleus each | Not found (image-specific) | — | No allowed source describes the image. The cytoplasm definition (https://www.cancer.gov/publications/dictionaries/cancer-terms/def/cytoplasm: "The fluid inside a cell but outside the cell's nucleus") only defines the term the caption uses. The NCI Dictionary has no "cytosol" entry (404). |

**Text and visual problems from the description:**
- No labels, scale bar, magnification or stain information
- Bright speckles cover the cell-free background and look like debris or noise
- Overexposed white blobs and streaks
- The caption is formatted entirely in bold (see the inventory)

**Figure verdict: Needs review.** There is a caption/description conflict, one Contradicted claim, two Not found claims, and visual problems.

---

## Figure 28.3.1 — The Blood-Brain Barrier

**Caption:** "This image shows a dense network of blood vessels (red) and nuclei (blue) obtained from mouse brain tissue that was optically cleared to look deeper into the tissue than otherwise possible. The brain's blood vessels are nearly impermeable, allowing only the passage of key nutrients while blocking that of harmful substances. Unfortunately, this blood-brain barrier (BBB) also excludes most therapeutics. By designing drug-containing nanoparticles that can 'hitchhike' across the BBB, researchers hope to finally penetrate the barrier, and deliver life-saving drugs to cancers in the brain. Pictured here is brain tissue before exposure to the experimental nanoparticles." Source: Emily Wyatt, Mark Davis, Caltech, via NCI Visuals Online.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| C1 | Dense network of blood vessels (red) | "A network of thin, branching, curving tubes" in red/magenta that interconnect | Shown (identity of the red signal not labeled) |
| C2 | Nuclei (blue) | "Very densely packed small round-to-oval blue objects (nucleus-like)" | Shown (identity not labeled) |
| C3 | Mouse brain tissue | No label | Not shown |
| C4 | Optically cleared tissue | No label | Not shown |
| C5–C8 | BBB function, exclusion of therapeutics, nanoparticle hitchhiking | Not image claims | n/a |
| C9 | Imaged before nanoparticle exposure | No label | Not shown |

**Classification: Match.** Nothing in the description conflicts with the caption. The species, clearing and timing claims simply can't be seen in an unlabeled micrograph.

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1–C4, C9 | This image is optically cleared mouse brain, red = vessels, blue = nuclei, imaged before nanoparticle exposure | **Not found** | NCI Visuals Online (the credited source) was unreachable (DNS failure). Even if it had loaded, its record is the origin of this caption text, so it could only confirm attribution, not the claims. | No independent allowed source describes this image. |
| C4 (general) | Optical clearing lets you image deeper into tissue | Supported | PMID 26186186 (Review, "Clarifying Tissue Clearing", *Cell* 2015, abstract) | "because of the obscuring effects of light scatter, imaging deep into a tissue volume is problematic. Although efforts to eliminate the scatter by 'clearing' the tissue…" |
| C4 (general) | (independent) | Supported | PMID 31896771 (Review, *Nat Rev Neurosci* 2020, abstract) | "State-of-the-art tissue-clearing methods provide subcellular-level optical access to intact tissues from individual organs" |
| C5 | Brain blood vessels are nearly impermeable | Supported (simplified) | PMID 22929442 (Pardridge 2012, Review, abstract) | "The blood-brain barrier (BBB) prevents the brain uptake of most pharmaceuticals. This property arises from the epithelial-like tight junctions within the brain capillary endothelium." |
| C6 | Only key nutrients pass, while harmful substances are blocked | Supported (simplified) | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/blood-brain-barrier | "helps keep harmful substances from reaching the brain. The blood-brain barrier lets some substances, such as water, oxygen, carbon dioxide, and general anesthetics, pass into the brain." The NCI list also includes anesthetics and gases, not "only key nutrients"; PMID 22929442 also describes lipid-soluble small drugs (<400 Da) crossing by free diffusion. So "only nutrients" is a simplification. |
| C7 | The BBB excludes most therapeutics | Supported | PMID 15717053 (Pardridge 2005, Review, abstract) | "excludes from the brain approximately 100% of large-molecule neurotherapeutics and more than 98% of all small-molecule drugs" |
| C7 (independent) | | Supported | NCI Dictionary, /def/blood-brain-barrier (above) | "It also keeps out bacteria and other substances, such as many anticancer drugs." |
| C8a | Nanoparticles can be designed to "hitchhike" across the BBB | Supported (simplified) | PMID 38615157 (Review, 2024, abstract) | "By hitchhiking cells, such as macrophages, red blood cells, monocytes, neutrophils, and platelets, nanoparticles can be internalized or attached to cells … CMNDDs can easily … cross biological barriers, such as the blood-brain barrier". "Hitchhike" is used loosely here. PMID 22929442 describes the related receptor-mediated "molecular Trojan horse" approach. |
| C8b | The aim is to deliver drugs to brain cancers | Supported | PMID 37415556 (Review, *Small* 2023, abstract) | "nanomedicine has made remarkable progress and expanded its application in brain drug delivery, providing a new treatment for brain tumors … the mechanism of nanomaterials crossing the blood-brain barrier is summarized." |
| C8c | "…finally penetrate the barrier" | Supported (simplified) | PMID 27678178 (Review, 2016, abstract) | "Although many articles have demonstrated delivery of metal nanoparticles to the brain by crossing the BBB after systemic administration, the percentage of the injected dose that reaches this organ is low". Crossing is still limited, so "finally penetrate" is aspirational. |

**Text and visual problems from the description:**
- No labels, scale bar, magnification or channel legend
- Blue objects so dense they are hard to tell apart
- The description notes no impossible shapes or artifacts

**Figure verdict: Needs review.** The image-specific claims are Not found in any allowed source, and the image has no labels or legend to identify its signals.

---

## Figure 28.5.1 — Carbon-coated FeCo nanoparticles (thermal images)

**Caption:** Title "Carbon-Coated FeCo Nanoparticles as Sensitive Magnetic-Particle-Imaging Tracers with Photothermal and Magnetothermal Properties" + "Infrared thermal images of tumor-bearing mouse injected with carbon-coated iron-cobalt (FeCo) nanoparticles for in vivo magnetic hyperthermia therapy." Source: Song G et al., *Nat Biomed Eng* 2020;4(3):325-334, PMID 32015409, via NCI Visuals Online.

### Caption vs description

| # | Caption claim | Description | Mark |
|---|---|---|---|
| T1 | FeCo NPs are sensitive MPI tracers | No imaging data shown | Not shown |
| T2 | FeCo NPs have photothermal properties | Top block "FeCo@C-PEG +NIR": a bright hot spot at 10 min, compared with slight warming for "PBS+NIR" | Shown |
| T3 | FeCo NPs have magnetothermal properties | Bottom block "FeCo@C-PEG+ Magnetic field": a bright hot spot at 10 min | Shown |
| C1 | Infrared thermal images | False-colour thermal images with °C colour bars | Shown |
| C2 | Of a tumor-bearing mouse | "Outline of an animal body", with a dashed circle as region of interest. No tumor is labeled. | Not shown |
| C3 | Injected with FeCo nanoparticles | Two of the four rows are FeCo@C-PEG; the other two are **PBS controls** | Shown (partly; the caption doesn't mention the controls) |
| C4 | …for in vivo magnetic hyperthermia therapy | Only the bottom block uses a magnetic field. **The top block is NIR laser (photothermal) heating.** | **Conflicting** |

**Classification: Conflict.** The descriptive sentence says the images are for magnetic hyperthermia, but half the figure shows NIR photothermal heating. The title does mention photothermal properties, which softens the conflict but does not remove it.

### Fact-check

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| Citation | Source paper exists as cited | Bibliographic record confirmed only | PMID 32015409 (PubMed record fetched) | Title, journal, volume, pages and PMCID PMC7071985 match the caption. Its publication type is "Journal Article" (primary research), **not a review**, so its abstract was not used to support any scientific claim. |
| T1 | Carbon-coated FeCo (FeCo@C-PEG) nanoparticles are sensitive MPI tracers | Supported (simplified) | PMID 35846005 (Review, *Front Physiol* 2022; body, PMC9285659) | "Other multimodal tracers have facilitated the generation of a stronger imaging signal, hyperthermia therapy, and the long-term monitoring of cancer using, for example, FeCo@C PEG … (… Song et al., 2020)". The review says "stronger imaging signal" without giving the quantitative sensitivity claim. |
| T3 / C4 | FeCo@C-PEG gives magnetothermal heating (magnetic hyperthermia) | Supported (simplified) | PMID 35846005 (as above) and PMID 38606627 (Review, abstract) | 35846005: FeCo@C PEG used for "hyperthermia therapy". 38606627: "Magnetic hyperthermia in cancer therapy aims to increase the temperature of the body tissue by locally delivering heat from the magnetic nanoparticles to cancer cells with the aid of an external alternating magnetic field". |
| T3 (mechanism) | Magnetic nanoparticles heat in an alternating magnetic field | Supported | PMID 39395441 (Review, "Roadmap on magnetic nanoparticles in nanomedicine", 2024; body, PMC11539342) | "When subjected to an alternating magnetic field (AMF), MNPs generate heat, mechanical force, and/or electric fields at the nanoscale." The same review notes MNPs are "composed of magnetic cores made from materials such as iron, cobalt, nickel, or their alloys". |
| T2 | FeCo@C-PEG specifically has photothermal properties | **Not found** | Searched PMID 35846005, 39395441, 32042345, 36004758 (abstract only) and PubMed for FeCo + photothermal reviews | No fetched review text attributes photothermal behaviour to FeCo@C nanoparticles. Only the primary paper says this, and it is not allowed. |
| T2 (general) | NIR irradiation of nanoparticles can heat tumors (photothermal effect) | Supported | PMID 32042345 (Review, *Theranostics* 2020; body, PMC6993224) | "Under NIR laser irradiation, PCB1-Bro underwent efficient photothermal conversion to increase the temperature around tumor" |
| C1–C3 | These are infrared thermal images of a tumor-bearing mouse injected with FeCo NPs | **Not found** | NCI Visuals Online unreachable. The primary paper is not allowed. | No allowed source describes this image. |
| (general) | Hyperthermia therapy uses heat to damage cancer cells | Supported | NCI Dictionary, https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hyperthermia-therapy | "A type of treatment in which body tissue is exposed to high temperatures to damage and kill cancer cells or to make cancer cells more sensitive to the effects of radiation and certain anticancer drugs." |
| D1 (description only) | The temperature scales are 30–55 °C (NIR) and 21.9–50 °C (magnetic) | Not found (image-specific) | — | Only the primary paper could confirm this. |

**Text and visual problems from the description:**
- "oC" used instead of "°C"
- Inconsistent spacing around "+"
- Two different colour scales with no tick marks
- Very low resolution (249 × 422 px)
- The rotated label may be clipped
- The ring heats in the PBS control
- The FeCo area looks warm already at 0 min
- No dashed circles in the bottom block
- A possible tiny artifact mark

**Inventory issues:**
- The title is the paper's title word for word, and the alt text duplicates it.
- The figure sits beside a paragraph on RBC/iron-oxide systems, and the chapter text never mentions FeCo.

**Figure verdict: Needs review.** There is a caption/description conflict (magnetic hyperthermia vs NIR panels), several Not found claims (the photothermal property and all image-specific claims), visual problems, and a placement issue.

---

## Chapter-level notes (from the inventory)

- **Figure count and numbering:**
  - There are 6 figures: 28.2.1–28.2.4, 28.3.1 and 28.5.1.
  - There are no numbering gaps or duplicate numbers.
  - Sections 28.1, 28.4 and 28.6 have no figures. The inventory flags that 28.4 "Nanomaterials for Imaging and Diagnosis" has none at all.
- **No in-text references:** none of the six figures is called out in the body text ("see Figure X"), and the text references no figures that don't exist.
- **Shared source:** 28.2.1 and 28.2.3 share the Jhaveri & Torchilin 2014 credit. This check confirmed both captions are word for word the legends of that paper's Figures 2 and 1 (PMC4007015), so the shared credit is correct.
- **Inconsistent caption style:**
  - 28.2.1 ends its title with ":".
  - 28.2.2 is title-only.
  - 28.2.4 is entirely bold.
  - 28.5.1's alt text duplicates its title.
  - 28.2.3 has the typo "self -assembly".
- **Placement:** 28.5.1 (FeCo) sits after a paragraph on RBC/iron-oxide/Ce6/doxorubicin systems, and FeCo is never mentioned in the text.
- **File housekeeping:**
  - All image files use the legacy `27-*` names, though the paths still resolve.
  - `public/images/27-1-1.png` is unused (probably an older raster of 28.2.1).
  - The old `/images/chapter27/` paths were flattened.
- **Merge `dba47eb`:** no figures were lost. All six carried over from the Chapter 27 nanotech content. The old Chapter 28 (Clinical Trials) had no images and only a dangling "(see Figure 3-4)" reference, which has since been removed.
- **Cross-figure issue found in this check:** the "nontoxic" claim in 28.2.4 is Contradicted. The chapter body text may make the same claim and is worth searching.

---

## Method limits

### How sources were accessed
- **PubMed:** searched and fetched with NCBI E-utilities (`eutils.ncbi.nlm.nih.gov`, `esearch`/`efetch`, db=pubmed). Every cited PubMed item was checked to carry the publication type "Review", except PMID 32015409, which was fetched only to verify the citation.
- **Full text:** read from PubMed Central (`efetch` db=pmc) for reviews with a PMCID. PMC is NCBI's full-text archive for these same PubMed review records. If PMC full text is considered outside "PubMed review articles", note that the following passages come from PMC body text rather than abstracts:
  - PMID 24795633 (PMC4007015)
  - PMID 26648870 (PMC4664963)
  - PMID 27375783 (PMC4924503)
  - PMID 33912692 (PMC8063742)
  - PMID 33928072 (PMC8076689)
  - PMID 35846005 (PMC9285659)
  - PMID 39395441 (PMC11539342)
  - PMID 32042345 (PMC6993224)
  - PMID 31382369 (PMC6722551)
  - PMID 37919282 (PMC10622502)
- **NCI Dictionary:** the `www.cancer.gov/publications/dictionaries/cancer-terms/def/<term>` pages returned HTTP 200 but contain only a JavaScript application shell, with no definition text. Definition text was retrieved from NCI's glossary API, `webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`, which is cancer.gov's own data service for the same entry. All definitions used are the Patient-audience versions.
- **Search engines:** no general web search (WebSearch) was run. All candidate sources were found with PubMed's own search (E-utilities esearch) and NCI's glossary API.
- **NCBI Gene and NCBI Bookshelf:** not queried. No figure makes a gene-level claim, and PubMed reviews plus the NCI Dictionary covered the concepts.
- **Use of fetched text:** every verdict quotes text fetched in this session. No verdict rests on search snippets or background knowledge. Where no allowed text was found, the claim is marked Not found, even when the claim is probably correct (e.g., folate as a "small molecule" ligand).

### Could not be reached
- **NCI Visuals Online (`visualsonline.cancer.gov`):** the host could not be resolved (DNS failure), both from the shell (`curl: (6) Could not resolve host`) and from a separate web-fetch agent (`getaddrinfo ENOTFOUND`). As a result, the image records credited for 28.3.1 and 28.5.1 (and possibly 28.2.4) could not be checked.
- **NIH Image Gallery and Wikimedia Commons:** credited sources for 28.2.4 and other figures. Not fetched, because they are not allowed sources.
- **Missing NCI Dictionary entries:** these API requests returned 404 (no such entry): `photothermal-therapy`, `gold-nanoparticle`, `theranostics`, `magnetic-hyperthermia`, `cytosol`, `nucleus-of-a-cell`.
- **PubMed rate limit:** three E-utilities requests hit HTTP 429 (rate limit). All three were rerun successfully (see log).
- **PMC9626731:** fetched (PMID 36163543), but no body text was available (0 characters extracted). Not used.

### Access log (every request, in order)

Status is HTTP status; `000` = no connection. E-utilities URLs are abbreviated as `eutils/…` = `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/…`, and the `&tool=factcheck` parameter is omitted.

**Initial connectivity checks (before logging script)**
1. 200 · `eutils/esearch.fcgi?db=pubmed&term=enhanced+permeability+retention+effect+lymphatic+drainage+AND+review[pt]` (empty body on first try)
2. 200 · `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/liposome` (status only)
3. 200 · `eutils/esearch.fcgi?db=pubmed&term=enhanced permeability retention lymphatic drainage AND review[pt]` → 13 hits (PMIDs 35597441, 41365275, 17671892, 27547843, 10699287, 37042320, 25385142, 28066677, 24993430, 41495179)

**Source-paper lookup**
4. 200 · `eutils/esearch … term=10.3389/fphar.2014.00077[doi]` → 24795633
5. 200 · `eutils/esearch … term=10.3389/fphar.2015.00286[doi]` → 26648870
6. 200 · `eutils/esearch … term=32015409[pmid]` → 32015409
7. 200 · `eutils/efetch db=pubmed id=24795633,26648870,32015409`
8. 200 · `eutils/efetch db=pmc id=4007015` (Jhaveri & Torchilin full text)
9. 200 · `eutils/efetch db=pmc id=4664963` (Sercombe et al. full text)

**NCI Dictionary HTML pages (all 200, JavaScript shell with no definition text)**
10–32. `https://www.cancer.gov/publications/dictionaries/cancer-terms/def/` + `liposome`, `nanoparticle`, `blood-brain-barrier`, `micelle`, `angiogenesis`, `endothelial-cell`, `hyperthermia-therapy`, `hyperthermia`, `polyethylene-glycol`, `photothermal-therapy`, `gold-nanoparticle`, `nanotechnology`, `lymphatic-vessel`, `lymph`, `theranostics`, `magnetic-hyperthermia`, `dark-field-microscopy`, `liposomal-doxorubicin`, `pegylated-liposomal-doxorubicin-hydrochloride`, `monoclonal-antibody`, `cytoplasm`, `cytosol`, `nucleus`

**NCI glossary API (`https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>`)**
33–54.
- 200: `liposome`, `nanoparticle`, `blood-brain-barrier`, `micelle`, `angiogenesis`, `endothelial-cell`, `hyperthermia-therapy`, `polyethylene-glycol`, `nanotechnology`, `lymphatic-vessel`, `monoclonal-antibody`, `cytoplasm`, `nucleus`, `blood-vessel`, `targeted-therapy`, `lymphatic-system`
- 404: `photothermal-therapy`, `gold-nanoparticle`, `theranostics`, `magnetic-hyperthermia`, `cytosol`, `nucleus-of-a-cell`

**PubMed searches (esearch, sort=relevance, retmax=8)**
55. 200 · `gold nanoparticles[ti] AND toxicity[ti] AND review[pt]` → 14 hits
56. 200 · `gold nanoparticles[ti] AND cancer[ti] AND (drug delivery OR theranostic) AND review[pt]` → 75
57. 200 · `gold nanoparticles AND dark-field AND imaging AND review[pt]` → 5
58. **429** · `blood-brain barrier[ti] AND drug delivery AND (98% OR "small molecule drugs") AND review[pt] AND Pardridge[au]` (rerun at #84)
59. 200 · `blood-brain barrier[ti] AND nanoparticles[ti] AND brain tumor AND review[pt]` → 10
60. 200 · `hitchhiking AND (nanoparticles OR cell) AND blood-brain barrier AND review[pt]` → 10
61. 200 · `tissue clearing[ti] AND review[pt]` → 60
62. **429** · `FeCo AND nanoparticles AND (magnetic particle imaging OR hyperthermia) AND review[pt]` (rerun at #83)
63. 200 · `magnetic hyperthermia[ti] AND alternating magnetic field AND cancer AND review[pt]` → 34
64. 200 · `photothermal therapy[ti] AND near-infrared AND nanoparticles AND review[pt]` → 47
65. 200 · `theranostic liposomes AND review[pt]` → 673
66. 200 · `liposomes AND targeting ligands AND folate AND small molecule AND review[pt]` → 6

**PubMed record fetches (efetch db=pubmed)**
67. 200 · ids 38612865, 33912692, 26002248, 26323426, 19587967, 21082078, 37514054, 33928072, 31057102, 24445488, 38380656, 37046039
68. 200 · ids 34026447, 37415556, 27678178, 37150326, 38615157, 31219666, 32196991, 31896771, 26186186

**More PubMed searches**
69. 200 · `Pardridge WM[au] AND blood-brain barrier[ti] AND review[pt]` → 47
70. 200 · `blood-brain barrier[ti] AND "small molecule" AND "large molecule" AND review[pt] AND brain drug delivery` → 6
71. 200 · `magnetic particle imaging[ti] AND tracers AND review[pt]` → 29
72. 200 · `iron-cobalt OR FeCo AND nanoparticles AND review[pt]` → 13
73. 200 · `liposomes[ti] AND theranostic[ti] AND review[pt]` → 3

**Further fetches**
74. 200 · efetch db=pubmed, ids 22929442, 15717053, 38809214, 35846005, 34047311, 36004758, 39395441, 36163543, 36504007, 35672632, 34415728, 28135901, 27375783, 21812415, 38606627, 36318111, 37060228, 36201623
75–80. 200 · efetch db=pmc, ids 11539342, 9285659, 4924503, 8063742, 8076689, 9626731 (the last returned no body text)

**Searches for FeCo photothermal and a photothermal definition**
81. 200 · `(FeCo OR "iron-cobalt") AND photothermal AND review[pt]` → 2 (both off-topic: PMIDs 39324063, 33690998)
82. 200 · `magnetic particle imaging AND photothermal AND review[pt] AND free full text[sb]` → 5
82a. 200 · `photothermal therapy[ti] AND "light into heat" AND review[pt] AND free full text[sb]` → 0
82b. **429** · efetch db=pubmed, ids 37919282, 31382369, 19296227, 21196238 (rerun as 82c with a revised ID list)
82c. 200 · efetch db=pubmed, ids 37919282, 31382369, 39324063, 33690998, 32042345, 35591689
82d–f. 200 · efetch db=pmc, ids 6722551, 6993224, 10622502

**NCI Visuals Online (unreachable)**
82g–i. 000 (DNS failure) · `https://visualsonline.cancer.gov/search.cfm?searchtype=text&searchtext=` + `blood-brain+barrier+nanoparticles`, `FeCo`, `gold+nanoparticles`
82j. Connectivity check: `visualsonline.cancer.gov` → `curl: (6) Could not resolve host`. `www.cancer.gov` → 200.
82k–m. Web-fetch agent, `visualsonline.cancer.gov/search.cfm?…searchtext=` + `blood-brain%20barrier`, `FeCo`, `gold%20nanoparticles` → all `getaddrinfo ENOTFOUND`

**EPR reviews and reruns**
82n. 200 · efetch db=pubmed, ids 35597441, 27547843, 28066677, 25385142
83. 200 · rerun of #62 → 2 hits (36163543, 21661754)
84. 200 · rerun of #58 → 5 hits (22929442, 15717053, 17198973, 33207605, 25936389)
85. 200 · efetch db=pubmed, id 21661754 (pre-2020 review; does not mention FeCo@C; not used)

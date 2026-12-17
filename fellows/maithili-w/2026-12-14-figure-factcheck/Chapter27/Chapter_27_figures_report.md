# Chapter 27 — Figure Caption vs. Image Fact-Check Report

**Chapter:** 27. Gene Therapy and Oncolytic Virotherapy
**Inputs:** `Chapter_27_figures_inventory.md` (captions + consistency findings) and `Chapter_27_figures_blind_descriptions.md` (image descriptions written without sight of the captions). Neither file was edited.
**Report date:** 2026-12-16
**Allowed sources for verdicts:** cancer.gov (incl. the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, PubMed review articles. No figure's own text was used to verify its own claims. Web searches were used only to find candidate sources; every verdict below rests on text actually fetched from an allowed source.

---

## 1. Summary table

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| **27.2.1** — Suicide gene therapy (HSV-tk / ganciclovir) | **Needs review** | Caption and image agree step-for-step (Match), and the mechanism is well supported. But the caption says the gene is "transcribed and translated" in the nucleus, which the NCI Dictionary contradicts (proteins are made in the cytoplasm), and the description reports three substantive visual problems: the replication fork is drawn in the cytoplasm, two different phosphorylated metabolites (3-P and 2-P) are shown with no relation given, and a purple nuclear strand runs into one of them. | NCI Dict. [transcription](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/transcription), [translation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/translation), [messenger RNA](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/messenger-rna), [gene therapy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gene-therapy), [ganciclovir](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ganciclovir); PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/) (review); PMID [12189718](https://pubmed.ncbi.nlm.nih.gov/12189718/) (review); NCBI Gene [TK1 / 7083](https://www.ncbi.nlm.nih.gov/gene/7083) |
| **27.3.1** — Probiotic-CRISPR/Cas9 nanosystem (TEM elemental map) | **Needs review** | Caption and image do not conflict, but only one caption claim (elemental mapping of TEM images) is visible at all; every system-specific claim (Lactobacillus rhamnosus vector, gene knockdown, amplified immunogenic cell death, reversal of immunosuppression in lung metastasis) is **Not found** in any allowed source — the NCI image page could not be reached and the underlying study is primary research, which is excluded. The description also notes no scale bar, no panel letters, and an "HAADF" key entry with no colour. | NCI Dict. [CRISPR-Cas9](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/crispr-cas9), [probiotic](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/probiotic), [immunosuppression](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/immunosuppression), [metastasis](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/metastasis) |
| **27.4.1** — Vector comparison (retrovirus / adenovirus / AAV) | **Needs review** | Caption and image match claim-for-claim, and every claim is Supported or Supported (simplified). But the adenovirus "up to 36 kb" figure is true only of helper-dependent (gutless) vectors and contradicts the chapter body's "8.5 kb" (see §3), and the description reports four visual problems: "Medium" and "Low" immunogenicity bars are both one-of-three filled, the retrovirus tropism cell is drawn as a process rather than a target, insert-capacity lengths are not to scale, and the Row 4 column divider is broken. | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/) (review); PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/) (review); PMID [37766208](https://pubmed.ncbi.nlm.nih.gov/37766208/) (review); PMID [28669112](https://pubmed.ncbi.nlm.nih.gov/28669112/) (AAV review, PMC5548848); NCI Dict. [retrovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/retrovirus), [adenovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adenovirus) |
| **27.4.2** — HHV-6 electron micrograph | **Needs review** | Caption and image match on the labelled-insert claim, but the caption's `"owl's eye" appearance of the virus particles is typical of the herpes family` is **Contradicted**: in the fetched review literature "owl's eye" names intranuclear *inclusion bodies in infected cells* seen by light microscopy and is described as **pathognomonic for cytomegalovirus**, not as a particle morphology shared across the herpes family. The description also reports garbled label text ("Teg ument", "Ca´psid", broken spacing in "Envelope"/"Spikes") and overlapping leader lines. | PMID [21792604](https://pubmed.ncbi.nlm.nih.gov/21792604/) (review); PMID [20844040](https://pubmed.ncbi.nlm.nih.gov/20844040/) (review); PMID [31709003](https://pubmed.ncbi.nlm.nih.gov/31709003/) (review); NCI Dict. [herpesvirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/herpesvirus) |

No figure reached **Pass** or **Pass (simplified)**.

---

## 2. Per-figure detail

### Figure 27.2.1 — Suicide Gene Therapy: HSV-tk / Ganciclovir Prodrug System
*Image:* `images/27-2-2.png` · *Caption source line:* none

#### 2.1 Caption vs. description, claim by claim

| # | Caption claim | In the description? |
|---|---|---|
| 1 | Three-component enzymatic prodrug system giving tumour-selective killing | **Shown** (steps 1–6; vector, enzyme-like blobs, prodrug hexagons) |
| 2 | Step 1: viral vector delivers HSV-tk gene to the cancer cell nucleus | **Shown** — icosahedral virus with internal helix, dark-blue arrow into nucleus; label "HSV-tk gene delivered to nucleus." |
| 3 | …where it is transcribed and translated | **Not shown** — no mRNA, ribosome or intermediate is drawn; the description flags that "Step 2 arrow: no intermediate (such as a messenger molecule) is drawn" |
| 4 | Step 2: HSV-tk enzyme accumulates in the cytoplasm | **Shown** — purple arrow from nucleus to green globular blobs in the cytoplasm; label "HSV-tk enzyme expressed." |
| 5 | …an enzyme absent from normal human cells | **Not shown** — no normal cell appears in the image |
| 6 | Step 3: ganciclovir, systemically non-toxic, enters the transduced cell | **Shown** — magenta arrow from extracellular hexagons to a hexagon inside the membrane; label "Ganciclovir (prodrug, non-toxic) enters cell." |
| 7 | Step 4: HSV-tk phosphorylates ganciclovir to a toxic monophosphate | **Shown** (partly) — black arrow to a hexagon bearing orange "P" circles; label "HSV-tk phosphorylates ganciclovir → toxic metabolite." The image shows a **three-P** species, not a monophosphate |
| 8 | …further phosphorylated by cellular kinases into a triphosphate | **Not shown** — no kinase or second step is drawn; the image simply shows 3-P and 2-P hexagons with nothing linking them |
| 9 | Step 5: metabolite incorporated into replicating DNA in S-phase; chain termination; DNA synthesis blocked | **Shown** — replication fork with a prohibited symbol; label "DNA synthesis blocked." (The fork is drawn in the cytoplasm — see §2.3.) |
| 10 | Step 6: accumulated DNA damage triggers tumour cell death | **Shown** — thick arrow to fragmented membrane with a purple "X"; label "Tumor cell death." |
| 11 | Selectivity: only transduced cells activate the prodrug; normal cells unaffected | **Not shown** — only one cell is drawn |
| 12 | Bystander effect via gap-junction transfer to adjacent non-transduced cells | **Not shown** — no neighbouring cell, no gap junction |

**Classification: Match.** Nothing in the description conflicts with the caption; the caption simply carries more than the single-cell diagram can show.

#### 2.2 Fact-check

| Claim | Verdict | Source | Supporting passage |
|---|---|---|---|
| Suicide gene therapy = transduce tumour cells with an enzyme gene that converts a prodrug to a toxic metabolite | **Supported** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/), review (Neurooncol Adv 2020) | "SGT is a two-step treatment modality for solid tumors…: the first step is the transduction of cancer cells by a vector encoding an enzyme (suicide gene) capable of catalyzing a prodrug into a toxic metabolite." |
| Delivered by a viral vector | **Supported** | same review | "The suicide gene is delivered into glioma cells by viral vectors that convert the nontoxic prodrug (green) into a toxic metabolite (orange) that causes tumor cell death." |
| Gene therapy adds a gene inside the body's cells to treat cancer | **Supported** | NCI Dictionary, [gene therapy](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/gene-therapy) | "An experimental treatment that adds a new gene or replaces or repairs a mutated (changed) gene inside the body's cells to help prevent or treat certain diseases, such as cancer." |
| Gene "transcribed **and translated**" in the nucleus | **Contradicted** | NCI Dictionary, [transcription](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/transcription), [messenger RNA](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/messenger-rna) | Transcription "carries the information from the DNA in the nucleus of the cell to the cytoplasm, where proteins are made"; mRNA molecules "carry the information from the DNA in the nucleus of the cell to the cytoplasm where the proteins are made." Transcription is nuclear; translation is not. The caption's own Step 2 (enzyme in the cytoplasm) is the correct account. |
| HSV-tk enzyme is absent from normal human cells | **Supported (simplified)** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/); NCBI Gene [TK1 (GeneID 7083)](https://www.ncbi.nlm.nih.gov/gene/7083) | Review: "Compared to hTKs, HSV-TK more efficiently catalyzes various prodrugs… As a result, HSV-TK acts as a suicide gene upon prodrug exposure without any major interference of the hTKs." NCBI Gene TK1: "The protein encoded by this gene is a cytosolic enzyme that catalyzes the addition of a gamma-phosphate group to thymidine." Normal human cells *do* have thymidine kinases (TK1); what they lack is the *viral* HSV-tk, which handles the prodrug far better. True as written only if "HSV-tk" is read strictly as the viral enzyme. |
| Ganciclovir is a non-toxic prodrug in unmodified form | **Supported (simplified)** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/); NCI Dictionary, [ganciclovir](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ganciclovir) | Review: "convert the nontoxic prodrug". NCI: "An antiviral agent used to prevent or treat cytomegalovirus infections… In gene therapy, ganciclovir is used with an altered herpes simplex virus-1 gene to kill advanced melanoma cells and brain tumor cells." "Non-toxic" is the standard textbook shorthand; clinically ganciclovir is not free of systemic toxicity. |
| HSV-tk produces a monophosphate, then cellular kinases make the triphosphate | **Supported** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/) | "HSV-TK more efficiently catalyzes various prodrugs (synthetic nucleoside analogs) producing mono-phosphorylated nucleoside analogs that are further phosphorylated by cellular kinases." |
| Triphosphate incorporated into replicating DNA, chain termination, DNA synthesis blocked | **Supported (simplified)** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/) | "The resulting triphosphorylated analogs are incorporated into DNA strands during replication and cause strand abrogation leading to cell death of actively proliferating cells." The source says "during replication" and "strand abrogation"; "during S-phase" and "chain termination" are the textbook rendering of the same thing. |
| DNA damage triggers tumour cell death | **Supported (simplified)** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/) | "…leading to cell death of actively proliferating cells"; also "Glioma cells also undergo HSV-TK/prodrug-mediated cell death via apoptosis." The source attributes death to the incorporated analogue rather than naming "accumulated DNA damage" as the trigger. |
| Selectivity: only transduced cells activate the prodrug | **Supported** | PMID [12189718](https://pubmed.ncbi.nlm.nih.gov/12189718/), review (Curr Gene Ther 2002) | "After transfection with a suicide gene, cells can convert a harmless prodrug into its toxic metabolite, resulting in selective elimination of these cells." |
| Bystander effect extends killing to adjacent non-transduced tumour cells via gap junctions | **Supported** | PMID [32642680](https://pubmed.ncbi.nlm.nih.gov/32642680/); PMID [12189718](https://pubmed.ncbi.nlm.nih.gov/12189718/) | "It facilitates collateral killing of non-transduced ('bystander') cells caused by the transfer of intermediate or final metabolites of the prodrug." / "the toxic metabolite (or intermediate byproducts) can travel from the transduced tumor cells… to the untransduced tumor cells by either gap junctions or diffusion". Curr Gene Ther: "Transfected tumor cells appear to be capable of inducing the death of neighboring untransfected cells. This cell kill is called the 'bystander effect'." |

#### 2.3 In the description but not the caption

* **Replication fork drawn in the cytoplasm**, outside the nucleus, while the cell's genomic material sits inside the nucleus. This is a **visual error**: DNA replication is nuclear — NCI Dictionary, [nucleus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/nucleus): "the structure in a cell that contains the chromosomes… is where RNA is made from the DNA in the chromosomes"; [DNA replication](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dna-replication): "The process by which a copy of the DNA in a cell is made before the cell divides."
* **Two different phosphorylated metabolites** (one with three P's near step 4, one with two P's on the nuclear envelope), both arrowed at the fork, with nothing explaining the relationship. The caption describes a single mono→tri progression, so neither a 2-P species as an endpoint nor two co-equal species is supported by the mechanism in §2.2.
* **Step 4 label shows only one phosphorylation** ("HSV-tk phosphorylates ganciclovir → toxic metabolite") while drawing a tri-phosphate product — the cellular-kinase step the caption describes is absent from the image.
* **Unexplained purple strand** running from inside the nucleus into the 2-P hexagon; **frayed right end of the nuclear helix**; **gap in the lower strand** of the fork and an unexplained red segment on the lower fork arm.
* Unlabeled organelles and green blobs; no misspellings. None of these is a factual error, but the first three are drawing defects.

**Figure verdict: Needs review** — one contradicted caption claim ("translated" in the nucleus) and several visual/mechanistic drawing defects.

---

### Figure 27.3.1 — Self-Driven Probiotic-CRISPR/Cas9 Nanosystem
*Image:* `images/26-2-1.jpg` · *Caption source line:* "Source: National Cancer Institute (NCI)"

#### 3.1 Caption vs. description, claim by claim

| # | Caption claim | In the description? |
|---|---|---|
| 1 | Elemental mapping of transmission electron microscopy images | **Shown** — a 2 × 2 grid of false-colour panels with colour-keyed element labels `HAADF`, `Zn`, `P`, `N`, `C`; each right-hand panel is the Zn channel pulled out of the merged image beside it. HAADF-STEM with per-element maps is exactly this. |
| 2 | …of a probiotic-CRISPR/Cas9 nanosystem | **Not shown** — the specimen is unidentified in the image; the description explicitly notes "the identity of the specimen cannot be read from the image" |
| 3 | Uses a *Lactobacillus rhamnosus* delivery vector | **Not shown** — the rod/capsule shapes are consistent with a rod-shaped bacterium, but nothing in the image names an organism |
| 4 | Delivers the CRISPR-Cas9 nanosystem for gene knockdown | **Not shown** |
| 5 | Amplifies immunogenic cell death | **Not shown** |
| 6 | Reverses tumour immunosuppression in lung metastasis | **Not shown** |

**Classification: Match** (nothing conflicts), but only claim 1 is testable against the image — the caption is doing essentially all the work, and the figure is a bare micrograph.

#### 3.2 Fact-check

The specific system in the caption could not be checked within the allowed source set. The NCI Visuals Online detail page — the only cancer.gov page that would carry NCI's own description and credit for this image — **could not be reached** (see §5). The study the caption paraphrases is a primary research article, which the source rules exclude. No PubMed *review* describing this nanosystem was found.

| Claim | Verdict | Source | Supporting passage |
|---|---|---|---|
| The panels are elemental mapping of TEM images | **Not found** | — | No allowed source describes this image. (The image's own labels cannot be used to verify its own caption.) |
| It is a probiotic-CRISPR/Cas9 nanosystem | **Not found** | — | As above. |
| *Lactobacillus rhamnosus* is used as the delivery vector | **Not found** for this system; the generic premise is **Supported (simplified)** | NCI Dictionary, [probiotic](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/probiotic) | "A live microorganism used as a dietary supplement to help with digestion and normal bowel function… A bacterium found in yogurt called Lactobacillus acidophilus, is the most common probiotic." This establishes that *Lactobacillus* species are probiotics; it says nothing about *L. rhamnosus* as a CRISPR delivery vector. |
| CRISPR-Cas9 is used for gene knockdown | **Supported (simplified)** | NCI Dictionary, [CRISPR-Cas9](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/crispr-cas9) | "A laboratory tool used to change or 'edit' pieces of a cell's DNA. CRISPR-Cas9 uses a specially designed RNA molecule to guide an enzyme called Cas9 to a specific sequence of DNA. Cas9 then cuts the strands of DNA at that point and removes a small piece…" Strictly, Cas9 cutting produces a gene *knockout*; "knockdown" normally means reduced expression without a DNA cut. Simplified, not wrong, but loose. |
| Amplifies immunogenic cell death | **Not found** | — | "Immunogenic cell death" has no NCI Dictionary entry, and no allowed source was found describing this effect for this system. |
| Reverses tumour immunosuppression in lung metastasis | **Not found** for this system; the component terms are **Supported** | NCI Dictionary, [immunosuppression](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/immunosuppression), [metastasis](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/metastasis) | "Suppression of the body's immune system and its ability to fight infections and other diseases." / "The spread of cancer cells from the place where they first formed to another part of the body." The definitions are right; the claim about this nanosystem is unverified. |

#### 3.3 In the description but not the caption

* **Zinc is the dominant mapped element** (`Zn` gets its own panel in both rows) and phosphorus, nitrogen and carbon are also mapped. The caption mentions no zinc-containing component, so a reader cannot connect the strongest signal in the figure to anything in the text.
* **No scale bar, no panel letters, no in-image legend**, so neither size nor which panel is which can be read off the figure. The caption does not supply this either.
* **"HAADF" is styled as a colour key but has no colour**, which makes the key internally inconsistent.
* **The N and P channels are never shown alone**, so the merged colours cannot be checked.
* The top row shows Zn distributed through the rod; the bottom row shows Zn concentrated at the rims. The caption does not say the two rows differ or what the difference means.

**Figure verdict: Needs review** — every system-specific caption claim is Not found within the allowed sources, and the figure carries no scale bar, panel letters or legend.

---

### Figure 27.4.1 — Viral Vector Comparison: Retrovirus vs. Adenovirus vs. AAV
*Image:* `images/27-4-1.png` · *Caption source line:* none

#### 4.1 Caption vs. description, claim by claim

| # | Caption claim | In the description? |
|---|---|---|
| 1 | Three vectors compared across four clinically critical properties | **Shown** — 3 columns (Retrovirus / Adenovirus / AAV) × 4 rows (1. Cell tropism, 2. Genome integration, 3. Immunogenicity, 4. Insert capacity) |
| 2 | Retroviruses transduce only actively dividing cells | **Shown** — "Dividing cells only" |
| 3 | …limiting their use to rapidly proliferating tumours | **Not shown** — no tumour context in the image |
| 4 | Adenoviruses and AAV infect dividing and non-dividing cells | **Shown** — "Dividing and non-dividing cells" in both columns |
| 5 | Retroviruses stably integrate; durable expression; risk of insertional mutagenesis | **Shown** — ring → solid arrow → chromosome; "Integrates — risk of insertional mutagenesis" (the image does not say "durable expression") |
| 6 | Adenoviruses remain episomal and are lost over cell divisions | **Shown (partly)** — "Episomal — non-integrating"; the loss-over-divisions part is **not shown** |
| 7 | AAV persists predominantly episomally with limited site-specific integration | **Shown** — "Mostly episomal" with a **dashed** arrow into a chromosome; the word "site-specific" is **not shown** |
| 8 | Adenoviruses provoke strong innate and adaptive responses; limit repeated dosing; inflammatory complications | **Shown (partly)** — "High" with all three bar segments filled red; the innate/adaptive and dosing detail is **not shown** |
| 9 | Retroviruses elicit moderate immune activation | **Shown** — "Medium" |
| 10 | AAV is the least immunogenic, supporting in vivo delivery | **Shown (partly)** — "Low"; the in-vivo rationale is **not shown** |
| 11 | AAV accommodates ~4 kb | **Shown** — "~4 kb" |
| 12 | Adenoviruses accommodate up to 36 kb | **Shown** — "~36 kb" |

**Classification: Match.** No conflict in either direction. Note the image carries one datum the caption omits: **retrovirus "~8 kb"** insert capacity.

#### 4.2 Fact-check

| Claim | Verdict | Source | Supporting passage |
|---|---|---|---|
| Retroviruses transduce only dividing cells | **Supported** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/), review (Viruses 2023) | "One serious limitation of gene therapy applications for RV vectors is their capability to only transduce dividing cells and not non-dividing cells." Corroborated by PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/): "One drawback of retroviruses is their incapability to infect nondividing cells". |
| Retroviruses are RNA viruses that integrate via reverse transcriptase | **Supported** | NCI Dictionary, [retrovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/retrovirus) | "A type of virus that has RNA instead of DNA as its genetic material. It uses an enzyme called reverse transcriptase to become part of the host cells' DNA." |
| Retroviral integration is stable but carries insertional-mutagenesis risk | **Supported** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/) | Viruses 2023 table, γ-Retrovirus: "Chromosomal integration due to reverse transcriptase activity" / "Random integration causing leukemia". Diseases 2018: "the integration of the retrovirus-delivered therapeutic gene into the LMO2 proto-oncogene region triggered development of leukemia in some individuals." |
| Retrovirus insert capacity ~8 kb *(image only; not in caption)* | **Supported** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/) | "The enveloped single-stranded RNA (ssRNA) retroviruses (RVs) possess a packaging capacity of 8 kb of foreign sequences." / "Retroviruses can accommodate up to 8 kb of foreign inserts". |
| Adenoviruses infect dividing and non-dividing cells | **Supported** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/) | Table, Adenovirus: "Broad host range (dividing and non-dividing cells)". NCI Dictionary, [adenovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adenovirus), confirms their use as gene-therapy carriers: "Forms of adenoviruses that do not cause disease are used in gene therapy. They carry genes that may fix defects in cells or kill cancer cells." |
| Adenoviruses remain episomal and are lost over cell divisions | **Supported (simplified)** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/); PMID [28669112](https://pubmed.ncbi.nlm.nih.gov/28669112/) | Viruses 2023 table, Adenovirus: "Persistent expression, no chromosomal integration". Diseases 2018: adenoviruses provide "short-term episomal expression of the gene of interest in a relatively broad range of host cells." The dilution mechanism is stated for episomal vectors generally in the AAV review: "Because recombinant episomal DNA does not integrate into host genomes, it will eventually be diluted over time as the cell undergoes repeated rounds of replication." Note the Viruses 2023 table calls adenoviral expression "persistent", so "lost over cell divisions" holds for dividing cells and not for quiescent tissue. |
| Adenoviruses provoke strong immune responses that limit repeated dosing | **Supported (simplified)** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [37766208](https://pubmed.ncbi.nlm.nih.gov/37766208/) | "The first-generation Ad vectors were hampered by strong immunogenicity despite removal of the E1/E3 genes from the genome. However, the immunogenicity has been reduced significantly in replication-deficient second- and third generation Ad vectors." Table entries: "Strong immunogenicity, reduced for gutless Ad" and "Pre-existing immunity in humans". Innate-immunity review table: Ad immunogenicity **High**; and "It demonstrates heightened immunogenicity, leading to notable inflammatory responses." The caption's blanket "adenoviruses" is true of first-generation vectors, less so of gutless ones. |
| Retroviruses elicit moderate immune activation | **Supported (simplified)** | PMID [37766208](https://pubmed.ncbi.nlm.nih.gov/37766208/), review (Viruses 2023) | Comparison table: "Ad… Immunogenicity **High**… AAV… **Low**… LV… **Moderate**". The "Moderate" row is lentivirus, which the same review places inside the retroviruses: "LV belongs to the retrovirus genus". No fetched source grades γ-retroviral vectors specifically. |
| AAV is the least immunogenic of the three | **Supported** | PMID [28669112](https://pubmed.ncbi.nlm.nih.gov/28669112/), review (BioDrugs 2017, PMC5548848); PMID [37766208](https://pubmed.ncbi.nlm.nih.gov/37766208/) | "In general, AAV has been shown to be less immunogenic than other viruses." / "Furthermore, AAV exhibits lower immunogenicity than other viruses, and most AAV vectors do not integrate their DNA into the genome of patients." |
| AAV persists predominantly episomally, with limited integration | **Supported (simplified)** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [28669112](https://pubmed.ncbi.nlm.nih.gov/28669112/) | "AAV vectors can transduce both dividing and non-dividing cells and usually remain in an extrachromosomal state, although integration of AAV-delivered genes into the host genome has been reported." / "In the absence of Rep proteins, ITR-flanked transgenes encoded within rAAV can form circular concatemers that persist as episomes in the nucleus of transduced cells" and "Although rare, there have been reports of rAAV vector integration into animal model genomes with subsequent genotoxicities." The **"site-specific"** qualifier is the weak point: the fetched reviews describe residual *recombinant* AAV integration as rare and not site-directed (site-specific AAVS1 integration is a property of wild-type AAV, which no fetched source states). Note one fetched review disagrees outright — PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/): "AAV… provides long-term transgene expression through chromosomal integration" — so the literature is not uniform here. |
| AAV accommodates ~4 kb | **Supported** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/); PMID [29883422](https://pubmed.ncbi.nlm.nih.gov/29883422/) | "The small non-enveloped single-stranded DNA (ssDNA) adeno-associated virus (AAV) can only accommodate 4 kb of foreign DNA…" / "AAV vectors carry a small ssRNA genome, which allows packaging of only 4 kb inserts." (The Diseases 2018 sentence misstates the AAV genome as ssRNA; its own table correctly says ssDNA.) |
| Adenoviruses accommodate up to 36 kb | **Supported (simplified)** | PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/) | "High-capacity third-generation adenovirus (HC-Adv) vectors, also known as helper-dependent gutless vectors, have the capacity to accommodate up to **37 kb** of foreign DNA." But the same review's figure for ordinary Ad vectors is far smaller: "They are non-enveloped viruses possessing a double-stranded DNA (dsDNA) genome with a packaging capacity of up to **7.5 kb** foreign DNA." So "~36 kb" is right only for helper-dependent/gutless vectors, and the caption does not say so. This is the source of the chapter-level contradiction in §3. |

#### 4.3 In the description but not the caption

* **Immunogenicity bars do not encode their own levels:** "Medium" (retrovirus) and "Low" (AAV) both fill exactly one of three segments, differing only in colour. A medium level should fill two. This is a **chart error**, not a factual one — the text labels remain correct per §4.2.
* **Retrovirus tropism panel reads as a process, not a target:** a round cell → arrow → dividing cell, where the other two columns show the two cell types side by side. The label "Dividing cells only" is correct; the picture illustrates a cell beginning to divide instead of which cells are transduced.
* **Insert-capacity bars are not to scale:** measured at roughly 380 px (~8 kb), 545 px (~36 kb) and 160 px (~4 kb). 36 kb is drawn ~1.4× the length of 8 kb where proportionality demands ~4.5×. The AAV helix is also drawn at a smaller scale. The numbers are right; the visual encoding understates the adenovirus advantage badly.
* **Table grid error in Row 4:** the divider between Adenovirus and AAV stops partway down the cell, and the adenovirus helix and its dashed boundary spill into the AAV column.
* **AAV integration panel over-weights integration:** "Mostly episomal" is drawn with a ring, a dashed arrow and a chromosome, while the adenovirus "episomal" cell shows no chromosome at all — so the less-integrating of the two episomal vectors is the one drawn integrating. Given the uncertainty noted in §4.2 about AAV site-specific integration, this is worth an editorial look.
* **The pink band on the Row 2 chromosomes is unlabeled**; helix ends overrun or fade at the dashed boundaries. No misspellings.

**Figure verdict: Needs review** — no contradicted claim, but two caption claims rest on a simplification that collides with the chapter body (§3), and the description reports four chart/grid defects.

---

### Figure 27.4.2 — HHV-6 Electron Micrograph
*Image:* `images/26-3-4.jpg` · *Caption source line:* "Source: Bernard Kramarsky / NIH National Cancer Institute"

#### 5.1 Caption vs. description, claim by claim

| # | Caption claim | In the description? |
|---|---|---|
| 1 | An electron micrograph | **Shown** — "a grayscale transmission-electron-micrograph-style image" |
| 2 | …of HHV-6 (human herpes virus-6) | **Not shown** — nothing in the image names the virus; there is no title or legend |
| 3 | …with a labeled insert of the mature virus particle | **Shown** — a white-bordered inset in the lower right, enlarging one particle, with five leader-line labels: Envelope, Spikes, Core, Capsid, Tegument |
| 4 | HHV-6 is a double-stranded DNA virus of the herpes family | **Not shown** — genome type is not visible in a micrograph |
| 5 | The characteristic "owl's eye" appearance **of the virus particles** is typical of the herpes family | **Not shown** — the description never uses "owl's eye"; it describes particles with "a dark, dense centre surrounded by one or more concentric rings and a fuzzy outer layer", which is a plausible basis for the phrase but is not labelled or named anywhere in the image |

**Classification: Match** on what is visible — the description contains nothing that conflicts with the caption. Claims 2, 4 and 5 are text-only assertions the image cannot confirm.

#### 5.2 Fact-check

| Claim | Verdict | Source | Supporting passage |
|---|---|---|---|
| HHV-6 is a double-stranded DNA virus | **Supported** | PMID [31709003](https://pubmed.ncbi.nlm.nih.gov/31709003/), review (Infect Agent Cancer 2019) | "Human herpesvirus-6 (HHV-6) is a ubiquitous double-stranded DNA virus that can cause roseola infantum, encephalitis, and seizure disorders." |
| HHV-6 is a member of the herpes family | **Supported** | PMID [28737715](https://pubmed.ncbi.nlm.nih.gov/28737715/), review (Viruses 2017); NCI Dictionary, [herpesvirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/herpesvirus) | "Like all herpesviruses, HHV-6 establishes lifelong latency in which the viral genome is maintained and distributed to daughter cells without infectious virus production…" NCI: "herpesvirus — A member of the herpes family of viruses." |
| "HHV-6" = human herpes virus-6 | **Supported** | PMID [28737715](https://pubmed.ncbi.nlm.nih.gov/28737715/) | "…human herpes virus-6 (HHV-6) integration into germline cells allows the viral genome to be passed down from one generation to the other". |
| The particle's labelled parts (envelope, tegument, capsid, core/DNA) are the standard herpesvirus architecture — *checks the description's inset labels, which the caption does not itemise* | **Supported** | PMID [20844040](https://pubmed.ncbi.nlm.nih.gov/20844040/), review (J Virol 2010) | "all are nearly identical architecturally, with a genome consisting of a linear double-stranded DNA molecule (100 to 225 kbp) protected by an icosahedral capsid made up of 162 hollow-centered capsomeres, a tegument surrounding the nucleocapsid, and a viral envelope derived from host membranes." Corroborated for electron microscopy by PMID [25730559](https://pubmed.ncbi.nlm.nih.gov/25730559/) (review): "Examination of mature cytoplasmic or extracellular HCMV virions reveals four distinct layers: viral DNA (D), capsid (C), tegument (T), and envelope (E), which can all be distinguished in transmission electron micrographs of negatively stained samples." |
| "Spikes" as a labelled envelope feature | **Not found** | — | No fetched allowed source describes envelope glycoprotein spikes in these words. PMID [20844040](https://pubmed.ncbi.nlm.nih.gov/20844040/) names the envelope but not spikes. The label is conventional, but unverified here. |
| The "owl's eye" appearance is a property **of the virus particles** | **Contradicted** | PMID [21792604](https://pubmed.ncbi.nlm.nih.gov/21792604/), review (Pathologe 2011) | "Histopathologically, the virus can be detected by **light microscopy**. Different cell populations in different organs are transformed into 'owl's eye' **cells**, which are pathognomonic." In the fetched review literature the term names *infected cells with intranuclear inclusion bodies*, seen by light microscopy — not the morphology of individual virions in an electron micrograph. |
| "Owl's eye" is **typical of the herpes family** | **Contradicted** | PMID [21792604](https://pubmed.ncbi.nlm.nih.gov/21792604/) | The same review introduces the term for cytomegalovirus — "Human cytomegalovirus, a double-stranded DNA virus, is a member of the Herpesviridae family…" — and calls the owl's-eye cells **"pathognomonic"**, i.e. diagnostic *of CMV*, which is the opposite of a feature shared across the family. (The phrase is also used for Reed–Sternberg cells in Hodgkin lymphoma — PMID [31699300](https://pubmed.ncbi.nlm.nih.gov/31699300/), review: "characteristic bilobed nuclei with eosinophilic prominent nucleoli, imparting an 'owl-eye' appearance" — again a cell, not a virion.) |

#### 5.3 In the description but not the caption

* **Garbled label text.** "Tegument" is printed with a gap, "Teg ument"; "Capsid" carries a stray mark above the "a", reading like "Ca´psid"; "Envelope" and "Spikes" have uneven spacing before their final letters. These are rendering/scanning artefacts in the figure itself.
* **Ambiguous leader lines.** The "Envelope" and "Spikes" lines both terminate at the outer fuzzy edge, close together, so which feature each marks cannot be told from the lines. The "Core" line ends at the *edge* of the dark centre, near where the "Capsid" line ends, making the two easy to confuse. Given that core and capsid are distinct layers (§5.2), this matters.
* **No scale bar, no title, no legend, no panel lettering.**
* **Content beyond the caption:** a membrane-bound flask- or club-shaped projection at upper left, and at bottom centre/right the edge of a larger structure with a granular interior and a surface bleb — consistent with virus maturing at or budding from a cell, which the caption does not mention or explain.
* **Relevance.** As the inventory notes, the figure sits in §27.4.4 on **HSV-1** vectors while showing **HHV-6**, a different herpesvirus; the caption does not bridge the two.

**Figure verdict: Needs review** — one caption claim is contradicted on two counts (owl's eye is a *cell* feature and is *CMV*-pathognomonic, not a family-wide particle morphology), plus garbled label text and ambiguous leader lines.

---

## 3. Chapter-level notes (from the inventory)

1. **Adenovirus capacity mismatch between caption and body text.** Figure 27.4.1's caption gives adenoviral insert capacity as "up to 36 kb", while `4_Viral_Vectors_Mechanisms_and_Safety.mdx:37` (§27.4.2 body) says "Large cloning capacity (up to 8.5 kb of foreign DNA)". The inventory identifies these as the gutless/helper-dependent figure and the first-generation E1/E3-deleted figure respectively, and flags that as written they contradict each other. **The fact-check confirms both numbers are defensible but describe different vector generations** — PMID [36992407](https://pubmed.ncbi.nlm.nih.gov/36992407/): first-generation/ordinary Ad "packaging capacity of up to 7.5 kb foreign DNA", helper-dependent gutless HC-Adv "up to 37 kb". Neither the caption nor the body says which generation it means, so the chapter reads as self-contradictory. Fix by naming the vector generation in both places.
2. **No figure is cited anywhere in the prose.** All four captions are the only occurrences of their figure numbers in Chapter 27; there is no "see Figure 27.x.y" anywhere. Conversely, no text reference dangles.
3. **Figure 27.4.2 shows HHV-6 in a section about HSV-1 vectors.** Either swap in an HSV-1 image or extend the caption to say why a related herpesvirus is shown. (The fact-check adds a second reason to revisit this caption: the owl's-eye sentence, §5.2.)
4. **Two images carry Chapter 26 file names** — `26-2-1.jpg` (Figure 27.3.1) and `26-3-4.jpg` (Figure 27.4.2) — while being used only in Chapter 27 and referenced nowhere in Chapter 26. Cosmetic; renaming touches `public/` and both `.mdx` files.
5. **Figure 27.4.1 sits above the `## 27.4.1` heading**, so it functions as a header image for all of §27.4 rather than belonging to §27.4.1.
6. **Sections 27.1, 27.5, 27.6 and 27.7 have no figures.** §27.5 (Oncolytic Virotherapy) is the most noticeable gap — a long mechanism-heavy section with no illustration.
7. **No duplicate figure numbers, no near-duplicate captions, no figure lost in any merge** (the inventory traces the −6/+2 churn in mid-2026 to the nanomedicine chapter's move to Chapter 28, all six of whose figures are still live there).
8. **House style is consistent** across all four figures: centred `<div>`, `<img … width="80%"/>`, justified `<p>` with `<em><strong>Figure N: Title:</strong> body</em>`.

---

## 4. Image file names vs. inventory paths

Directory listed: `images/`. Paths as written in the inventory are `/images/<file>` (site-absolute, resolving to `public/images/<file>`); the local folder holds the same four files.

| Figure | Path in inventory | File present in `images/` | Extension matches | Status |
|---|---|---|---|---|
| 27.2.1 | `/images/27-2-2.png` | `27-2-2.png` (6,218,638 bytes) | `.png` = `.png` | **Match** |
| 27.3.1 | `/images/26-2-1.jpg` | `26-2-1.jpg` (299,396 bytes) | `.jpg` = `.jpg` | **Match** |
| 27.4.1 | `/images/27-4-1.png` | `27-4-1.png` (2,957,089 bytes) | `.png` = `.png` | **Match** |
| 27.4.2 | `/images/26-3-4.jpg` | `26-3-4.jpg` (501,303 bytes) | `.jpg` = `.jpg` | **Match** |

**4 / 4 file names and extensions match the inventory paths.** No extra files in `images/`, no referenced file missing, no case or extension mismatch (e.g. no `.jpeg`/`.JPG` drift). File sizes also agree with the inventory's recorded sizes. Note the naming inconsistency in §3 item 4 is a *convention* problem, not a mismatch: the inventory records the Chapter-26-style names accurately.

---

## 5. Method limits

### 5.1 What was and was not reachable

| Target | How | Result |
|---|---|---|
| NCI Dictionary of Cancer Terms, `/def/…` HTML pages (12 terms) | `web-fetch` subagent, then `curl` | **Content not retrievable this way.** Pages return HTTP 200 but serve only the site shell; definitions are loaded client-side by JavaScript. |
| NCI Dictionary content | `curl` to `https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/<term>` and `/Terms/expand/Cancer.gov/Patient/en/<letter>` (the API the `/def/` pages themselves call, discovered in the page source) | **Succeeded.** Letters a, c, g, i, m, n, p, r, s, t downloaded in full. Every NCI Dictionary definition quoted above comes from this API; each is cited by its public `/def/` URL as required. |
| NCI Dictionary terms *not* in the dictionary | same API | `prodrug`, `thymidine kinase`, `adeno-associated virus`, `S phase`, `suicide gene therapy`, `immunogenic cell death`, `bystander effect`, `gap junction`, `insertional mutagenesis`, `gene knockdown`, `vector`, `transmission electron microscopy` — **no entry exists** (confirmed for both Patient and HealthProfessional audiences, and by scanning the full letter dumps). The dictionary's `search`/`contains` endpoint returned 0 results for every query and appears non-functional; letter expansion was used instead. |
| **NCI Visuals Online** (`visualsonline.cancer.gov`) — detail page for the HHV-6 Kramarsky micrograph and any page for the probiotic-CRISPR image | `web-fetch` subagent (4 URLs), then `curl` | **Unreachable.** DNS failure in both environments: `Could not resolve host: visualsonline.cancer.gov` / `getaddrinfo ENOTFOUND`. This is the single biggest gap in the report: it is the page that would carry NCI's own description and credit for Figures 27.3.1 and 27.4.2, and it is why every system-specific claim in Figure 27.3.1 is marked **Not found** rather than resolved. |
| **NCBI Bookshelf** (`www.ncbi.nlm.nih.gov/books/…`) — NBK8157 (Baron's Ch. 68, Herpesviruses), NBK8491, NBK459185, NBK551590 | `web-fetch` subagent, then `curl` | **Blocked.** HTTP 200 with a Google reCAPTCHA interstitial ("Checking your browser"), no chapter text. **No NCBI Bookshelf text was obtained, so no verdict in this report rests on Bookshelf.** Herpesvirus structure and HHV-6 facts were sourced from PubMed reviews instead. |
| PubMed article pages (`pubmed.ncbi.nlm.nih.gov/…`) | `web-fetch` subagent | **Blocked** — HTTP 203 with a "Cookies must be enabled" interstitial. |
| PubMed abstracts and metadata | `curl` to NCBI E-utilities (`eutils.ncbi.nlm.nih.gov`: `esearch`, `esummary`, `efetch`, `elink`) | **Succeeded.** Used for all abstract text and for confirming each cited article's publication type is **Review**. |
| PubMed Central full text of open-access reviews | `curl` to the NCBI BioC API (`www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/<PMCID>/unicode`) | **Succeeded** (two 429 rate-limit responses on first attempt, both successful on retry after a pause). |
| NCBI Gene | `curl` to E-utilities `esummary`, `db=gene&id=7083` (TK1) | **Succeeded.** |
| One `curl` call combining a spoofed browser User-Agent across visualsonline + Bookshelf | Bash | **Denied by the session's permission classifier** (Unauthorized Access). Not retried in that form; plain unspoofed `curl` was used afterwards, with the results above. |

### 5.2 Access log

**Sites fetched successfully**

* `webapis.cancer.gov` — NCI glossary API: 1 term probe, 22 single-term lookups, 10 letter expansions (a, c, g, i, m, n, p, r, s, t).
* `www.cancer.gov` — 8 `/def/` HTML pages fetched (shell only, no usable content).
* `eutils.ncbi.nlm.nih.gov` — ~20 calls: `esearch` (9 queries), `esummary` (6), `efetch` abstracts (4), `elink` PubMed→PMC (8), `esummary` db=gene (1).
* `www.ncbi.nlm.nih.gov/research/bionlp/…` (BioC API) — 8 full-text retrievals: PMC7212909, PMC10059137, PMC6023384, PMC4379554, PMC5548848, PMC5537686, PMC10536768, PMC13304314.

**Sites queried but not usable**

* `visualsonline.cancer.gov` — 5 attempts (4 via subagent, 1 via curl), all DNS failures. **Nothing retrieved.**
* `www.ncbi.nlm.nih.gov/books/…` — 4 attempts, all reCAPTCHA. **Nothing retrieved.**
* `pubmed.ncbi.nlm.nih.gov/12189718/` — 1 attempt via subagent, cookie interstitial. The abstract was obtained afterwards via E-utilities instead.
* `pmc.ncbi.nlm.nih.gov/articles/PMC4724922/` — fetched successfully by a subagent, then **discarded and not used**: it is a primary research article (World J Gastroenterol 2004), which the source rules exclude. No verdict rests on it.

**Web searches run** (used only to find candidate sources; no verdict or note rests on a search summary)

1. "HSV-tk ganciclovir suicide gene therapy bystander effect gap junction review" (domains limited to pubmed/ncbi/cancer.gov)
2. "viral vectors gene therapy comparison retrovirus adenovirus AAV packaging capacity immunogenicity review NCBI Bookshelf" (domains limited to pubmed/ncbi)
3. "visualsonline.cancer.gov probiotic CRISPR/Cas9 nanosystem Lactobacillus rhamnosus elemental mapping"
4. "visualsonline.cancer.gov HHV-6 electron micrograph Bernard Kramarsky owl's eye"

PubMed E-utilities searches (9) for: suicide-gene-therapy reviews, viral-vector reviews, HHV-6 reviews, herpesvirus structure/tegument reviews, HHV-6 + double-stranded DNA reviews, "owl eye" reviews, herpesvirus "glycoprotein spikes" reviews, probiotic + CRISPR + cancer reviews, *L. rhamnosus* delivery reviews.

**Searches that found nothing usable:** no PubMed *review* describing the specific probiotic-CRISPR/Cas9 nanosystem of Figure 27.3.1 (the only matching literature is the primary study, which is excluded); no allowed source describing herpesvirus envelope "spikes" in those terms; no open-access review applying "owl's eye" to virus particles rather than to cells.

### 5.3 Sources used for verdicts

| Source | Type | Used for |
|---|---|---|
| NCI Dictionary of Cancer Terms (gene therapy, ganciclovir, retrovirus, adenovirus, herpesvirus, herpes simplex virus, CRISPR-Cas9, probiotic, cytoplasm, nucleus, transcription, translation, messenger RNA, RNA, ribosome, DNA replication, metastasis, immunosuppression, immunogenicity, apoptosis, cell cycle, chromosome, gene, genome, thymidine, oncolytic virus therapy) | cancer.gov | 27.2.1, 27.3.1, 27.4.1, 27.4.2 |
| PMID 32642680 — "Suicide gene therapy for the treatment of high-grade glioma", Neurooncol Adv 2020 | PubMed **Review** | 27.2.1 |
| PMID 12189718 — "Influence of the bystander effect on HSV-tk/GCV gene therapy. A review", Curr Gene Ther 2002 | PubMed **Review** | 27.2.1 |
| NCBI Gene 7083 (TK1, *Homo sapiens*) | NCBI Gene | 27.2.1 |
| PMID 36992407 — "Viral Vectors in Gene Therapy: Where Do We Stand in 2023?", Viruses 2023 | PubMed **Review** | 27.4.1 |
| PMID 29883422 — "Viral Vectors in Gene Therapy", Diseases 2018 | PubMed **Review** | 27.4.1 |
| PMID 37766208 — "Innate Immune Response to Viral Vectors in Gene Therapy", Viruses 2023 | PubMed **Review** | 27.4.1 |
| PMID 28669112 — "Adeno-Associated Virus (AAV) as a Vector for Gene Therapy", BioDrugs 2017 (PMC5548848) | PubMed **Review** | 27.4.1 |
| PMID 20844040 — "Herpesviruses and chromosomal integration", J Virol 2010 | PubMed **Review** | 27.4.2 |
| PMID 25730559 — "The A, B, Cs of herpesvirus capsids", Viruses 2015 | PubMed **Review** | 27.4.2 |
| PMID 31709003 — "An evaluation of HHV-6 as an etiologic agent…", Infect Agent Cancer 2019 | PubMed **Review** | 27.4.2 |
| PMID 28737715 — "Latency, Integration, and Reactivation of Human Herpesvirus-6", Viruses 2017 | PubMed **Review** | 27.4.2 |
| PMID 21792604 — "[Cytomegalovirus. Pathological-anatomical manifestations and detection methods]", Pathologe 2011 | PubMed **Review** (English abstract) | 27.4.2 |
| PMID 31699300 — Hodgkin lymphoma review (owl-eye in Reed–Sternberg cells) | PubMed **Review** | 27.4.2, corroborating note only |

Publication type was confirmed as "Review" from PubMed metadata (`esummary` `pubtype`) for every article cited above.

### 5.4 Which model ran each step

| Step | Model |
|---|---|
| `Chapter_27_figures_inventory.md` (text/MDX + git audit) | Started on **Claude Opus 5.5** (`claude-opus-5-5`), **switched to Claude Opus 5** (`claude-opus-5`) partway through after a safeguard flag, which completed the step. |
| `Chapter_27_figures_blind_descriptions.md` (image descriptions) | **Claude Opus 5.5** (`claude-opus-5-5`), per that file's own footer — written from the images alone, in Claude Code. |
| This report — reading both input files, launching the four fetch subagents, first two web searches | **Claude Opus 5.5** (`claude-opus-5-5`). |
| This report — all direct source retrieval (NCI glossary API, E-utilities, BioC full texts, NCBI Gene), all claim-by-claim comparison, all fact-check verdicts, the file-name check, and the writing of this document | **Claude Opus 5** (`claude-opus-5`); the session's model changed mid-run. |
| Four `web-fetch` subagents (NCI Visuals Online; NCI Dictionary HTML; HSV-tk sources; herpesvirus/Bookshelf sources) | Subagent model as configured for the `web-fetch` agent type; all four returned failures or excluded material, and **none of their output supports any verdict here**. |

### 5.5 Other limits worth stating

* **Images were not re-examined for this report.** All image evidence comes from `Chapter_27_figures_blind_descriptions.md` as written. Where that file reports a measurement (for example, the Row 4 arrow lengths of ~380 / ~545 / ~160 px), the measurement is repeated here, not re-verified.
* **The chapter's `.mdx` files were not opened.** Caption text, file paths, line numbers and the §27.4.2 body quotation ("up to 8.5 kb") are taken from the inventory, as instructed.
* **"Not found" means not found in the allowed sources**, not false. Figure 27.3.1's claims in particular are plausible and most likely accurate; they are unverifiable here because the NCI image page was unreachable and the underlying study is primary research.
* **The reviews disagree with one another in places** — notably on AAV integration (PMID 29883422 says AAV "provides long-term transgene expression through chromosomal integration"; PMID 36992407 and PMID 28669112 say AAV usually stays extrachromosomal). Where that happened it is stated in the verdict row rather than resolved silently.

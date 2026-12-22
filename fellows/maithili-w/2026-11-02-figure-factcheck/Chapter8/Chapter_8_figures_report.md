# Chapter 8 Figures: Caption vs. Description Fact-Check Report

- **Inputs:** `Chapter_8_figures_inventory.md` (captions, consistency findings) and `Chapter_8_figures_blind_descriptions.md` (descriptions written without the captions). Neither file was edited.
- **Allowed sources:** cancer.gov (including the NCI Dictionary of Cancer Terms), NCBI Gene, NCBI Bookshelf, and PubMed review articles.
- **Date:** 2026-11-08

## Summary

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 8.3.1 Oncogene Activation | **Needs review** | **Conflict.** The caption says an "oncogene" is in the normal cell. The figure labels that gene "Proto-oncogene", and NCI defines an oncogene as the *mutated* form of a proto-oncogene. The source credit (Jane Hurd, NCI) was not found. | NCI Dictionary: [proto-oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/proto-oncogene), [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene), [carcinogen](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carcinogen), [DNA](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dna); cancer.gov [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer), [Cancer-Causing Substances](https://www.cancer.gov/about-cancer/causes-prevention/risk/substances), [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents) |
| 8.3.2 Melanoma | **Needs review** | **Caption too brief to compare.** Nothing in the image (no labels, no scale bar) and no allowed source confirms that it shows human melanoma at ×130, or the source credit. The solar-radiation sentence is Supported, but it repeats the body text almost word for word. | NCI Dictionary: [melanoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/melanoma), [ultraviolet radiation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ultraviolet-radiation); PMID [41542817](https://pubmed.ncbi.nlm.nih.gov/41542817/) |
| 8.4.1 HTLV Family | **Needs review** | **Match**, but one claim is Contradicted: reviews say HTLV-II has **not** been definitively associated with hairy cell leukemia (NCI also defines that leukemia as a B-cell disease). The label "HIV-I" doesn't match "HIV-1" or "HTLV-III" in the caption. The "HTLV family" framing that includes HIV is historical: the link to HTLV-I was later disproved. | NCI Dictionary: [HTLV-1](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/htlv-1), [adult T-cell leukemia/lymphoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adult-t-cell-leukemia-lymphoma), [hairy cell leukemia](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hairy-cell-leukemia), [retrovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/retrovirus); cancer.gov [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents); PMIDs [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/), [16155606](https://pubmed.ncbi.nlm.nih.gov/16155606/), [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/), [6084947](https://pubmed.ncbi.nlm.nih.gov/6084947/), [36817417](https://pubmed.ncbi.nlm.nih.gov/36817417/), [39459862](https://pubmed.ncbi.nlm.nih.gov/39459862/), [33572761](https://pubmed.ncbi.nlm.nih.gov/33572761/), [7904348](https://pubmed.ncbi.nlm.nih.gov/7904348/) |
| 8.4.2 HIV Infecting a Human T Cell | **Needs review** | **Match.** But "the most common AIDS-related cancers are Kaposi sarcoma, NHL, and cervical cancer" is Contradicted by current NCI wording: these are the historical "AIDS-defining cancers", and NCI says lung cancer is the second most common cancer in people living with HIV. The colour key and the NCI credit were not found in allowed sources. | NCI Dictionary: [HIV](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hiv), [T cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/t-cell), [AIDS-related cancer](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/aids-related-cancer), [Kaposi sarcoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/kaposi-sarcoma); cancer.gov [HIV Infection and Cancer Risk](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents/hiv-fact-sheet); PMIDs [7904348](https://pubmed.ncbi.nlm.nih.gov/7904348/), [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) |

**How to read this:** all four figures are **Needs review**. Two have a substantive caption error (8.3.1 oncogene/proto-oncogene; 8.4.1 HTLV-II/hairy cell leukemia). One has a dated claim (8.4.2 "most common" cancers). One can't be verified (8.3.2 image identity and magnification). None of the four source credits could be confirmed, because NCI Visuals Online could not be reached (see Method limits).

**About the NCI Dictionary citations:** every NCI Dictionary passage below was fetched from NCI's glossary API (`webapis.cancer.gov/glossary/v1/...`). Each one is cited by its `cancer.gov/.../def/<term>` URL, and the API returns that same name (`prettyUrlName`) for the term. The `/def/` pages themselves were also fetched, but their definitions load by script and didn't appear in the fetched text. See Method limits.

---

## Figure 8.3.1: Oncogene Activation

**Image:** `8-2-2.jpg`. **Caption:** "This illustration explains how a normal cell becomes a cancer cell. An oncogene in a normal cell regulates and influences cell growth and division. When a cancer-causing agent affects a cell's DNA and the oncogene is activated, a cancer cell develops. *Source: Illustration by Jane Hurd, National Cancer Institute. Public domain.*"

### Caption vs. description

| # | Caption claim | vs. description |
|---|---|---|
| C1 | The illustration shows a normal cell becoming a cancer cell | **Shown.** "Normal cell" at the top, "Cancer cell" at the bottom, in a top-to-bottom sequence. (The description notes that no arrow links the two cells directly.) |
| C2 | An **oncogene** in a normal cell regulates growth and division | **Conflicting.** The figure labels the gene in the normal cell's DNA "**Proto-oncogene**". "Activated oncogene" appears only in the lower (cancer) DNA. |
| C3 | A cancer-causing agent affects the cell's DNA | **Shown.** "Cancer-causing agents" (a virus-like particle and a molecular model), with a broad yellow arrow toward the DNA. |
| C4 | The oncogene is activated and a cancer cell develops | **Shown.** The lower DNA is labelled "Activated oncogene", with a glowing yellow segment, and links to the "Cancer cell". |
| C5 | Source: Jane Hurd, NCI, public domain | **Not shown** (no credit in the image). Not visual. |

**Classification: Conflict** (C2: the caption calls the gene an oncogene; the figure labels it a proto-oncogene).

### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| C1 | Supported (simplified) | cancer.gov, [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer) | "Most often, cancer-causing genetic changes accumulate slowly as a person ages"; "Each person's cancer has a unique combination of genetic changes." *(The one-step change shown is a textbook simplification.)* |
| C2: "an oncogene in a normal cell regulates… growth" | **Contradicted** | NCI Dictionary, [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene); [proto-oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/proto-oncogene) | oncogene: "A mutated (changed) form of a type of gene called a proto-oncogene, which is involved in normal cell growth and division." proto-oncogene: "A gene involved in normal cell growth. Mutations (changes) in a proto-oncogene may cause it to become an oncogene, which can cause the growth of cancer cells." |
| C3: a cancer-causing agent affects DNA | Supported | cancer.gov, [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer); NCI Dictionary, [carcinogen](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carcinogen) | "…damage to DNA caused by harmful substances in the environment, such as the chemicals in tobacco smoke and ultraviolet rays from the sun." carcinogen: "Any substance that causes cancer." |
| C4: oncogene activation leads to a cancer cell | Supported (simplified) | cancer.gov, [What Is Cancer?](https://www.cancer.gov/about-cancer/understanding/what-is-cancer); NCI Dictionary, [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene) | "when these genes are altered in certain ways or are more active than normal, they may become cancer-causing genes (or oncogenes), allowing cells to grow and survive when they should not." "Oncogenes may cause normal cells to become cancer cells." *("may cause" vs. the caption's "a cancer cell develops"; other changes usually also contribute, per C1.)* |
| C5: Jane Hurd / NCI / public domain | **Not found** | — | NCI Visuals Online (where this image is probably catalogued) could not be reached. No allowed page found that credits it. |
| D1 (description only): the cancer-causing agents are drawn as a virus-like particle and a chemical molecule | Supported | cancer.gov, [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents); [Cancer-Causing Substances](https://www.cancer.gov/about-cancer/causes-prevention/risk/substances) | "Certain infectious agents, including viruses, bacteria, and parasites, can cause cancer…"; "environmental exposures that damage DNA. These exposures may include substances, such as the chemicals in tobacco smoke…" |
| D2 (description only): DNA drawn as a single tube labelled "DNA strand" | Supported (simplified) | NCI Dictionary, [DNA](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/dna) | "DNA is made up of two strands that twist into the shape of a spiral ladder called a double helix." *(A single-tube drawing of a double-stranded molecule is a stylization, not an error.)* |
| D3 (description only): the gene in the normal cell is labelled "Proto-oncogene" and the gene in the cancer DNA "Activated oncogene" | Supported | NCI Dictionary, [oncogene](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/oncogene) | "When a proto-oncogene is changed so that too many copies are made or it becomes more active than normal, it is called an oncogene." |

**Visual problems in the description:** no garbled or misspelled text. Minor stylization only: DNA drawn as a single tube, flat-facet atoms, projection wedges with no arrowheads, and one yellow arrow coming from both agents.

### Verdict: **Needs review**
The caption conflicts with its own figure and with NCI's definitions. **Suggested fix:** "A **proto-oncogene** in a normal cell regulates… When a cancer-causing agent damages the cell's DNA and the proto-oncogene is changed into an **activated oncogene**, the cell can become a cancer cell." The source credit also needs confirming.

---

## Figure 8.3.2: Melanoma

**Image:** `8-2-3.jpg`. **Caption:** "Scanning electron micrograph of human melanoma, a type of skin cancer (magnification x130). Solar radiation is an established carcinogen in humans, causing cutaneous malignant melanoma and non-melanocytic skin cancer. *Source: National Cancer Institute. Public domain.*"

### Caption vs. description

| # | Caption claim | vs. description |
|---|---|---|
| C1 | Scanning electron micrograph | **Shown.** "It looks like a scanning electron micrograph because of its 3-D surface shading." |
| C2 | Of **human melanoma** | **Not shown.** The image has no labels. The description notes "nothing in the image identifies the cell type". What it shows (spindle-shaped cells with processes, microvilli and blebs) doesn't contradict the caption. |
| C3 | Magnification ×130 | **Not shown.** "No scale bar or magnification is shown." |
| C4 | Melanoma is a type of skin cancer | Not shown (not visual) |
| C5 | Solar radiation is a human carcinogen causing melanoma and non-melanocytic skin cancer | Not shown (not visual) |
| C6 | Source: NCI, public domain | Not shown |

**Classification: Caption too brief to compare.** The only visual claim that can be checked (SEM) matches. The image itself can't confirm what it shows or its magnification. There is no conflict.

### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| C1/C2: SEM of human melanoma | **Not found** | — | No allowed source identifies this image. NCI Visuals Online could not be reached. A web search found no catalogue record. |
| C3: ×130 | **Not found** | — | Same as above. |
| C4: melanoma is a type of skin cancer | Supported (simplified) | NCI Dictionary, [melanoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/melanoma) | "A form of cancer that begins in melanocytes… It may begin in a mole (skin melanoma), but can also begin in other pigmented tissues, such as in the eye or in the intestines." *(Most melanomas are skin cancers, but not all.)* |
| C5: solar radiation is an established human carcinogen causing melanoma and non-melanocytic skin cancer | Supported | PMID [41542817](https://pubmed.ncbi.nlm.nih.gov/41542817/) (review, *Mol Oncol* 2026); NCI Dictionary, [ultraviolet radiation](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ultraviolet-radiation) | "UVR and radon are classified as carcinogenic to humans (group 1 carcinogens) in the International Agency for Research on Cancer (IARC) Monographs. Solar UVR… [is a] major cause of skin cancer." NCI: UV radiation "comes from the sun… It can cause skin damage, premature aging, melanoma, and other types of skin cancer." |
| C6: NCI, public domain | **Not found** | — | Visuals Online could not be reached. |
| D1 (description only): spindle-shaped cells with processes, microvilli/blebs, no scale bar | Not found (not fact-checkable) | — | This is image content only. No allowed source describes melanoma-cell SEM morphology in text that was fetched. |

**Visual problems in the description:** no artifacts or garbled text. But there is **no scale bar or magnification** in the image, and the ×130 claim can't be checked from it.

### Verdict: **Needs review**
The image's subject, its magnification and the credit are all Not found. The second sentence of the caption repeats the body text (see the chapter-level notes). Consider removing it or replacing it with something about the image. Also note that "solar radiation" in the caption is narrower in the source: what IARC classifies is solar *UV* radiation.

---

## Figure 8.4.1: Electron Micrographs of HTLV Family

**Image:** `8-3-1.jpg`. **Caption:** "Electron micrographs of the family of retroviruses that reproduce in T-lymphocytes. The first two human retroviruses discovered, HTLV-I and HTLV-II, have been associated with adult T-cell leukemia and hairy cell leukemia respectively. HTLV-III is the AIDS virus, now called HIV-1. Epidemiologic studies show that HTLV-I infection and T-cell malignancy cluster in certain geographic areas and populations. *Source: National Cancer Institute. Public domain.*"

### Caption vs. description

| # | Caption claim | vs. description |
|---|---|---|
| C1 | Electron micrographs | **Shown.** Six thin-section (TEM-like) micrographs in a 2 × 3 grid. |
| C2 | Of a family of retroviruses | **Shown.** Title "HTLV Family". |
| C3 | The retroviruses reproduce in T-lymphocytes | Not shown |
| C4 | HTLV-I and HTLV-II are pictured / were the first two human retroviruses | **Shown** in part: columns "I" and "II". The "first two" part is not visual. |
| C5 | HTLV-I is linked to ATL; HTLV-II to hairy cell leukemia | Not shown |
| C6 | HTLV-III = the AIDS virus, now HIV-1 | **Shown in part.** The third column is labelled "**HIV-I**": not "III", and written with a Roman I rather than "1". This is a notation mismatch, not a conflicting claim. |
| C7 | HTLV-I and T-cell malignancy cluster geographically | Not shown |
| C8 | Source: NCI | Not shown |
| — | *Not in caption:* row a = "Budding process", row b = "Mature particles"; the HIV-I/b particle has a dark, cone/bar-shaped core | Description only |

**Classification: Match.** What is visible agrees with the caption. The main mismatch is the "HIV-I" label.

### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| C2/C3: a family of retroviruses that reproduce in T-lymphocytes | Supported (simplified) | NCI Dictionary, [HTLV-1](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/htlv-1), [retrovirus](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/retrovirus); PMID [16155606](https://pubmed.ncbi.nlm.nih.gov/16155606/); PMID [7904348](https://pubmed.ncbi.nlm.nih.gov/7904348/) | HTLV-1: "A type of virus that infects T cells". Retrovirus: "The virus that causes AIDS, the human immunodeficiency virus (HIV), is a type of retrovirus." 16155606: "Both HTLV-1 and HTLV-2 can efficiently immortalize and transform T lymphocytes". 7904348: "The primary cellular receptor for… HIV-1… is the CD4 antigen… HIV infection of CD4+ cells…" *(HIV infects CD4+ cells in general, not only T cells.)* |
| C2: HIV belongs to the "HTLV family" (figure title and caption framing) | **Contradicted** (historical framing) | PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) (review, *Biol Rev* 2004); PMID [6084947](https://pubmed.ncbi.nlm.nih.gov/6084947/) (review, 1984) | 1984: "this family of human T-lymphotropic retroviruses which we collectively term HTLV… a novel member of this family of viruses, HTLV-III, is causally linked to the AIDS syndrome." 2004: "his independent isolate of the AIDS virus, termed HTLV-III, was closely related to HTLV-I… the relationship was eventually disproved." The same review calls HIV "a lentivirus". |
| C4: HTLV-I and HTLV-II were the first two human retroviruses discovered | Supported | PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/) (review, *Retrovirology* 2019) | "HTLV-1 was the first discovered human retrovirus… Shortly after the discovery of HTLV-1, human T-cell leukemia virus type 2 (HTLV-2) was isolated…"; "the two oldest human retroviruses". |
| C5a: HTLV-I is associated with adult T-cell leukemia | Supported | NCI Dictionary, [adult T-cell leukemia/lymphoma](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/adult-t-cell-leukemia-lymphoma); PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/) | "An aggressive (fast-growing) type of T-cell non-Hodgkin lymphoma caused by the human T-cell leukemia virus type 1 (HTLV-1)." / "the etiologic agent of adult T-cell leukemia". |
| C5b: HTLV-II is associated with hairy cell leukemia | **Contradicted** (as an established association) | PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/); PMID [16155606](https://pubmed.ncbi.nlm.nih.gov/16155606/) (review, *Oncogene* 2005); NCI Dictionary, [hairy cell leukemia](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hairy-cell-leukemia) | 31391116: HTLV-2 "was isolated from a patient with hairy cell leukemia. Despite possession of similar structural features to HTLV-1, HTLV-2 has not been definitively associated with lymphoproliferative disease." 16155606: "HTLV-2 is much less pathogenic with reports of only a few cases of variant hairy cell leukemia… [which] has, to date, precluded convincing epidemiological demonstration of a definitive etiologic role of HTLV-2 in human disease." NCI: hairy cell leukemia involves "abnormal B-lymphocytes". *The historical isolation is true, but presenting it as a parallel to HTLV-I/ATL overstates the link.* |
| C6: HTLV-III is the AIDS virus, now called HIV-1 | Supported (simplified) | PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) | "his independent isolate of the AIDS virus, termed HTLV-III…"; "the AIDS virus (now termed HIV by international agreement)"; "both HTLV-III and another independent isolate CBL-1… were actually LAV isolates"; "the origin of HIV-1 to be a chimpanzee lentivirus". *(HTLV-III was one isolate/name, alongside LAV; the name was replaced by HIV.)* |
| C7: HTLV-I infection and T-cell malignancy cluster geographically | Supported | cancer.gov, [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents); PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/); PMID [36817417](https://pubmed.ncbi.nlm.nih.gov/36817417/) | NCI: "Infection with this virus is more common in Japan, Africa, the Caribbean, and South America than in the United States." 15682876: "adult T-cell leukaemia (ATL), a rare form of leukaemia endemic to south-west Japan"; "HTLV-1 has been infecting man in isolated areas". 36817417: "HTLV-1 distribution is very heterogeneous in Africa". |
| C8: source NCI, public domain | **Not found** | — | Visuals Online could not be reached. |
| D1 (description only): row a shows budding, row b mature particles | Supported | PMID [39459862](https://pubmed.ncbi.nlm.nih.gov/39459862/) (review, *Viruses* 2024) | Gag proteins "are directed to the inner leaflet of the plasma membrane (PM), where they facilitate the budding and release of immature viral particles." |
| D2 (description only): the HIV mature particle has a dense, elongated, cone-like core | Supported | PMID [33572761](https://pubmed.ncbi.nlm.nih.gov/33572761/) (review, *Life* 2021) | "In the final phase of maturation, Gag is cleaved, and CA is released, allowing for the assembly of CA into a fullerene cone, known as the capsid core." |
| D3 (description only): third column labelled "HIV-I" | Not found (notation) | PMID [31391116](https://pubmed.ncbi.nlm.nih.gov/31391116/); PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) | The current reviews write "HTLV-1", "HTLV-2" and "HIV-1" with Arabic numerals. The 1984 review uses Roman numerals for HTLV-I/II/III. No fetched source uses "HIV-I". |

**Visual problems in the description:** the column labels are inconsistent ("I", "II", "HIV-I"), and the Roman-numeral "HIV-I" doesn't match the caption's "HIV-1". There are no scale bars, panels may be at different magnifications, the plate is a grainy scan with specks, and structures are cut off at the edges.

### Verdict: **Needs review**
- Rewrite the HTLV-II sentence. For example: "HTLV-II was first isolated from a patient with a T-cell variant of hairy cell leukemia, but it has not been definitively linked to any cancer."
- Note that HIV-1 (first reported as HTLV-III) is a lentivirus and was later shown not to be closely related to HTLV-I, so the "HTLV family" title is historical.
- Make the "HIV-I" label and the caption agree (for example, add "column labelled HIV-I = HIV-1").
- Consider adding a line explaining rows a/b (budding vs. mature particles).

---

## Figure 8.4.2: HIV Infecting a Human T Cell

**Image:** `8-3-1-2.jpg`. **Caption:** "This human T cell (blue) is under attack by HIV (yellow), the virus that causes AIDS. HIV specifically targets T cells, which play a critical role in the body's immune response. The most common AIDS-related cancers are Kaposi sarcoma, non-Hodgkin lymphoma, and cervical cancer. *Source: Seth Pincus, Elizabeth Fischer, and Austin Athman, National Cancer Institute. Public domain.*"

### Caption vs. description

| # | Caption claim | vs. description |
|---|---|---|
| C1 | A human T cell, coloured blue | **Shown** (colour). "A single large, roughly round cell… Its body is colored blue." That it is a T cell can't be seen; nothing in the image identifies the cell. |
| C2 | HIV, coloured yellow, attacking the cell | **Shown** (colour). "Many small spherical particles colored yellow-orange/gold are spread over the cell surface." That they are HIV can't be seen. |
| C3 | HIV causes AIDS | Not shown (not visual) |
| C4 | HIV specifically targets T cells; T cells are important for immunity | Not shown (not visual) |
| C5 | Most common AIDS-related cancers: KS, NHL, cervical | Not shown (not visual) |
| C6 | Credit: Pincus, Fischer, Athman, NCI | Not shown |
| — | *Not in caption:* pale-green surface projections; orange-red structures at the edges; no scale bar | Description only |

**Classification: Match.** The colour key in the caption matches what is visible. The description's pale-green projections and orange-red edge structures aren't explained, but they don't conflict.

### Fact-check

| Claim | Verdict | Source | Passage |
|---|---|---|---|
| C1/C2: blue = T cell, yellow = HIV | **Not found** | — | The false-colour key can only be confirmed from the image's source record. No allowed source with that record was reached. |
| C3: HIV is the virus that causes AIDS | Supported | NCI Dictionary, [HIV](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/hiv); cancer.gov, [Infectious Agents](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents) | "The cause of acquired immunodeficiency syndrome (AIDS). Also called human immunodeficiency virus." / "HIV is the virus that causes acquired immunodeficiency syndrome (AIDS)." |
| C4a: HIV specifically targets T cells | Supported (simplified) | PMID [7904348](https://pubmed.ncbi.nlm.nih.gov/7904348/) (review, *Phil Trans R Soc B* 1993); PMID [15682876](https://pubmed.ncbi.nlm.nih.gov/15682876/) | "The primary cellular receptor for… HIV-1… is the CD4 antigen… HIV infection of CD4+ cells is initiated by binding of the virus to the cell surface". "LAV killed CD4+ T-cells, furnishing an explanation for the pathogenesis of AIDS". *(More precisely: CD4+ cells, mainly CD4+ T cells.)* |
| C4b: T cells play a critical role in immunity | Supported | NCI Dictionary, [T cell](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/t-cell) | "T cells are part of the immune system… They help protect the body from infection and may help fight cancer." |
| C5: the **most common** AIDS-related cancers are KS, NHL and cervical cancer | **Contradicted** (dated framing) | cancer.gov, [HIV Infection and Cancer Risk](https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents/hiv-fact-sheet) (reviewed 30 Apr 2025); NCI Dictionary, [AIDS-related cancer](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/aids-related-cancer) | "In the past, Kaposi sarcoma, aggressive non-Hodgkin lymphoma, and cervical cancer were considered 'AIDS-defining cancers'…"; "because lung cancer is relatively common in the general population, it represents the second-most-common cancer in people living with HIV." Dictionary: "AIDS-related cancers include Kaposi sarcoma, non-Hodgkin lymphoma, cervical cancer, Hodgkin lymphoma, and cancers of the mouth, throat, liver, lung, and anus." *The three named cancers are the AIDS-defining cancers, not the three most common.* |
| C6: credit Pincus/Fischer/Athman, **NCI** | **Not found** | — | No allowed source with this credit was reached. *Lead only, not a verdict:* a web search summary attributed this image to these authors at **NIAID**, not NCI. That came from an nih.gov page, which is not an allowed source, and from a search summary, so it should be checked against the original image record. |
| D1 (description only): pale-green projections, orange-red structures at the edges | Not found (not fact-checkable) | — | Image content only. The colour key for these isn't given anywhere that was fetched. |

**Visual problems in the description:** no scale bar. The false colours aren't fully explained (green projections, orange-red edge structures). No garbled text and no artifacts.

### Verdict: **Needs review**
- Change "The most common AIDS-related cancers are…" to "Kaposi sarcoma, aggressive non-Hodgkin lymphoma, and cervical cancer are the AIDS-defining cancers…".
- "Specifically targets T cells" could read "targets CD4+ T cells".
- Check the institutional credit (possibly NIAID, not NCI).
- Optional: align the alt text ("HIV infecting a human cell") with the title.

---

## Chapter-level notes (from the inventory)

- **4 figures on 2 of 7 pages** (`3_Radiation_Carcinogenesis.mdx`, `4_Viral_Carcinogenesis.mdx`). All image files exist, and none are orphaned.
- **The text never refers to any figure.** All 4 figures are unreferenced.
- **Figure numbers look like section numbers but don't line up** (8.3.1 sits in §8.3.2, 8.3.2 in §8.3.3, 8.4.2 in §8.4.4). A reader could confuse them.
- **Image filenames are out of step with figure numbers** (`8-2-2.jpg` = Fig 8.3.1, etc.), left over from an earlier layout. This has no effect on rendering.
- **Fig 8.3.2's second caption sentence nearly duplicates body text** (`3_Radiation_Carcinogenesis.mdx` line 51).
- **Figs 8.4.1 and 8.4.2 overlap on HIV/AIDS** but make different points. They are not duplicates.
- **Alt text for 8.4.2** ("HIV infecting a human cell") is less specific than its title.
- **Fact-check pointers flagged by the inventory, now resolved:** the 8.3.1 proto-oncogene wording (confirmed: Contradicted) and the 8.4.1 HTLV-II/hairy cell leukemia link (confirmed: Contradicted as an established association). The inventory also notes that 8.4.1 sits under an overview that names HTLV-1 and HIV-1, but the chapter has no HTLV subsection.
- **Merge `dba47eb` lost no figures.** It did drop a text-only "Future Directions and Integration" section from page 6. This is outside figure scope, but worth a look.
- **All 4 source lines say "NCI, public domain".** None could be confirmed here, and one (8.4.2) may be a NIAID image.

---

## Method limits

### Rules followed
- Verdicts and notes rest only on text fetched from cancer.gov (including the NCI glossary API, which serves the NCI Dictionary), from PubMed records of articles indexed as *Review*, and from text the scripts printed out. Web search results were used only to find candidate sources. Nothing in the search summaries was used as evidence. The one search-derived lead (the NIAID credit for 8.4.2) is labelled as an unverified lead.
- No figure's own text was used to support its own claims.
- **NCBI Gene was not used.** No caption makes a claim about a specific gene. **NCBI Bookshelf** was tried but blocked (see below).
- PubMed evidence is from **abstracts only**. No full texts were read.
- Image-identity claims (what the micrograph shows, magnification, false-colour key, credits) normally need the original image catalogue record. None was reachable, so these are all **Not found**, not Contradicted.

### Access log

**Fetched successfully**

| # | Tool | URL / query | Used for |
|---|---|---|---|
| 1–5 | WebFetch | `cancer.gov/publications/dictionaries/cancer-terms/def/` + `proto-oncogene`, `oncogene`, `carcinogen`, `melanoma`, `hiv` | The pages loaded, but **the definitions didn't appear in the fetched text** (they load by script). Not used as evidence. |
| 6 | curl | `webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/{proto-oncogene, oncogene, carcinogen, melanoma, hiv}` | Dictionary definitions (OK) |
| 7 | curl | same API: `retrovirus`, `htlv-1`, `human-t-cell-leukemia-virus-type-1`, `adult-t-cell-leukemia-lymphoma`, `hairy-cell-leukemia`, `t-cell`, `kaposi-sarcoma`, `ultraviolet-radiation`, `aids-related-cancer` | Dictionary definitions (OK) |
| 8 | curl | same API: `dna` | Dictionary definition (OK) |
| 9 | WebFetch | `cancer.gov/about-cancer/causes-prevention/risk/infectious-agents/hiv-fact-sheet` | First read. Then re-read with curl (#10) for exact wording. |
| 10 | curl | `cancer.gov/.../infectious-agents/hiv-fact-sheet`, `cancer.gov/about-cancer/understanding/what-is-cancer`, `cancer.gov/.../risk/substances`, `cancer.gov/.../risk/infectious-agents` | Passages quoted above |
| 11 | curl | `cancer.gov/about-cancer/causes-prevention/risk/sunlight` | Read. Its sentences were general ("damage that can lead to skin cancer"), so it wasn't cited. |
| 12 | curl (E-utilities) | `eutils.ncbi.nlm.nih.gov` esearch + esummary, queries: HTLV-2 + hairy cell leukemia + review; HTLV-2 review disease; HTLV-1 epidemiology review; HTLV-III + HIV + history review; HIV + CD4 + entry review; AIDS-defining cancers review; HTLV-III discovery/history review; HTLV-1 discovery/history review; solar radiation IARC Group 1 melanoma review; HIV-1 capsid cone maturation review; HTLV-1 assembly/budding review; solar radiation "carcinogenic to humans" review | Candidate review PMIDs |
| 13 | curl (E-utilities efetch) | PMIDs 31391116, 16155606, 36817417, 15682876, 6084947, 16155599, 20970064, 7904348, 41542817, 33572761, 39459862 | Abstracts. All are indexed as Review. 16155599 and 20970064 were read but not cited. |

**Could not be reached or used**

| URL | Problem |
|---|---|
| First batch of E-utilities searches (6 queries) | Returned nothing because curl misread the square brackets in the field tags. Re-run successfully with globbing turned off (#12). |
| `visualsonline.cancer.gov/results.cfm?keyword=...` (HTLV, melanoma, oncogene, HIV T cell) via curl | DNS failure (curl exit 6: host could not be resolved) |
| `visualsonline.cancer.gov/details.cfm?imageid=9186` via WebFetch | `getaddrinfo ENOTFOUND`. NCI Visuals Online could not be reached, so **no image credit or magnification could be checked**. |
| `ncbi.nlm.nih.gov/books/NBK304366/` (NCBI Bookshelf, which I expected to hold IARC Monograph 100D on solar and UV radiation) via curl and WebFetch | Blocked by a reCAPTCHA "Checking your browser" page. The chapter's title and content were never confirmed, and nothing from it was used. |

**Web searches run (candidate-finding only, never used as evidence)**

1. `visualsonline.cancer.gov HTLV family electron micrographs budding mature particles`: no Visuals Online hit.
2. `visualsonline.cancer.gov scanning electron micrograph human melanoma x130`: no matching NCI record.
3. `visualsonline.cancer.gov oncogene activation Jane Hurd normal cell proto-oncogene`: no NCI record.
4. `HIV infecting human T cell Seth Pincus Elizabeth Fischer Austin Athman cancer.gov`: the summary pointed to an nih.gov file page crediting NIAID. That page is not an allowed source and was not fetched. Recorded only as a lead.

**Other observations**
- Every cancer.gov page fetched carried a banner about "Super Intelligence" terminology. It has nothing to do with these claims and was ignored.

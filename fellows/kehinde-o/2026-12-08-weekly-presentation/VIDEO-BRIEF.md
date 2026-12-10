# Video content brief: Chapters 33, 8, 20, 21 and 26

**Week of 8 December 2026 · Medhavy cancer textbook fact-check · Kehinde Obidele**

## How to use this document

This is the source of record for this week's video content. Every fact, figure and
quotation below has been verified against a primary source and is already in the
textbook repository as a pending correction. Build the video from this material.

Two rules:

1. **Do not add facts that are not in this document.** If a beat needs a number or a
   claim that is not here, cut the beat or ask. Everything stated here can be defended;
   anything added cannot.
2. **Read the "Do not claim" section before writing the script.** It lists things that
   look like good lines but are wrong, overstated, or not mine to say.

The chapter sections below give every finding with what the textbook said, what is
actually true, and the source. Use them for detail. Use the sections immediately below
for the shape of the story.

## What happened this week, in one paragraph

I fact-checked and corrected five chapters of an AI-generated cancer textbook:
Chapter 33 on hematologic malignancies, Chapter 8 on cancer etiology and
carcinogenesis, Chapter 20 on the principles of cancer therapy, Chapter 21 on surgical
oncology and Chapter 26 on cancer immunotherapy. That is 1,976 workbook rows and 1,876
distinct claims. 193 rows needed a change. 136 text edits went in across 26 content
files, in 31 commits, plus an encoding pass that repaired 157 broken characters and
stripped a byte-order mark from 23 files. All of it is in one pull request.

## The through-line: the facts are real, they are attached to the wrong thing

The useful framing for the video is that most of these are not invented numbers. They
are **real findings bolted onto the wrong claim.**

A figure that belongs to one trial is printed against another. A result that belongs to
one company's vaccine is given to a competitor's. A statistic that was current in 2020
appears with no year on it in a 2026 book. An approval that nobody has is stated as
fact. In every case the underlying material exists somewhere, and the textbook has
moved it onto a sentence it does not support. Four versions of that showed up this
week:

- **The result given to the wrong product.** Chapter 26 says BNT122 showed improved
  recurrence-free survival in melanoma with pembrolizumab. That is mRNA-4157's
  KEYNOTE-942 result, and the chapter states it correctly one bullet later. BNT122's
  melanoma trial, NCT03815058, is in unresected advanced disease with progression-free
  survival as its primary endpoint, so recurrence-free survival is not an endpoint it
  could report.
- **The figure taken from the wrong trial.** Chapter 26 prints a 55.5 percent Grade 3
  to 4 toxicity rate in three separate places. CheckMate 067, the trial every other
  number in that passage comes from, reports 55.0 percent. The source the automated
  pass checked against was CheckMate 069, a different and much smaller trial, whose
  figure is 54 percent.
- **The claim with nothing behind it.** Chapter 21 states that several 3D-bioprinted
  constructs and stem cell therapies have received FDA and EMA approval. None has.
  Chapter 26 describes "autophaga-targeting mRNA vaccines" with breakthrough results in
  2024 to 2025. No such vaccine class exists.
- **The statistic with the year stripped off.** Chapter 33 gives global leukemia
  incidence as 474,519 cases and names no year. That is the GLOBOCAN 2020 number;
  GLOBOCAN 2024 gives 495,113.

Chapter 20 is the exception and it is the one that looks most like last week. **356 of
the 892 words in section 20.4, just under 40 percent, are copied verbatim from uncited
sources**, measured by matching ten-word runs against the full text of the sources.
Most of that chapter's edits restore attribution rather than fix facts.

## Verified numbers

Use these exactly. Every one is checked.

| Figure | Value | What it means |
|---|---|---|
| Chapters completed | 5 | Chapters 33, 8, 20, 21 and 26 |
| Workbook rows reviewed | 1,976 | Across 15 tabs, 5 workbooks |
| Distinct claims | 1,876 | A claim can occupy several rows, one per source checked |
| Rows needing a change | 193 | Marked Needs Revision |
| Text edits applied | 136 | Discrete find-and-replace changes to the .mdx files |
| Content files edited | 26 | 38 files touched in total, counting encoding-only changes |
| Commits | 31 | One per subsection, plus one encoding commit per affected chapter |
| Edits, Chapter 33 | 44 | |
| Edits, Chapter 8 | 31 | |
| Edits, Chapter 20 | 11 | |
| Edits, Chapter 21 | 27 | |
| Edits, Chapter 26 | 23 | |
| Broken characters repaired | 157 | 10 in Ch20, 87 in Ch21, 60 in Ch26. Chapters 33 and 8 were clean |
| Byte-order marks stripped | 23 files | Including three `meta.json` files, where it breaks strict JSON parsers |
| Copied words, section 20.4 | 356 of 892 | 39.9 percent, by ten-word shingle match against three uncited sources |
| Verification passes per chapter | 4 | The fourth checks my own corrections |
| Chapters done to date | 27 | Of 38 in the book |
| Pull request | one, open | Branch `text-edits` into `development` |

**Careful with these two.** "136 edits" counts text changes, not sentences and not
workbook rows. The workbook has more rows than sentences, because one sentence checked
against three sources gets three rows. Do not say "136 sentences were wrong" and do not
convert any of these into percentages of a chapter.

## The six strongest beats, ranked

If the video only has room for a few, use them in this order.

**1. A technology that does not exist.** Chapter 26 announces "breakthrough results in
2024 to 2025 using autophaga-targeting mRNA vaccines." There is no such vaccine class.
The real pancreatic cancer result from that window is autogene cevumeran: in a phase 1
trial, at 3.2-year median follow-up, the eight patients with vaccine-induced T cells had
a median recurrence-free survival that was not reached, against 13.4 months in the eight
without. This is the strongest beat available because the viewer does not need
any oncology to judge it. The book named a thing that is not a thing.

**2. An approval nobody has.** Chapter 21 says several 3D-bioprinted constructs and
stem cell therapies have received FDA and EMA approval. No 3D-bioprinted construct is
approved by either agency for breast reconstruction or for anything else. Regulatory
approval is binary and checkable, which is what makes it a good beat.

**3. The same result given to two different companies.** Chapter 26 credits BNT122 with
mRNA-4157's melanoma result, then states the same finding correctly for mRNA-4157 one
bullet later. A reader looking up BNT122 will not find it.

**4. A biomarker claim from a trial that measured no biomarker.** Chapter 33 says
soluble CD138 was elevated in 72 percent of TEAMM trial patients, confirming its utility
as a biomarker of active disease. TEAMM was a randomized trial of prophylactic
levofloxacin in newly diagnosed myeloma. It did not measure soluble CD138 at all. The
claim was deleted rather than corrected, because there is nothing to correct it to.

**5. A category that was abolished seven years ago.** Chapter 8 lists IARC Group 4,
"probably not carcinogenic to humans," as a current classification. IARC retired Group 4
in 2019. One substance, caprolactam, was ever placed in it, and it was reclassified.

**6. Forty percent of a section, copied.** In Chapter 20, section 20.4, 356 of 892 words
are verbatim from sources the chapter never names, including a 2011 National Research
Council report, a 2021 Manchester University Press book and a 2013 Institute of Medicine
workshop summary. One of the copied sentences opens a subsection with "This is one of
the largest ever personalised medicine trials" and the trial is not named for another
2,500 characters.

## Three good visual ideas

Only if the format wants them.

- **The mark strip.** Every sentence checked in a chapter, in order, as a row of marks,
  grey for correct and red for wrong. The one-page sheet already uses it. Chapter 20's
  row is almost all red, Chapter 8's is almost all grey, and that contrast reads in half
  a second without a word of narration.
- **The name swap.** BNT122 on screen, then the result underneath, then the name changes
  to mRNA-4157 while the result stays still.
- **The dictionary lookup.** Type "autophaga-targeting mRNA vaccine" into a search and
  show that nothing comes back. Then show autogene cevumeran and its real numbers.
---

# Chapter 33. Hematologic Malignancies

25 sentence-level errors corrected · 82 flagged sentences checked and left alone · 10 AI-only findings · 12 editorial findings · 44 text edits applied

## Errors corrected

**ID 9** · `33.2_Leukemias.mdx`

- Said: GLOBOCAN, a global observatory for cancer trends, showed a global incidence of 474,519 cases with significant regional variation.
- True: 474,519 is the GLOBOCAN 2020 figure for all leukemia subtypes combined. The sentence gives no year and no scope, and it sits straight after a discussion of the acute leukemias, so a reader takes it for a current, narrower number. It is also superseded: the GLOBOCAN 2024 leukaemia fact sheet gives 495,113 new cases worldwide, age-standardized rate 5.1 per 100,000, ranking leukemia 12th in incidence.
- Replaced with: GLOBOCAN, a global observatory for cancer trends, estimated 495,113 new cases of leukemia worldwide in 2024, all subtypes combined, with significant regional variation.
- Source: https://gco.iarc.who.int/media/globocan/factsheets/cancers/36-leukaemia-fact-sheet.pdf, https://doi.org/10.3322/caac.70090

**ID 11** · `33.2_Leukemias.mdx`

- Said: ALL accounts for approximately 2 percent of the lymphoid neoplasms diagnosed in the United States.
- True: The 2 percent figure carries no source and cannot be reproduced. Taking SEER's 2026 estimates for the lymphoid neoplasms (non-Hodgkin lymphoma, Hodgkin lymphoma, CLL, myeloma and ALL), ALL's 6,250 cases are about 4 percent of that total, not 2 percent. SEER states ALL's share as 0.3 percent of all new cancer cases, which is the figure that can be cited.
- Replaced with: ALL accounts for approximately 0.3 percent of all new cancer diagnoses in the United States, with an estimated 6,250 new cases in 2026.
- Source: https://seer.cancer.gov/statfacts/html/alyl.html, https://seer.cancer.gov/statfacts/html/nhl.html

**ID 12** · `33.2_Leukemias.mdx`

- Said: Acute lymphoblastic leukemia occurs slightly more frequently in males than females and three times as frequently in Whites as in Blacks.
- True: The direction of both disparities is right but the magnitude is not. SEER age-adjusted incidence is 1.8 per 100,000 in non-Hispanic White males against 1.2 in non-Hispanic Black males, and 1.4 against 0.9 in females, a gap of roughly 1.5-fold rather than three-fold. SEER also records the highest rates of all in Hispanic people (3.2 males, 2.5 females), which the sentence leaves out.
- Replaced with: Acute lymphoblastic leukemia occurs slightly more frequently in males than females, and incidence is highest in Hispanic populations; rates in non-Hispanic White people are roughly one and a half times those in non-Hispanic Black people.
- Source: https://seer.cancer.gov/statfacts/html/alyl.html

**ID 36** · `33.2_Leukemias.mdx`

- Said: [Chronic lymphocytic leukemia] comprises 25 to 30 percent of leukemias in the United States.
- True: SEER's 2026 estimates give 22,760 new CLL cases against 67,790 new leukemias of all types, which is about 34 percent. The 25 to 30 percent range understates CLL's current share of US leukemias. Note the Sentence cell above is not the file text: the chapter reads 'It is the most common adult leukemia in Western populations and comprises 25 to 30 percent of leukemias in the United States', so the replacement has to keep the first clause. Flagging one thing the row does not ask about: the retained first clause calls CLL the most common adult leukemia, and on SEER's 2026 estimates CLL is 22,760 against AML's 22,720, a gap of 40 cases. The claim is still nominally true but the margin is now inside the noise, so it is worth a second look book-wide rather than a silent correction here.
- Replaced with: It is the most common adult leukemia in Western populations and comprises about one third of leukemias in the United States.
- Source: https://seer.cancer.gov/statfacts/html/clyl.html, https://seer.cancer.gov/statfacts/html/leuks.html

**ID 52** · `33.2_Leukemias.mdx`

- Said: Chronic myeloid leukemia has 3 phases chronic, acute, and blastic.
- True: 'Acute' is not a phase of CML. The standard nomenclature is chronic phase, accelerated phase and blast phase (blast crisis). Note this row overlaps Editorial finding 1, which proposes adding the colon after 'phases' and makes the same correction.
- Replaced with: Chronic myeloid leukemia has three phases: chronic, accelerated, and blast phase.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13827211/

**ID 59** · `33.3_Lymphomas.mdx`

- Said: It represents approximately 5% of malignancies.
- True: Read in the file, the antecedent of 'It' is lymphoma as a whole, not one subtype: the preceding sentence defines lymphoma generally. On that reading 5 percent is in the right area but still high, since SEER gives non-Hodgkin lymphoma 3.8 percent of new US cancer cases and Hodgkin lymphoma 0.4 percent, about 4.2 percent combined, and the sentence names no population. The fix is to split the two subtypes rather than quote one combined figure. Separately, the two sentences before this one restate the same definition of lymphoma in almost the same words; that redundancy is not covered by Editorial finding 2, which is about the CLL subsection.
- Replaced with: Non-Hodgkin lymphoma represents approximately 4 percent of new cancer diagnoses in the United States, and Hodgkin lymphoma less than 1 percent.
- Source: https://seer.cancer.gov/statfacts/html/nhl.html, https://seer.cancer.gov/statfacts/html/hodg.html

**ID 60** · `33.3_Lymphomas.mdx`

- Said: Overall survival is estimated to be 72%.
- True: Same antecedent problem as ID 59: this follows a general definition of lymphoma, so 'overall survival' is unattributed to any subtype, and it carries no time horizon. SEER gives 5-year relative survival of 74.3 percent for non-Hodgkin lymphoma and 89.3 percent for Hodgkin lymphoma, so 72 percent sits below both. Splitting the subtypes and naming the horizon fixes it.
- Replaced with: Five-year relative survival is approximately 74 percent for non-Hodgkin lymphoma and 89 percent for Hodgkin lymphoma.
- Source: https://seer.cancer.gov/statfacts/html/nhl.html, https://seer.cancer.gov/statfacts/html/hodg.html

**ID 72** · `33.3_Lymphomas.mdx`

- Said: Non-Hodgkin's lymphoma (NHL) is the 6th most common type of cancer in the UK.
- True: Cancer Research UK, which is the body that publishes UK rankings, puts non-Hodgkin lymphoma 8th with around 13,700 new cases a year (2019, 2021-2022 data). Sixth place appears in older CRUK material and in its fundraising pages, which is the likely origin of the figure. The automated pass could not settle this because none of the approved statistics domains publishes UK rankings.
- Replaced with: Non-Hodgkin's lymphoma (NHL) is the 8th most common type of cancer in the UK, with around 13,700 new cases diagnosed each year.
- Source: https://www.cancerresearchuk.org/health-professional/cancer-statistics/statistics-by-cancer-type/non-hodgkin-lymphoma/incidence

**ID 80** · `33.3_Lymphomas.mdx`

- Said: It is based on the Ann Arbor staging system, originally developed for Hodgkin lymphoma in 1974 and modified in 1988.
- True: Both dates are wrong. The Ann Arbor classification came out of an April 1970 conference and was published as the Committee report in Cancer Research in 1971 by Carbone and colleagues. The revision is the Cotswolds modification, published by Lister and colleagues in the Journal of Clinical Oncology in 1989, not 1988.
- Replaced with: It is based on the Ann Arbor staging system, originally developed for Hodgkin lymphoma and published in 1971, and revised as the Cotswolds modification in 1989.
- Source: https://pubmed.ncbi.nlm.nih.gov/5121694/, https://pubmed.ncbi.nlm.nih.gov/2809679/

**ID 95** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: Multiple myeloma (MM) is the most common malignant plasma cell tumor, accounting for about 1 percent of all cancer types, and the second most common hematologic malignancy in the United States.
- True: 'Second most common hematologic malignancy' is the standard framing and stands. 'About 1 percent' does not: SEER puts myeloma at 1.7 percent of all new US cancer cases, with 36,000 estimated for 2026.
- Replaced with: Multiple myeloma (MM) is the most common malignant plasma cell tumor, accounting for about 1.7 percent of all cancer diagnoses, and the second most common hematologic malignancy in the United States.
- Source: https://seer.cancer.gov/statfacts/html/mulmy.html

**ID 100** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: With an age-adjusted incidence rate of 5.5 cases per 100,000 population, the American Cancer Society estimated that there were 19,900 new diagnoses and 10,790 deaths due to myeloma in 2007.
- True: A 2007 estimate printed in the present tense with nothing to mark it as historical. SEER's current figures are 36,000 new cases and 10,850 deaths estimated for 2026, at an age-adjusted incidence of 7.4 per 100,000. New diagnoses have nearly doubled since the quoted figure while deaths are almost unchanged, so the sentence understates incidence badly and implies a far worse mortality ratio than the current one.
- Replaced with: With an age-adjusted incidence rate of 7.4 cases per 100,000 population, an estimated 36,000 new diagnoses and 10,850 deaths from myeloma were expected in the United States in 2026.
- Source: https://seer.cancer.gov/statfacts/html/mulmy.html

**ID 113** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: When compared with chemotherapy alone, intensified chemotherapy followed by hematopoietic cell transplantation (HCT) has been shown to improve both the disease-free survival and the overall survival.
- True: True of the trials that established transplant, not of current practice, and the sentence states it as a settled general fact. Attal's IFM90 trial gave 5-year overall survival of 52 percent with high-dose therapy against 12 percent with conventional chemotherapy. In the lenalidomide era, DETERMINATION found median progression-free survival of 67.5 against 46.2 months favoring transplant but reported no overall survival benefit. The disease-free survival half holds; the overall survival half needs the qualifier.
- Replaced with: When compared with chemotherapy alone, intensified chemotherapy followed by hematopoietic cell transplantation (HCT) was shown in the earlier randomized trials to improve both disease-free and overall survival. In trials using modern induction regimens, transplant continues to prolong progression-free survival but has not shown an overall survival benefit.
- Source: https://pubmed.ncbi.nlm.nih.gov/8649495/, https://pubmed.ncbi.nlm.nih.gov/35660812/

**ID 119** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: Patients with MGUS or smoldering myeloma do not respond more frequently, achieve longer remissions, or have improved survival if chemotherapy is started early while they are still asymptomatic as opposed to waiting for progression before treatment is initiated.
- True: No longer true for high-risk smoldering myeloma, which the sentence covers by naming smoldering myeloma without qualification. In the QuiRedex trial at 12.5 years median follow-up, lenalidomide plus dexamethasone gave median time to progression of 9.5 years against 2.1 years with observation, and median overall survival was not reached against 8.5 years. The statement still holds for MGUS and for standard-risk smoldering myeloma, so the fix is to narrow it rather than remove it.
- Replaced with: Patients with MGUS or standard-risk smoldering myeloma do not respond more frequently, achieve longer remissions, or have improved survival if chemotherapy is started early while they are still asymptomatic, as opposed to waiting for progression before treatment is initiated. In high-risk smoldering myeloma, early treatment with lenalidomide and dexamethasone has been shown to delay progression an...
- Source: https://pubmed.ncbi.nlm.nih.gov/36067617/

**ID 124** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: Plasmacytoma can be divided into the following types according to the International Myeloma Working Group: Solitary plasmacytoma of bone (SPB), which arises from plasma cells of the bone marrow, and Extramedullary plasmacytoma (EMP), which arises from plasma cells of the mucosal surfaces.
- True: The IMWG attribution is sound, but the list is incomplete. Under that framework solitary plasmacytoma presents as solitary bone plasmacytoma, as extramedullary plasmacytoma, or as multiple solitary plasmacytomas; the third category is missing. 'Mucosal surfaces' is also narrower than the definition, which is extraosseous soft tissue, most often in the upper airway.
- Replaced with: Plasmacytoma can be divided into the following types according to the International Myeloma Working Group: Solitary plasmacytoma of bone (SPB), which arises from plasma cells of the bone marrow, Extramedullary plasmacytoma (EMP), which arises from plasma cells in soft tissue outside bone, most often the mucosa of the upper airway, and multiple solitary plasmacytomas.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12208396/

**ID 129** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Said: The median survival is approximately 50 months, not that dissimilar from the best reported series of patients with MM.
- True: Outdated. The 50 to 60 month figure is the older literature on Waldenstrom macroglobulinemia; the Swedish Lymphoma Registry reports median overall survival of 96 months for patients diagnosed 2000 to 2014, and survival has improved further with BTK inhibitors. The comparison with myeloma in the same sentence has also moved, since myeloma survival has risen over the same period.
- Replaced with: In contemporary series the median survival exceeds 8 years, and has improved further with BTK inhibitor therapy.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8137404/

**ID 137** · `33.5_Diagnostic_Approaches.mdx`

- Said: Fluorodeoxyglucose (FDG) PET/CT scan is considered to have superior sensitivity because of the FDG avidity in some T-cell lymphomas and helps in staging and treatment response assessment.
- True: The reasoning runs backwards. PET/CT's sensitivity in lymphoma rests on the reliably FDG-avid histologies, Hodgkin lymphoma and aggressive B-cell NHL, where pooled staging accuracy is 98 percent against 87 percent in indolent lymphoma. Several T-cell lymphomas sit in the variable or low avidity group, including enteropathy-associated T-cell lymphoma and primary cutaneous anaplastic large T-cell lymphoma, so they cannot be the general justification for the technique's sensitivity.
- Replaced with: Fluorodeoxyglucose (FDG) PET/CT is considered to have superior sensitivity in the FDG-avid lymphomas, particularly Hodgkin lymphoma and aggressive B-cell non-Hodgkin lymphoma, and helps in staging and treatment response assessment. FDG avidity varies by subtype and is lower or more variable in several indolent and T-cell lymphomas.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6016278/, https://pmc.ncbi.nlm.nih.gov/articles/PMC4747979/

**ID 140** · `33.5_Diagnostic_Approaches.mdx`

- Said: Bone marrow biopsy is not necessary for diagnosis, but if done, it will usually show 100% cellular marrow with increased granulocyte precursors, basophils, eosinophils, and occasional monocytes.
- True: Two problems. The sentence never names the disease, which is Editorial finding 7, and the context (the Philadelphia chromosome above, CLL in the next sentence) makes CML the only reading. And '100 percent cellular marrow' is not how CML marrow is described: the literature gives a hypercellular marrow with granulocytic proliferation and markedly reduced erythroid cells, a myeloid-to-erythroid ratio above 10 to 1. The rest of the description, increased granulocyte precursors with basophils and eosinophils, is accurate.
- Replaced with: In chronic myeloid leukemia, bone marrow biopsy is not necessary for diagnosis, but if done, it will usually show a markedly hypercellular marrow with increased granulocyte precursors, basophils, eosinophils, and occasional monocytes.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC10807181/

**ID 147** · `33.6_Treatment_Approaches.mdx`

- Said: Maintenance therapy utilizes oral 6-mercaptopurine or methotrexate delivered once weekly or once monthly.
- True: Both the drugs and the schedule are wrong. The maintenance backbone of ALL therapy is daily oral 6-mercaptopurine combined with weekly methotrexate, not either drug given once weekly or once monthly. The 'or' makes it worse by implying one drug instead of both. Same finding as Editorial 9.
- Replaced with: Maintenance therapy utilizes daily oral 6-mercaptopurine combined with weekly methotrexate.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5414888/, https://pubmed.ncbi.nlm.nih.gov/24936744/

**ID 154** · `33.6_Treatment_Approaches.mdx`

- Said: Although the administration of multiagent induction chemotherapy can achieve complete remission, allogeneic stem cell transplantation is the only established curative therapy.
- True: Overstated as 'the only' curative therapy. Acute promyelocytic leukemia reaches cure rates around 80 percent with all-trans retinoic acid and chemotherapy, and arsenic trioxide has made it the most curable AML subtype, with regimens that avoid conventional cytotoxic chemotherapy altogether and no transplant involved. Favorable-risk AML and standard-risk pediatric ALL are likewise cured without transplant. The sentence also does not name the disease it applies to, which is Editorial finding 8, and it follows a myeloma passage where allogeneic transplant is not standard of care at all. Beyond this row: the same claim appears again, unflagged, in 33.2_Leukemias.mdx, where the line asserts it twice over ('HSCT remains the only curative therapy' and then 'allogeneic stem cell transplantation is the only established curative therapy'). Correcting only the row above would leave two copies of the error standing.
- Replaced with: Although the administration of multiagent induction chemotherapy can achieve complete remission, allogeneic stem cell transplantation remains the main curative option for patients with high-risk or relapsed disease.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4021483/

**ID 184** · `33.7_Prognosis_and_Outcomes.mdx`

- Said: The median survival for patients with stage III and IV disease is between 7 and 10 years.
- True: A pre-rituximab figure presented as current. SEER gives 5-year relative survival of 88.7 percent for stage III and 82.3 percent for stage IV follicular lymphoma on 2016 to 2022 data. With more than four in five patients alive at 5 years, median survival is far longer than 7 to 10 years.
- Replaced with: Five-year relative survival is 88.7 percent for stage III and 82.3 percent for stage IV disease, and median survival now extends well beyond a decade.
- Source: https://seer.cancer.gov/statfacts/html/follicular.html

**ID 187** · `33.7_Prognosis_and_Outcomes.mdx`

- Said: Although the median survival has improved to 5 years with current standards of treatment, the annual costs of modern therapies can range from $50,000 to $125,000 per patient.
- True: SEER puts 5-year relative survival for myeloma at 63.7 percent, so median survival already exceeds 5 years and 'improved to 5 years' understates it. The cost range is a separate problem: I could not verify 50,000 to 125,000 dollars in any source I could read, and none of the cancer statistics domains publishes cost data. It needs its own citation or it should come out.
- Replaced with: Although survival has improved substantially with current standards of treatment, with 5-year relative survival now 63.7 percent, the annual costs of modern therapies remain high.
- Source: https://seer.cancer.gov/statfacts/html/mulmy.html

**ID 193** · `33.8_Special_Populations.mdx`

- Said: For children with acute lymphoblastic leukemia, induction therapy consists of anthracycline, vincristine, L-asparaginase, and a corticosteroid.
- True: Anthracycline is not universal. Pediatric ALL induction is vincristine, a glucocorticoid and asparaginase, with or without an anthracycline such as daunorubicin depending on risk group. Listing all four as 'consists of' makes a risk-stratified choice look like a fixed regimen. Beyond this row: the identical sentence also appears, unflagged, in 33.2_Leukemias.mdx. Both copies need the same correction.
- Replaced with: For children with acute lymphoblastic leukemia, induction therapy consists of vincristine, L-asparaginase, and a corticosteroid, with an anthracycline added for higher-risk disease.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4219466/

**ID 195** · `33.8_Special_Populations.mdx`

- Said: If a patient is not a candidate for high-dose chemotherapy and autologous HCT, the only treatment option is chemotherapy alone.
- True: Not current practice, and 'the only treatment option' is wrong twice over. Lenalidomide plus dexamethasone was already the standard for transplant-ineligible myeloma, and in the MAIA trial adding daratumumab raised 30-month progression-free survival from 55.6 to 70.6 percent. Describing what remains as 'chemotherapy alone' also mislabels the novel agents.
- Replaced with: If a patient is not a candidate for high-dose chemotherapy and autologous HCT, treatment is a novel-agent combination such as daratumumab with lenalidomide and dexamethasone.
- Source: https://pubmed.ncbi.nlm.nih.gov/31141632/

**ID 212** · `33.9_Nursing_and_Supportive_Care.mdx`

- Said: Evidence-based interventions include regular oral rinses with normal saline or sodium bicarbonate solutions and cryotherapy (ice chips) during certain chemotherapy infusions.
- True: Cryotherapy is a genuine recommendation; the rinses are not. The MASCC/ISOO guidelines state that no guideline was possible for the individual use of saline or sodium bicarbonate mouth rinses in patients receiving chemotherapy, because the evidence is inadequate or conflicting. Oral cryotherapy is recommended for bolus fluorouracil and suggested for high-dose melphalan conditioning. Calling the rinses evidence-based contradicts the guideline that governs the topic.
- Replaced with: Evidence-based interventions include oral cryotherapy (ice chips) during bolus fluorouracil infusions and high-dose melphalan conditioning; basic oral care with bland rinses is recommended by panel consensus rather than on strong evidence.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4164022/

**ID 229** · `33.10_Summary.mdx`

- Said: Levels of soluble CD138 were elevated in 72% of TEAMM trial patients compared with the healthy cohort, confirming its utility as a biomarker of active disease; during treatment, levels of soluble CD138 decreased every 4 weeks, demonstrating its potential role in treatment monitoring.
- True: The trial name and the findings do not belong together. TEAMM is the Tackling Early Morbidity and Mortality in Myeloma trial, a double-blind placebo-controlled phase 3 trial of prophylactic levofloxacin in newly diagnosed myeloma, published in Lancet Oncology in 2019 with febrile episodes and death as its endpoints. It measured no biomarker. Nothing published under that trial reports soluble CD138 elevated in 72 percent of patients or falling every 4 weeks. The whole claim has to go; soluble CD138 as a myeloma marker is a separate literature and would need its own sourced sentence.
- Source: https://pubmed.ncbi.nlm.nih.gov/31668592/

## AI-only tab findings

**ID 33** · `33.2_Leukemias.mdx`

- Flagged: CLL/SLL is defined as a monoclonal lymphoproliferative disease characterized by the proliferation and accumulation of morphologically mature but immunologically dysfunctional B-cell lymphocytes that are smudge cells, as noted on peripheral smear.
- True: Fair point. Smudge cells are an artifact of fragile CLL lymphocytes rupturing during smear preparation, not a defining property of the malignant cell, and 'B-cell lymphocytes that are smudge cells' reads as though they were.

**ID 40** · `33.2_Leukemias.mdx`

- Flagged: This eventually progresses to the lymphoma phase, representing SLL, where the cells are found in the lymph nodes.
- True: Agreed. CLL and SLL are the same disease differing in where the burden sits, blood against nodes, not a mandatory sequence in which every case starts as CLL and later becomes SLL. 'Eventually progresses to' states a progression that does not have to happen.

**ID 62** · `33.3_Lymphomas.mdx`

- Flagged: One of the widely accepted principles of lymphomagenesis is being on long term immunosuppressive therapies, which makes the innate immune system less able to detect and destroy cancer cells or ward off infections that could result in cancers.
- True: Agreed on the mechanism. Immune surveillance against lymphomagenesis, particularly virus-driven disease such as EBV-associated PTLD, is predominantly T-cell mediated, so attributing it to the innate immune system is wrong.

**ID 76** · `33.3_Lymphomas.mdx`

- Flagged: The most common mature B cell neoplasms are Follicular lymphoma, Burkitt lymphoma, diffuse large B cell lymphoma, Mantle cell lymphoma, marginal zone lymphoma, and primary CNS lymphoma.
- True: Agreed. Burkitt lymphoma does not belong on a list of the most common mature B-cell neoplasms in adults; it is rare outside pediatric and endemic settings.

**ID 89** · `33.3_Lymphomas.mdx`

- Flagged: Adult T-cell lymphoma and mycosis fungoides are the most common mature T cell lymphomas.
- True: Agreed. In Western population series peripheral T-cell lymphoma NOS and angioimmunoblastic T-cell lymphoma are more common than adult T-cell leukemia/lymphoma, which is confined to HTLV-1-endemic regions. Mycosis fungoides is the most common cutaneous T-cell lymphoma, which is a narrower claim than the sentence makes.

**ID 96** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Flagged: Plasma cell neoplasms (PCN) is a group of mature B-cell disorders that result from an abnormal generation of cloned plasma cells that produce monoclonal, heavy-chain, class-switched immunoglobulin referred to as paraprotein or M-protein.
- True: Agreed. The M-protein can be light-chain only, and IgM in lymphoplasmacytic disorders is not class-switched, so describing the paraprotein as always heavy-chain and class-switched is too narrow.

**ID 118** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Flagged: Despite significant advances in treating multiple myeloma, the overall prognosis of renal recovery is still poor.
- True: Agreed. With bortezomib-based regimens most patients with myeloma and renal impairment now achieve at least partial renal recovery, so 'still poor' across the board is dated. In one series of newly diagnosed patients with renal impairment on bortezomib, dexamethasone and thalidomide, 33 percent had full reversal of renal function and a further 47 percent improved, and 8 of 12 patients on dialysis at diagnosis came off it.

**ID 122** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Flagged: It may present as a solitary or multiple mass anywhere in the body.
- True: Agreed. 'Solitary' means a single lesion by definition, so describing it as possibly multiple blurs it with multiple solitary plasmacytomas. See main-tab ID 124, where that third category is missing from the classification.

**ID 126** · `33.4_Plasma_Cell_Dyscrasias.mdx`

- Flagged: Most cases of plasmacytomas cause paraproteinemia.
- True: Confirmed against a published series: a paraprotein was detectable in 18 of 34 patients, 53 percent, with solitary plasmacytoma. About half is not 'most'.

**ID 215** · `33.9_Nursing_and_Supportive_Care.mdx`

- Flagged: Cranial irradiation, a history of intrathecal chemotherapy, older age at the time of treatment, and hematopoietic cell transplantation can lead to neurologic and psychiatric complications like post-traumatic stress disorder.
- True: Agreed. Cranial irradiation and intrathecal chemotherapy cause neurocognitive late effects, not post-traumatic stress disorder; PTSD in survivors is attributed to the trauma of diagnosis and treatment. The sentence attaches the wrong outcome to the right exposures.

## Editorial findings

**ID 1** · `None`

- Issue: 
- True: Correct about the missing colon, but the quoted replacement repeats the chapter's own error. The phases are chronic, accelerated and blast phase. 'Blastic' should also go. Same sentence as main-tab ID 52; apply that correction and this finding is covered.
- Replaced with: Chronic myeloid leukemia has three phases: chronic, accelerated, and blast phase.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13827211/

**ID 2** · `None`

- Issue: 
- True: Confirmed on reading the subsection. Three consecutive sentences restate the same definition of CLL. Cutting to one keeps the content and removes the repetition.

**ID 3** · `None`

- Issue: 
- True: Confirmed. The symbol needs to read as 'greater than or equal to 10 percent' in prose.

**ID 4** · `None`

- Issue: 
- True: Confirmed, and it matters beyond style. First-person 'we' in a textbook claims work the book did not do, and it is the signature of text carried over from a source paper. The same pattern ran through Chapter 3. Recast in the third person.

**ID 5** · `None`

- Issue: 
- True: Confirmed as an inconsistency within the file. 'Non-Hodgkin lymphoma' without the possessive is the dominant form across the chapter and the book, so that is the form to standardize on.

**ID 6** · `None`

- Issue: 
- True: Confirmed, and the two sentences are also wrong on the numbers, not just vague. See main-tab IDs 59 and 60: non-Hodgkin lymphoma is about 4 percent of new US cancer cases with 5-year relative survival of 74.3 percent, Hodgkin lymphoma under 1 percent with 89.3 percent. Fixing those two rows resolves this finding.
- Source: https://seer.cancer.gov/statfacts/html/nhl.html, https://seer.cancer.gov/statfacts/html/hodg.html

**ID 7** · `None`

- Issue: 
- True: Confirmed. The sentence describes CML and never says so. Main-tab ID 140 names the disease and also corrects '100 percent cellular marrow', which is the other defect in the same sentence.

**ID 8** · `None`

- Issue: 
- True: Confirmed, and the ambiguity is doing real damage here: the sentence sits in a myeloma passage where allogeneic transplant is not standard of care, while the claim only makes sense for leukemia. Main-tab ID 154 fixes both that and the 'only curative therapy' overstatement.

**ID 9** · `None`

- Issue: 
- True: Confirmed. Daily 6-mercaptopurine with weekly methotrexate is the standard backbone. Same as main-tab ID 147.
- Replaced with: Maintenance therapy utilizes daily oral 6-mercaptopurine combined with weekly methotrexate.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5414888/

**ID 10** · `None`

- Issue: 
- True: Confirmed. Under a Psychological Support heading the referent needs to be stated rather than carried over from the preceding myeloma bone disease text.

**ID 11** · `None`

- Issue: 
- True: Confirmed. 'Multiple chain lymphadenopathy' is not standard usage; nodal chains or sites is the usual wording.

**ID 12** · `None`

- Issue: 
- True: Confirmed against the sibling files. The rest of the chapter uses the 'NN.N Title' pattern in frontmatter, so this file is the outlier and should match.

## Flagged and left alone

These were flagged by the automated pass, checked, and found correct. They were approved unchanged.

IDs: 8, 18, 19, 20, 21, 24, 29, 30, 41, 43, 44, 45, 46, 47, 48, 50, 55, 56, 66, 69, 77, 79, 83, 84, 85, 90, 91, 97, 104, 105, 106, 107, 108, 114, 115, 117, 120, 127, 130, 132, 133, 134, 136, 138, 139, 141, 142, 143, 145, 146, 148, 149, 150, 151, 152, 153, 155, 175, 177, 178, 179, 181, 185, 186, 188, 189, 191, 192, 201, 202, 204, 205, 206, 211, 214, 218, 220, 224, 225, 226, 227, 228

---

# Chapter 8. Cancer Etiology and Carcinogenesis

16 sentence-level errors corrected · 69 flagged sentences checked and left alone · 6 AI-only findings · 6 editorial findings · 31 text edits applied

## Errors corrected

**ID 23** · `2_Chemical_Carcinogens.mdx`

- Said: Group 4: Probably not carcinogenic to humans
- True: Group 4 no longer exists. The current IARC list for Volumes 1 to 143 carries exactly four groups: Group 1 carcinogenic to humans (135 agents), Group 2A probably carcinogenic (99), Group 2B possibly carcinogenic (329) and Group 3 not classifiable (498). The 2019 Preamble defines those same four and never uses the phrase 'probably not carcinogenic' anywhere in its 44 pages. Caprolactam, the only agent ever placed in Group 4, went to Group 3. The line should be deleted rather than reworded, since presenting a retired category as current is the whole defect. Same finding as Editorial 4. In the file the line is a markdown list item, '- **Group 4**: Probably not carcinogenic to humans', one of five bullets under the IARC classification list, so the whole bullet comes out and the four remaining bullets stay as they are.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/, https://monographs.iarc.who.int/wp-content/uploads/2019/07/Preamble-2019.pdf

**ID 26** · `2_Chemical_Carcinogens.mdx`

- Said: In 1969, FOULDS had the intuition in the natural history of cancer of its stage evolution, and in 1982, BERENBLUM established three distinct stages: the initiation stage, the promotion stage and the progression stage.
- True: The Foulds attribution is sound; the Berenblum date is wrong by four decades. Berenblum's two-stage work dates to the 1940s: Friedewald and Rous renamed his first two steps 'initiation' and 'promotion' in 1944, and Berenblum accepted that terminology in a 1947 paper. 'Progression' as the third stage comes from Foulds, whose six rules of tumor progression are the 1969 contribution the sentence credits him with. So the sentence gives Berenblum a 1982 'establishment' of a model that was in place by the late 1940s, and it credits him with a third stage that is Foulds's. Editorial 1 raises the same sentence for its phrasing.
- Replaced with: The notion that cancer evolves through stages was developed by Foulds, who set out six rules of tumor progression in 1969, building on Berenblum's earlier two-stage work from the 1940s; initiation and promotion were named by Friedewald and Rous in 1944, and progression was added as the third stage.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11171183/

**ID 80** · `3_Radiation_Carcinogenesis.mdx`

- Said: Recent analyses of early-stage non-small cell lung cancer patients treated with both conventional fractionated radiotherapy and stereotactic body radiotherapy (SBRT) have provided clinical validation of the model across diverse dose ranges.
- True: 'Clinical validation of the model across diverse dose ranges' describes a contested question as settled. The comparative work calls the applicability of the linear-quadratic model to hypofractionated NSCLC SBRT controversial, with mixed results between the LQ and LQ-L fits, and the supporting study that does back the LQ formalism limits that to smaller fraction sizes. The sentence should report the debate rather than announce a validation.
- Replaced with: Recent analyses of early-stage non-small cell lung cancer patients treated with conventional fractionated radiotherapy and stereotactic body radiotherapy (SBRT) have tested the model across a range of doses, and its applicability at the large fraction sizes used in SBRT remains debated.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4859978/, https://pubmed.ncbi.nlm.nih.gov/24183066/

**ID 82** · `3_Radiation_Carcinogenesis.mdx`

- Said: Comparative dosimetric studies demonstrate potential increases of 7-64% in biological effective dose to prostate tissue using high-dose-rate brachytherapy compared to conventional external beam radiotherapy.
- True: The direction is well supported, since high-dose-rate brachytherapy does deliver a higher biological effective dose than conventional external beam radiotherapy, but I could not find the 7 to 64 percent range in any source. A span that wide quoted to the nearest percent, with no study named, is the shape of a figure that was invented rather than measured. It needs its primary citation or the numbers should come out and the comparison stay qualitative.
- Replaced with: Comparative dosimetric studies show that high-dose-rate brachytherapy delivers a higher biological effective dose to prostate tissue than conventional external beam radiotherapy.
- Source: https://pubmed.ncbi.nlm.nih.gov/28344597/

**ID 84** · `3_Radiation_Carcinogenesis.mdx`

- Said: Epidemiological studies consistently show no significant cancer increase at doses below 100-200 mSv, with some investigations identifying potential thresholds around 40-60 mSv.
- True: The sentence turns an absence of evidence into evidence of absence, and the source it rests on says the opposite. Mattsson and Nilsson state that there is very limited knowledge about cancer risk at low absorbed doses of 10 to 100 mSv, because epidemiological studies cannot detect small excess risks against background variation, and that although there may be deviations from linearity in the 0 to 100 mSv range, the magnitude and even the direction of any such deviation are unknown: risks could be lower than a linear extrapolation predicts, but they could equally be higher. That is not a consistent finding of no increase. ICRP continues to recommend the linear no-threshold model with a dose and dose-rate effectiveness factor of 2, and no threshold is established, so the 40 to 60 mSv threshold figure has nothing behind it and should come out.
- Replaced with: Epidemiological studies have limited power to detect cancer risk at low doses of roughly 10 to 100 mSv, so no increase has been reliably demonstrated in that range; this reflects the limits of detection rather than an established absence of risk, and no dose threshold has been established, which is why radiation protection continues to assume risk proportional to dose.
- Source: https://pubmed.ncbi.nlm.nih.gov/25802468/

**ID 86** · `3_Radiation_Carcinogenesis.mdx`

- Said: Clinical evidence from over one million radiotherapy patients demonstrates that cancer incidence patterns are incompatible with LNT predictions, particularly at doses below 3 Gy cumulative exposure.
- True: Neither number checks out. The cited source does argue that the linear no-threshold model is inconsistent with radiobiological data, which is a real minority position, but it gives no cohort of over one million radiotherapy patients and no 3 Gy cumulative threshold. Two precise-sounding figures attached to a real debate, with no study named for either, is the pattern to be most careful about. The argument can stay if it is attributed as a minority view; the statistics cannot stay without a primary source.
- Replaced with: Some authors argue that cancer incidence patterns among radiotherapy patients are difficult to reconcile with linear no-threshold predictions at low cumulative doses, though this remains a minority position.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC2663584/

**ID 88** · `3_Radiation_Carcinogenesis.mdx`

- Said: Advanced modeling approaches, including the linear-quadratic-linear (LQ-L) model, incorporate dose thresholds and demonstrate superior fit to clinical data, particularly for hypofractionated treatments.
- True: 'Superior fit' overstates it. The directly relevant comparison is framed in its own title as an open question, and reports that the LQ and LQ-L fits did not differ substantially for the NSCLC SBRT data examined. The LQ-L model is a real alternative under active study, which is what the sentence should say.
- Replaced with: Advanced modeling approaches, including the linear-quadratic-linear (LQ-L) model, incorporate dose thresholds and are being evaluated for hypofractionated treatments, where their fit relative to the standard linear-quadratic model remains unresolved.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4859978/

**ID 95** · `4_Viral_Carcinogenesis.mdx`

- Said: The viruses are human papillomaviruses (HPVs), 13 subtypes of which are classified as carcinogenic, hepatitis B virus (HBV), hepatitis C virus (HCV), Epstein–Barr virus (EBV), Kaposi sarcoma-associated herpesvirus (KSHV), human T-cell lymphotropic virus type 1 (HTLV-1), and HIV-1.
- True: The count depends on which IARC document is being followed, and the chapter does not say. Monograph 100B puts 12 HPV types in Group 1 (16, 18, 31, 33, 35, 39, 45, 51, 52, 56, 58, 59), with HPV68 in Group 2A. The figure of 13 comes from IARC's own Biological Agents narrative, which groups them slightly differently. Since the sentence is a list of Group 1 agents, the Group 1 count of 12 is the one that belongs, or the sentence should say which classification it is quoting. Worth noting the surrounding list is otherwise correct.
- Replaced with: The viruses are human papillomaviruses (HPVs), 12 subtypes of which are classified as carcinogenic to humans (Group 1), hepatitis B virus (HBV), hepatitis C virus (HCV), Epstein-Barr virus (EBV), Kaposi sarcoma-associated herpesvirus (KSHV), human T-cell lymphotropic virus type 1 (HTLV-1), and HIV-1.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/

**ID 137** · `5_Bacterial_Carcinogenesis.mdx`

- Said: Multiple systematic reviews and meta-analyses demonstrate that H. pylori eradication therapy reduces gastric cancer incidence by approximately 35% in infected individuals, with stronger protective effects observed in healthy populations compared to those with established gastric pathology.
- True: 35 percent sits below the main meta-analytic estimate. The pooled incidence rate ratio for gastric cancer after eradication is 0.53 (95 percent CI 0.44 to 0.64), about a 47 percent reduction, and that analysis found the benefit varies with baseline gastric cancer incidence while applying at all levels of baseline risk. A large population-level trial found a smaller effect, so a range would be more honest than a single midpoint. The second half of the sentence, about stronger effects in healthy populations, is the part that most needs its own source.
- Replaced with: Multiple systematic reviews and meta-analyses demonstrate that H. pylori eradication therapy reduces gastric cancer incidence in infected individuals, with a pooled incidence rate ratio of 0.53 (95 percent CI 0.44 to 0.64), and the size of the benefit varies with baseline gastric cancer risk.
- Source: https://pubmed.ncbi.nlm.nih.gov/26836587/

**ID 138** · `5_Bacterial_Carcinogenesis.mdx`

- Said: Long-term follow-up studies extending 26.5 years show sustained cancer prevention, with 2.57% of eradicated patients developing gastric cancer compared to 4.31% in untreated controls (hazard ratio 0.60, 95% CI 0.36-1.00).
- True: The confidence interval is wrong, but not for the reason the flag gives. The Changle trial table reports two estimates for exactly these case counts (817 with 21 cancers, 813 with 35): EE1 0.60 (0.35 to 1.02) from univariate analysis and EE2 0.57 (0.33 to 0.98) from multivariate. So the chapter's 0.60 is a genuine published estimate and the automated note was mistaken to call it unmatched. What does not match either estimate is the interval: 0.36 to 1.00 is neither 0.35 to 1.02 nor 0.33 to 0.98. The percentages and the 26.5-year follow-up are exact. Fix the interval and say which estimate it is.
- Replaced with: Long-term follow-up studies extending 26.5 years show sustained cancer prevention, with 2.57% of eradicated patients developing gastric cancer compared to 4.31% in untreated controls (hazard ratio 0.60, 95% CI 0.35-1.02 on univariate analysis; 0.57, 95% CI 0.33-0.98 adjusted).
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11674435/

**ID 141** · `5_Bacterial_Carcinogenesis.mdx`

- Said: Standard triple therapy comprising proton pump inhibitors, clarithromycin, and amoxicillin achieves eradication rates of 85-95% in most populations, with success rates influenced by bacterial resistance patterns and patient compliance.
- True: Outdated. Clarithromycin triple therapy no longer reaches 85 to 95 percent in most populations: reported eradication had already fallen to about 77.5 percent by 2007 and has kept declining with rising clarithromycin resistance, which now exceeds 20 to 30 percent in many regions, and current guidance restricts the regimen to low-resistance areas while favoring bismuth or non-bismuth quadruple therapy as first line elsewhere. Quoting 85 to 95 percent as a current general figure would lead a reader to the wrong first-line choice, which makes this more than a stale number.
- Replaced with: Standard triple therapy comprising a proton pump inhibitor, clarithromycin, and amoxicillin now achieves eradication rates below 80 percent in many regions because of rising clarithromycin resistance, and is recommended as first-line treatment only where local resistance is low; bismuth and non-bismuth quadruple regimens are preferred elsewhere.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC7459868/, https://pmc.ncbi.nlm.nih.gov/articles/PMC9774604/

**ID 144** · `5_Bacterial_Carcinogenesis.mdx`

- Said: For patients with early gastric cancer undergoing endoscopic resection, H. pylori eradication reduces metachronous cancer development by approximately one-third over three-year follow-up periods.
- True: Both the magnitude and the follow-up period are wrong, and the source the automated pass cited does not say what it was credited with. The landmark randomized trial, Choi and colleagues in the New England Journal of Medicine in 2018, found metachronous gastric cancer in 7.2 percent of treated patients against 13.4 percent on placebo, hazard ratio 0.50 (95 percent CI 0.26 to 0.94), over a median follow-up of 5.9 years. That is a halving, not approximately one third, and the follow-up is nearly six years, not three. Separately, the 2024 meta-analysis quoted in the evidence column reports RR 1.58 for persistent infection and RR 0.79 for post-resection eradication; the RR 0.54 attributed to it does not appear in that paper, so that citation should not be reused.
- Replaced with: For patients with early gastric cancer undergoing endoscopic resection, H. pylori eradication roughly halves metachronous cancer development, with metachronous cancer in 7.2 percent of treated patients compared with 13.4 percent of controls (hazard ratio 0.50, 95 percent CI 0.26 to 0.94) over a median follow-up of 5.9 years.
- Source: https://pubmed.ncbi.nlm.nih.gov/29562147/

**ID 149** · `5_Bacterial_Carcinogenesis.mdx`

- Said: Eradication therapy is generally well-tolerated, with moderate adverse effects reported in approximately 10-15% of patients and severe intolerable events being rare.
- True: 10 to 15 percent is roughly right for individual symptoms but well below the composite rate, which is what 'moderate adverse effects reported in' reads as. Reported overall adverse-event rates are 26.1 percent in one standard triple therapy cohort and 54 percent in another, while individual symptoms such as abdominal pain at 11 percent and diarrhea at 6.5 to 10.4 percent do fall in the stated band. The sentence needs to say which it means.
- Replaced with: Eradication therapy is generally well-tolerated, with individual adverse effects such as abdominal pain and diarrhea each reported in roughly 10 to 15 percent of patients, overall adverse-event rates ranging from about 26 to 54 percent across cohorts, and severe intolerable events being rare.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6874330/, https://pmc.ncbi.nlm.nih.gov/articles/PMC8184113/

**ID 164** · `5_Bacterial_Carcinogenesis.mdx`

- Said: The relationship between microbes and cancer reflects complex evolutionary dynamics, with approximately 15-20% of cancers directly attributable to microbial pathogens, while larger numbers of malignancies associate with commensal microbiota dysbiosis.
- True: 15 to 20 percent is above the published estimate. The IARC analysis of infection-attributable cancer counts 2.2 million cases worldwide in 2018 against the 18.1 million cancers GLOBOCAN estimated for that year, with H. pylori (810,000), HPV (690,000), hepatitis B (360,000) and hepatitis C (160,000) as the leading causes. That is around 13 percent, not 15 to 20. Figures as high as 20 percent appear for developing regions specifically, so if the higher range is meant the sentence has to say where it applies.
- Replaced with: The relationship between microbes and cancer reflects complex evolutionary dynamics, with an estimated 2.2 million cancer cases worldwide, roughly 13 percent of the total, attributable to infectious agents, while larger numbers of malignancies associate with commensal microbiota dysbiosis.
- Source: https://pubmed.ncbi.nlm.nih.gov/31862245/

**ID 186** · `6_Multifactorial_Nature_of_Carcinogenesis.mdx`

- Said: Epidemiological evidence supports immune system priming benefits, with childhood infections including measles, mumps, and chickenpox associated with significantly decreased lifetime cancer risk for multiple tumor types.
- True: The claim is broader than the evidence. The study behind it found a protective association for measles and pertussis, not mumps or chickenpox, and specifically for chronic lymphoid leukemia, with pertussis also linked to acute myeloid leukemia. So the sentence names the wrong infections and generalizes a leukemia-specific finding to multiple tumor types. The underlying hygiene-hypothesis link to lymphoid cancers has support and can stay if stated at that scope.
- Replaced with: Epidemiological evidence supports immune system priming benefits, with childhood measles and pertussis infection associated with decreased risk of chronic lymphoid leukemia.
- Source: https://pubmed.ncbi.nlm.nih.gov/23575988/

**ID 188** · `6_Multifactorial_Nature_of_Carcinogenesis.mdx`

- Said: Clinical trials in high-risk populations, such as individuals with advanced colonic adenomas, demonstrate vaccine immunogenicity in 47% of participants, with response rates correlated to immunosuppressive cell populations.
- True: The figure is 43.6 percent, not 47. The MUC1 vaccine feasibility trial in people with advanced colonic adenoma reported durable antigen-specific immunity, defined as at least a two-fold rise in IgG titer, in 43.6 percent (17 of 39) of participants, and non-responders had higher baseline levels of myeloid-derived suppressor cells. The correlation with immunosuppressive cells is right; only the percentage is wrong, and 47 is not a rounding of 43.6.
- Replaced with: Clinical trials in high-risk populations, such as individuals with advanced colonic adenomas, demonstrate vaccine immunogenicity in 43.6% of participants, with response rates correlated to immunosuppressive cell populations.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC10961508/

## AI-only tab findings

**ID 8** · `1_Introduction.mdx`

- Flagged: Physical agents, particularly ionizing and ultraviolet radiation, damage DNA through direct energy transfer to biological macromolecules.
- True: Agreed, and the mechanism matters in a carcinogenesis chapter. Ionizing radiation damages DNA by ionization and direct energy transfer, but ultraviolet radiation is non-ionizing and acts through photochemical absorption by DNA bases, forming pyrimidine dimers. Grouping both under 'direct energy transfer' is wrong for UV.

**ID 41** · `2_Chemical_Carcinogens.mdx`

- Flagged: N-nitroso compounds have been detected in foods, in gastrointestinal contents, and in blood or urine, there has been much concern during the past 10 to 15 years about the role of N-nitroso compounds in the etiology of human cancer.
- True: Agreed. 'During the past 10 to 15 years' has no anchor date and is meaningless to a reader, which is the signature of text lifted from an older source without updating. Same finding as Editorial 2, which also catches the comma splice in the same sentence.

**ID 59** · `3_Radiation_Carcinogenesis.mdx`

- Flagged: Both sites of action are vulnerable to the lethal and mutagenic effects of UVR.
- True: Agreed. The section is about ionizing radiation and this sentence narrows without warning to UVR, which reads as carried over from a UV-specific source. Same as Editorial 5.

**ID 61** · `3_Radiation_Carcinogenesis.mdx`

- Flagged: An oncogene in a normal cell regulates and influences cell growth and division.
- True: Agreed, and this is a genuine terminology error rather than a style point. The normal cell carries proto-oncogenes; 'oncogene' applies only after activation. Same as Editorial 6, which covers both caption sentences.

**ID 62** · `3_Radiation_Carcinogenesis.mdx`

- Flagged: When a cancer-causing agent affects a cell's DNA and the oncogene is activated, a cancer cell develops.
- True: Agreed, and it compounds the previous sentence: saying the oncogene is 'activated' implies it already existed in the normal cell, when activation is what converts a proto-oncogene into an oncogene. Fix both sentences of the Figure 8.1 caption together.

**ID 190** · `6_Multifactorial_Nature_of_Carcinogenesis.mdx`

- Flagged: The highest return on investment comes from educating primary care physicians and pediatricians about cancer-preventive properties of vaccination, particularly in settings where cost is not the primary barrier.
- True: Agreed. 'Highest return on investment' is a ranking claim against every other prevention investment, with no figure and no source behind it. Physician and pediatrician education is defensible as one effective lever; the superlative is not.

## Editorial findings

**ID 1** · `None`

- Issue: 
- True: Confirmed on both counts, and the accuracy problem is the bigger one. See main-tab ID 26: Berenblum's two-stage work is from the 1940s, initiation and promotion were named by Friedewald and Rous in 1944, and progression is Foulds's third stage, so 1982 is wrong by four decades. Rewriting for clarity and fixing the date are the same edit.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11171183/

**ID 2** · `None`

- Issue: 
- True: Confirmed. An undated 'past 10 to 15 years' tells the reader nothing and marks the sentence as carried over from an older source. The comma splice is in the same sentence, so both go in one edit. Same sentence as AI-Only ID 41.

**ID 3** · `None`

- Issue: 
- True: Confirmed. The processed meat classification is from 2015, so 'recently' is eleven years stale, though the Group 1 classification itself is still current. Dropping 'recently' or naming the year fixes it without touching the fact.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/

**ID 4** · `None`

- Issue: 
- True: Confirmed, and this is the strongest of the editorial findings. The current IARC list carries only Groups 1, 2A, 2B and 3, and the 2019 Preamble defines those four without ever using 'probably not carcinogenic'. Same as main-tab ID 23; the line should be removed rather than relabelled.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/, https://monographs.iarc.who.int/wp-content/uploads/2019/07/Preamble-2019.pdf

**ID 5** · `None`

- Issue: 
- True: Confirmed. In a section on mechanisms of radiation carcinogenesis generally, narrowing to UVR without a transition leaves the reader unsure which radiation the mechanism applies to. Same sentence as AI-Only ID 59.

**ID 6** · `None`

- Issue: 
- True: Confirmed. Both caption sentences use 'oncogene' where 'proto-oncogene' is meant, and together they imply an oncogene pre-exists in the normal cell and is merely switched on. Correct both sentences at once; see AI-Only IDs 61 and 62.
- Replaced with: A proto-oncogene in a normal cell regulates and influences cell growth and division. When a cancer-causing agent affects a cell's DNA and the proto-oncogene is activated to become an oncogene, a cancer cell develops.

## Flagged and left alone

These were flagged by the automated pass, checked, and found correct. They were approved unchanged.

IDs: 4, 19, 20, 21, 22, 31, 33, 36, 43, 47, 68, 70, 71, 74, 78, 79, 81, 83, 85, 87, 91, 93, 94, 97, 98, 103, 105, 106, 109, 110, 111, 113, 114, 115, 116, 121, 122, 123, 124, 126, 127, 129, 131, 135, 136, 139, 140, 142, 143, 145, 147, 151, 154, 156, 157, 158, 160, 163, 170, 171, 174, 175, 177, 178, 179, 180, 181, 184, 199

---

# Chapter 20. Principles of Cancer Therapy

7 sentence-level errors corrected · 6 flagged sentences checked and left alone · 0 AI-only findings · 9 editorial findings · 11 text edits applied

## Errors corrected

**ID 12** · `2_Goals_of_Cancer_Treatment.mdx`

- Said: Curable cancers are cancers for which treatment can give patients a high potential for being disease free in the 10 years following cessation of treatment.
- True: The window is wrong and so is the certainty. The American Cancer Society says most cancers come back within the first 5 years, that recurrence is still possible after 5 years, and that 'some doctors consider a cancer cured if it hasn't come back by then'. Ten years appears nowhere on that page. The same source is explicit that a cure means no trace of disease and no expectation of return rather than the passing of a fixed interval, so writing the definition around a 10-year window states as settled both a number and a framing that the source hedges.
- Replaced with: Curable cancers are cancers for which treatment can give patients a high potential for remaining disease free long term; most recurrences happen within 5 years of treatment, which is why that interval is commonly used as a benchmark, though later recurrence remains possible.
- Source: http://web.archive.org/web/20261112204710/https://www.cancer.org/cancer/understanding-cancer/can-cancer-be-cured.html

**ID 33** · `2_Goals_of_Cancer_Treatment.mdx`

- Said: The World Health Organization (WHO) defines palliative care in cancer as the "active total care of patients whose disease is not responsive to curative treatment."
- True: This is WHO's 1990 cancer-specific definition presented in the present tense as current. WHO's current fact sheet defines palliative care as 'an approach that improves the quality of life of patients (adults and children) and their families who are facing problems associated with life-threatening illness', which prevents and relieves suffering through early identification and assessment. The phrase 'not responsive to curative treatment' does not appear anywhere on the current fact sheet, and its removal was the point of the revision: palliative care is no longer defined as what happens after curative treatment fails. The current definition is also not cancer-specific. See Editorial 9: the chapter states the current principle correctly in file 3, so it contradicts itself.
- Replaced with: The World Health Organization (WHO) defines palliative care as an approach that improves the quality of life of patients and their families who are facing problems associated with life-threatening illness, through the prevention and relief of suffering by means of early identification, assessment and treatment.
- Source: https://www.who.int/news-room/fact-sheets/detail/palliative-care

**ID 34** · `2_Goals_of_Cancer_Treatment.mdx`

- Said: The definition is extended in an important way with the statement, "Many aspects of palliative care are also applicable earlier in the course of the illness, in conjunction with anticancer treatment."
- True: Part of the same superseded 1990 text as ID 33, and it inherits the same problem: it is quoted as an extension of a current WHO definition when it belongs to the definition WHO replaced. The idea itself survives and is stronger in WHO's current fact sheet, which says palliative care is required for a wide range of diseases, that it is most effective when considered early in the course of the illness, and that health systems should place it in the continuum of care alongside prevention, early detection and treatment. The same page lists the belief that palliative care is 'only for patients with cancer, or for the last weeks of life' among the misconceptions that block access to it, which is precisely what the sentence as written implies. Fix this sentence and ID 33 together, since on their own each leaves the other stranded.
- Replaced with: WHO's current position is broader still: palliative care is required for a wide range of diseases rather than cancer alone, and it is most effective when considered early in the course of the illness, which is why national health systems are expected to include it in the continuum of care for people with chronic and life-threatening conditions, linking it to prevention, early detection and treatme...
- Source: https://www.who.int/news-room/fact-sheets/detail/palliative-care

**ID 108** · `4_Personalized_Medicine_Tailoring_Treatment_to_the_Individual.mdx`

- Said: The vision for a New Taxonomy informed by the proposed "Knowledge Network" shares some similarities with the widely discussed concept of "Personalized Medicine," recently defined by the President's Council on Advisors on Science and Technology (PCAST) as "the tailoring of medical treatment to the in...
- True: The sentence is copied verbatim from the 2011 National Research Council report "Toward Precision Medicine", with no citation. Measured against the full report, 81 words of it match word for word, which is 8.9 percent of this chapter file. Two things do not survive the copy. First, the report carries the citation "(PCAST 2008, p. 1)" at the end of the quoted definition, and the textbook drops it, so the quotation marks now open on a definition with no owner. Second, the report wrote "recently defined" in 2011 about a 2008 PCAST report; kept in a 2026 textbook, "recently" describes an 18-year-old definition. There is a third, subtler problem: the quoted definition does not appear in this form in one place in the report. The opening clause and "the tailoring of medical treatment to the individual characteristics of each patient" come from the body text on page 12, while "in the biology and/or prognosis of those diseases they may develop" comes from the glossary entry for "precision medicine" in Appendix E. The ellipsis in the middle of the quotation sits exactly on the join. The wording is faithful to what the report attributes to PCAST in both places, so this is a splice rather than a misquotation, but a reader following the quotation to page 12 will not find the clause.
- Replaced with: The vision for a New Taxonomy informed by the proposed "Knowledge Network" shares some similarities with the widely discussed concept of "Personalized Medicine," which the President's Council on Advisors on Science and Technology defined in 2008 as "the tailoring of medical treatment to the individual characteristics of each patient," that is, the ability to classify individuals into subpopulation...
- Source: http://web.archive.org/web/20240428070653/https://ncbi.nlm.nih.gov/books/NBK91503/pdf/Bookshelf_NBK91503.pdf, https://pubmed.ncbi.nlm.nih.gov/22536618/

**ID 110** · `4_Personalized_Medicine_Tailoring_Treatment_to_the_Individual.mdx`

- Said: For several major tumor types, including melanoma and breast, colorectal, lung, ovarian, and brain cancers, about half of those tumors harbor at least one identifiable genetic alteration that fosters tumor growth or survival and is "actionable."
- True: Verified, and the finding is not the number. The two sentences are copied verbatim from the Institute of Medicine's "Implementing a National Cancer Clinical Trials System for the 21st Century: Second Workshop Summary" (2013), 55 words in a continuous run, with no citation. In that report the claim is not the report's own assertion: it introduces a named speaker, Levi Garraway of Brigham and Women's Hospital and the Dana-Farber Cancer Institute, who "began this session by pointing out that" about half of those tumors harbor an actionable alteration. The textbook strips the speaker, the workshop and the year, so one researcher's spoken framing in 2013 is printed in 2026 as the book's statement of fact. One word was also changed: the report says an actionable alteration is one that suggests the inappropriateness of treatment using "particular agents", the chapter says "certain approaches", which widens a statement about specific drugs into one about treatment strategy. Both the attribution and the original wording need restoring, and the figure needs a date.
- Replaced with: At a 2013 Institute of Medicine workshop, Levi Garraway observed that for several major tumor types, including melanoma and breast, colorectal, lung, ovarian, and brain cancers, about half of those tumors harbor at least one identifiable genetic alteration that fosters tumor growth or survival and is "actionable." He defined an actionable alteration as one that can be targeted by approved or exper...
- Source: http://web.archive.org/web/20231117032417/https://www.ncbi.nlm.nih.gov/books/NBK202108/pdf/Bookshelf_NBK202108.pdf, https://www.ncbi.nlm.nih.gov/books/NBK202098/

**ID 112** · `4_Personalized_Medicine_Tailoring_Treatment_to_the_Individual.mdx`

- Said: This is one of the largest ever personalised medicine trials in any cancer, one which attempts to match the right treatment to the right patient based on an in-depth understanding of what makes their own cancer cells grow and survive.
- True: The superlative is real but it is not the chapter's to make, and as printed it has nothing to attach to. The sentence is 40 words copied verbatim from Kerr, Chekar, Ross, Swallow and Cunningham-Burley, "Personalised Cancer Medicine: Future Crafting in the Genomic Era" (Manchester University Press, 2021), where it appears as a direct quotation from the trial's principal investigator, Gary Middleton, taken from press releases about the National Lung Matrix trial in non-small cell lung cancer. The original quotation dates from Cancer Research UK's announcement of 17 April 2014, when the trial had not yet opened. In the book the trial is introduced first and Middleton is then quoted about it. The chapter reverses that: "This is one of the largest ever personalised medicine trials" opens a subsection under 20.4.2 with no antecedent at all, and Matrix is not named until roughly 2,500 characters later, under 20.4.4, in a second passage copied from the same book. So a reader meeting this sentence cannot tell what "This" is, and the one sentence that would tell them sits two sections away. Name the trial, attribute the quotation, and date it.
- Replaced with: The National Lung Matrix trial, launched by Cancer Research UK in 2014, was described by its chief investigator, Gary Middleton, as 'one of the largest ever personalised medicine trials in any cancer, one which attempts to match the right treatment to the right patient based on an in-depth understanding of what makes their own cancer cells grow and survive'.
- Source: https://eprints.whiterose.ac.uk/id/eprint/216199/8/9781526141019_fullhl.pdf, https://news.cancerresearchuk.org/2014/04/17/revolutionary-clinical-trial-aims-to-advance-lung-cancer-treatment-thanks-to-cancer-research-uk-and/

**ID 138** · `4_Personalized_Medicine_Tailoring_Treatment_to_the_Individual.mdx`

- Said: Recent reports suggest that in one of the largest markets, the USA, spending on cancer drugs in the genomic era has increased dramatically â€“ rising from $26 billion in 2012 to more than $45 billion in 2016, with targeted therapies accounting for 60 per cent of this increase.
- True: The figures are right and the sentence is still a problem, for a reason the flag did not reach. All 46 words are copied verbatim from Kerr et al., "Personalised Cancer Medicine: Future Crafting in the Genomic Era" (Manchester University Press, 2021), where the sentence ends with the citation "(Bekelman and Joffe 2018)". That citation is Bekelman JE and Joffe S, "Three Steps Toward a More Sustainable Path for Targeted Cancer Drugs", JAMA 2018;319(21):2167-2168, and the accompanying University of Pennsylvania release states the numbers in the same terms: spending on cancer drugs in the US jumped from 26 billion dollars in 2012 to more than 45 billion in 2016, and 60 percent of that growth is the result of spending on targeted cancer drugs. So the data check out; what the chapter has done is lift the sentence and drop the citation. Two consequences. "Recent reports suggest" was written in a 2021 book about a 2018 paper reporting 2012 to 2016 data, and in a 2026 textbook it presents eight-year-old analysis as recent. And the mojibake en dash flagged as Editorial 6 sits exactly where the source book has a real en dash, which is physical evidence of the paste rather than a separate typographic slip. Add the citation, date the claim, and fix the dash.
- Replaced with: Bekelman and Joffe reported in JAMA in 2018 that in one of the largest markets, the USA, spending on cancer drugs in the genomic era rose from $26 billion in 2012 to more than $45 billion in 2016, with targeted therapies accounting for 60 percent of that growth.
- Source: https://eprints.whiterose.ac.uk/id/eprint/216199/8/9781526141019_fullhl.pdf, https://pubmed.ncbi.nlm.nih.gov/29710240/

## Editorial findings

**ID 1** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 2 of the 10.

**ID 2** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 1 of the 10, an en dash.

**ID 3** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 2 of the 10.

**ID 4** · `None`

- Issue: 
- True: Confirmed, and the ellipsis is hiding a great deal more than a missing clause. It is not a truncation at the end of a thought; it is the seam between two passages that sit about 500 words apart in the same uncited source. Both halves come from Kerr et al., "Personalised Cancer Medicine: Future Crafting in the Genomic Era" (Manchester University Press, 2021). The first half, 28 words, is that book's chapter conclusion. The second half, 18 words, is a figure the book attributes to Tim Maughan of the CRUK/MRC Oxford Institute, who was himself quoting Fojo, Mailankody and Lo, JAMA Otolaryngology-Head and Neck Surgery 2014;140(12):1225-1236. The chapter has collapsed a sentence of commentary and a third-hand statistic into one sentence joined by three dots, with no citation at either end, and the figure as printed reads as though overall survival with these therapies is 2.1 months rather than that the median gain over the comparator was 2.1 months. The following sentence in the chapter, under Complexity Challenges, is a further 37 words from the same page of the same book, also uncited. This whole passage needs rebuilding with its sources named, not repunctuating.
- Source: https://eprints.whiterose.ac.uk/id/eprint/216199/8/9781526141019_fullhl.pdf, https://pubmed.ncbi.nlm.nih.gov/25068501/

**ID 5** · `None`

- Issue: 
- True: Confirmed. The preceding sentence writes 'Palliative care' in full, so 'PC' arrives undefined. Expanding it on first use, or simply writing it out here, fixes it.

**ID 6** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 1 of the 10, the en dash inside the spending sentence at main-tab ID 138. Worth reading alongside that row: the source the sentence was copied from has a real en dash at that exact position, so the broken character marks where the paste happened.

**ID 7** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 4 of the 10, across this sentence and Editorial 8.

**ID 8** · `None`

- Issue: 
- True: Confirmed in the file, but I would not call it benign. These sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash should be, which is a defect in the published text rather than a display quirk at our end. Chapter-wide count by byte inspection: 10 sequences across all five files, 8 em dash and 2 en dash. Separately, every one of the five files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. Same file as Editorial 7; the 4 em dashes in 5_Summary.mdx cover both findings.

**ID 9** · `None`

- Issue: 
- True: Confirmed, and this is the most useful finding in the chapter because it shows the error is internal, not just outdated. File 3 states the current principle correctly, that palliative care is based on the needs of the patient and not on prognosis, while file 2 quotes the 1990 WHO definition restricting it to disease 'not responsive to curative treatment'. The two cannot both be right, and a reader meeting file 2 first is told palliative care begins where curative treatment ends. The fix is at main-tab IDs 33 and 34, which bring file 2 up to WHO's current definition; file 3 needs no change.
- Source: https://www.who.int/news-room/fact-sheets/detail/palliative-care

## Flagged and left alone

These were flagged by the automated pass, checked, and found correct. They were approved unchanged.

IDs: 31, 48, 133, 143, 150, 156

---

# Chapter 21. Surgical Oncology

11 sentence-level errors corrected · 69 flagged sentences checked and left alone · 5 AI-only findings · 11 editorial findings · 27 text edits applied

## Errors corrected

**ID 41** · `2_Principles_of_Cancer_Surgery.mdx`

- Said: Incomplete or inadequate breast cancer resection following lumpectomy or mastectomy has been reported at rates as high as 15–45 percent in some settings.
- True: The range is in the right territory but the sentence attaches it to the wrong operation. The largest multi-institution study of this question, McCahill and colleagues in JAMA 2012, followed 2,206 women having partial mastectomy and found 509 (22.9 percent) went back for re-excision, with the rate varying from 0 to 70 percent between individual surgeons and from 1.7 to 20.9 percent between institutions. So "as high as 15 to 45 percent in some settings" is a fair characterisation of breast-conserving surgery. The problem is "lumpectomy or mastectomy": the evidence base behind these figures is partial-mastectomy series, and a positive margin after mastectomy is a much rarer and clinically different event, so joining the two under one range tells the reader something untrue about mastectomy. Second, "incomplete or inadequate resection" is not the same as what was measured. Most re-excisions in that study were for close rather than involved margins: the re-excision rate was 85.9 percent for frankly positive margins but 47.9 percent for margins under 1.0 mm and 20.2 percent for 1.0 to 1.9 mm, which means a large share of these operations followed margins that were negative. One practical note: the line also carries a broken dash character (see the Editorial tab), so applying the replacement above clears that at the same time and the encoding fix should not be applied to this line separately.
- Replaced with: Re-excision after breast-conserving surgery is common and varies widely between surgeons and centers: in a study of 2,206 women undergoing partial mastectomy, 22.9 percent underwent re-excision, with rates ranging from 0 to 70 percent across individual surgeons.
- Source: https://pubmed.ncbi.nlm.nih.gov/22298678/

**ID 44** · `2_Principles_of_Cancer_Surgery.mdx`

- Said: For example, palliative surgery in the contexts of florid metastatic disease has a 20% to 30% perioperative mortality.
- True: The figure is roughly triple what the best prospective data show. Miner and colleagues followed 1,022 palliative procedures in 823 patients with advanced cancer prospectively and reported 30-day morbidity of 29 percent and 30-day mortality of 11 percent. Rates in the 20 to 30 percent band appear only at the top of the worst-case subset: a systematic review of surgery for malignant bowel obstruction in peritoneal carcinomatosis found mortality of 6 to 32 percent and serious complications in 7 to 44 percent. So the number is not invented, but as a general statement about palliative surgery in metastatic disease it presents the ceiling of one high-risk indication as the typical outcome. The sentence also gives no procedure and no denominator, which is what makes it unfalsifiable as written. Worth noting separately that "in the contexts of florid metastatic disease" is not standard oncologic wording and reads like a phrase carried over from another text.
- Replaced with: Palliative surgery in advanced metastatic disease carries substantial risk: a prospective series of 1,022 palliative procedures reported 30-day morbidity of 29 percent and mortality of 11 percent, and in the highest-risk setting of malignant bowel obstruction from peritoneal carcinomatosis reported mortality ranges from 6 to 32 percent.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC1356473/, https://pubmed.ncbi.nlm.nih.gov/24477929/

**ID 51** · `3_Types_of_Surgical_Procedures.mdx`

- Said: The routine dissection of regional nodes in close proximity to the primary malignancy is recommended for most cancer types even when these structures are not clinically involved with tumor.
- True: Right for some cancers, specifically wrong for the two where this question is asked most often, and "most cancer types" is what makes it fail. For breast cancer the ASCO guideline states that women without sentinel lymph node metastases should not receive axillary lymph node dissection, and that women with one or two metastatic sentinel nodes having breast-conserving surgery with whole-breast radiotherapy should not undergo it either in most cases. For melanoma the ASCO-SSO guideline does not even recommend routine sentinel node biopsy in T1a lesions, and after a positive sentinel node it offers completion dissection or careful observation rather than mandating dissection. Both recommendations rest on randomized trials. Regional lymphadenectomy genuinely is routine in colon and several other gastrointestinal resections, where it is part of the oncologic specimen, so the underlying idea is not wrong; what is wrong is generalising it to most cancer types and framing it as applying when nodes are not clinically involved, which is precisely the situation in which modern practice moved away from it.
- Replaced with: Regional lymphadenectomy is performed routinely as part of the oncologic specimen in colon and several other gastrointestinal resections, regardless of clinical nodal status. For breast cancer and melanoma, however, sentinel lymph node biopsy has replaced elective regional dissection in clinically node-negative patients, with completion dissection reserved for selected node-positive cases.
- Source: https://pubmed.ncbi.nlm.nih.gov/27937089/, https://pubmed.ncbi.nlm.nih.gov/29232171/

**ID 65** · `3_Types_of_Surgical_Procedures.mdx`

- Said: Interval debulking surgery (IDS) is usually performed after 2 to 4 cycles of chemotherapy so as to prevent the development of chemo-resistance.
- True: The rationale is right and the lower bound is not. Both randomized trials that established interval debulking, EORTC 55971 and CHORUS, assigned patients to three cycles of neoadjuvant chemotherapy before interval cytoreduction followed by at least three more. The chapter's stated reason also checks out against the literature: studies have shown that platinum resistance increases after three cycles and that patients with a complete response after three cycles do not benefit from further preoperative chemotherapy, and more than four preoperative cycles has been associated with worse survival despite optimal cytoreduction. All of that anchors on three, which means "2 to 4 cycles" reads a lower bound into the standard that no trial tested and no guideline recommends. Changing it to three to four keeps the chapter's point intact and makes it match the trials it is describing.
- Replaced with: Interval debulking surgery (IDS) is usually performed after 3 to 4 cycles of chemotherapy, the schedule used in the randomized trials that established the approach, so as to limit the development of chemoresistance; platinum resistance increases beyond three cycles, and more than four preoperative cycles has been associated with worse survival.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9026414/

**ID 128** · `4_Minimally_Invasive_Surgery.mdx`

- Said: A meta-analysis encompassing 1,618 patients (690 laparoscopic, 928 open) demonstrated a 16–27% reduction in the hazard of death with laparoscopic approaches (HR 0.81, 95% CI 0.68–0.96), along with 99 mL less intraoperative blood loss, a 3.22-day shorter hospital stay, and significantly fewer overall...
- True: The flag is wrong about the substance and right that something is off. These are not composite or fabricated numbers: every one of them comes from a single real meta-analysis, Kabir and colleagues in the British Journal of Surgery, which pooled eleven randomized and propensity-matched studies comprising 1,618 patients, 690 laparoscopic versus 928 open, exactly as the chapter states. Its one-stage analysis gives HR 0.81 (95 percent CI 0.68 to 0.96), and its secondary outcomes give mean difference -99 mL for blood loss, -3.22 days for length of stay, odds ratio 0.49 for overall complications and 0.45 for major complications. All six figures match. The error is in the one number the chapter computed rather than quoted: the paper says its two analyses together "indicated a 16-26 per cent reduction in the HR of death", and the chapter writes 16 to 27 percent. The two papers the automated pass compared this against are different meta-analyses of a different population, which is why nothing matched. One practical note: the line also carries a broken dash character (see the Editorial tab), so applying the replacement above clears that at the same time and the encoding fix should not be applied to this line separately.
- Replaced with: A meta-analysis encompassing 1,618 patients (690 laparoscopic, 928 open) demonstrated a 16 to 26 percent reduction in the hazard of death with laparoscopic approaches (HR 0.81, 95% CI 0.68-0.96), along with 99 mL less intraoperative blood loss, a 3.22-day shorter hospital stay, and significantly fewer overall (OR 0.49) and major (OR 0.45) complications.
- Source: https://pubmed.ncbi.nlm.nih.gov/34757385/

**ID 154** · `4_Minimally_Invasive_Surgery.mdx`

- Said: The hazard ratio for recurrence or cancer-related death was 3.74 (95% CI 1.63–8.58), and the hazard ratio for death was 6.00 (95% CI 1.77–21.30).
- True: Confirmed, and the primary source settles it. The LACC trial, published by Ramirez and colleagues in the New England Journal of Medicine in 2018, reports a hazard ratio for disease recurrence or death from cervical cancer of 3.74 (95 percent CI 1.63 to 8.58), which the chapter has exactly right, and a hazard ratio for death from any cause of 6.00 (95 percent CI 1.77 to 20.30). The chapter gives the upper bound as 21.30. That is a transposition of the last two digits, and it matters because it is the only place a reader can gauge how imprecise the mortality estimate is. Worth noting that the source cited for this row is a 2022 narrative review of minimally invasive radical hysterectomy, not the trial itself; the figures should be taken from and attributed to the trial report. One practical note: the line also carries a broken dash character (see the Editorial tab), so applying the replacement above clears that at the same time and the encoding fix should not be applied to this line separately.
- Replaced with: The hazard ratio for recurrence or cancer-related death was 3.74 (95% CI 1.63-8.58), and the hazard ratio for death from any cause was 6.00 (95% CI 1.77-20.30).
- Source: https://pubmed.ncbi.nlm.nih.gov/30380365/

**ID 185** · `4_Minimally_Invasive_Surgery.mdx`

- Said: Minimally invasive Ivor Lewis esophagectomy — combining laparoscopic gastric mobilization with thoracoscopic esophageal resection — is performed at experienced centers with overall morbidity rates of approximately 39%, anastomotic leak rates of 8%, and mortality of 2%, comparable to high-volume open...
- True: All three figures are exactly right, and the sentence still misreports the source. They come from Casas and colleagues, a systematic review and meta-analysis of totally minimally invasive Ivor-Lewis esophagectomy pooling 5,619 patients, which gives overall morbidity 39 percent (95 percent CI 33 to 45), anastomotic leak 8 percent (6 to 10) and mortality 2 percent (2 to 2). Two things do not survive. First, "performed at experienced centers" narrows the population: these are pooled proportions across all published series, not a high-volume subset, and the chapter offers no separate evidence for experienced centers. Second, and more serious, the chapter turns the finding into reassurance. The paper's own conclusion is that totally minimally invasive Ivor-Lewis esophagectomy "is a challenging procedure with high morbidity rates" and that strategies to improve outcomes are still needed. Presenting 39 percent morbidity as "comparable to high-volume open esophagectomy series" tells the reader the opposite of what the authors concluded from the same numbers, and the comparison with open series is not drawn in that paper at all. One practical note: the line also carries a broken dash character (see the Editorial tab), so applying the replacement above clears that at the same time and the encoding fix should not be applied to this line separately.
- Replaced with: A systematic review and meta-analysis of 5,619 patients undergoing totally minimally invasive Ivor Lewis esophagectomy reported overall morbidity of 39 percent (95% CI 33-45%), anastomotic leak in 8 percent (6-10%), and mortality of 2 percent; the authors concluded that the procedure remains a challenging one with high morbidity, and that strategies to improve postoperative outcomes are still need...
- Source: https://pubmed.ncbi.nlm.nih.gov/34955315/

**ID 336** · `5_Reconstructive_Surgery.mdx`

- Said: Allows for revisions and corrections following adjuvant radiation therapy when tissue expanders are used
- True: The source says close to the opposite, so this needs more than softening. The primary description of the biplanar technique is Kaminsky and colleagues in Gland Surgery, a series of ten patients. Expanders were used in two of them, and the paper gives one reason: they were used in cases where the patient wanted slightly larger breasts postoperatively, and both of those patients went on to contralateral augmentation. Nothing in the paper presents expanders as enabling revision after radiation. The technique is in fact defined by the opposite sequence: the paper states that it differs from earlier approaches in that the device is placed before radiation, that acceptable results have been demonstrated as long as the device is placed prior to radiation, and that earlier attempts at volume restoration using devices placed following radiation produced an unacceptable rate of capsular contracture, asymmetry and other adverse events. Nine of the ten patients were irradiated and the one radiation-related complication was wound dehiscence requiring implant exchange. So the bullet attributes a general reconstructive convenience to a named technique whose source explicitly warns against post-radiation device work.
- Replaced with: Device placement precedes adjuvant radiation therapy, which the technique's authors identify as the reason for its acceptable outcomes; earlier approaches that placed implants after radiation were associated with unacceptable rates of capsular contracture and asymmetry.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4461703/

**ID 353** · `5_Reconstructive_Surgery.mdx`

- Said: Several 3D-bioprinted constructs and stem cell therapies have received Food and Drug Administration (FDA) and European Medicines Agency (EMA) approval over the past decade.
- True: Half true, and the untrue half is the half the sentence leads with. The stem cell part holds: the European Medicines Agency has authorised several cell-based and tissue-engineered advanced therapy medicinal products over the past decade, and the FDA has approved mesenchymal stromal cell therapies. The 3D-bioprinted part does not. A 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational and that no implantable cell-laden bioprinted tissue with FDA marketing approval was identified in the literature it reviewed. Its regulatory table records no approved product for every application it covers: skin investigational only, articular cartilage clinical study with no approved product, auricular and nasal cartilage holding orphan and rare-pediatric designations but no marketing approval, bone with no approved cell-laden implant, vascular soft tissue preclinical. The one first-in-human bioprinted implant it reports, an auricular construct implanted in 2022, has no marketing approval and its registered trial was terminated by company decision after two participants. Writing "several 3D-bioprinted constructs ... have received" approval conflates tissue-engineered cell grafts with bioprinting and overstates the field by a clinical generation.
- Replaced with: Several cell-based and tissue-engineered therapies have received Food and Drug Administration (FDA) and European Medicines Agency (EMA) approval over the past decade. No 3D-bioprinted tissue construct has yet received marketing approval from either agency; implantable cell-laden bioprinted tissues remain investigational, with only isolated first-in-human implantations reported to date.
- Source: https://doi.org/10.3390/cells15171595, https://www.ema.europa.eu/en/human-regulatory-overview/advanced-therapy-medicinal-products-overview

**ID 371** · `5_Reconstructive_Surgery.mdx`

- Said: Higher satisfaction: Studies report satisfaction rates of 85-95% with tissue-engineered breast reconstruction compared to 70-85% with traditional methods
- True: Not fabricated, which is what the automated pass suspected, but wrong twice over, and the source is the very paper cited on this row. Meretsky and colleagues in Cureus report that "Satisfaction rates for traditional methods ranged from 70-85%", which the chapter has right, and that "Satisfaction rates for tissue engineering procedures ranged from 90-95%", which the chapter gives as 85 to 95 percent. The 85 figure appears in that paper, but attached to a different outcome: approximately 85 to 90 percent of patients reported better scar quality with tissue engineering techniques, against 60 to 75 percent reporting acceptable scar quality with traditional techniques. So the chapter has taken the floor of the scar-quality range and the ceiling of the satisfaction range and published the result as one satisfaction figure. The second problem is larger. That review is not about breast reconstruction at all: it synthesises fourteen studies across bone, cartilage, vascular, periodontal, penile, oral and maxillofacial and skin applications, breast reconstruction is not mentioned in its text, and it labels several of the included studies early-stage with limited clinical trials. Attributing these pooled figures to "tissue-engineered breast reconstruction" invents a population the evidence does not cover. The suggested phrase keeps the bullet marker and the bold label, since the row quotes the bullet without them.
- Replaced with: - **Higher satisfaction**: in a review of tissue-engineered reconstruction across bone, cartilage, vascular, periodontal and skin applications, satisfaction rates of 90-95% were reported, compared with 70-85% for traditional reconstructive methods; comparable breast-specific data are not yet available.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11457798/

**ID 373** · `5_Reconstructive_Surgery.mdx`

- Said: Oncoplastic and reconstructive breast surgery minimizes the impact of cancer surgery and yields equivalent survival outcomes without psychological morbidity.
- True: The survival half is sound and the last three words are not. Survival equivalence is well supported, including a 2025 analysis in BJS Open finding no significant survival disadvantage for oncoplastic breast-conserving surgery against mastectomy. "Without psychological morbidity" is a different kind of claim: it asserts an absence, and the patient-reported data show change rather than absence. A prospective BREAST-Q study of patients undergoing oncoplastic or traditional conservative surgery found psychosocial well-being and satisfaction with breasts improved significantly at three months, sexual well-being did not change significantly, and physical well-being of the chest worsened against baseline. That is a mixed and partly negative picture on measured domains, and none of those instruments can establish that psychological morbidity does not occur. The sentence should claim the improvement that was measured rather than an absence that was not.
- Replaced with: Oncoplastic and reconstructive breast surgery minimizes the impact of cancer surgery and yields equivalent survival outcomes, while improving patient-reported psychosocial well-being and satisfaction with breast appearance.
- Source: https://pubmed.ncbi.nlm.nih.gov/40103401/, https://pmc.ncbi.nlm.nih.gov/articles/PMC10404206/

## AI-only tab findings

**ID 302** · `5_Reconstructive_Surgery.mdx`

- Flagged: Cost-effectiveness: Relatively simple and low-cost production suitable for large-scale clinical implementation
- True: Confirmed as an overstatement, and it is worth recording why these bullets keep failing rather than treating each one separately. The 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational, that it identified no such tissue with FDA marketing approval, and that the first investigational human implantations mark an early stage rather than the culmination of clinical translation. The one first-in-human bioprinted implant it reports had its trial terminated after two participants. Against that, "suitable for large-scale clinical implementation" is not a cost claim at all but a readiness claim, and it contradicts the same section of the chapter, which rests on a single proof-of-principle human case and says elsewhere that substantial work remains before clinical implementation. The low cost and simplicity of 3D printing itself is fair; the readiness clause should go. Same finding as Editorial 9.

**ID 369** · `5_Reconstructive_Surgery.mdx`

- Flagged: Superior cosmetic outcomes: Tissue-engineered procedures consistently provide minimal scarring compared to traditional methods
- True: Confirmed as an overstatement, and it is worth recording why these bullets keep failing rather than treating each one separately. The 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational, that it identified no such tissue with FDA marketing approval, and that the first investigational human implantations mark an early stage rather than the culmination of clinical translation. The one first-in-human bioprinted implant it reports had its trial terminated after two participants. "Consistently" is the word that fails here: it asserts a settled comparative result across practice for procedures that have barely entered human use, and no completed randomized human trial of a bioprinted construct against a conventional graft has been reported.

**ID 370** · `5_Reconstructive_Surgery.mdx`

- Flagged: Reduced pain: Mild-to-moderate postoperative pain with rapid resolution versus moderate-to-severe pain requiring prolonged management with traditional techniques
- True: Confirmed as an overstatement, and it is worth recording why these bullets keep failing rather than treating each one separately. The 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational, that it identified no such tissue with FDA marketing approval, and that the first investigational human implantations mark an early stage rather than the culmination of clinical translation. The one first-in-human bioprinted implant it reports had its trial terminated after two participants. A graded pain comparison, mild-to-moderate with rapid resolution against moderate-to-severe requiring prolonged management, implies head-to-head postoperative data that do not exist for these procedures. Either cite the study or drop the comparison.

**ID 372** · `5_Reconstructive_Surgery.mdx`

- Flagged: Functional outcomes: Better preservation of sensation, natural tissue characteristics, and long-term aesthetic stability
- True: Confirmed as an overstatement, and it is worth recording why these bullets keep failing rather than treating each one separately. The 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational, that it identified no such tissue with FDA marketing approval, and that the first investigational human implantations mark an early stage rather than the culmination of clinical translation. The one first-in-human bioprinted implant it reports had its trial terminated after two participants. "Long-term aesthetic stability" is the specific problem: the longest human follow-up the review reports is a single-arm study of ten patients, so there is no long-term series from which stability could be known.

**ID 386** · `5_Reconstructive_Surgery.mdx`

- Flagged: Enhanced understanding of anatomic relationships through 3D models allows better aesthetic surgical outcomes while simultaneously achieving negative surgical margins.
- True: Confirmed as an overreach, and the two halves of the sentence need separating. That 3D models help a surgeon understand anatomic relationships and plan for appearance is reasonable and uncontroversial. Achieving negative surgical margins is determined by the extent of resection and intraoperative oncologic judgement, and attributing it to the model is a causal claim the chapter does not support and that would need a margin-rate comparison to make. Keep the planning benefit, drop the margin claim or state it as a hypothesis.

## Editorial findings

**ID 1** · `None`

- Issue: 
- True: Confirmed in the file, and larger than the finding suggests. These are literal characters in the .mdx rather than a display problem at our end, so the reader sees stray glyphs where a dash should be. Chapter-wide count by byte inspection: 87 sequences across the six files, 63 em dash, 23 en dash and 1 multiplication sign. By file: 1 in 1_Introduction, 1 in 2_Principles, none in 3_Types, 76 in 4_Minimally_Invasive, 7 in 5_Reconstructive and 2 in 6_Summary. Separately, every one of the six files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. These two files hold 2 of the 87, one em dash and one en dash.

**ID 2** · `None`

- Issue: 
- True: Confirmed, and the list is not only missing an item, it has been shuffled. Reading the file in order, the numbers appear as (1), (2), (4), (5), (3), (7): item (6) is absent and item (3) has ended up after item (5). That pattern is what a single numbered list looks like after it has been cut into three pieces and placed under invented bold headers in the wrong order, which means the missing item (6) was probably dropped in the same operation rather than deliberately omitted. Two consequences for the fix. Renumbering the surviving items would hide the gap rather than close it, so whatever source the list came from needs to be found and item (6) restored. And the source needs citing: this passage, like the 5 cm bowel margin sentence at main-tab ID 49, reads as lifted from a surgical reference, and the chapter attributes none of it.

**ID 3** · `None`

- Issue: 
- True: Confirmed, and it is a useful signal rather than a one-off awkwardness. "The procedure of tumor fighting" is not surgical-oncology terminology in any register, and the construction is the kind produced by translation or by paraphrasing machinery, not by a surgeon writing in English. It sits in the same file as the scrambled palliative-procedures list at Editorial 2, which points the same way. On the substance, the sentence is defensible if it means cytoreductive or debulking surgery, since slow-growing tumors with low metastatic potential are exactly where debulking has a rationale, but as written a reader cannot tell which procedure is meant. Name the procedure.
- Replaced with: Cytoreductive (debulking) surgery can be successfully applied to tumors with slow growth and a low metastatic rate.

**ID 5** · `None`

- Issue: 
- True: Confirmed against the primary source rather than secondary descriptions. The LACC trial report gives the hazard ratio for death from any cause as 6.00 with a 95 percent confidence interval of 1.77 to 20.30. The file has 21.30, a transposition of the final two digits. Fix at main-tab ID 154, and take the figures from the trial report rather than the 2022 review currently cited there.
- Source: https://pubmed.ncbi.nlm.nih.gov/30380365/

**ID 6** · `None`

- Issue: 
- True: Confirmed in the file, and larger than the finding suggests. These are literal characters in the .mdx rather than a display problem at our end, so the reader sees stray glyphs where a dash should be. Chapter-wide count by byte inspection: 87 sequences across the six files, 63 em dash, 23 en dash and 1 multiplication sign. By file: 1 in 1_Introduction, 1 in 2_Principles, none in 3_Types, 76 in 4_Minimally_Invasive, 7 in 5_Reconstructive and 2 in 6_Summary. Separately, every one of the six files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 76 of the 87 on its own, 53 em dash, 22 en dash and the single multiplication sign, so a find-and-replace pass on this file alone clears most of the chapter.

**ID 7** · `None`

- Issue: 
- True: Confirmed. "Primary reconstruction of the breast is often performed at the time of mastectomy." appears twice in 5_Reconstructive_Surgery.mdx, at line 11 and again at line 18, closing the 21.5.1 Timing Considerations paragraph and then opening the 21.5.2 Immediate Reconstruction paragraph. The second instance is the one to keep, since the sentence introduces the section it heads, and deleting the first leaves the Timing Considerations paragraph intact.

**ID 8** · `None`

- Issue: 
- True: Confirmed in the file, and larger than the finding suggests. These are literal characters in the .mdx rather than a display problem at our end, so the reader sees stray glyphs where a dash should be. Chapter-wide count by byte inspection: 87 sequences across the six files, 63 em dash, 23 en dash and 1 multiplication sign. By file: 1 in 1_Introduction, 1 in 2_Principles, none in 3_Types, 76 in 4_Minimally_Invasive, 7 in 5_Reconstructive and 2 in 6_Summary. Separately, every one of the six files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 7 of the 87, all em dash, including the two this row quotes.

**ID 9** · `None`

- Issue: 
- True: Confirmed as an overstatement, and it is worth recording why these bullets keep failing rather than treating each one separately. The 2026 review of bioprinting in reconstructive plastic surgery states that implantable cell-laden bioprinted tissues remain investigational, that it identified no such tissue with FDA marketing approval, and that the first investigational human implantations mark an early stage rather than the culmination of clinical translation. The one first-in-human bioprinted implant it reports had its trial terminated after two participants. The internal inconsistency is real and the fix is narrow: the cost-effectiveness bullet should claim what 3D printing is actually cheap and simple at, which is fabrication, and stop short of asserting readiness for large-scale clinical implementation when the same section rests on a single proof-of-principle human case and says elsewhere that substantial work remains before clinical implementation. Same finding as AI-Only ID 302.
- Replaced with: Cost-effectiveness: relatively simple and low-cost fabrication, though clinical use remains investigational.
- Source: https://doi.org/10.3390/cells15171595

**ID 10** · `None`

- Issue: 
- True: Confirmed in the file, and larger than the finding suggests. These are literal characters in the .mdx rather than a display problem at our end, so the reader sees stray glyphs where a dash should be. Chapter-wide count by byte inspection: 87 sequences across the six files, 63 em dash, 23 en dash and 1 multiplication sign. By file: 1 in 1_Introduction, 1 in 2_Principles, none in 3_Types, 76 in 4_Minimally_Invasive, 7 in 5_Reconstructive and 2 in 6_Summary. Separately, every one of the six files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. Both instances this row quotes are among the 7 in this file. Worth noting that calling this a known false-positive pattern understates it: the characters are in the file and reach the reader, so the pattern is a real recurring defect in the source text rather than an artifact of how it is being read.

**ID 11** · `None`

- Issue: 
- True: Confirmed in the file, and larger than the finding suggests. These are literal characters in the .mdx rather than a display problem at our end, so the reader sees stray glyphs where a dash should be. Chapter-wide count by byte inspection: 87 sequences across the six files, 63 em dash, 23 en dash and 1 multiplication sign. By file: 1 in 1_Introduction, 1 in 2_Principles, none in 3_Types, 76 in 4_Minimally_Invasive, 7 in 5_Reconstructive and 2 in 6_Summary. Separately, every one of the six files also opens with a byte-order mark before the frontmatter, which is not flagged anywhere in this workbook and should be stripped in the same pass. Not corrected in this round, which is fact-checking only. This file holds 2 of the 87, both em dash.

**ID 12** · `None`

- Issue: 
- True: Confirmed. The two-stage macrophage-modulating bone-regeneration scaffold claim appears at line 221 under Musculoskeletal Oncology Applications and again at line 313 under Clinical Applications Across Organ Systems, the second a shortened paraphrase of the first. Consolidating them is right, and the second is the one to drop, since the first carries the fuller description. Worth checking the surrounding bullets at the same time: the pattern of a detailed list reappearing in compressed form later in the file suggests the two sections were assembled from the same source material twice over, which is also what Editorial 2 shows in a different file.

## Flagged and left alone

These were flagged by the automated pass, checked, and found correct. They were approved unchanged.

IDs: 49, 108, 109, 111, 112, 113, 114, 116, 117, 118, 119, 121, 123, 124, 125, 131, 133, 136, 143, 144, 145, 146, 150, 152, 153, 155, 158, 159, 160, 164, 166, 167, 171, 172, 174, 175, 176, 177, 179, 188, 191, 195, 196, 198, 202, 203, 205, 208, 223, 229, 234, 235, 278, 279, 280, 293, 294, 295, 296, 297, 303, 317, 321, 333, 341, 351, 385, 419, 444

---

# Chapter 26. Cancer Immunotherapy

26 sentence-level errors corrected · 122 flagged sentences checked and left alone · 1 AI-only findings · 9 editorial findings · 23 text edits applied

## Errors corrected

**ID 160** · `3_Immune_Checkpoint_Inhibitors.mdx`

- Said: **Nivolumab** and **Pembrolizumab** are fully human monoclonal antibodies of the IgG4 isotype targeting PD-1:
- True: Half of this sentence is right and half is not. Nivolumab is a fully human IgG4 antibody: the CheckMate 037 report describes it in exactly those words, "a fully human IgG4 PD-1 immune checkpoint inhibitor antibody". Pembrolizumab is not. It is a humanized IgG4 antibody, built by taking a very high affinity mouse anti-human PD-1 antibody and grafting its variable region onto a human IgG4 framework carrying the stabilising S228P mutation. The review that documents this lists the two drugs side by side in its table of PD-1 and PD-L1 biologics, pembrolizumab as "Humanized IgG4" and nivolumab as "Human IgG4", so the distinction is not a quibble about wording. It matters because "fully human" is a statement about how the antibody was made and about its expected immunogenicity, and a reader who carries the label forward will apply it to the wrong drug. The IgG4 isotype and the PD-1 target are correct for both.
- Replaced with: **Nivolumab** (a fully human IgG4 antibody) and **Pembrolizumab** (a humanized IgG4 antibody derived from a mouse anti-PD-1 variable region grafted onto a human IgG4 framework) both target PD-1:
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4282825/, https://pubmed.ncbi.nlm.nih.gov/25795410/

**ID 161** · `3_Immune_Checkpoint_Inhibitors.mdx`

- Said: Previously treated melanoma: 31.7% objective response rate with nivolumab versus 10.7% with chemotherapy
- True: One digit out. The source is CheckMate 037, Weber and colleagues in Lancet Oncology 2015, and it reports confirmed objective responses in 38 of the first 120 patients in the nivolumab group (31.7 percent, 95 percent CI 23.5 to 40.8) versus five of 47 patients in the investigator's-choice chemotherapy group (10.6 percent, 95 percent CI 3.5 to 23.1). The nivolumab figure in the chapter is exact. The chemotherapy figure is 10.6, not 10.7, and five of 47 is 10.638 percent, so 10.6 is also the correct rounding. A one-tenth slip changes nothing clinically, but a reader checking the chapter against the trial will find the mismatch, and in a textbook that is the cost.
- Replaced with: * Previously treated melanoma: 31.7% objective response rate with nivolumab versus 10.6% with chemotherapy
- Source: https://pubmed.ncbi.nlm.nih.gov/25795410/

**ID 173** · `3_Immune_Checkpoint_Inhibitors.mdx`

- Said: Enhanced efficacy comes with increased toxicity: 55.5% Grade 3-4 adverse events
- True: The figure should be 55.0 percent, and the paper the automated pass checked against is the wrong trial. All three of the numbers in this part of the chapter (57.6 percent objective response, median progression-free survival of 11.5 versus 6.9 versus 2.9 months, and the Grade 3-4 rate) come from CheckMate 067, Larkin and colleagues in the New England Journal of Medicine 2015. That paper states treatment-related adverse events of grade 3 or 4 occurred in 16.3 percent of the nivolumab group, 55.0 percent of the nivolumab-plus-ipilimumab group and 27.3 percent of the ipilimumab group. The source cited against this row, PMID 25891304, is CheckMate 069, a different and much smaller trial (142 patients, nivolumab plus ipilimumab versus ipilimumab plus placebo) whose grade 3-4 rate was 54 percent, which is why nothing matched. The same 55.5 appears twice more in the chapter, in 26.7.4 and in 26.8.1, and all three should move together.
- Replaced with: * Enhanced efficacy comes with increased toxicity: 55.0% Grade 3-4 adverse events
- Source: https://pubmed.ncbi.nlm.nih.gov/26027431/

**ID 315** · `5_Cancer_Vaccines.mdx`

- Said: BNT122 (BioNTech): Personalized neoantigen vaccine in melanoma combined with pembrolizumab showing improved recurrence-free survival
- True: The result described here belongs to the vaccine in the very next bullet. BNT122, also called autogene cevumeran, does have a melanoma trial with pembrolizumab: NCT03815058, a randomized phase 2 of autogene cevumeran plus pembrolizumab versus pembrolizumab alone in previously untreated advanced melanoma. Its primary endpoint is progression-free survival, and advanced melanoma is unresected metastatic disease, so recurrence-free survival is not an endpoint it could report. The improved recurrence-free survival in melanoma with pembrolizumab is the KEYNOTE-942 result for mRNA-4157, Moderna's product in the adjuvant resected high-risk setting, and the chapter states that correctly one line below. As written the chapter gives the same finding to two different companies' vaccines, and a reader looking up BNT122 will not find it.
- Replaced with: - **BNT122 (BioNTech):** Personalized neoantigen vaccine combined with pembrolizumab in previously untreated advanced melanoma (NCT03815058), a randomized Phase 2 study with progression-free survival as its primary endpoint
- Source: https://clinicaltrials.gov/study/NCT03815058

**ID 318** · `5_Cancer_Vaccines.mdx`

- Said: Pancreatic cancer vaccines: Breakthrough results in 2024-2025 using autophaga-targeting mRNA vaccines
- True: There is no such thing as an autophaga-targeting vaccine. Autophagy is a cellular degradation pathway, it is not a vaccine target, and no product or mechanism by that name exists in the literature. What the line is reaching for is real and is worth stating properly: the pancreatic result of 2024 to 2025 is autogene cevumeran, the same individualized neoantigen mRNA-lipoplex vaccine named two bullets above as BNT122. Sethna and colleagues reported in Nature in 2025 that at an extended 3.2-year median follow-up of the phase 1 trial of surgery, atezolizumab, autogene cevumeran and modified FOLFIRINOX, the eight patients with vaccine-induced T cells had prolonged recurrence-free survival, median not reached, against a median of 13.4 months in the eight without (P = 0.007), with vaccine-induced CD8 clones persisting at an average estimated lifespan of 7.7 years. Replacing an invented mechanism with the actual trial also makes the bullet checkable.
- Replaced with: - **Pancreatic cancer vaccines:** At 3.2-year median follow-up of a Phase 1 trial of adjuvant autogene cevumeran (BNT122), patients with vaccine-induced T cells had prolonged recurrence-free survival (median not reached) versus 13.4 months in those without
- Source: https://pubmed.ncbi.nlm.nih.gov/39972124/

**ID 322** · `5_Cancer_Vaccines.mdx`

- Said: Integration with CRISPR-Cas9 technology for enhanced immune programming
- True: Not fabricated, but placed among things that are further along than it is. The convergence is a genuine line of work: a 2026 Expert Review of Anticancer Therapy review on CRISPR-mRNA synergy finds that CRISPR-driven tumor sensitization, through checkpoint disruption or antigen restoration, amplifies T-cell responses to mRNA vaccination in preclinical models, and that early-phase trials in melanoma, non-small-cell lung cancer and pancreatic cancer show sequential CRISPR editing followed by individualized mRNA vaccination is technically feasible. What does not yet exist is a combined CRISPR plus mRNA-vaccine product in clinical use. Listing it unqualified next to optimized LNP formulations and the KISIMA platform, both of which are in trials as products, tells the reader it has reached the same stage. One clause fixes that.
- Replaced with: - Integration with CRISPR-Cas9 technology for enhanced immune programming, so far demonstrated in preclinical models and early-phase feasibility studies rather than in a combined clinical product
- Source: https://pubmed.ncbi.nlm.nih.gov/41441852/

**ID 334** · `5_Cancer_Vaccines.mdx`

- Said: Prostate cancer (PROSTVAC)
- True: Listing PROSTVAC under Clinical Applications without qualification tells the reader it is a therapy in use. It is not. The PROSPECT trial, Gulley and colleagues in the Journal of Clinical Oncology 2019, randomized 1,297 men with metastatic castration-resistant prostate cancer to PROSTVAC, PROSTVAC plus GM-CSF or placebo. At the third interim analysis the criteria for futility were met and the trial was stopped early: median overall survival was 34.4 months with PROSTVAC and 34.3 months with placebo (hazard ratio 1.02, 95 percent CI 0.86 to 1.22), and patients alive without events at six months were 29.4, 28.0 and 30.3 percent respectively. The phase 2 signal of an 8.5-month survival benefit did not reproduce. A 2019 review puts it plainly: single-agent phase 3 vaccine trials with GVAX and PROSTVAC have failed to demonstrate survival benefit. The vector platform is still a fair illustration, so the entry can stay with the outcome attached.
- Replaced with: - Prostate cancer (PROSTVAC, whose Phase III PROSPECT trial was stopped early for futility and showed no overall survival benefit)
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6494360/, https://pubmed.ncbi.nlm.nih.gov/31482315/

**ID 390** · `5_Cancer_Vaccines.mdx`

- Said: PANVAC-VF: Tumor burden identified as factor in failure to meet primary endpoint in metastatic pancreatic cancer
- True: The trial and its failure are documented; the reason given is not. PANVAC-VF is a real regimen, a recombinant vaccinia prime with fowlpox boosts expressing CEA, MUC-1 and the TRICOM costimulatory triad, and it did enter a randomized phase 3 trial in metastatic pancreatic cancer (NCT00088660), which is where it failed and where recent reviews still list it in their tables of randomized therapeutic cancer vaccine failures. What could not be confirmed anywhere is the specific attribution to tumor burden. The source cited against this row, Petrulio and Kaufman 2006, was written while the phase 3 was still running and says nothing about why it failed; the phase 1 study from the same group found survival longer in patients who mounted an antigen-specific immune response, which is a different finding. Attributing the failure to a cause no publication states is the kind of detail a reader cannot check, so the honest line is the one that stops at what happened.
- Replaced with: - **PANVAC-VF:** Failed to meet its primary endpoint in a randomized Phase 3 trial in metastatic pancreatic cancer (NCT00088660)
- Source: https://pubmed.ncbi.nlm.nih.gov/16451103/, https://pmc.ncbi.nlm.nih.gov/articles/PMC12573121/

**ID 485** · `6_Cytokine_Therapy.mdx`

- Said: However, it remains an option for select patients, particularly given the potential for durable complete responses.
- True: The first sentence is right and the second has been overtaken. High-dose IL-2 keeps its FDA approvals, so it has not disappeared, but a 2025 consensus review in the Journal for ImmunoTherapy of Cancer, written by the group that has used the drug longest, states that HD IL-2 monotherapy "has now fallen out of routine use". What changed is not only checkpoint inhibitors. In 2024 lifileucel became the first FDA-approved tumor-infiltrating lymphocyte therapy, and HD IL-2 is routinely given after TIL infusion to support the survival and proliferation of the T-cell product; in that setting fewer doses are given, the parameters for holding a dose are more conservative, and cytokine-related toxicity is much lower than with monotherapy. So the drug's current role is real but different from the one the chapter describes, and "remains an option for select patients" reads as though monotherapy were still on the menu.
- Replaced with: With the advent of checkpoint inhibitors showing superior efficacy and tolerability, HD IL-2 monotherapy has fallen out of routine use. Its main current role is as an adjunct after tumor-infiltrating lymphocyte (TIL) infusion, following the 2024 approval of lifileucel, where fewer doses are given and cytokine-related toxicity is substantially lower.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12128428/

**ID 506** · `6_Cytokine_Therapy.mdx`

- Said: Phase I trials demonstrate acceptable safety
- True: This has been overtaken by an approval, and by one of the molecules named two bullets above it. ALT-803, now nogapendekin alfa inbakicept-pmln and marketed as Anktiva, was approved by the FDA on 22 April 2024 for use with BCG in adults with BCG-unresponsive non-muscle-invasive bladder cancer with carcinoma in situ, with or without papillary tumors. The approval rested on QUILT-3.032, a single-arm trial of 77 patients, with a complete response rate of 62 percent (95 percent CI 51 to 73); 58 percent of responders had a duration of response of at least 12 months and 40 percent at least 24 months. Describing the current status of the IL-15 class as phase 1 safety data understates where one of its members has got to, and a reader deciding whether IL-15 agents are available to patients would come away with the wrong answer.
- Replaced with: - ALT-803 (nogapendekin alfa inbakicept-pmln) was approved by the FDA in April 2024 for use with BCG in BCG-unresponsive non-muscle-invasive bladder cancer with carcinoma in situ, on a complete response rate of 62%; the other variants remain in early-phase trials, which have demonstrated acceptable safety
- Source: https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-nogapendekin-alfa-inbakicept-pmln-bcg-unresponsive-non-muscle-invasive-bladder-cancer

**ID 536** · `6_Cytokine_Therapy.mdx`

- Said: Development has decreased since 2015
- True: An uncited date anchor that adds nothing the three bullets above it have not already said. "Modest single-agent efficacy", "value primarily as vaccine adjuvant" and the sipuleucel-T role together tell the reader exactly what GM-CSF's standing is. "Development has decreased since 2015" then adds a specific inflection year with no citation anywhere in the section, and no bibliometric source could be found that dates a GM-CSF-specific decline to 2015 or to any other year. The direction is plausible, but a precise year that cannot be checked is worse than no year, because it invites a reader to treat it as a measured finding. The same problem runs through the Clinical Trial Landscape section at the end of this file, which is flagged separately. Dropping the bullet costs the section nothing.
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 593** · `6_Cytokine_Therapy.mdx`

- Said: Interferons (decreasing trend since 2000-2004)
- True: This whole numbered list is presented as the output of an analysis of clinical trial activity, and no such analysis is cited here or anywhere else in the chapter. For interferons specifically, no bibliometric source could be located that dates a decline to the 2000-2004 window. The underlying direction is not in doubt, interferon has been displaced by checkpoint blockade, but the chapter is making a quantitative claim about trial counts over time without a source behind it, and a ranked list implies a measurement that no reader can reproduce. The fix that keeps the section honest is to drop the date-anchored parentheses and the ranking and let the list say what it can support, which is which cytokines are in active development. The same correction applies to the five entries below it, and the lead-in sentence and the 60 percent figure are flagged separately.
- Replaced with: - Interferons
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 594** · `6_Cytokine_Therapy.mdx`

- Said: IL-2 (steady development, combinations increasing)
- True: Same problem as the interferon entry above. "Steady development, combinations increasing" reads as a finding from a trial-registry analysis, and no analysis is cited. That IL-2 is now studied mostly in combination is consistent with everything else in this file, including the low-dose IL-2 bullets which say it is investigated in combination strategies, so the chapter does not need this line to carry the point. Stripping the uncited characterisation leaves the entry doing the one job the section can support.
- Replaced with: - IL-2
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 595** · `6_Cytokine_Therapy.mdx`

- Said: GM-CSF (decreasing since 2015-2019)
- True: Same uncited bibliometric problem, and it also repeats a claim made earlier in the file. Section 26.6.7 already states that GM-CSF development has decreased since 2015, which is flagged separately on its own grounds. Giving a 2015-2019 window here, with no source, compounds the issue: the two statements do not even use the same date, so a reader who notices both is left with a contradiction inside one file.
- Replaced with: - GM-CSF
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 596** · `6_Cytokine_Therapy.mdx`

- Said: TGF-β (antagonists, continuous increase)
- True: Two problems in one line. The first is the one shared across this list: "antagonists, continuous increase" is an uncited trend claim with no supporting analysis. The second is specific to this entry. TGF-beta appears here for the first and only time in a file about cytokine therapy, with no section of its own, unlike interferon, IL-2, IL-12, IL-15, IL-21, IL-7 and GM-CSF, every one of which the chapter introduces and explains before the landscape list. A reader meeting TGF-beta for the first time in a ranked list of development activity has nothing to attach it to, and TGF-beta antagonists are a different therapeutic class from the cytokine agonists the chapter has been describing. Removing the entry is cleaner than adding a trend claim that cannot be sourced; anti-TGF-beta therapy is covered properly in 26.8.2.
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 597** · `6_Cytokine_Therapy.mdx`

- Said: IL-12 (active research post-2015)
- True: Same uncited bibliometric problem. IL-12 gene therapy and fusion-protein constructs genuinely are an active area in this period, and section 26.6.4 of this file already describes that work, so the point survives without the date anchor. What cannot be supported is "post-2015" as a measured inflection, which is what the phrasing implies.
- Replaced with: - IL-12
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 598** · `6_Cytokine_Therapy.mdx`

- Said: IL-15 (growing interest, continuous increase post-2010)
- True: Same uncited bibliometric problem, and here the mismatch with the cited source is worth naming. The literature-mining analysis offered against this row documents growth in cancer immunotherapy publications overall since 2010; it is not an IL-15-specific trend analysis and does not support "continuous increase post-2010" for IL-15 alone. Growing interest in IL-15 is evident from the chapter's own IL-15 section, which runs to four named constructs and now includes an approved drug, so the entry does not need an unsourced growth curve to make its point.
- Replaced with: - IL-15
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 605** · `6_Cytokine_Therapy.mdx`

- Said: Over 60% of trials use combination approaches
- True: A precise percentage with no source behind it. No analysis is cited for this section, and no source could be found that puts combination designs at more than 60 percent of cytokine trials in cancer. A ClinicalTrials.gov search does show that combination designs are common, which supports the direction but not the number: a figure given to the percentage point reads as a measurement, and this one cannot be traced to anything. The sentence immediately below it, "monotherapy less common due to limited efficacy", already carries the same meaning without the false precision, and that claim is well supported by the rest of the chapter, so the replacement drops the number and leaves that line to do the comparative work rather than restating it.
- Replaced with: - Combination approaches predominate
- Source: https://pubmed.ncbi.nlm.nih.gov/30413827/

**ID 628** · `7_Immune_related_Adverse_Events.mdx`

- Said: Incidence: 40% with PD-1 inhibitors, 6-11% with PD-L1 inhibitors
- True: The PD-1 figure is far too high for an unqualified incidence statement. Pooled trial data put thyroid dysfunction well below 40 percent: a meta-analysis of 16 trials and 6,208 patients found endocrine irAEs, of which thyroid dysfunction is the commonest, in 7 percent of patients (95 percent CI 4 to 10), the single highest organ-specific category, with PD-1 inhibitors producing more irAEs of any grade than PD-L1 inhibitors. The Barroso-Sousa meta-analysis of 38 randomized trials and 7,551 patients confirms the direction the chapter is drawing: PD-1 inhibitors carry a higher risk of hyperthyroidism than PD-L1 inhibitors (odds ratio 5.36, 95 percent CI 2.04 to 14.08) and a higher risk of hypothyroidism than ipilimumab (odds ratio 1.89). Figures near 40 percent do appear in individual real-world series using sensitive serial thyroid-function testing, but presenting one as the incidence, beside a tight 6 to 11 percent range for PD-L1, implies a four-to-sixfold class difference that the pooled evidence does not show.
- Replaced with: - Incidence: more common with PD-1 than with PD-L1 inhibitors; pooled trial data put endocrine irAEs, most often thyroid dysfunction, at about 7% of patients (95% CI 4-10)
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6558759/, https://pmc.ncbi.nlm.nih.gov/articles/PMC5838579/

**ID 673** · `7_Immune_related_Adverse_Events.mdx`

- Said: Does not appear to diminish anti-tumor efficacy
- True: True of the situation the section is describing, but stated as though it were true of corticosteroids generally, and that is where it goes wrong. For steroids given to treat an irAE that has already developed, the evidence supports the chapter: a 2025 analysis of patients with non-small-cell lung cancer treated with checkpoint inhibitors found no negative effect of corticosteroid use on either progression-free or overall survival, and the survival advantage associated with developing an irAE was not erased by treating it. The opposite holds for steroids already running when immunotherapy starts. Arbour and colleagues, in two independent cohorts totalling 640 patients, found baseline corticosteroids at 10 mg prednisone equivalent or more associated with lower response rate and shorter progression-free and overall survival, surviving adjustment for smoking history, performance status and brain metastases (hazard ratio 1.7 for overall survival). A reader who takes the bullet at face value could reasonably conclude that steroid exposure never matters, which is the one conclusion the evidence does not support.
- Replaced with: * Corticosteroids given to treat an established irAE do not appear to diminish anti-tumor efficacy, though baseline corticosteroids at 10 mg prednisone equivalent or more, started for reasons unrelated to toxicity, are associated with poorer outcomes
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11845686/, https://pubmed.ncbi.nlm.nih.gov/30125216/

**ID 677** · `7_Immune_related_Adverse_Events.mdx`

- Said: 55.5% Grade 3-4 adverse events versus 16.3% (nivolumab) or 27.3% (ipilimumab) alone
- True: The two monotherapy figures are exact and the combination figure is one decimal out. All three come from CheckMate 067, Larkin and colleagues 2015, which reports treatment-related grade 3 or 4 adverse events in 16.3 percent of the nivolumab group, 55.0 percent of the nivolumab-plus-ipilimumab group and 27.3 percent of the ipilimumab group, in 945 previously untreated patients with metastatic melanoma. The chapter's 16.3 and 27.3 match that paper exactly, which is itself the evidence that 55.0 is the figure it is quoting from and 55.5 is a transcription slip rather than a different source. The same number appears in 26.3.3 and in 26.8.1 and should be corrected in all three places together.
- Replaced with: * 55.0% Grade 3-4 adverse events versus 16.3% (nivolumab) or 27.3% (ipilimumab) alone
- Source: https://pubmed.ncbi.nlm.nih.gov/26027431/

**ID 695** · `8_Challenges_and_Current_Strategies.mdx`

- Said: Grade 3–4 adverse events occur in 10–20% of patients receiving checkpoint inhibitor monotherapy and up to 55.5% with combination CTLA-4 plus PD-1 blockade.
- True: The monotherapy range is too narrow to cover both classes, and the combination figure carries the same 55.5 slip found twice elsewhere in the chapter. Khoja and colleagues, across 48 prospective monotherapy trials, found grade 3/4 immune-related adverse events in 31 percent of patients on CTLA-4 antibodies against 10 percent on PD-1 antibodies, so a single 10 to 20 percent band fits PD-1 blockade and leaves ipilimumab outside it, and CheckMate 067's own ipilimumab arm, at 27.3 percent, is already above the chapter's ceiling. The combination figure in that trial is 55.0 percent, not 55.5. Splitting the monotherapy claim by class fixes both at once and makes the combination number look like what it is, a step up from the higher of the two monotherapies rather than from an average.
- Replaced with: Immune activation inevitably carries risks of autoimmune toxicity. Grade 3–4 adverse events occur in roughly 10% of patients receiving PD-1 inhibitor monotherapy and about 31% with CTLA-4 inhibitor monotherapy, rising to 55.0% with combination CTLA-4 plus PD-1 blockade.
- Source: https://pubmed.ncbi.nlm.nih.gov/28945858/, https://pubmed.ncbi.nlm.nih.gov/26027431/

**ID 700** · `8_Challenges_and_Current_Strategies.mdx`

- Said: Many immunotherapies, particularly CAR T-cell products and personalized cancer vaccines, involve complex manufacturing processes and substantial costs ($100,000–$500,000 per patient), limiting global accessibility and raising healthcare equity concerns.
- True: The range is in the right territory but the sentence does not say what it is a range of, and that is what makes it misleading. Commercial CAR T-cell treatment has been reported at approximately 373,000 to 475,000 US dollars, and that figure explicitly excludes hospitalization, supportive care and management of treatment-associated toxicities; other recent analyses cite per-patient manufacturing and acquisition costs in the same band. So the chapter's upper bound is about right for the product and too low for the episode of care, which runs from leukapheresis and manufacturing through lymphodepletion, infusion, toxicity management and long-term follow-up. The 100,000 lower bound is a reasonable floor for personalized vaccines, which the chapter itself prices at more than 100,000 dollars per patient in 26.5. Naming what the figure covers keeps both ends of the range defensible.
- Replaced with: Many immunotherapies, particularly CAR T-cell products and personalized cancer vaccines, involve complex manufacturing processes and substantial costs: commercial CAR T-cell treatment alone has been reported at roughly $373,000–$475,000 per patient, before hospitalization, supportive care and toxicity management, limiting global accessibility and raising healthcare equity concerns.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13753331/, https://pmc.ncbi.nlm.nih.gov/articles/PMC13775019/

**ID 715** · `8_Challenges_and_Current_Strategies.mdx`

- Said: Tumor mutational burden (TMB): High TMB correlates with neoantigen load and better checkpoint inhibitor responses across tumor types
- True: The mechanism is right and "across tumor types" is the part that fails. McGrail and colleagues, in Annals of Oncology 2021, used data from more than 10,000 tumors in The Cancer Genome Atlas and split cancers by whether CD8 T-cell levels correlate with neoantigen load. Where they do, in melanoma, lung and bladder cancer, tumors with high mutational burden had a 39.8 percent objective response rate to checkpoint blockade (95 percent CI 34.9 to 44.8) against low-burden tumors (odds ratio 4.1). Where they do not, in breast cancer, prostate cancer and glioma, high-burden tumors failed to reach a 20 percent response rate (15.3 percent, 95 percent CI 9.2 to 23.4) and actually did worse than low-burden tumors in the same types (odds ratio 0.46, P = 0.02). The paper's conclusion is explicit that the analysis failed to support high tumor mutational burden as a biomarker in all solid cancer types. A tissue-agnostic approval exists for high-burden tumors, which is probably why the chapter generalised, but the evidence behind that approval was drawn from the tumor types where the relationship holds.
- Replaced with: - **Tumor mutational burden (TMB):** High TMB correlates with neoantigen load and better checkpoint inhibitor responses in cancers where CD8 T cell infiltration tracks neoantigen load, such as melanoma, lung and bladder cancer (39.8% objective response rate), but not in breast cancer, prostate cancer or glioma, where TMB-high tumors did not reach a 20% response rate
- Source: https://pubmed.ncbi.nlm.nih.gov/33736924/, https://pmc.ncbi.nlm.nih.gov/articles/PMC6964127/

**ID 716** · `8_Challenges_and_Current_Strategies.mdx`

- Said: PD-L1 expression: While imperfect as a predictor, remains clinically useful for patient stratification in NSCLC, urothelial carcinoma, and other settings
- True: Right about non-small-cell lung cancer, wrong about the second example. A 2024 critical review of PD-L1 expression in muscle-invasive and metastatic urothelial carcinoma concludes that PD-L1 expression does not appear to be a valuable predictive biomarker in that disease, in neither the muscle-invasive nor the metastatic setting, and that it is probably prognostic rather than predictive. Its evidence is the pattern of results themselves: in the AMBASSADOR adjuvant trial, disease-free survival improved significantly in the PD-L1-low group (CPS under 10) and not in the PD-L1-high group, and the predictive value of PD-L1 status comes out entirely differently in single-arm phase 2 studies and in randomized phase 3 studies using the same drugs and the same testing kit. Regulators have moved accordingly, with the FDA removing the PD-L1 requirement from the relevant urothelial labels. Urothelial carcinoma is therefore close to the opposite of the example the chapter wants here.
- Replaced with: - **PD-L1 expression:** While imperfect as a predictor, remains clinically useful for patient stratification in NSCLC and several other settings; in urothelial carcinoma, by contrast, PD-L1 expression appears to be prognostic rather than predictive, and the FDA has removed PD-L1 requirements from the relevant labels
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11393474/, https://pmc.ncbi.nlm.nih.gov/articles/PMC12249751/

**ID 756** · `8_Challenges_and_Current_Strategies.mdx`

- Said: Biosimilar checkpoint inhibitors entering the market to increase competition and reduce prices
- True: Stated in the present tense about something that has not happened. The FDA's list of approved biosimilar products contains no biosimilar for pembrolizumab, nivolumab, ipilimumab, atezolizumab or durvalumab, or for any other checkpoint inhibitor; the approved biosimilars are for other classes entirely, adalimumab, bevacizumab, trastuzumab, rituximab, denosumab, aflibercept and so on. The major PD-1 and PD-L1 agents remain under patent and exclusivity protection, so "entering the market" describes a future rather than a current cost-reduction strategy. The underlying point is sound, biosimilar competition has cut prices for other cancer biologics and will eventually reach this class, and saying so is both accurate and still useful in a section about reducing cost.
- Replaced with: - Biosimilar competition, which has already reduced prices for other cancer biologics, though it has not yet reached checkpoint inhibitors: no PD-1, PD-L1 or CTLA-4 biosimilar appears on the FDA's list of approved biosimilar products
- Source: https://www.fda.gov/drugs/biosimilars/biosimilar-product-information

## AI-only tab findings

**ID 592** · `6_Cytokine_Therapy.mdx`

- Flagged: Analysis of clinical trial activity (as of 2023) shows:
- True: The sanity check is right to stop here. "Analysis of clinical trial activity (as of 2023) shows:" promises a specific piece of work, with a cut-off date attached, and then names no study, no registry query and no author. Everything the lead-in introduces inherits that problem: six date-anchored trend claims and a figure of more than 60 percent of trials using combination approaches, all flagged individually on the main tab, none of which could be matched to any published analysis. The lead-in is what turns an ordinary list of active cytokines into an apparent finding, so it is the right place to fix the section. Changing it to describe what the list actually is, and dropping the uncited trend parentheses from the entries below, leaves the section saying something true without pretending to a measurement.

## Editorial findings

**ID 1** · `None`

- Issue: 
- True: Confirmed and already fixed. A full round-trip sweep of all ten files found 60 broken character runs, not the handful the finding lists: the em dashes and the Greek letters it names, plus several more it does not. The pattern is uniform, UTF-8 text read once as Windows-1252, so every multi-byte character came out as its byte sequence rendered in the wrong code page. All ten files also carried a UTF-8 byte-order mark, including meta.json, where a leading BOM can break a strict JSON parser. Both were repaired in a single commit ahead of the content edits, so that the find-and-replace strings for the other corrections match the repaired text rather than the broken bytes. Worth noting for future batches that the Greek letters are the easy ones to miss: a sweeper that only looks for the dash sequences will pass a file full of IFN-gamma and TGF-beta damage.

**ID 2** · `None`

- Issue: 
- True: Correct, and worth fixing. "BRAF wild-type melanoma" is the standard construction: the convention is gene first, then the allele state, as in "BRAF V600-mutant melanoma", which is how the rest of the chapter writes it in 26.8.2. "Wild-type BRAF melanoma" inverts that and reads as though "wild-type" modified melanoma rather than BRAF. The number it introduces is correct, so this is purely a wording change, and making it brings the line into line with the chapter's own usage elsewhere.
- Replaced with: * First-line BRAF wild-type melanoma: 1-year overall survival 72.9% versus 42.1% with dacarbazine

**ID 4** · `None`

- Issue: 
- True: Correct, and fixed with the rest of the encoding damage. The registered-trademark sign was the only broken character in this file, which is why a reader skimming for garbled dashes would pass over it. It was repaired in the same encoding commit as the other 59 runs across the chapter, so Oncophage now carries a proper registered sign. The content of the bullet, that subset analyses suggested benefit in earlier-stage disease while the trials overall missed their primary endpoints, is not affected.
- Replaced with: - **Oncophage® (gp96-peptide complex):** Subset analyses showed potential benefit in earlier-stage disease, but overall trials did not meet primary endpoints

**ID 5** · `None`

- Issue: 
- True: Confirmed, and the worst-affected file in the chapter. The Greek letters alone account for 26 broken runs in this one file, spread across the IL-2 receptor biology bullets, the interferon-alpha headings and body text, the IL-15 trans-presentation description and the trial landscape list, exactly the lines the finding points to. All were repaired in the encoding commit. The reason this file took the heaviest damage is simply that it names more Greek-lettered molecules than any other: IFN-alpha, IFN-beta, IFN-gamma, IL-2R alpha/beta/gamma, IL-15R alpha and TGF-beta.

**ID 6** · `None`

- Issue: 
- True: Confirmed, and this is the most substantive editorial finding in the chapter. Section 26.6.12 presents itself as the output of an analysis of clinical trial activity as of 2023, then gives a ranked list of six cytokines with date-anchored trends and a figure of more than 60 percent of trials using combination approaches, none of it attributable to any source. Searches across PubMed and PMC for a cytokine-specific bibliometric or trial-landscape analysis matching these claims returned nothing. Each individual claim is flagged on the main tab (IDs 593 to 598 and 605), and the lead-in sentence on the AI-Only tab (ID 592). The corrections taken together strip the uncited date anchors and the percentage, convert the ranked list to a plain list of cytokines in active development, and reword the lead-in so it no longer claims a measurement. That leaves the section saying something the chapter can stand behind.
- Replaced with: Cytokine therapy trials in oncology cluster around a small number of agents:

**ID 7** · `None`

- Issue: 
- True: Correct, and it compounds the sourcing problem in the same section. Every other cytokine in that ranked list has a full subsection earlier in the file: interferons in 26.6.2, IL-2 in 26.6.3, IL-12 in 26.6.4, IL-15 in 26.6.5, GM-CSF in 26.6.7. TGF-beta has none. It appears once, in the list, as an antagonist rather than an agonist, which also makes it a different class of agent from everything around it. A reader has no way to place it. Removing the entry, which is the correction recorded against ID 596 on the main tab, resolves both the scope problem and the uncited trend claim in one move; anti-TGF-beta therapy is introduced properly in 26.8.2, where it belongs.

**ID 8** · `None`

- Issue: 
- True: Confirmed, and it is the only place in the chapter where an approval has been missed outright. ALT-803 is described in 26.6.5 as an investigational construct and the section's Current Status bullet says phase 1 trials demonstrate acceptable safety, with nothing to indicate that this same molecule, as nogapendekin alfa inbakicept-pmln, was approved by the FDA on 22 April 2024 for use with BCG in BCG-unresponsive non-muscle-invasive bladder cancer with carcinoma in situ, on a complete response rate of 62 percent in QUILT-3.032. The correction is recorded against ID 506 on the main tab and replaces the Current Status bullet so the approval is stated where a reader looking for the class's standing will find it. The ALT-803 bullet itself, which describes the construct, stays as it is, because the description is accurate.
- Source: https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-nogapendekin-alfa-inbakicept-pmln-bcg-unresponsive-non-muscle-invasive-bladder-cancer

**ID 9** · `None`

- Issue: 
- True: Confirmed. The sweep found seven broken runs in this file: the beta in pancreatic beta-cells, the acute accent in Guillain-Barre syndrome, the less-than-or-equal sign in the steroid taper threshold, and four dash sequences. The accented name and the mathematical operator are the ones that matter most for a clinical reader, since a corrupted threshold in a treatment-resumption criterion is the kind of thing that gets transcribed into practice. All seven were repaired in the encoding commit, along with the file's byte-order mark.

**ID 10** · `None`

- Issue: 
- True: Confirmed. Nine broken runs in this file, the eight dash sequences the finding names plus the beta in anti-TGF-beta therapies in 26.8.2, which a dash-only sweep would miss. The damage sits in places that carry numbers, the 15-40 percent response range, the Grade 3-4 heading and the cost range, so the repair also makes those lines legible before the content corrections recorded against IDs 688, 695 and 700 are applied to them. All were fixed in the encoding commit.

## Flagged and left alone

These were flagged by the automated pass, checked, and found correct. They were approved unchanged.

IDs: 39, 52, 75, 76, 124, 133, 135, 137, 138, 139, 140, 141, 145, 162, 163, 171, 172, 182, 183, 184, 185, 186, 188, 201, 202, 203, 204, 205, 206, 207, 208, 209, 211, 218, 219, 226, 228, 238, 239, 240, 241, 242, 243, 244, 252, 254, 294, 295, 309, 314, 316, 317, 321, 324, 346, 347, 348, 349, 389, 391, 392, 397, 405, 409, 411, 414, 415, 416, 417, 445, 446, 449, 450, 451, 452, 454, 455, 456, 484, 492, 493, 494, 496, 499, 502, 503, 504, 505, 507, 508, 514, 524, 529, 535, 554, 568, 575, 577, 580, 588, 590, 624, 626, 631, 655, 663, 666, 670, 688, 693, 702, 703, 708, 717, 718, 719, 720, 721, 749, 750, 771, 779
---

# Pre-verified claims

Every claim the video can make, with its source. If a line in the script is not on this
list and not in a chapter section above, it is not verified and should not be said.

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | Five chapters completed this week: 33, 8, 20, 21 and 26 | TRUE | Review record, PR #58 on `text-edits` |
| 2 | 1,976 workbook rows and 1,876 distinct claims reviewed | TRUE | Row count across the 15 tabs of the five workbooks |
| 3 | 193 rows needed a change | TRUE | Rows marked Needs Revision |
| 4 | 136 text edits applied across 26 content files in 31 commits | TRUE | 44 + 31 + 11 + 27 + 23; `git diff` against the branch point |
| 5 | 157 broken characters repaired and a byte-order mark stripped from 23 files | TRUE | 10 in Ch20, 87 in Ch21, 60 in Ch26; byte-level count |
| 6 | 36 of Chapter 26's broken characters were Greek letters | TRUE | Byte-level count, UTF-8 read as cp1252 |
| 7 | There is no such thing as an autophaga-targeting mRNA vaccine | TRUE | No such product or mechanism in the literature; autophagy is a degradation pathway |
| 8 | The real result is autogene cevumeran: median RFS not reached against 13.4 months | TRUE | Sethna et al., Nature 2025, PMID 39972124 |
| 9 | That was a phase 1 trial, 8 patients with vaccine-induced T cells against 8 without | TRUE | Same paper |
| 10 | No 3D-bioprinted construct is FDA or EMA approved | TRUE | FDA and EMA approval records |
| 11 | BNT122's melanoma trial is NCT03815058, PFS primary, advanced unresected disease | TRUE | ClinicalTrials.gov NCT03815058 |
| 12 | The improved RFS in melanoma belongs to mRNA-4157 in KEYNOTE-942 | TRUE | KEYNOTE-942 |
| 13 | CheckMate 067 reports 55.0 percent Grade 3-4 events on nivolumab plus ipilimumab | TRUE | Larkin et al., NEJM 2015, PMID 26027431 |
| 14 | The chapter printed 55.5 percent in three separate places | TRUE | Chapter text, 26.3, 26.7.4 and 26.8.1 |
| 15 | The source the pre-check cited was CheckMate 069, a different trial, at 54 percent | TRUE | PMID 25891304 |
| 16 | Pembrolizumab is a humanized IgG4 antibody, not fully human | TRUE | Ohaegbulam et al., PMC4282825 |
| 17 | Nivolumab is a fully human IgG4 antibody | TRUE | Weber et al., CheckMate 037, PMID 25795410 |
| 18 | CheckMate 037's chemotherapy ORR is 10.6 percent, not 10.7 | TRUE | Same paper; 5 of 47 is 10.638 percent |
| 19 | PROSPECT, the phase 3 trial of PROSTVAC, was stopped for futility | TRUE | PMC6494360 |
| 20 | Thyroid irAE incidence with PD-1 blockade pools at about 7 percent (95 percent CI 4 to 10) | TRUE | Barroso-Sousa et al., PMC5838579 |
| 21 | ALT-803 was approved as Anktiva in April 2024 for BCG-unresponsive NMIBC | TRUE | FDA approval notice |
| 22 | TMB does not predict checkpoint inhibitor response across all tumor types | TRUE | McGrail et al., PMID 33736924 |
| 23 | No checkpoint inhibitor biosimilar exists | TRUE | FDA biosimilar product list |
| 24 | TEAMM was a phase 3 trial of prophylactic levofloxacin in newly diagnosed myeloma | TRUE | Drayson et al., Lancet Oncol 2019, PMID 31668592 |
| 25 | TEAMM measured no biomarker, and reports nothing about soluble CD138 | TRUE | Same paper |
| 26 | CML has three phases: chronic, accelerated and blast. There is no acute phase | TRUE | Standard CML nomenclature |
| 27 | GLOBOCAN 2024 gives 495,113 new leukemia cases worldwide, all subtypes | TRUE | GLOBOCAN 2024 leukaemia fact sheet |
| 28 | 474,519 is the GLOBOCAN 2020 figure, and the chapter named no year | TRUE | GLOBOCAN 2020; chapter text |
| 29 | IARC retired Group 4 in 2019 | TRUE | IARC Monographs preamble and agent list |
| 30 | Caprolactam was the only agent ever placed in Group 4, and it moved to Group 3 | TRUE | IARC agent list |
| 31 | Berenblum's initiation and promotion work is from the 1940s, not 1982 | TRUE | Carcinogenesis literature |
| 32 | The three-stage model came with Friedewald and Rous in 1944 | TRUE | Same |
| 33 | About 13 percent of cancers are attributable to infectious agents | TRUE | Current IARC estimate |
| 34 | There are 12 carcinogenic HPV types, not 13 | TRUE | IARC Group 1 classification |
| 35 | 356 of the 892 words in section 20.4 are verbatim from uncited sources | TRUE | 10-word shingle match against the full text of three sources |
| 36 | Those sources are a 2011 NRC report, a 2021 Kerr et al. book and a 2013 IOM workshop summary | TRUE | Same sweep |
| 37 | The "about half of those tumors harbor an actionable alteration" line is Levi Garraway's, from a 2013 IOM workshop | TRUE | IOM 2013 workshop summary |
| 38 | WHO's current palliative care definition is not the 1990 "not responsive to curative treatment" wording | TRUE | WHO palliative care fact sheet |
| 39 | The LACC trial confidence interval was printed as 21.30 where the trial reports 20.30 | TRUE | LACC trial report |
| 40 | Each chapter goes through four verification passes | TRUE | Workflow |
| 41 | 27 of the book's 38 chapters are now reviewed | TRUE | Running total |

## Arithmetic the video can state

- 44 + 31 + 11 + 27 + 23 = 136 text edits. Checked.
- 10 + 87 + 60 = 157 broken characters. Checked.
- 6 + 7 + 10 = 23 files with a byte-order mark. Checked.
- 356 of 892 = 39.9 percent of section 20.4. Checked.
- 27 of 38 chapters = 71 percent of the book. Checked.
- 5 of 47 = 10.6 percent, which is the CheckMate 037 chemotherapy ORR. Checked.

---

# Do not claim

Read this before writing the script. These are lines that would be wrong, overstated, or
not mine to make.

**Do not say 136 sentences were wrong.** 136 is the number of text changes made. Some
rewrote a paragraph, some deleted a claim outright, some repaired a broken list. The
count of distinct sentences corrected is lower.

**Do not convert the figures into percentages of a chapter.** The workbook has more rows
than sentences, because one sentence gets a row for each source it is checked against.
"29 of 166" is rows, not sentences, and dividing them produces a meaningless number.

**Do not say the textbook is plagiarised, or use the word plagiarism.** What is measured
is verbatim uncited text, in one section of one chapter. Say copied, or uncited, or
unattributed.

**Do not generalise the Chapter 20 copying figure.** 39.9 percent is section 20.4 of
Chapter 20, measured against three sources. It is not a figure for Chapter 20, for this
week, or for the book.

**Do not name or blame any person.** No author, editor or team member is named as
responsible for any error, and the book was AI-generated in the first place. The subject
is the text, never a person.

**Do not say the corrections are live.** The pull request is open and waiting on review.
Nothing reaches the site until it is merged.

**Do not treat a flag as a finding.** 82 flagged sentences in Chapter 33 alone were
checked and found correct, and approved unchanged. Across the five chapters most flagged
rows survived the check. Approving correct text is part of the result, not a gap in it.

**Do not say the autophaga line was a typo for autophagy.** It is not a spelling
problem. There is no autophagy-targeting cancer vaccine either. The whole claim had to
be replaced with a real trial, not respelled.

**Do not say Chapter 26's 55.5 figure was "rounded wrong."** It is a different number
from a different trial. CheckMate 067 says 55.0 and CheckMate 069 says 54.

**Do not give medical advice, or imply any of this changes patient care.** This is a
review of a textbook's accuracy.

**Do not claim a figure from a source I could not open.** Several publishers block
scripted reads: Wiley, the National Academies Press, cancer.org, eCFR, EUR-Lex and the
EMA. Where that happened I say in the chapter entry what I read instead. If a number is
not in this document, it did not survive verification.

---

# If the video wants the honest moment

Every one of these reels is better when it includes something that went wrong on my
side, and this week has a real one.

My own mojibake detector was broken, and it had been broken for weeks.

Mojibake is what you get when text written as UTF-8 is read back as if it were Windows
cp1252. An em dash stops being an em dash and becomes three visible garbage characters.
My detector looked for a short list of the lead characters that start those sequences,
and I had written that list by hand from the examples I had seen: the ones that come
from dashes and accented letters.

On Chapter 26 it reported 22 broken runs. The chapter actually had 60. Of the 38 it
missed, 36 were Greek letters, because a Greek letter in UTF-8 starts with a byte that
was simply not on my list. Alpha, beta, gamma, kappa. In an immunotherapy chapter, which
is wall to wall interferon alpha and interleukin receptors, that is the one category you
cannot afford to miss.

The fix was to stop hand-writing the list. UTF-8 lead bytes run from C2 to F4, and
cp1252 maps every one of those to a character you can test for, so the correct list is
derivable rather than guessable. I rewrote the detector that way and re-scanned the four
chapters I had already finished this week, including Chapter 21, where the old detector
had found 87 broken characters and I had repaired all of them. All four came back clean,
so nothing shipped wrong.

The point for the video: a tool that reports a number is not the same as a tool that is
right. Mine reported 22 with complete confidence, and the only reason I caught it was
that 22 looked low for a chapter that size.

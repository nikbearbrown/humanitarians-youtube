# Video content brief: Chapters 29, 3 and 4

**Week of 1 December 2026 · Medhavy cancer textbook fact-check · Kehinde Obidele**

## How to use this document

This is the source of record for the video content for this week's work. Every fact,
figure and quotation below has been verified against a primary source and is already in
the textbook repository as a merged or pending correction. Build the video from this
material.

Two rules:

1. **Do not add facts that are not in this document.** If a beat needs a number or a
   claim that is not here, cut the beat or ask. Everything stated here can be defended;
   anything added cannot.
2. **Read the "Do not claim" section before writing the script.** It lists things that
   look like good lines but are wrong, overstated, or not mine to say.

The chapter sections below give every corrected error with what the textbook said, what
is actually true, and the source. Use them for detail. Use the sections immediately
below for the shape of the story.

## What happened this week, in one paragraph

I fact-checked and corrected three chapters of an AI-generated cancer textbook:
Chapter 29 on clinical trials and regulation, Chapter 3 on cancer epidemiology, and
Chapter 4 on genetics and genomic instability. Seventy-seven corrections went in, across
fifteen files, in one pull request. The chapters are unrelated in subject, but the
errors in them turned out to have a single shared cause, which is the story worth
telling.

## The through-line: this is a copying problem, not a knowledge problem

The useful framing for the video is that these are mostly not wrong facts. They are
**correct facts that stopped being correct when they were moved.**

A passage gets copied out of a paper, a meeting transcript or an older report. In the
original it carries a date, an author and a context. In the textbook it carries none of
those. So a statement that was true of the FDA in 2011, or of world cancer rates in
2002, is printed in the present tense with no attribution, and the reader has no way to
know it was ever time-bound. Three different symptoms of the same mechanism showed up
this week:

- **The source's voice survives the copy.** Chapter 3 says, in the textbook's own voice,
  "Since our 2005 review ... based on our MEDLINE search." The textbook never did a
  MEDLINE search. That sentence belongs to a paper. Six first-person constructions like
  this survived into one file, including "We argue for a new cancer prevention paradigm."
- **The source's date is stripped.** Chapter 29 copies 175 words from a 2011 Institute
  of Medicine meeting and deletes the speakers' names, so things two named people said
  at a meeting fifteen years ago read as the book's current position. One of those
  passages describes an FDA structure that was reorganized in 2019.
- **Editions get spliced.** Chapter 3 opens by announcing "the latest GLOBOCAN 2022
  estimates" and the section is then assembled from four different editions, including a
  2007 report whose figures come from 2002. Several numbers people would read as current
  are twenty-four years old.

Measured across the three chapters: **1,375 words copied verbatim from twelve uncited
sources.** Say "at least", because that is a floor and not a total. Five further sources
were identified in passages I read but were not separately measured, so the real figure
is higher.

## Verified numbers

Use these exactly. Every one is checked.

| Figure | Value | What it means |
|---|---|---|
| Chapters completed | 3 | Chapters 29, 3 and 4 |
| Corrections made | 77 | Discrete text changes applied to the .mdx files |
| Files changed | 15 | Five files in each of the three chapters |
| Corrections, Chapter 29 | 21 | |
| Corrections, Chapter 3 | 36 | |
| Corrections, Chapter 4 | 20 | |
| Encoding repairs | 15 | Broken characters, Chapter 29 only, across 3 of its 5 files |
| Copied words found | 1,375 | 218 in Ch29, 655 in Ch3, 502 in Ch4 |
| Uncited sources copied from | 12 | 2 in Ch29, 6 in Ch3, 4 in Ch4 |
| Flagged sentences checked and left alone | 8 | 1 in Ch29, 7 in Ch4 |
| Verification passes per chapter | 4 | The fourth checks my own corrections |
| Chapters done to date | 22 | Of 38 in the book |
| Pull request | one, open | Branch `text-edits` into `development` |

**Careful with these two.** "77 corrections" counts text changes, not sentences and not
workbook rows. The workbook has more rows than sentences, because one sentence can be
checked against several sources and gets a row for each. Do not say "77 sentences were
wrong" or convert these into percentages of the chapter.

## The five strongest beats, ranked

If the video only has room for a few, use them in this order.

**1. The textbook claims research it never did.** Chapter 3 says "based on our MEDLINE
search." No search was done. This is the strongest beat available, because it is not a
wrong number, it is the book describing work that does not exist. A viewer feels this
immediately and needs no domain knowledge to judge it.

**2. A Nobel laureate deleted.** Chapter 4 says the 2015 Nobel Prize in Chemistry went
to Tomas Lindahl and Aziz Sancar. Three people shared it. Paul Modrich is missing, and
the mismatch repair work he won it for is credited to the other two. Concrete, checkable
in ten seconds, and the kind of error that is embarrassing rather than technical.

**3. The chapter contradicting itself two paragraphs apart.** Chapter 4 opens a section
saying DNA copying errors run at about one in a billion, then says proofreading alone
achieves that, then says other mechanisms improve on it further, which would put the
total below the number it started from. The truth: proofreading reaches about one in ten
million, and mismatch repair supplies the last thousandfold. This is a good beat because
the evidence that it is wrong is already inside the chapter.

**4. Two laws fused into one.** Chapter 29 says the Food, Drug and Cosmetic Act of 1906
established the FDA. 1906 is the Pure Food and Drugs Act, enforced by a bureau that was
not named the Food and Drug Administration until 1930. The FDCA is 1938 and came after
the Elixir Sulfanilamide deaths. One sentence, three errors.

**5. The seven sentences I left alone.** In Chapter 4, seven flagged sentences turned
out to be correct, and I approved them unchanged. They were flagged because the
automated pass was restricted to cancer-statistics websites, which cannot confirm
hydrogen-bond counts or nucleosome dimensions. Worth including because it shows the job
is verification, not error-hunting, and that a flag is not a finding.

## Three good visual ideas

Only if the format wants them.

- **The strikethrough.** Wrong sentence in red with a line through it, correction
  underneath. It is what the work physically produces.
- **The date stamp.** Show a figure, then reveal the year it actually comes from. 2002
  under a number presented as current does the work without narration.
- **The missing name.** Three portraits for the 2015 Nobel, one of them blank, then
  filled in. Only if images of the laureates can be used legitimately.

---

# Chapter 29. Clinical Trials and Regulatory Pathways

12 sentence-level errors corrected · 1 flagged sentences checked and left alone · 12 editorial findings

## Errors corrected

**ID 12** · `2_Trial_Phases_and_Design.mdx`

- Said: The Food, Drug, and Cosmetic Act (FDCA) of 1906 was the first federal law to establish the FDA as the main regulatory body for all medications in the United States.
- True: Two different statutes conflated. The 1906 law is the Food and Drugs Act, commonly called the Pure Food and Drugs Act. The Federal Food, Drug, and Cosmetic Act is 1938, passed after the Elixir Sulfanilamide deaths. The sentence is also wrong about the agency: the 1906 Act was enforced by the Department of Agriculture's Bureau of Chemistry, which did not take the name Food and Drug Administration until July 1930.
- Source: https://www.fda.gov/about-fda/fda-history/milestones-us-food-and-drug-law

**ID 53** · `2_Trial_Phases_and_Design.mdx`

- Said: Primary endpoints typically overall survival or disease-free survival
- True: The bullet omits progression-free survival, which has overtaken overall survival as the most common primary endpoint in phase 3 oncology trials: alternative primary endpoints in 63 percent of trials against overall survival primary or co-primary in 35 percent. Note that the pre-check overstates its own source. PMC3654394 (Korn and Crowley, Clin Cancer Res 2013) says PFS is 'increasingly used as an important and even a primary endpoint', not that it is the most common, so that row should not be read as CONTRADICTED on the strength of that paper.
- Source: https://pubmed.ncbi.nlm.nih.gov/40451185/

**ID 62** · `2_Trial_Phases_and_Design.mdx`

- Said: They may be used primarily for medical marketing.
- True: Phase IV's defined purpose is postmarketing study of a drug's risks, benefits and optimal use under 21 CFR 312.85, not marketing. Marketing-driven seeding trials are real and documented, but they are a criticised practice, not the primary use of the phase. Also flagging that Evidence 1 cites the wrong paper: PMC4625816 is a questionnaire survey of Japanese physicians on post-marketing surveillance and contains no instance of 'Phase IV', 'phase 4', 'cancer' or 'principal reason', so the quote attributed to it is not in it.
- Source: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-312/subpart-E/section-312.85

**ID 91** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: Review staff within the two divisions of oncology products will specialize in specific oncologic diseases (e.g., breast cancer, gastrointestinal cancer, melanoma), an approach that Dr.
- True: The two-division structure is the 2011 OHOP arrangement (Division of Oncology Products 1 and 2) and was superseded in November 2019, when OHOP became the Office of Oncologic Diseases with three Divisions of Oncology, DO1, DO2 and DO3, alongside DHM1, DHM2 and DHOT. The chapter's own examples now span two of those three: breast sits in DO1, gastrointestinal and melanoma in DO3.
- Source: https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder-offices-and-divisions/office-oncologic-diseases-ood

**ID 92** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: The motivation for this restructuring was to encourage more consistency of review and improved career building of the FDA staff through increased interaction among FDA staff and outside academic investigators.
- True: This is not unverifiable, it is uncited. The sentence is a 42-word verbatim run from the Institute of Medicine's 2011 report The National Cancer Policy Summit, where it is Dr. Pazdur's and ends 'he said'. The chapter drops the attribution, turning a 2011 workshop remark into an unsourced statement of fact about a structure that no longer exists. Restore the attribution and the date. See editorial finding ED10 for the full extent of the copying in this file.
- Source: https://nap.nationalacademies.org/read/13101/chapter/2

**ID 94** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: The agency also is hiring people to become thematic leaders, including leaders with expertise in clinical pharmacology or biomarkers.
- True: Same source as ID 92: a 37-word verbatim run from the IOM's 2011 National Cancer Policy Summit report, where the statement is Dr. Pazdur's. The term 'thematic leaders' is real, it simply needed citing and dating. 'Is hiring' presents a 2011 recruitment plan as current practice fifteen years on.
- Source: https://nap.nationalacademies.org/read/13101/chapter/2

**ID 95** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: The "centralized" procedure works with one single application for a licence, which is then valid for the entire EU; this route is compulsory for some product types, in particular those derived from biotechnology, and for those containing a new active substance licensed after May 2004 and intended...
- True: The omission is confirmed. Point 3 of the Annex to Regulation (EC) No 726/2004 lists six disease categories and the chapter gives four, dropping auto-immune diseases and other immune dysfunctions, and viral diseases, which came into mandatory scope on 20 May 2008. The pre-check's second objection does not hold, though. 'May 2004' is correct: the Annex defines a new active substance as one not authorised in the Union at the Regulation's date of entry into force, which was 20 May 2004, twenty days after publication in OJ L 136 of 30 April 2004.
- Source: https://eur-lex.europa.eu/eli/reg/2004/726/oj

**ID 106** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: Dr. Mace Rothenberg — Chief Development Officer for Oncology at Pfizer and a leading voice in clinical trial design — suggested that traditional end points for cancer clinical trials, such as overall survival, may not be adequate, especially for assessing the value of newer targeted therapies, and...
- True: A 55-word verbatim run from the IOM's 2011 National Cancer Policy Summit report, uncited. The title is also wrong for the occasion: the report gives Rothenberg as senior vice president of clinical development and medical affairs for the Oncology Business Unit at Pfizer. He became Chief Development Officer for Oncology later, so the chapter attributes a 2011 remark to a title he did not hold at the time. 'A leading voice in clinical trial design' is the chapter's own addition and is not in the source.
- Source: https://nap.nationalacademies.org/read/13101/chapter/2

**ID 107** · `3_FDA_EMA_Approval_Processes.mdx`

- Said: Increased investment in regulatory science studies that assess how best to craft regulations on the basis of the scientific evidence, as recently advocated by the FDA commissioner, might aid with the determination of such data standards.
- True: Three problems in one sentence. The commissioner is not named, 'recently' is undated in a passage otherwise describing 2011, and 'such data standards' has no antecedent anywhere in the chapter, which is the signature of a sentence cut out of a longer source. The underlying claim is sound: Commissioner Margaret Hamburg argued for investment in regulatory science in Science on 25 February 2011, describing it as underappreciated and underfunded. Name her and date it, or cut the sentence.
- Source: https://pubmed.ncbi.nlm.nih.gov/21350129/

**ID 130** · `4_Compassionate_Use_and_Expanded_Access.mdx`

- Said: Manufacturing capacity allows for expanded distribution (Widespread Treatment Access criterion)
- True: Manufacturing capacity is not a criterion. Under 21 CFR 312.320(a) the determinations are trial status, marketing status, and sufficient clinical evidence of safety and effectiveness, on top of the three in 312.305(a). Manufacturing appears only in the submission requirements at 312.305(b)(2)(v) and (vi).
- Source: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-312/subpart-I/section-312.320

**ID 151** · `4_Compassionate_Use_and_Expanded_Access.mdx`

- Said: The Agency seeks knowledge from civil society organizations (CSOs) to improve the quality of its work and substantiate its scientific opinions, while CSOs offer their experience as patients and expertise as patients' representatives to promote their main interest, namely ensuring better access to...
- True: Picked this up outside the Expert Review scope: the row is marked Overall TRUE with Expert Review No, but its Evidence 2 is UNVERIFIED and the reason given is that the PDF could not be parsed. I parsed it. The cited EMA engagement framework document contains no instance of 'civil society', 'substantiate', 'main interest' or 'high quality information', so it is the wrong source for this sentence, and the URL itself now returns an EMA error page.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK459045/

**ID 22** · ``

- Said: If the IND application is approved, then clinical trials can begin.
- True: The sanity check is right. An IND is never approved. Under 21 CFR 312.40(b) it goes into effect 30 days after the FDA receives it unless the agency imposes a clinical hold, or earlier if the FDA notifies the sponsor that trials may begin. The distinction is the basis of the 30-day review clock, so it is worth getting right in a chapter about regulatory pathways.
- Source: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-312/subpart-C/section-312.40

## Flagged but correct, left unchanged

- **ID 46** Phase III trials are considered the "gold standard" for changing medical practice because the results of these trials are used to obtain Food and... Checked and correct.

## Editorial findings

- **ED1** File 1 mojibake
- **ED2** 'tumour sites' British spelling
- **ED3** [Pending] '**Pivotal Trials:**' is a bold inline label, not a numbered subsection
- **ED4** File 5 mojibake
- **ED5** 3_FDA_EMA_Approval_Processes.mdx carries five mojibake sequences that the automated editorial pass did not report: four em dashes (two around the Pazdur appositive, two around the Rothenberg appositive) and one en dash in 'positive...
- **ED6** File 1 states that 'both agencies have developed expedited pathways - Fast Track, Breakthrough Therapy, Accelerated Approval, and Conditional Marketing Authorization'.
- **ED7** The first sentence of 29.4.1 Historical Development reads 'By the end of the 1960s, this concept had been incorporated into the compassionate use IND...'. Nothing before it introduces a concept: the heading is the preceding text.
- **ED8** The bold label '**EMA Organizational Structure:**' in 29.3.4 is followed by a single sentence about orphan designation, expedited review mechanisms and stakeholder engagement.
- **ED9** Section 29.4.7 Global Perspectives opens under the heading 'European Medicines Agency' with a 52-word sentence about the Agency seeking knowledge from civil society organizations to substantiate its scientific opinions.
- **ED10** Sections 29.3.3 and 29.3.7 contain 175 words copied verbatim from the Institute of Medicine's 2011 report The National Cancer Policy Summit: Opportunities and Challenges in Cancer Research and Care, in five consecutive runs measured at 26...
- **ED11** The sentence reads 'Phase II studies may involve up to several hundred participants who have the disease under study, compared with 20 to 100 healthy individuals in Phase I trials, in which subjects are often randomized.' The relative...
- **ED12** Line 16 gives the statute as 'the Food, Drug, and Cosmetics Act'. The name is the Federal Food, Drug, and Cosmetic Act, singular, which matters in a chapter that already mis-names the same statute in file 2 (main-tab ID 12).
- **ED13** Section 29.4.3 gives criteria for the three expanded access tiers without ever stating the three criteria in 21 CFR 312.305(a) that apply to all of them: a serious or immediately life-threatening disease with no comparable or satisfactory...


---

# Chapter 3. Cancer Epidemiology and Risk Factors

35 sentence-level errors corrected · 0 flagged sentences checked and left alone · 8 editorial findings

## Errors corrected

**ID 101** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: According to the latest GLOBOCAN 2022 estimates from the International Agency for Research on Cancer (IARC), there were close to 20 million new cases of cancer in the year 2022 (including nonmelanoma skin cancers (NMSC)) alongside 9.7 million cancer deaths worldwide.
- True: The 2022 figures are right and are a verbatim run from Bray et al., the GLOBOCAN 2022 paper. 'The latest' is what fails: GLOBOCAN 2024 was published in CA Cancer J Clin in 2026 and reports 20.6 million new cases (19.5 million excluding NMSC) and 9.8 million deaths (9.7 million excluding NMSC) for 2024. Update the figures to the 2024 edition, or keep the 2022 numbers and drop 'the latest' so they read as a dated estimate. Note this sentence opens the section that the rest of my file-2 findings concern, so fixing it first makes the others read correctly.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 102** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: The disease causes three in 10 global premature deaths from non-communicable diseases (NCDs) (30.3% in those aged 30–69 years), and it is among the three leading causes of death in this age group in 177 of 183 countries.
- True: The 30.3 percent share of premature NCD deaths is corroborated. The '177 of 183 countries' half is the problem, and not only because I could not confirm it. The denominator does not match the source the sentence sits next to: GLOBOCAN 2022 covers 185 countries and GLOBOCAN 2024 covers 186, so a figure out of 183 comes from somewhere else, most likely a WHO cause-of-death dataset, and the chapter gives no citation that would let a reader find it. Either cite the figure properly or cut the clause.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 103** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: In males, lung cancer was the most commonly diagnosed cancer worldwide in 2022 (1.57 million new cases [95% UI: 1.56-1.58]), followed by prostate cancer (1.47 million [1.46-1.48]).
- True: Reopened when ED9 was resolved in favour of moving section 3.2 onto GLOBOCAN 2024. On its own this sentence was defensible, because it dates itself ('in 2022') and the GLOBOCAN 2022 figures are correct for 2022. But once rows 2:4 and 10:11 carry 2024 figures, leaving 2022 sex-specific counts between them makes the section read as two editions spliced together, which is the defect ED9 describes.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 104** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: In both sexes combined, lung cancer is the most commonly diagnosed cancer (11.6% of the total cases) and the leading cause of cancer death (18.4% of the total cancer deaths), closely followed by female BC (11.6%).
- True: This is the clearest case of the chapter's version problem, and it is sharper than 'the percentages do not match'. The paragraph is two verbatim runs spliced from two different editions. The first sentence is 36 words from the GLOBOCAN 2018 abstract, where 11.6% of cases and 18.4% of deaths are the 2018 figures. The second is 34 words from the GLOBOCAN 2020 abstract, where 1.8 million deaths (18%), colorectal 9.4%, liver 8.3%, stomach 7.7% and breast 6.9% are the 2020 figures.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 105** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Almost one half of all cases (49.2%) and the majority (56.1%) of cancer deaths globally were estimated to occur in Asia in 2022, where 59.2% of the world's population resides.
- True: The regional pattern holds, and the decimals are presented as current when they are a 2022 snapshot inside a section whose framing claims to be the latest. The fix is the same as ID 101: date the figures or move them to GLOBOCAN 2024. I could not confirm the exact 2022 decimals because the Bray 2024 paper is Wiley-hosted and blocks me, and it has no PMC deposit, so I am not asserting they are wrong. What I can say is that they are not 2024 figures and the section does not say so.
- Source: https://pubmed.ncbi.nlm.nih.gov/38572751/

**ID 106** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Europe has a disproportionately higher cancer incidence and mortality burden, given that the continent has one fifth of the global cancer cases (22.4%) and cancer deaths (20.4%) yet less than 10% of the global population (9.6%).
- True: Same situation as ID 105 and the same fix: the qualitative point about Europe's disproportionate burden is sound, the decimals are 2022 and are not labelled as such. One thing the pre-check did not catch: the sentence says Europe has 'one fifth of the global cancer cases (22.4%)', and 22.4% is closer to a quarter than a fifth. Either the words or the figure should move.
- Source: https://pubmed.ncbi.nlm.nih.gov/38572751/

**ID 107** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Overall incidence was from 2-fold to 3-fold higher in transitioned versus transitioning countries for both sexes, whereas mortality varied <2-fold for men and little for women.
- True: Confirmed, and it is copying rather than a mis-citation. The whole passage is 64 words run verbatim from the GLOBOCAN 2020 abstract, in two runs of 21 and 43 words, including the 15.0 versus 12.8 and 12.4 versus 5.2 per 100,000 figures. The chapter presents it under a heading claiming GLOBOCAN 2022. Either attribute it to the 2020 edition and date it, or replace it with the current transition-level comparison from GLOBOCAN 2024.
- Source: https://pubmed.ncbi.nlm.nih.gov/33538338/

**ID 108** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: The global cancer burden is expected to be 28.4 million cases in 2040, a 47% rise from 2020, with a larger increase in transitioning (64% to 95%) versus transitioned (32% to 56%) countries due to demographic changes, although this may be further exacerbated by increasing risk factors associated...
- True: The pre-check is right that this one dates itself honestly, and I agree the projection is not misrepresented. But it is still 55 words verbatim from the GLOBOCAN 2020 abstract with no citation, which is the same defect as ID 107 even though the number is defensible. And there is now a newer projection: GLOBOCAN 2024 predicts 34.4 million cases by 2050, up 67% from 2024. Attribute the 2040 projection or replace it with the 2050 one.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 110** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: The majority of cancer cases globally now occur in LMIC, and 65% of cancer deaths worldwide occur in these countries.
- True: The 65% is unsourced and does not match the figure the pre-check found on an approved source (about 70% of cancer deaths in LMICs, with incidence below 60%). The two numbers are measuring the same thing, so this is not a definitional difference. The sentence needs either a citation that supports 65% or the current figure. I have left the Suggested Phrase without a hard number rather than swap in a figure I have not verified at its own source.
- Source: https://canceratlas.cancer.org/burden-of-cancer/

**ID 111** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: In 2012, the proportion of new cancer cases attributable to infectious agents was 25.3%, 21.5%, 13.2%, and 7.6% in countries with low, medium, high, and very high HDI, respectively.
- True: The four HDI-tier percentages are uncited and I could not confirm the individual decimals. The underlying work is real and findable: Plummer et al., Lancet Glob Health 2016, estimated that 2.2 million of 14 million new cancer cases in 2012 (15.4%) were attributable to carcinogenic infections, with attributable fractions ranging from under 5% in the USA, Canada, Australia, New Zealand and parts of western and northern Europe to over 50% in some sub-Saharan African countries.
- Source: https://pubmed.ncbi.nlm.nih.gov/27470177/

**ID 112** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: The incidence of colon and rectal cancers varies about 25-fold from the high-income and high incidence areas (North America, Australia and New Zealand, Western Europe, and Japan) to Africa and Asia, where incidence is lowest.
- True: Traced the source. This is a 37-word verbatim run from the Institute of Medicine's 2007 report Cancer Control Opportunities in Low- and Middle-Income Countries, which is built on GLOBOCAN 2002 data, uncited. That is why the multiplier is wrong: 25-fold is a 2002-era figure.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 113** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: In China, annual increases of 3 to 4 percent are reported
- True: An 11-word verbatim run from the same uncited 2007 IOM report, which attributes it to data from around 2002. The pre-check marked the row True because the general pattern of 3% to 5% annual increases in historically low-incidence countries is corroborated, and that is fair, but a 2002-era rate for one named country presented in the present tense in a 2026 textbook is not something I can approve. Either date it or re-source it to current Chinese registry data.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK54028/

**ID 114** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: [Liver cancer] Although it is sixth in incidence worldwide, it is third in mortality, after lung and stomach cancers. With 5-year survival at 5 percent or less even in developed countries.
- True: Both halves are wrong and both come from the same place: a 30-word verbatim run from the uncited 2007 IOM report, carrying GLOBOCAN 2002 rankings and 2002-era survival. On the ranking, liver is third in mortality after lung and colorectal, not after lung and stomach, and that has been true in every edition since at least 2020; stomach now ranks below liver. On incidence, liver is seventh, not sixth. On survival, SEER gives 21.9% five-year relative survival for liver and intrahepatic bile duct cancer, roughly four times the claimed 5 percent or less.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 115** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: The global BC mortality rate increased overall by 0.23% per year (95% CI=0.20, 0.25), with statistically significant increases in the under 50 and 70 and over age groups, and in 5 out of 7 regions. Annual rates increased by 1-5% in half of examined countries.
- True: A dense bundle of precise statistics with no citation anywhere in the paragraph: a global rate of 0.23% per year with a confidence interval, a count of 29 countries, a count of seven countries, and two named examples. The WHO Global Breast Cancer Initiative and its 2.5% per year target are corroborated, and Denmark is among the fastest-declining countries, but Belgium is not named in the list the pre-check found, and the 0.23% and the two country counts could not be located. Precise numbers carrying confidence intervals have to name their study.
- Source: https://canceratlas.cancer.org/burden-of-cancer/breast-cancer/

**ID 116** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Colorectal cancer incidence and mortality varied among countries, with the age-standardized incidence ranging from the highest of 112.3 per 100,000 population in Belgium to the lowest of 35.8 per 100,000 population in Iran, and the age-standardized mortality from the highest of 41.0 per 100,000...
- True: These country-level rates are not credible and I could not trace them to any source. A colorectal age-standardised incidence of 112.3 per 100,000 for Belgium is roughly ten times the world rate and well above the highest national rates on record. IARC's own colon fact sheet gives a world age-standardised incidence rate of 10.8 and names Hungary as the highest country at 28.2 per 100,000 for both sexes, with the highest male rate 35.9, also Hungary. A Belgian rate of 112.3 is therefore about four times the highest national rate IARC records.
- Source: https://pubmed.ncbi.nlm.nih.gov/42417444/

**ID 117** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Area socioeconomic patterns in U.S. male cancer mortality changed dramatically between 1950 and 1998. Throughout the 1950s and 1960s, there was a positive socioeconomic gradient, with higher cancer mortality rates in high area socioeconomic groups than in low area socioeconomic groups.
- True: The problem is attribution, not accuracy. The passage reports a specific historical finding with a confidence interval, covering 1950 to 1998, and names no source. SEER's own area-socioeconomic monograph begins at 1975 and does not carry the 1950-1952 comparison, so a reader cannot check it from the chapter. The figure is consistent with Singh and Siahpush's 2002 analysis in JNCI, which is almost certainly where it comes from. Name the study and the sentence is fine.
- Source: https://seer.cancer.gov/archive/publications/ses/ses_monograph.pdf

**ID 118** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: Most prominently, the 8th edition of its report, Cancer Incidence in Five Continents, includes information on more than 200 countries.
- True: Confirmed error, and I can say exactly how it happened. The 2007 IOM report the surrounding paragraphs are copied from says 'Volume 8, in 2002, included 186 registries in 57 countries representing 214 populations'. The chapter has turned 214 populations into 'more than 200 countries'. Separately, the 8th volume is long superseded: Cancer Incidence in Five Continents Volume XII is current, covering cancers diagnosed from 2013 to 2017 in 460 registries across 65 countries.
- Source: https://ci5.iarc.who.int/ci5-xii

**ID 119** · `2_Global_Cancer_Incidence_and_Mortality.mdx`

- Said: About 18 percent of low-income countries have recorded mortality data any time since 1950, and about 35 percent have published some population-based incidence data, although fewer than half of them are represented in the most recent edition of IARC's Cancer Incidence in Five Continents.
- True: The pre-check found the verbatim match and could not use it because of its domain rules. I can: this is a 40-word verbatim run from the 2007 IOM report, uncited. The figures are therefore from 2007 at the latest and rest on registry coverage as it stood then, presented in the present tense in a section about current surveillance. Registry coverage has changed substantially since, so the sentence needs dating and attribution, or replacing with current coverage figures.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK54028/

**ID 121** · `3_Genetic_vs_Environmental_Contributions.mdx`

- Said: Environmental exposures are responsible for 70%–90% of disease risk.
- True: Two problems. The claim is about all disease, not cancer, and it sits in a cancer chapter without that qualifier, so a reader will take it as a cancer figure. And it is uncited: the 70% to 90% range comes from Rappaport and Smith's 2010 exposome paper in Science. Combined with ID 122 a few paragraphs later, which gives 50% to 80% for what reads as the same quantity, the chapter states two different ranges for one idea without reconciling them. See editorial finding ED3.
- Source: https://pubmed.ncbi.nlm.nih.gov/20966241/

**ID 122** · `3_Genetic_vs_Environmental_Contributions.mdx`

- Said: Multiple, often interacting, genetic and environmental risk factors contribute to the development of diseases, with an estimated 50%–80% of overall disease etiology based on environmental factors.
- True: Same defect as ID 121 and the two rows should be fixed together. This gives 50% to 80% for the environmental share of disease etiology where ID 121 gives 70% to 90%, a few paragraphs apart, with no cross-reference and no citation on either. The two ranges overlap only between 70% and 80%. Whichever figures the chapter keeps, it needs to say where they come from and why they differ. Handled as one correction in the Suggested Phrase on ID 121.
- Source: https://pubmed.ncbi.nlm.nih.gov/20966241/

**ID 123** · `3_Genetic_vs_Environmental_Contributions.mdx`

- Said: The World Health Organization (WHO) has estimated that exposure to ozone and ambient air pollution, defined in their global burden estimates as particulate matter with a diameter less than or equal to 2.5 µm (PM2.5), can be attributed to 4 to 9 million global deaths annually.
- True: Confirmed misattribution, and a consequential one. The 4 million figure is the ambient PM2.5 estimate and belongs to WHO and the Global Burden of Disease work. The 9 million figure is the Lancet Commission on Pollution and Health's estimate for all pollution, air, water and soil together. Presenting them as a single WHO range for ozone and PM2.5 roughly doubles the apparent air-pollution death toll by folding in water and soil pollution. Two different studies measuring two different things.
- Source: https://pubmed.ncbi.nlm.nih.gov/35525115/

**ID 126** · `4_Lifestyle_Associated_Cancers.mdx`

- Said: Smoking accounts for at least 30 percent of all cancer deaths and 80 percent of lung cancer deaths... However, smoking heightens the risk of up to 18 types of cancers, including head and neck cancers, leukemia, and cancers of the esophagus, bladder, pancreas, kidney, liver, stomach, colorectum...
- True: The 30% and 80% figures are confirmed on the American Cancer Society's own pages, so the headline claim is sound and I would have approved it. What stops me is '18 types': the ACS page that confirms the other two figures enumerates about 12 cancer sites, and the chapter gives no source for the higher count. Different authorities do count differently, which is precisely why the number needs its citation. Also flagging that the pre-check reads this and the sentence after it as uncited copied text, consistent with the pattern measured in file 5.
- Source: https://www.cancer.org/cancer/risk-prevention/tobacco/health-risks-of-smoking-tobacco.html

**ID 128** · `4_Lifestyle_Associated_Cancers.mdx`

- Said: One meta-analysis of 5 cohort and 34 case-control studies found that nonsmoking women who lived with a smoker had an approximately 25 percent greater risk of developing lung cancer than non-smoking women who lived with a nonsmoker.
- True: The magnitude is well supported. SEER's summary of the 1993 EPA report gives at least a 30 percent excess risk for spousal exposure, so roughly 25 percent is in the right territory. The unsupported part is the study composition, '5 cohort and 34 case-control studies', which is the kind of detail that can only come from one specific meta-analysis and is given here with no citation at all. A reader cannot check it. Name the meta-analysis or drop the composition and keep the risk estimate.
- Source: https://seer.cancer.gov/archive/studies/epidemiology/study13.html

**ID 129** · `4_Lifestyle_Associated_Cancers.mdx`

- Said: Consumption of red meat and processed meat increases the risk of colorectal cancer by an estimated 43 percent.
- True: A bare 43 percent with no citation and no exposure definition, which makes it unusable as written. Risk increases for red and processed meat are normally reported per 50 g per day or as highest versus lowest intake, and those give very different numbers; the widely cited IARC-era dose-response figures are closer to 15 to 20 percent per serving. A single percentage with no denominator invites the reader to apply it to any amount of meat. Either state the comparison the 43 percent refers to and cite it, or give the dose-response form.
- Source: https://www.cancer.org/cancer/risk-prevention/diet-physical-activity/how-diet-and-physical-activity-impact-cancer-risk/red-meat-and-cancer.html

**ID 131** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: As of 2007, the International Agency for Research on Cancer (IARC) identified 415 known or suspected carcinogens.
- True: Verified at the source. The sentence, and the one that follows it about the 'complicated web of multiple causes' and 'we will likely never know', is a verbatim run from Clapp, Jacobs and Loechler, 'Environmental and Occupational Causes of Cancer: New Evidence 2005-2007', uncited. I read the paper and it contains the text word for word. Beyond the attribution problem the figure is 19 years old: as of 24 November 2026 IARC classifies 135 agents in Group 1 out of 1,060 evaluated across Volumes 1 to 142.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/

**ID 132** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: A total of 120 agents were substances, mixtures or types of radiation classified in IARC Group 1 with 'sufficient evidence of carcinogenicity' in humans from studies of exposed workers and evidence of occupational exposure documented in the apposite monograph.
- True: The giveaway is 'the apposite monograph', which is not textbook register and is the phrasing of the source, Ledda and Rapisarda (2020), uncited. The count of 120 occupational Group 1 agents is a specific subset figure that no approved source publishes and that the chapter does not attribute, so a reader has no way to check it, and IARC has continued evaluating since: the Group 1 list now stands at 135 agents. Needs the citation and the date, or the count should go.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/

**ID 133** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: Occupational exposure to carcinogens is a major cause of death and disability worldwide, with an estimated occurrence of 666,000 fatal work-related cancers annually. Occupational carcinogens have been shown to cause a considerable disease burden at a national and global level.
- True: The 666,000 figure is real but it is an ILO modelled estimate based on 2010 and 2011 data, and the chapter gives it bare, in the present tense, as if it were settled. The Global Burden of Disease 2016 analysis puts deaths from occupational carcinogens at 349,000 (95% UI 269,000 to 427,000), roughly half, because it covers a defined set of 14 Group 1 occupational carcinogens with literature-derived relative risks. A two-fold methodological divergence of that size belongs in the text, not hidden behind one number.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4551060/

**ID 134** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: The World Health Organization (WHO) estimates that 20% of cancers worldwide are attributable to environmental risks, predominantly air pollution, management of chemicals, radiation, and workers' protection.
- True: A 26-word verbatim run from Gatto, 'Environmental Carcinogens and Cancer Risk' (2021), uncited, and the sentence before it about attributable risks being large despite small relative risks is another 26-word run from the same source. The 20 percent itself traces back through Gatto to a WHO estimate from around 2006 that has been recycled for two decades without reaffirmation. Attributing a 2006-vintage number to 'the World Health Organization estimates', present tense, overstates how current and how settled it is.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC7915061/

**ID 135** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: IARC has classified over 50 occupational agents, occupations, and industries as Group 1 carcinogens (carcinogenic to humans), including asbestos, benzene, formaldehyde, and ionizing radiation.
- True: The four named examples are all genuinely Group 1, so the substance is fine. The 'over 50' count is uncited, traces to the World Cancer Report 2020, and is stale relative to IARC's continued evaluations, with the overall Group 1 list now standing at 135 agents. 'Over 50' is not wrong so much as unanchored: it needs a date and a source, or it should be expressed as a proportion of the Group 1 list.
- Source: https://monographs.iarc.who.int/agents-classified-by-the-iarc/

**ID 136** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: Because tobacco smoking is a potent carcinogen, secondary causes of lung cancer are often diminished in perceived importance. The goal of this review is to describe the occurrence and recent findings of the 27 agents currently listed by the International Agency for Research on Cancer (IARC) as lung...
- True: 'The goal of this review is to describe...' is a sentence about a journal review, carried intact into a textbook that is not a review and conducted no such survey. It comes from Field and Withers (2012) in Clinics in Chest Medicine, uncited. As printed, the chapter makes a false statement about itself, which is worse than the stale count of 27 lung carcinogens sitting next to it. Both need fixing, and the sentence has to be rewritten as textbook prose rather than repaired in place.
- Source: https://canceratlas.cancer.org/risk-factors/environmental-pollutants-and-occupational-exposures/

**ID 137** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: To date, the IRIS's weight-of-evidence approach has identified over 150 of such chemicals as carcinogenic, likely to be carcinogenic, or suggestive evidence of carcinogenic potential.
- True: A 51-word verbatim run from Gatto (2021), uncited, covering both this sentence and the one before it describing the IRIS programme. 'To date' is doing work it cannot support: the chapter inherits the source's 2021 'to date', so the count is at least five years old and the EPA IRIS database has changed. Attribute it, date it, or point the reader at the database rather than quoting a frozen count.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC7915061/

**ID 138** · `5_Environmental_and_Occupational_Cancer_Risks.mdx`

- Said: Since our 2005 review, over one-hundred epidemiological studies have been published investigating the link between environmental and/or occupational exposures and cancer, based on our MEDLINE search.
- True: I fetched the source and confirmed it word for word. Clapp, Jacobs and Loechler (2008) contains this exact sentence, where 'our 2005 review' is their own earlier paper and 'our MEDLINE search' is their own search. In the textbook it asserts that the book's authors conducted a 2005 review and a MEDLINE search, which they did not.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC2791455/

**ID 139** · `6_Cancer_Health_Disparities_and_Social_Determinants.mdx`

- Said: African Americans/Blacks (AA/Bs) have the highest incidence rates of CRC (45.7/100,000) as compared with American Indians/Alaska Natives (AI/ANs) (43.3), Non-Hispanic Whites (NHWs) (38.6), Hispanics/Latinos (34.1) and some Asian populations (30.0).
- True: Confirmed, and the rank order is the serious part. The sentence puts Black Americans first at 45.7 per 100,000 and American Indian and Alaska Native populations second at 43.3. Current ACS data reverse that: Alaska Native 88.5 per 100,000, American Indian 46.0, Black 41.7, White 35.7. The Alaska Native rate is roughly double the figure the chapter gives for the group it ranks highest, so this is not a rounding drift but a reversal that would mislead anyone using the chapter to think about where screening effort should go.
- Source: https://www.cancer.org/content/dam/cancer-org/research/cancer-facts-and-statistics/colorectal-cancer-facts-and-figures/colorectal-cancer-facts-and-figures-2023.pdf

**ID 140** · `6_Cancer_Health_Disparities_and_Social_Determinants.mdx`

- Said: Freeman's health disparities cancer model provides a framework for organizing racial and ethnic disparities in cancer research. The model is based on the premise that social setting contributes to disease outcome and considers 3 major variables, ie, poverty, culture, and social justice, and posits...
- True: A one-word error that inverts the model it describes. Freeman's 2004 paper is titled 'Poverty, Culture, and Social Injustice: Determinants of Cancer Disparities'. The chapter lists the third variable as 'social justice'. Freeman's framework is about the harm done by social injustice, so naming its opposite as the causal variable makes the sentence say that social justice determines cancer disparities. Worth fixing precisely because it is small enough to survive a read-through.
- Source: https://pubmed.ncbi.nlm.nih.gov/15061597/

**ID 142** · `6_Cancer_Health_Disparities_and_Social_Determinants.mdx`

- Said: Socioeconomic factors and physician supply are key predictors of CRC screening. Adjustment for socioeconomic determinants explained black-white disparities; further adjustment for physician supply explained Hispanic-white disparities.
- True: The finding is accurately reported, so this is not a factual correction. The issue is that a single study's result, from a Medicare population using data from around 2008, is printed as a general textbook statement with no study, population or date attached. A reader has no way to judge whether it generalises to current screening patterns, and the specificity of the claim, that one adjustment explains one disparity and a second adjustment explains another, is exactly the kind of result that needs its study named.
- Source: https://pubmed.ncbi.nlm.nih.gov/23277775/

## Editorial findings

- **ED1** GLOBOCAN version mixing in file 2
- **ED2** Unattributed verbatim text from multiple papers in file 5
- **ED3** Unreconciled 70-90% and 50-80% environmental etiology figures
- **ED4** [Pending] Disjointed framing between adjacent subsections
- **ED5** [Pending] Overlap with Chapter 2 not cross-referenced
- **ED6** [Rejected] '&lt;2-fold' encoding artifact
- **ED7** 'major genes' used without definition
- **ED8** 'can interaction with' grammatical error
- **ED9** GLOBOCAN 2024 was published in CA Cancer J Clin in 2026 (Sung et al., 76(4):e70090) and reports 20.6 million new cases and 9.8 million deaths for 2024, covering 34 cancers in 186 countries, with a projection of 34.4 million cases by 2050.
- **ED10** Seven first-person constructions survive in this file from the papers they were copied from: 'we will likely never know' (3.5.1), 'The goal of this review is to describe' (3.5.4), 'Since our 2005 review' and 'based on our MEDLINE search'...
- **ED11** The sentence gives colorectal age-standardised incidence ranging from 112.3 per 100,000 in Belgium down to 35.8 in Iran, and mortality from 41.0 in Fiji down to 6.4 in South Korea.


---

# Chapter 4. Genetics and Genomic Instability in Cancer

20 sentence-level errors corrected · 7 flagged sentences checked and left alone · 9 editorial findings

## Errors corrected

**ID 21** · `2_DNA_Structure_and_Replication.mdx`

- Said: Eukaryotic DNA is organized into loops, which can vary from 25 to 200 base pairs long.
- True: Real error, and the pre-check's reasoning is sound. Chromatin loop domains are measured in kilobases, not base pairs: the literature puts them at tens to hundreds of kilobases, with loops and topologically associating domains spanning several to hundreds of kilobases. A unit has been dropped, so the figure is out by a factor of about a thousand.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6457944/

**ID 41** · `2_DNA_Structure_and_Replication.mdx`

- Said: Combined with the ability to discriminate against the insertion of mismatched bases, the proofreading activity of DNA polymerases is sufficient to reduce the error frequency of replication to about one mismatched base per 10⁹.
- True: This is an error the pre-check missed, because it treated the row as a domain-scope problem rather than reading it against the rest of the section. Replication fidelity is achieved by three processes in series: base selectivity, exonucleolytic proofreading, and mismatch repair of the errors that escape proofreading.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4465240/

**ID 85** · `3_Mutations_Types_and_Consequences.mdx`

- Said: Recently, growing evidence has shown that X‐linked TSGs have specific role in cancer progression and metastasis as well.
- True: The science is right, X-linked tumour suppressors do have documented roles in progression and metastasis. Two things need fixing. The sentence is a near-verbatim lift from Dakal et al. 2024 with no citation, and 'have specific role' is ungrammatical, which is itself a sign of text moved without being reread. There is also a non-ASCII hyphen in 'X-linked' here, U+2010 rather than a normal hyphen, the only one in the chapter, which is another fingerprint of pasted text.
- Source: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11141506/

**ID 110** · `3_Mutations_Types_and_Consequences.mdx`

- Said: The second tumor suppressor gene to have been identified is TP53, which is frequently inactivated in a wide variety of human cancers, including leukemias, lymphomas, sarcomas, brain tumors, and carcinomas of many tissues, including breast, colon, and lung.
- True: The history is accurate and I am not disputing it. The problem is that this sentence and the one after it are 54 words copied verbatim from Cooper's The Cell on NCBI Bookshelf, uncited, in two runs of 10 and 31 words with the TP53 figure continuing straight into ID 111. See editorial row 2 for the full extent of the copying in this file, which the sweep measured at 370 words in 15 runs from three sources.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK9894/

**ID 111** · `3_Mutations_Types_and_Consequences.mdx`

- Said: In total, mutations of TP53 may play a role in up to 50% of all cancers, making it the most common target of genetic alterations in human malignancies.
- True: The figure is right, so the pre-check's suggestion to reclassify the row out of STAT is fair: TP53 is mutated in roughly half of all human cancers and is the most commonly altered gene in cancer. But the sentence is the tail of the same 23-word verbatim run from Cooper that produced ID 110, so it needs the same citation rather than approval. Fix the two together.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK9894/

**ID 116** · `3_Mutations_Types_and_Consequences.mdx`

- Said: Retinoblastoma (RB1): RB1 gene, also called 'Governor of the Cell Cycle,' encodes the RB protein that, when hypophosphorylated, binds and inhibits E2F transcriptions factors.
- True: Copied, and the proof is a typo. StatPearls 'Tumor-Suppressor Genes' contains 'RB gene, also called Governor of the Cell Cycle, encodes the RB protein that, when hypophosphorylated, binds and inhibits E2F transcriptions factors'. The chapter reproduces it with the same error, 'transcriptions factors', changing only RB to RB1 and dropping the reference marker. A shared misspelling is not coincidence.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK532243/

**ID 119** · `3_Mutations_Types_and_Consequences.mdx`

- Said: We find that inactivation of tumor suppressors in cancer correlates frequently with destabilizing mutations preferably in the core of the protein, while enhanced activity of oncogenes is often linked to specific mutations at functional sites.
- True: The most serious instance in the chapter. These are 56 words copied verbatim from the abstract of Stehr et al., Molecular Cancer 2011, with the authors' first person intact. Under the heading 'Structural Impact of Cancer Mutations' the textbook says 'We find' and 'our results show', which asserts that the book's authors performed a structural analysis of cancer mutations that they did not perform. That is a false statement about the book, separate from the copying.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3123651/

**ID 133** · `3_Mutations_Types_and_Consequences.mdx`

- Said: Recent studies estimate the rate of mutation accumulation to range from 13 to 44 mutations per genome per year.
- True: A precise numeric range with no citation, copied from the StatPearls Carcinogenesis chapter, which itself gives no inline citation for the figure. Neither I nor the pre-check could locate 13 to 44 mutations per genome per year in any primary source. 'Recent studies estimate' is doing the work a citation should do: it signals provenance without providing any. Either name the studies or drop the range and keep the qualitative point that somatic mutations accumulate with age and exposure.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK604463/

**ID 135** · `3_Mutations_Types_and_Consequences.mdx`

- Said: The density of single-nucleotide mutations across a genome differs by nearly 4 orders of magnitude (> 10 000-fold) between cancer types with strong environmental factors and tumours with little such evidence, such as paediatric cancers.
- True: Copied verbatim from the Genomics chapter of the IARC World Cancer Report, uncited. There is also a numeric question I could not settle and am flagging rather than guessing at: the World Cancer Report attributes 'more than 10,000-fold', four orders of magnitude, to Lawrence et al., Nature 2013, but the figure usually quoted from that paper is more than 1,000-fold, one order of magnitude lower.
- Source: https://www.ncbi.nlm.nih.gov/books/NBK606519/

**ID 138** · `4_Chromosomal_Abnormalities.mdx`

- Said: Theodor Boveri first proposed that chromosomal abnormalities were a common characteristic of tumors over a century ago. Based on the observation of abnormal mitotic divisions in tumor cells, Boveri formalized the "chromosomal abnormalities hypothesis," proposing the tendency of tumor cells to...
- True: The history is right and well sourced; only the label is wrong. The literature calls this the Hansemann-Boveri hypothesis or the chromosomal theory of cancer. 'Chromosomal abnormalities hypothesis' is not an established name, and inventing a name for a well-known hypothesis makes it harder, not easier, for a student to follow the idea into the literature. The fix also lets the chapter credit von Hansemann, whose observations of abnormal mitoses Boveri was building on.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3154738/

**ID 144** · `4_Chromosomal_Abnormalities.mdx`

- Said: Philadelphia chromosome (Ph), named after the city where it was first described, was described for the first time by Nowell and Hungerford in 1960, in two patients who had lost the long arm of chromosome 22.
- True: The dates and people are right: Nowell and Hungerford described the abnormality in 1960 and Rowley showed the t(9;22) translocation in 1973 once banding improved. The detail that is wrong is what the 1960 report said. The original description was of a characteristically small or 'minute' chromosome; that it represents loss of the long arm of chromosome 22 is what the later banding work established. Writing it the other way round makes 1960 look like it already knew what 1973 discovered, which quietly removes the point of the Rowley sentence that follows.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC1934591/

**ID 151** · `4_Chromosomal_Abnormalities.mdx`

- Said: Compared with nontumorigenic but immortalized prostate epithelium, prostate tumor cell lines showed high levels of chromosomal rearrangements that led to gains of 1p, 5, 11q, 12p, 16q, and 20q and losses of 1pter, 11p, 17, 20p, 21, 22, and Y.
- True: A 59-word verbatim run from the abstract of Phillips et al., Cancer Research 2001, uncited. The science is accurate, but as printed the chapter reports a specific 2001 microarray experiment, down to the array size and the list of gained and lost arms, as though it were a general statement about prostate cancer. A reader has no way to know it is one study on cell lines from 2001, which matters because cell line karyotypes are not a safe guide to primary tumours. Together with ID 153 the two runs total 132 words.
- Source: https://pubmed.ncbi.nlm.nih.gov/11719443/

**ID 153** · `4_Chromosomal_Abnormalities.mdx`

- Said: However, of these genes, very few (e.g., 5 of 101 genes on chromosome 11q), and in some instances only two genes (MMP-9 and PROCR on chromosome 20q), were overexpressed by > or =1.7-fold when scored individually.
- True: The second half of the same 132-word lift from the Phillips 2001 abstract, a 73-word run. 'However, of these genes' has no antecedent once the sentence is read on its own, because the clause it refers back to belongs to the source abstract rather than to the chapter. Fixing ID 151 and this row together restores both the attribution and the logic.
- Source: https://pubmed.ncbi.nlm.nih.gov/11719443/

**ID 217** · `5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx`

- Said: One of the best characterized of these is xeroderma pigmentosum, which results from a mutation in any one of several genes for proteins involved in nucleotide excision repair.
- True: The biology is right: xeroderma pigmentosum arises from mutations in any of several nucleotide excision repair genes, and nucleotide excision repair is the pathway that removes UV photoproducts. 'Cyclobutyl dimers' is the problem. The lesion is a cyclobutane pyrimidine dimer, usually written CPD, and 'cyclobutyl' names a substituent group rather than the dimer. In a chapter a student will use to look terms up, a nonstandard name for a standard lesion is worth correcting.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8228863/

**ID 218** · `5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx`

- Said: The 2015 Nobel Prize in Chemistry was awarded to Tomas Lindahl and Aziz Sancar for their groundbreaking research on fundamental DNA repair mechanisms, including mismatch repair, base excision repair, and nucleotide excision repair.
- True: The most serious factual error in the chapter, and the pre-check is exactly right. The 2015 Nobel Prize in Chemistry was awarded jointly, one third each, to Tomas Lindahl, Paul Modrich and Aziz Sancar 'for mechanistic studies of DNA repair'. Lindahl's work was on base excision repair, Modrich's on mismatch repair, Sancar's on nucleotide excision repair. The chapter omits Modrich entirely and hands his mismatch repair work to the other two. It names three pathways and two people, which is how the error survived: the sentence looks complete.
- Source: https://www.nobelprize.org/prizes/chemistry/2015/press-release/

**ID 220** · `5_DNA_Repair_Mechanisms_and_Their_Failure_in_Cancer.mdx`

- Said: There are over 100 different types of DNA repair enzymes in every cell in our body, keeping constant vigil over the sacred genetic code.
- True: The count is not the issue; over 100 repair enzymes is a commonly cited and defensible figure. 'Keeping constant vigil over the sacred genetic code' is the issue. That is devotional language in a textbook, it makes no claim a reader can check, and it reads as rhetoric carried in from a popular source. The sentence says something true and then undercuts it.

**ID 237** · `6_Genomic_Instability.mdx`

- Said: In patients with hereditary nonpolyposis colorectal cancer, or HNPCC, the cancer cells in the tumors that develop are unusual, examination of their chromosomes reveals a normal (or almost normal) karyotype.
- True: The contrast the passage draws is real and important: Lynch syndrome tumours are microsatellite-unstable but near-diploid, whereas most sporadic colorectal tumours are chromosomally unstable and aneuploid. What it lacks is any source for the specific claim that non-HNPCC colorectal tumours carry a total of 55 to 70 or more chromosomes. That is a precise cytogenetic figure given with no citation in a chapter where several neighbouring passages have turned out to be uncited lifts, which is reason enough to ask where it came from.
- Source: https://www.cancer.org/cancer/types/colon-rectal-cancer/causes-risks-prevention/risk-factors.html

**ID 253** · `6_Genomic_Instability.mdx`

- Said: In addition to the leukemogenic effect, evidence suggests that BCR-ABL1 oncogene independently leads to genomic instability. Studies have shown that primary or acquired resistance to treatment as well as relapse, can be attributed to different mutations.
- True: The science checks out across four sources, so this is a precision fix rather than a correction. 'Rearrangements in the BCR gene can help in the prediction of response to therapy' will read to a student as additional chromosomal rearrangements beyond the Philadelphia translocation. What the literature actually means is variation in the BCR-ABL1 breakpoint and resulting transcript type, principally e13a2 versus e14a2, which does associate with response to tyrosine kinase inhibitors. Saying so costs a clause and removes the ambiguity.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5505321/

**ID 176** · ``

- Said: Philadelphia chromosome is the hallmark of chronic myeloid leukemia (CML) along with some other leukemias including acute lymphoblastic leukemia (ALL), acute myeloid leukemia (AML), chronic neutrophilic leukemia (CNL), and mixed phenotype acute leukemia (MPAL).
- True: The sanity check is right and the reasoning is sound. Chronic neutrophilic leukaemia is by definition a BCR-ABL1-negative myeloproliferative neoplasm, driven by CSF3R mutations, usually with SETBP1, ASXL1 or TET2. A Philadelphia-positive case presenting with neutrophilia is a recognised diagnostic pitfall that is reclassified as chronic myeloid leukaemia, so a Ph-positive CNL does not exist as an entity. The other three in the list, Ph-positive ALL, AML and mixed phenotype acute leukaemia, are all real. Removing CNL is the whole fix.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC7296009/

**ID 206** · ``

- Said: Mismatch repair is a type of correcting mechanism that fixes mistakes in DNA after replication or transcription that remain uncorrected by the exonuclease function of DNA polymerase, specifically bases that incorrectly match with the wrong base on the complementary strand.
- True: Also right. Mismatch repair is post-replicative: it corrects base-base mismatches and insertion-deletion loops that escape the polymerase's proofreading exonuclease during replication. It has nothing to do with transcription errors, which are not a substrate for it. The pathway that does interact with transcription, transcription-coupled repair, is a branch of nucleotide excision repair and deals with transcription-blocking lesions rather than mismatches. Deleting 'or transcription' fixes it.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4465240/

## Flagged but correct, left unchanged

- **ID 14** The two strands are held together by hydrogen bonds between complementary base pairs: adenine pairs with thymine through two hydrogen bonds, and... Checked and correct.
- **ID 17** The entire structure is called a nucleosome, each of which includes an octamer of histone proteins and 146 to 147 base pairs of DNA. Checked and correct.
- **ID 25** Eukaryotes have multiple origins of replication whereas prokaryotes have one. Checked and correct.
- **ID 36** The accuracy of DNA replication is critical to cell reproduction, and estimates of mutation rates for a variety of genes indicate that the frequency... Checked and correct.
- **ID 142** Notably, approximately 90% of cancers have lost or gained at least one chromosome. Checked and correct.
- **ID 164** Chromosome 1 abnormalities are present in most breast carcinomas. Checked and correct.
- **ID 214** Mutations in at least 30 DNA-repair-associated genes have been linked to increased cancer susceptibility or premature aging. Checked and correct.

## Editorial findings

- **ED1** Unattributed verbatim text from multiple sources in file 3
- **ED2** Unattributed verbatim text from Phillips et al. 2001 in file 4
- **ED3** Ph-positive chronic neutrophilic leukaemia does not exist
- **ED4** 'Governor of the Cell Cycle' is a thinly attested nickname
- **ED5** 'chromosomal abnormalities hypothesis' is not the established name
- **ED6** [Pending] 'approximately 90% of cancers' aneuploid overstates precision
- **ED7** Mismatch repair does not correct transcription errors
- **ED8** Section 4.2.3 opens by stating that replication errors occur at only one incorrect base per 10^9 to 10^10 nucleotides, which is the overall fidelity achieved by base selectivity, proofreading and mismatch repair acting in series.
- **ED9** Under the heading 'Structural Impact of Cancer Mutations' the chapter reads 'We find that inactivation of tumor suppressors ... Furthermore, our results show that ...'.
- **ED10** The chapter names two of the three 2015 Nobel laureates in Chemistry and three pathways, attributing mismatch repair to Lindahl and Sancar.
---

# Pre-verified claims

Every claim the video can make, with its source. If a line in the script is not on this
list and not in a chapter section above, it is not verified and should not be said.

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | Three chapters completed this week: 29, 3 and 4 | TRUE | Review record, PR on `text-edits` |
| 2 | 77 corrections applied across 15 files | TRUE | 21 + 36 + 20, one commit per subsection |
| 3 | 15 broken characters repaired in Chapter 29 | TRUE | Byte-level count, 3 of its 5 files |
| 4 | At least 1,375 words copied verbatim from at least 12 uncited sources | TRUE | 10-word shingle sweep, 218 + 655 + 502 |
| 5 | The 1906 Act is the Pure Food and Drugs Act, not the FDCA | TRUE | FDA history |
| 6 | The agency was not named the Food and Drug Administration until 1930 | TRUE | FDA history |
| 7 | The FDCA is 1938 and followed the Elixir Sulfanilamide deaths | TRUE | FDA history |
| 8 | 175 words in Chapter 29 are copied from the IOM 2011 National Cancer Policy Summit | TRUE | Shingle sweep against the report, 5 runs |
| 9 | The FDA's two oncology divisions became three in a 2019 reorganization | TRUE | Office of Oncologic Diseases structure |
| 10 | An IND takes effect 30 days after the FDA receives it unless placed on clinical hold | TRUE | 21 CFR 312.40 |
| 11 | None of Chapter 29's three expanded access tiers matched the regulation | TRUE | 21 CFR 312.305, 312.310, 312.315, 312.320 |
| 12 | Chapter 3 announced GLOBOCAN 2022 while using four editions, one built on 2002 data | TRUE | Shingle sweep, 2018 / 2020 / 2022 / IOM 2007 |
| 13 | GLOBOCAN 2024 is the current edition | TRUE | Sung et al., CA Cancer J Clin 2026;76(4):e70090 |
| 14 | GLOBOCAN 2024: 20.6 million new cases and 9.8 million deaths in 2024 | TRUE | Same paper, abstract |
| 15 | GLOBOCAN 2024 projects 34.4 million new cases by 2050, up 67% | TRUE | Same paper, abstract |
| 16 | Chapter 3 said "based on our MEDLINE search" in the textbook's own voice | TRUE | Chapter text, file 5 |
| 17 | Six first-person constructions survived into that one file | TRUE | Read in full, counted |
| 18 | IARC currently classifies 135 agents in Group 1 | TRUE | IARC MonDO database |
| 19 | The 2015 Nobel Prize in Chemistry was shared by Lindahl, Modrich and Sancar | TRUE | nobelprize.org |
| 20 | Modrich won it for mismatch repair | TRUE | nobelprize.org |
| 21 | Proofreading reaches roughly one error in 10⁷, not 10⁹ | TRUE | PMC4465240 |
| 22 | Mismatch repair supplies roughly a further thousandfold of fidelity | TRUE | Nobel committee summary of Modrich's work |
| 23 | Chromatin loop domains are measured in kilobases, not base pairs | TRUE | Chromosome architecture literature |
| 24 | The Philadelphia chromosome is not a feature of chronic neutrophilic leukemia | TRUE | CNL is CSF3R-driven |
| 25 | Nowell and Hungerford described a minute chromosome of unknown origin in 1960 | TRUE | Cytogenetics history |
| 26 | Rowley identified the 9;22 translocation in 1973 | TRUE | Cytogenetics history |
| 27 | Seven flagged sentences in Chapter 4 were correct and approved unchanged | TRUE | Review record, IDs 14, 17, 25, 36, 142, 164, 214 |
| 28 | Each chapter goes through four verification passes | TRUE | Workflow |
| 29 | 22 of the book's 38 chapters are now reviewed | TRUE | Running total |

## Arithmetic the video can state

- 21 + 36 + 20 = 77 corrections. Checked.
- 218 + 655 + 502 = 1,375 copied words. Checked.
- 2 + 6 + 4 = 12 measured sources. Checked, and it is a floor.
- 22 of 38 chapters = 58 percent of the book. Checked.
- Chapter 29's encoding: 5 + 5 + 5 = 15 across three files. Checked.

---

# Do not claim

Read this before writing the script. These are lines that would be wrong, overstated, or
not mine to make.

**Do not say 77 sentences were wrong.** 77 is the number of text changes made. Some
changes rewrote a paragraph, some fixed a heading, some inserted missing regulatory
criteria. The count of distinct sentences corrected is lower.

**Do not convert the figures into percentages of a chapter.** The workbook has more rows
than sentences, because one sentence gets a row for each source checked against it.
"40 of 88" is rows, not sentences, and dividing them produces a meaningless number.

**Do not say the textbook is plagiarised, or use the word plagiarism.** What is
measured is verbatim uncited text. Say copied, or uncited, or unattributed. The
distinction matters and the measured claim is strong enough without the loaded word.

**Do not name or blame any person.** No author, editor or team member is named as
responsible for any error, and the book was AI-generated in the first place. The subject
is the text, never a person.

**Do not say the corrections are live.** The pull request is open and waiting on review.
Nothing reaches the site until it is merged.

**Do not treat a flag as a finding.** Seven flagged sentences in Chapter 4 were correct.
The automated pass was restricted to cancer-statistics websites, which cannot verify
molecular biology, so it flagged correct text as unverifiable. Approving those is part of
the result, not a gap in it.

**Do not give medical advice, or imply any of this changes patient care.** This is a
review of a textbook's accuracy.

**Do not say Chapter 29's "tumour" spelling was fixed.** It was deliberately left. The
spelling appears 118 times across 18 chapters, so it needs one book-wide pass rather than
two isolated fixes, and that is a decision for the project manager.

**Do not present the Pivotal Trials heading as corrected.** It is on hold, because
changing it would renumber two sections.

**Do not claim a figure from a source I could not open.** On Chapter 3 I nearly published
a "five- to six-fold" colorectal variation taken from a report summary I had never read.
The fourth pass caught it and it was removed. If a number is not in this document, it did
not survive verification.

---

# If the video wants the honest moment

Every one of these reels is better when it includes something that went wrong on my side,
and this week has a real one.

Eleven of the corrections I had written were right as corrections and still could not be
pasted in as they stood. They were written as whole replacement paragraphs while the
flagged sentence was only part of the paragraph, so applying them literally would have
duplicated the surrounding sentences. Two carried their own bullet marker into a line
that already had one. Two ended with a note addressed to the editor, in brackets, which
would have been printed in the textbook as though it were part of the chapter.

One of those was not cosmetic. In Chapter 3, the row about the 415-carcinogen figure was
raised partly because the sentence after it read "we will likely never know", which is
the copied paper's voice. Replacing only the flagged sentence would have left the "we"
standing, inside the edit that existed to remove it.

The point for the video: the fact-check being right is not the same as the fix being
right. Finding the error is the first half of the job.

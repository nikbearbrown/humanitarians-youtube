# Video content brief: Chapters 22, 24 and 34 to 38

The verified source material behind this week's one-page sheet, talking notes and project
update video. Every row below carries a reviewer decision of Needs Revision, the comment
that justifies it, and the source or sources I used. These are the rows as they were filed
in the REVIEWED workbooks, not a summary of them.

Counts: 188 rows needing a change across seven chapters, applied as 160 text edits in 40
commits across 41 content files in `Medhavy/medhavi-cancer` PR #58, which is open.

## Chapter 22. Radiation Therapy

30 rows needing a change.

### Main row 4

The 16 percent is not invented, but it is undated, unattributed and low, and the pre-check's objection to it is itself wrong. The pre-check says the figure is contradicted by an estimate of 40 percent and that no source states 16 percent. Both halves of that need correcting. The 40 percent figure is the proportion of CURED patients in whom radiotherapy contributed, not the proportion of all cancer cases, so it is not a competing value for this sentence at all; and 16 percent does appear in print, in the StatPearls entry on adverse effects of radiation therapy, which is a tertiary source with no primary citation behind the number. The denominator the chapter is using is the right one, so the question is only what the correct value is. The best patient-level evidence is the FORTY project, Mee and colleagues in the British Journal of Radiology 2023, which followed 1,029,569 English patients diagnosed between 2009 and 2013. It reports cancer-specific five-year survival of 52 percent, and that radiotherapy was delivered to 39 percent of those five-year survivors. Multiplying those gives about 20 percent of all patients, not 16. FORTY also says in terms that the long-standing 40 percent estimate is old and warrants review, so the chapter should carry the modern figure with its source and its date rather than an unsourced round number. Separately, the clause 'approximately 50% of all cancer patients receive radiation therapy' is sound, but it sits two sentences away from 'nearly 40% of patients worldwide' in the same paragraph, which is an internal contradiction: see main ID 5.

**Replacement filed.**

> Radiation therapy now plays a central role in the curative and palliative management of cancer across virtually every organ system. Approximately 50% of all cancer patients receive radiation therapy at some point during their care. In the FORTY project's analysis of more than one million English patients diagnosed between 2009 and 2013, radiotherapy was delivered to 39% of those who survived five years, and five-year cancer-specific survival was 52%, so radiotherapy contributed to the cure of roughly one in five of all patients treated, a therapeutic contribution second only to surgery among local treatment modalities.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC10646636/

### Main row 5

Two separate problems, and only one of them is the one the pre-check raised. The pre-check could not confirm the 5 percent and 40 percent figures on an approved statistics domain and so marked the row unverified. The 5 percent figure is real and citable: ASCO's Global Radiotherapy white paper, published in JCO Global Oncology in 2021, states that radiotherapy accounts for roughly 5 percent of the total cancer care budget, and the same figure is carried by the UICC. Its exact words are that radiotherapy 'only consumes roughly 5% of the total cancer care budget and about 0%-5% of the total health care budget'. It is a rough benchmark rather than a precise one, since country-level estimates range from about 4 percent to 12 percent, but it is defensible if attributed. The real defect is the second figure. 'Nearly 40% of patients worldwide' contradicts the sentence immediately before it in the same paragraph, which says approximately 50 percent of all cancer patients receive radiation therapy. The chapter gives two different utilisation rates two sentences apart, and the same pair reappears in the Summary at main ID 277. The 50 percent figure is the one supported by the literature, and the same ASCO white paper settles it in the same breath: 'There is ample evidence that roughly half of all patients diagnosed with cancer require at least one course of radiotherapy during their disease history.' So the 40 percent clause is the one to go. It looks as though a figure about radiotherapy's share of cured patients has been reused as if it were a utilisation rate.

**Replacement filed.**

> Radiation therapy is also among the most cost-effective cancer treatments, accounting for roughly 5% of the total cancer care budget, by ASCO's 2021 estimate, while forming a significant component of treatment for about half of all cancer patients.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8457786/, http://web.archive.org/web/20260611162740/https://www.cancer.org/cancer/managing-cancer/treatment-types/radiation.html

### Main row 28

The relationship is real and the direction is right, but the sentence puts it in a context where it does not belong. This is the Sparrow interphase chromosome volume relationship, set out in Baetcke, Sparrow, Nauman and Schwemmer, 'The relationship of DNA content to nuclear and chromosome volumes and to radiosensitivity (LD50)', PNAS 1967. Larger interphase chromosome volume does go with greater radiosensitivity, so the chapter is not wrong about the direction, and the pre-check's second evidence row only marked it unverified because the PMC copy is a scanned article whose text cannot be fetched, which is a retrieval problem and not a contradiction. What the sentence gets wrong is scope. That relationship was established by comparing whole species against one another, largely higher plants, using LD50 as the endpoint. It is an interspecies regularity, not a factor that explains why one human tissue is more radiosensitive than another. Here it is printed in a list headed 'Factors Affecting Radiosensitivity', immediately after a sentence about proliferation rate and immediately before cell cycle phase and oxygenation, both of which genuinely do vary between human tissues and tumors. A reader works through that list and takes chromosome volume to be a fourth clinical determinant of the same kind. It is not, and no clinical decision rests on it. Keep it, but say what it is.

**Replacement filed.**

> Tissues that undergo rapid cell growth and mitosis under normal conditions are most sensitive to radiation effects, while tissues with little cell growth (such as central nervous system, adrenal, and connective tissues) are more resistant. Across species, radiosensitivity also correlates with interphase chromosome volume, organisms with larger chromosomal material volumes being more radiosensitive, a classical relationship established by Sparrow and colleagues that describes variation between species rather than between human tissues.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC335668/

### Main row 170

The figure was right once and is no longer, and the sentence gives no year, so there is nothing to tell the reader when it was right. The 2025 clinical white paper from the Hadrontherapy for Life symposium, Thariat and colleagues in the International Journal of Particle Therapy, states that as of 2025, 17 centers are operational or in advanced stages of development worldwide, and that more than 50,000 patients have been treated with carbon ion radiotherapy to date. Approximately 13 was a fair count for roughly 2019 to 2023. Note that 17 is not a count of operating centers alone: it includes facilities in advanced development, and the white paper points at the PTCOG facilities directory as its source. I could not read the PTCOG directory directly to separate the two, as the site returned a 503 on repeated attempts, so the honest correction is to give the white paper's number in the white paper's own terms, with the year attached, rather than to assert a bare operating count I cannot stand behind. The substantive point of the sentence, that cost limits global availability, is unaffected.

**Replacement filed.**

> - Cost and accessibility: Building and maintaining carbon ion facilities is substantially more expensive than photon or proton centers, limiting global availability to 17 centers operational or in advanced development worldwide as of 2025

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC12774709/

### Main row 186

The sentence claims a survival benefit as settled fact, and the trial it rests on did not show one. It also needs saying that the paper cited against this row is not the paper the row is about: PMC12316828 is a Charite single-center study of lutetium-177 DOTATOC, a different compound, not the NETTER-1 report of DOTATATE. The trial that matters is NETTER-1, and its prespecified final overall survival analysis, Strosberg and colleagues in Lancet Oncology 2021, states the result plainly: 'The secondary endpoint of overall survival was not met.' Median overall survival was 48.0 months (95 percent CI 37.4 to 55.2) with Lu-177 DOTATATE against 36.3 months (25.9 to 51.7) with high-dose long-acting octreotide, hazard ratio 0.84 (0.60 to 1.17), two-sided p = 0.30, at a median follow-up of about 76 months. The authors add that the 11.7-month difference might be considered clinically relevant, which is a careful statement precisely because the trial did not establish it. What NETTER-1 did establish, in its primary analysis, is a large and significant progression-free survival benefit, along with symptom control and quality of life. So the chapter is right about PRRT's value and wrong about which endpoint carries it. Saying 'survival benefit' without qualification tells a reader that an overall survival advantage is proven, and a reader who checks will find the opposite sentence in the trial report.

**Replacement filed.**

> Peptide receptor radionuclide therapy (PRRT) using lutetium-177 (Lu-177) conjugated to somatostatin analogs (Lu-177 DOTATATE) targets somatostatin receptors overexpressed on neuroendocrine tumors, providing symptomatic control and a substantial progression-free survival benefit in progressive metastatic disease; in the NETTER-1 trial the prespecified final analysis of overall survival did not reach statistical significance (48.0 versus 36.3 months, HR 0.84, p = 0.30).

**Sources.** https://pubmed.ncbi.nlm.nih.gov/34793718/, https://pubmed.ncbi.nlm.nih.gov/28076709/

### Main row 187

Listing this under 'Emerging Applications' is wrong, and it is more wrong than the pre-check says. Lutetium Lu 177 vipivotide tetraxetan, marketed as Pluvicto, was approved by the FDA in March 2022 for PSMA-positive metastatic castration-resistant prostate cancer after an androgen receptor pathway inhibitor and taxane chemotherapy, and the indication was expanded in March 2025 to patients considered appropriate to delay taxane chemotherapy. The current prescribing information goes further still: it now carries two indications, one in metastatic androgen pathway modulation-naive or -sensitive disease in combination with an ARPI, and one in metastatic androgen pathway modulation-resistant disease. So the drug is not only approved, it has moved into the hormone-sensitive setting, which is the opposite end of the disease course from where an emerging therapy would sit. Two consequences for the chapter. The bullet has to move out of 'Emerging Applications' and be described as approved, with the setting named. And the chapter's phrase 'metastatic castration-resistant prostate cancer' is now behind the label's own terminology, which has shifted to androgen pathway modulation-resistant; the older phrase is still widely understood, so it can stay, but it should not be the only thing the bullet says. See Editorial finding 5, which raises the same categorisation problem.

**Replacement filed.**

> - **Prostate-specific membrane antigen (PSMA) therapy**: Lu-177 PSMA-617 (Pluvicto), FDA approved since March 2022 for PSMA-positive metastatic castration-resistant prostate cancer and, since 2025, in the hormone-sensitive setting in combination with an androgen receptor pathway inhibitor

**Sources.** https://www.fda.gov/drugs/resources-information-approved-drugs/fda-expands-pluvictos-metastatic-castration-resistant-prostate-cancer-indication, https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=215833

### Main row 229

The range is too wide at the top, too high at the bottom, and carries the word 'currently' with no date behind it. The largest prospective series available is Westerhoff and colleagues in Clinical and Translational Radiation Oncology 2025, covering 4,942 fractions in 645 patients on a 1.5 T MR-Linac. Mean total treatment time was 15 minutes (SD 2) for prostate cancer on the adapt-to-position workflow and 39 (SD 7) for the same site on adapt-to-shape, with 34 (SD 8) for pelvic nodal metastases, 41 (SD 11) for abdominal nodal metastases and 40 (SD 7) for rectal cancer. All adapt-to-position prostate fractions were delivered within 30 minutes and 68 percent within 15. Across the adapt-to-shape groups, 95 to 99 percent of fractions were within 60 minutes and 73 to 89 percent within 45. The same paper notes that the early feasibility studies, which is where a 45 to 70 minute impression comes from, reported 45 to 60 minutes. So 30 to 70 minutes describes the state of the field some years ago rather than now, and it misses the fast non-adaptive workflow entirely at the lower end. The surrounding argument, that automation is what makes adaptive radiotherapy deliverable at scale, is sound and is if anything strengthened by the newer numbers.

**Replacement filed.**

> Widespread implementation of adaptive radiotherapy, including MR-guided approaches, depends on automation to keep on-table time manageable. In a prospective series of 4,942 fractions on a 1.5 T MR-Linac, mean total treatment time ranged from 15 minutes for a virtual couch shift workflow in prostate cancer to 41 minutes for online adaptive treatment of abdominal nodal metastases, with 95% to 99% of adaptive fractions delivered within 60 minutes.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11759539/

### Main row 247

Far too low. The pre-check marked the row unverified because no approved statistics domain carries a trismus incidence, which is true but leaves the figure standing, and the figure does not survive contact with the literature. Watters and colleagues, in Head and Neck 2019, pooled 15 studies covering 2,786 patients with head and neck cancer treated with surgery, radiotherapy and chemotherapy alone or in combination, defining trismus as maximum mouth opening of 35 mm or less. Weighted average prevalence rose from 17.3 percent at baseline (95 percent CI 10.8 to 26.5) to a peak of 44.1 percent at six months (36.7 to 51.8), fell to 32.1 percent at twelve months (27.2 to 37.4), and was still averaging 32.6 percent at three to ten years (22.0 to 45.3). Every one of those is several times the chapter's 5 to 10 percent. Two caveats that the replacement should carry rather than hide: that pooled figure is for head and neck cancer treatment generally, not radiotherapy in isolation, and a meta-analysis by Borges and colleagues in 2024 found that adding chemotherapy to radiotherapy more than doubles the odds of trismus (OR 2.55, 95 percent CI 1.53 to 4.23), so the rate is treatment-dependent. Technique matters too, which is where the 5 to 10 percent probably comes from: modern IMRT series report far lower rates than older three-dimensional conformal series. The honest fix is to give the pooled long-term figure with its source rather than a flat number that is wrong under every technique.

**Replacement filed.**

> Late complications include alopecia, telangiectasia, fibrosis of masticator muscles resulting in trismus, alterations in taste sensations, and dysphagia. In a meta-analysis of 2,786 patients treated for head and neck cancer, trismus was present in 44.1% at six months and still in about a third at three to ten years, with rates higher after chemoradiotherapy than after radiotherapy alone and lower with intensity-modulated techniques.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/31215723/

### Main row 248

The list names agents the current guideline cannot support and leaves out the two it actually recommends. The reference standard here is the MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy, Elad and colleagues in Cancer 2020, built from 1,197 publications. For oral mucositis in head and neck radiotherapy the panel recommends benzydamine mouthwash for prevention at moderate dose (under 50 Gy), suggests it for patients receiving chemoradiation, and recommends intraoral photobiomodulation using low-level laser therapy for prevention in both settings. Neither appears anywhere in the chapter's management sentence. Of the three agents the chapter does name beyond basic care, doxepin is the problem: the 2014 guideline carried a suggestion in favor of doxepin mouthwash, and the 2020 update withdrew it, moving it to 'no guideline possible' because of the stringent criteria and the mixed study populations in the relevant trials. Mucoadhesive hydrogel was reviewed in the same section and likewise did not yield a guideline. For pain, what the panel does suggest in this setting is topical morphine 0.2 percent mouthwash for mucositis-associated pain in head and neck patients receiving chemoradiation. The antacid and diphenhydramine mouthwash is a reasonable thing to mention, since NCCN patient materials describe that combination, but it is a comfort measure with no guideline recommendation behind it, not a peer of the two interventions the chapter omits. As written, a reader taking this list as guidance would skip both recommended interventions and reach first for one that was withdrawn.

**Replacement filed.**

> Management of severe mucositis includes scrupulous oral hygiene, dietary modification, and analgesia. The MASCC/ISOO guidelines recommend benzydamine mouthwash for prevention in patients receiving moderate-dose head and neck radiotherapy and intraoral photobiomodulation (low-level laser therapy) for prevention during radiotherapy and chemoradiation, and suggest topical morphine 0.2% mouthwash for mucositis-associated pain during chemoradiation. Systemic opioid analgesia and enteral tube feeding are used in severe cases.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC7540329/

### Main row 250

One of the three components is recommended against by the relevant guideline, in this exact patient group. The MASCC/ISOO 2020 guidelines state that the panel suggests chlorhexidine not be used in the prevention of oral mucositis in patients undergoing head and neck radiotherapy. The chapter's sentence is about xerostomia and dental care rather than mucositis, so this is not a direct contradiction, but it recommends chlorhexidine rinses without qualification to the same population in the paragraph immediately after the mucositis paragraph, and a reader will not draw the distinction. Chlorhexidine also stains teeth and alters taste with prolonged use, which matters in a group already living with taste disturbance. Fluoride and structured dental follow-up are the parts that carry the weight here and are standard: pre-treatment dental assessment and lifelong fluoride are long-established in preventing radiation caries and reducing osteoradionecrosis risk, and the pre-check was right that this is well-established practice even though it could not find a single approved-domain page stating the combination. The fix is to keep fluoride and dental follow-up, add the pre-treatment dental evaluation that the sentence currently skips, and drop the unqualified chlorhexidine recommendation.

**Replacement filed.**

> Management includes pre-treatment dental evaluation, appropriate oral hygiene, daily topical fluoride, saliva substitutes or stimulants for symptom relief, and lifelong dental follow-up to reduce the risk of radiation caries and osteoradionecrosis.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC7540329/

### Main row 258

One item on this list has been tested in a randomized trial against placebo and failed, and it is still printed as treatment. Hamilton and colleagues, in Radiotherapy and Oncology 2020, ran a phase 3 double-blind randomized placebo-controlled trial of cranberry capsules in prostate cancer patients with acute non-hemorrhagic radiation cystitis; the title states the result, that cranberry capsules are not superior to placebo. Cranberry's reputation comes from urinary tract infection prophylaxis, which is a different condition with a different mechanism, and it has been carried across into radiation cystitis without evidence. Hyperbaric oxygen, by contrast, is the best-supported item on the list and the chapter is right to include it: RICH-ART, Oscarsson and colleagues in Lancet Oncology 2019, is a randomized controlled phase 2-3 trial of hyperbaric oxygen for radiation-induced cystitis, and a 2024 systematic review supports it for the hemorrhagic form. The pre-check marked this row unverified on the grounds that PMC is not an approved domain for the guideline category, which is a rule about where it was allowed to look rather than a finding about the claim; the underlying evidence is there. Pain management, anticholinergics and antispasmodics and surgery for late complications are all standard. So the single change needed is to remove cranberry juice.

**Replacement filed.**

> Treatment is symptomatic with pain management, anticholinergics or antispasmodics, and, for hemorrhagic radiation cystitis, hyperbaric oxygen therapy, with surgical intervention reserved for refractory late complications.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/32413530/, https://pubmed.ncbi.nlm.nih.gov/31537473/

### Main row 261

This overstates the radiation-attributable risk by roughly an order of magnitude, because it attaches the whole second-cancer rate to radiotherapy. The sentence says radiation induces secondary malignancies with an absolute risk of 0.2 to 1 percent per year. The definitive quantification is Berrington de Gonzalez and colleagues in Lancet Oncology 2011, who analyzed 647,672 five-year survivors in nine SEER registries across the 15 cancer sites routinely treated with radiotherapy, followed for a mean of 12 years. 60,271 of them, 9 percent, developed a second solid cancer. Of those, the authors estimated 3,266 (95 percent CI 2,862 to 3,670) were attributable to radiotherapy: 8 percent of the total, or five excess cancers per 1,000 patients treated by 15 years after diagnosis. Five per thousand over 15 years is about 0.03 percent per year, not 0.2 to 1 percent. Their own conclusion is that a relatively small proportion of second cancers are related to radiotherapy and most are due to other factors such as lifestyle or genetics, which is the opposite of the impression the chapter's sentence leaves. The 0.2 to 1 percent range is in the right neighbourhood for the total incidence of second cancers in survivors from all causes, which is probably where it came from, so this reads as a figure that has lost its denominator somewhere. The bimodal timing in the second half of the sentence is sound and well supported by cancer.org. The same figure is restated in the Summary at main ID 286 and both should move together.

**Replacement filed.**

> Second malignancies in cancer survivors arise from many causes, and only a minority are attributable to radiotherapy: in a SEER cohort of 647,672 five-year survivors, about 8% of second solid cancers were related to radiotherapy, amounting to five excess cancers per 1,000 patients treated by 15 years after diagnosis. There is a bimodal distribution: the first peak within three years is predominantly hematological malignancies like acute leukemias, while the second peak over ten years is driven primarily by solid malignancies.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/21454129/, http://web.archive.org/web/20250906042109/https://www.cancer.org/cancer/types/hodgkin-lymphoma/after-treatment/second-cancers.html

### Main row 263

Two of the three lists hold up and the third does not. The pre-check reached the same conclusion and I agree with it, but it marked the row unverified for want of an approved-domain page rather than checking the cervical clause against the literature, so the specific defect was never named. For Hodgkin lymphoma and for breast cancer, cancer.org confirms the patterns as written. The cervical clause is the problem. The largest study of this question is Chaturvedi and colleagues in the Journal of the National Cancer Institute 2007, covering 104,760 one-year survivors of cervical cancer across 13 population-based registries in Denmark, Finland, Norway, Sweden and the United States, with more than 40 years of follow-up. Among the 52,613 treated with radiotherapy, and only among them, risk was raised at the heavily irradiated sites: colon, rectum and anus, urinary bladder, ovary, and genital sites. The chapter names bladder and rectum, which is right, and then adds leukemia and sarcomas, which that study does not identify among the radiotherapy-associated sites, while omitting colon, ovary and the genital sites, which it does. It is also worth saying what the study shows about the non-radiotherapy group, since the chapter's framing makes all of this sound like a radiation effect: risks of HPV-related and smoking-related cancers were raised in treated and untreated women alike, so a substantial part of the excess in this population is not radiation at all.

**Replacement filed.**

> Hodgkin lymphoma patients develop breast, lung, thyroid, and stomach cancers; breast cancer patients develop lung, leukemia, and opposite breast cancers; cervical cancer patients treated with radiotherapy have raised risks at the heavily irradiated sites, namely colon, rectum and anus, urinary bladder, ovary, and other genital sites.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/17971527/, http://web.archive.org/web/20250906042109/https://www.cancer.org/cancer/types/hodgkin-lymphoma/after-treatment/second-cancers.html

### Main row 274

The figures are right, the sentence is copied, and the thing it is pegged to has changed. Both halves come from Jaffray and Gospodarowicz, 'Radiation Therapy for Cancer', chapter 14 of Cancer: Disease Control Priorities, third edition, published by the World Bank in 2015. That chapter opens: 'More than 14 million new cases of cancer are diagnosed globally each year; radiation therapy (RT) has the potential to improve the rates of cure of 3.5 million people and provide palliative relief for an additional 3.5 million people.' It also contains, nearly word for word, the clause the chapter opens with: 'RT is now recognized as an essential element of an effective cancer care program throughout the world, regardless of countries' economic status.' So this is an uncited verbatim run, not a paraphrase, and it should be attributed. The substantive problem is that the two 3.5 million figures are not free-standing. The chapter's own next sentence derives them: approximately half of all cancer patients can benefit from radiotherapy, and of those, approximately half present early enough for curative intent. Half of 14 million is 7 million; half again is 3.5 million. The denominator has since moved. GLOBOCAN now puts annual incidence around 20 million, so the same arithmetic on current numbers gives about 5 million rather than 3.5 million, and the textbook's word 'annually' presents a 2015 estimate as a standing fact. Attribute it and date it, or recompute it; do not print it bare. I could only obtain the published summary of that chapter rather than its full text, so I have confirmed this one run and cannot say how much else of the passage comes from the same source.

**Replacement filed.**

> RT is now recognized as an essential element of effective cancer care programs throughout the world. On the 2015 estimate of Jaffray and Gospodarowicz in Disease Control Priorities, based on the roughly 14 million cancers then diagnosed each year, radiotherapy had the potential to improve cure rates for 3.5 million people and provide palliative relief for a further 3.5 million; on current global incidence of about 20 million cases a year, the same assumptions give roughly 5 million in each group.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26913334/

### Main row 276

Same 16 percent figure as main ID 4, restated in the Summary, and it has to move with it. See that row for the full reasoning: the denominator is right but the value is low, the FORTY project's patient-level data give about 20 percent of all patients rather than 16, and the pre-check's objection that the figure should be 40 percent is comparing against a different denominator (the proportion of cured patients, not of all cases). The second clause of this sentence, that radiotherapy provides meaningful benefit, curative or palliative, to roughly half of all cancer patients, is sound and is confirmed by cancer.org. Note that this sentence and main ID 277 immediately after it repeat the same internal contradiction as the introduction: 'roughly half of all cancer patients' here, 'nearly 40% of patients worldwide' in the next sentence.

**Replacement filed.**

> Radiation therapy occupies an indispensable position in modern cancer care, contributing to the cure of roughly one in five of all patients treated, on the FORTY project's analysis of more than one million patients, and providing meaningful benefit, curative or palliative, to roughly half of all cancer patients over the course of their disease.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC10646636/

### Main row 277

The Summary restatement of main ID 5, carrying the same internal contradiction. The sentence before it says radiotherapy benefits roughly half of all cancer patients; this one says it is a core component of treatment for nearly 40 percent of patients worldwide. Those are the same quantity given two values, one sentence apart, and the pair appears twice in the chapter. The 5 percent expenditure figure is defensible and should be attributed to ASCO's 2021 Global Radiotherapy white paper, with the caveat that national estimates range from roughly 4 to 12 percent, so 'approximately' is doing real work and should stay. The 40 percent clause should go.

**Replacement filed.**

> It achieves this at exceptional cost-effectiveness, accounting for roughly 5% of total cancer care expenditure, by ASCO's 2021 estimate, while forming a core component of treatment for about half of all cancer patients.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8457786/, http://web.archive.org/web/20260611162740/https://www.cancer.org/cancer/managing-cancer/treatment-types/radiation.html

### Main row 286

The Summary restatement of main ID 261, and it carries the same error: the whole second-cancer rate is attributed to radiation. See that row for the full reasoning. In brief, Berrington de Gonzalez and colleagues in Lancet Oncology 2011 estimated that about 8 percent of second solid cancers in 647,672 SEER five-year survivors were attributable to radiotherapy, five excess cancers per 1,000 patients by 15 years, which is about 0.03 percent per year rather than 0.2 to 1 percent. The bimodal distribution and the recommendation for lifelong site-tailored screening are both sound; the pre-check confirmed the bimodal pattern on cancer.org and only the quantitative range fails. Because this sentence also instructs the reader to screen for life, getting the magnitude right matters more here than in the body text: an inflated annual risk is exactly the kind of figure that gets quoted back to a patient.

**Replacement filed.**

> Only a minority of second malignancies in long-term survivors are attributable to radiation: about 8% of second solid cancers in a SEER cohort of 647,672 five-year survivors, or five excess cancers per 1,000 patients by 15 years. They follow a bimodal distribution of hematologic and solid malignancies, requiring lifelong screening tailored to the primary treatment site.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/21454129/

### Main row 292

The count is stale and the word 'currently' makes that worse. The figure of 29 of 52 traces back to an IAEA directory snapshot from around 2010 that has been recirculated in review articles ever since. The current figure is on an approved domain, in the Cancer Atlas, fourth edition, chapter 37: 'In 23 LMICs with populations over 1 million, mostly in sub-Saharan Africa (78%), no active radiotherapy is available in 2024.' Its underlying source is the IAEA's DIRAC directory of radiotherapy centers, accessed August 2024. Seventy-eight percent of 23 is about 18 countries, so the chapter's 29 is roughly half as many again as the current count, and the denominator differs too, since the Atlas counts low- and middle-income countries with populations over a million rather than all sub-Saharan countries. The direction of the chapter's argument is not in doubt and the Atlas supports it in terms: access to radiotherapy remains highly inequitable. The fix is to carry the 2024 figure with its date and its exact scope rather than an undated count from fifteen years ago.

**Replacement filed.**

> Simultaneously, compact proton systems, automated planning tools, and AI-driven quality assurance platforms are beginning to address the global access crisis: as of 2024, 23 low- and middle-income countries with populations over one million, 78% of them in sub-Saharan Africa, had no active radiotherapy services at all.

**Sources.** http://web.archive.org/web/20260710205553/https://canceratlas.cancer.org/taking-action/management-and-treatment/

### AI-Only row 7

The sanity check has a point, though a mild one. The sentence makes free radical generation the mechanism by which ionizing radiation damages DNA, and the indirect pathway is only part of the story: direct ionization of the DNA backbone accounts for a substantial share of the damage, and it dominates for high linear energy transfer radiation, which is exactly what the chapter goes on to discuss when it reaches carbon ions and protons. The chapter does describe the direct pathway in the next paragraph, so this is an ordering problem rather than a false statement, but the lead sentence is the one a reader carries forward. One word fixes it.

**Replacement filed.**

> Ionizing radiation damages the genetic material in cells both by direct ionization of DNA and, predominantly at low linear energy transfer, through the generation of free radicals, which damage vital cellular components and lead to double-stranded DNA breaks (DSBs), resulting in chromosomal aberrations and rearrangements.

### AI-Only row 215

Agreed, and this is the sharpest instance of a tone problem that runs through the whole section: see Editorial finding 7. 'Dramatically improves outcomes' is an outcome claim with no outcome in it. No endpoint, no population, no magnitude, no study. The evidence base for interfraction adaptation is still largely dosimetric and feasibility work plus early-phase series, and the same section concedes as much elsewhere when it notes that the technology is confined to specialized centers and awaiting prospective validation. A sentence making a general claim of dramatic outcome improvement cannot sit alongside that concession. Say what adaptation does, which is well evidenced, rather than what it is hoped to achieve.

**Replacement filed.**

> Interfraction adaptation allows the plan to account for day-to-day changes in tumor and organ position and shape, improving target coverage and normal tissue sparing; prospective evidence that this translates into improved clinical outcomes is still being gathered.

### AI-Only row 217

Same defect as AI-Only 215 and a degree worse, because this one asserts causation: adaptation 'has improved outcomes and resulted in tumor remissions that may not have been achieved with non-adaptive approaches.' That is a comparative counterfactual claim, which requires a comparison, and none is named. The rectal cancer MR-linac literature is early-phase and feasibility work and small series; there is no randomized comparison supporting a remission advantage over non-adaptive delivery. The underlying rationale is legitimate and can be stated as rationale.

**Replacement filed.**

> Adapting treatment to the location and size of the tumor at each fraction allows dose escalation to the target while sparing surrounding tissue, which is the rationale for ongoing trials of adaptive approaches in rectal cancer; comparative outcome data against non-adaptive treatment are not yet available.

### AI-Only row 235

The quotation is garbled and what is printed is a tautology. The sanity check and Editorial finding 6 both catch it, and they are right. Harold Johns' line is a three-step chain, see then hit then cure: 'If you can't see it, you can't hit it, and if you can't hit it, you can't cure it.' The chapter replaces the middle term, giving 'if you can't cure it, you can't cure it', which says nothing and destroys the point of quoting it, since the whole force of the line is the dependency of treatment on imaging, which is precisely why it is being quoted in a section about image guidance. The attribution to Johns as a pioneer of cobalt-60 therapy is correct.

**Replacement filed.**

> As Harold Johns, pioneer of Cobalt-60 therapy, stated: "If you can't see it, you can't hit it, and if you can't hit it, you can't cure it."

### AI-Only row 264

A wording slip, and the sanity check reads it correctly. Stereotactic surgery is a neurosurgical technique that uses a frame or navigation system to reach a target in the brain; it is not a radiation delivery method and does not belong in a list of radiotherapy techniques for reducing side effects. The intended term is stereotactic radiosurgery, which pairs naturally with the SBRT that immediately follows it in the same list. Editorial finding 8 raises the same point. Left as written it puts a surgical procedure into a list a reader is using to understand radiotherapy options.

**Replacement filed.**

> Techniques to reduce side effects include stereotactic radiosurgery and SBRT for precise dose delivery, brachytherapy for localized treatment, appropriate fractionation schedules, and image-guided radiation therapy for precise targeting.

### Editorial row 1

Confirmed in the files, and I would not call it benign. The workbook describes this as a benign encoding artifact consistent with a known false-positive pattern. It is not: these sequences are literal characters in the .mdx, so they render to the reader as visible garbage where a dash, an umlaut, a bullet or a subscript should be. That is a defect in the published text, not a display quirk at our end. Counted by byte inspection with a detector rebuilt for this chapter, Chapter 22 carries 31 mojibake runs across four of its six .mdx files: 15 em dashes, one o-umlaut in Rontgen, two bullets, two subscript digits and two less-than-or-equal signs. Separately, every one of the six .mdx files and meta.json opens with a UTF-8 byte-order mark, which is not flagged anywhere in this workbook and should be stripped in the same pass; in meta.json it will break a strict JSON parser. Worth recording how the subscripts were found, because they nearly were not. The sequence for a subscript one ends in byte 0x81, which Windows-1252 leaves undefined, so a detector built on the standard cp1252 table cannot round-trip it and reports nothing. The software that produced this mojibake passes those bytes through regardless. I rebuilt the detector to do the same and re-scanned the eight chapters already corrected on this branch; all of them came back clean, so nothing previously shipped was affected. Not corrected in this round, which is fact-checking only.

### Editorial row 3

Confirmed, and the same correction to the framing applies as in Editorial finding 1: this is not a benign false positive. The em dash sequences in this file are literal characters in the source and will render as garbage. This file carries nine of the chapter's 31 runs, seven em dashes and the two less-than-or-equal signs in the dose constraint figures. The two inequality signs matter more than the dashes: a dose constraint that renders as broken characters instead of a less-than-or-equal sign is a clinical number a reader cannot act on. Handle with Editorial finding 1 in one pass across the chapter rather than file by file.

### Editorial row 5

Confirmed, and it understates the case slightly. See main ID 187 for the full detail. Lu-177 PSMA-617 has been FDA approved since March 2022, the indication was expanded in March 2025, and the current label now also covers the hormone-sensitive setting in combination with an androgen receptor pathway inhibitor. So the item is not merely past the emerging stage; it has moved earlier in the disease course than the chapter's own description of it. The bullet needs to come out from under the 'Emerging Applications' heading rather than just be reworded in place, which means the surrounding list structure has to be looked at: the other two items under that heading, radioimmunotherapy and theranostics, are reasonably placed there, so the heading itself stays and only this bullet moves. Whoever applies this should decide where it lands, which is an editorial decision about section structure rather than a fact correction.

### Editorial row 6

Confirmed, and this is the clearest defect in the chapter. The quotation as printed ends 'and if you can't cure it, you can't cure it', which is a tautology and cannot have been intended. Johns' line is a three-step chain and its whole point is the middle step: seeing enables hitting, hitting enables curing. Substituting 'cure' for 'hit' in the second clause removes the dependency the quotation exists to express, in a section specifically about image guidance, where that dependency is the argument. AI-Only ID 235 raises the same point and carries the corrected wording.

**Replacement filed.**

> As Harold Johns, pioneer of Cobalt-60 therapy, stated: "If you can't see it, you can't hit it, and if you can't hit it, you can't cure it."

### Editorial row 7

Confirmed, and it is worth separating the tone problem from the claims underneath it, because they need different treatment. The promotional register the finding lists ('The Future is Now', 'revolutionizing', 'revolutionary', 'dramatically', 'ultimate realization') is out of keeping with the rest of the chapter, which is carefully hedged, and it is inconsistent with this same section's own acknowledgement that MRI-linacs are confined to specialized centers and awaiting prospective outcome validation. That much is a style fix. But two of those phrases are not style: 'dramatically improves outcomes' and 'has improved outcomes and resulted in tumor remissions' are unsupported clinical claims, and they are carried separately as AI-Only IDs 215 and 217 with replacement wording. So this finding should be applied as a heading and register change, with the two substantive sentences corrected through those rows rather than here, to avoid two edits colliding on the same lines.

**Replacement filed.**

> Heading: "## 22.4.2 MRI-Guided Radiation Therapy". In the section's opening sentence, "revolutionizing cancer treatments by offering possibilities to adapt radiation therapy with greater precision and in real-time" becomes "offering the ability to adapt radiation therapy with greater precision and in real time". "The revolutionary capability of MRI-linacs" becomes "The defining capability of MRI-linacs". And "MRI-guided RT brings this principle to its ultimate realization." becomes "MRI-guided radiotherapy applies that principle directly, by making the target visible at the time of treatment."

### Editorial row 8

Confirmed. Stereotactic surgery is a neurosurgical targeting technique, not a radiotherapy delivery method, and it does not belong in a list of radiotherapy techniques used to reduce side effects. The intended term is stereotactic radiosurgery, which is what pairs with the SBRT immediately following it. AI-Only ID 264 raises the same defect and carries the replacement sentence; apply it once from there.

**Replacement filed.**

> Techniques to reduce side effects include stereotactic radiosurgery and SBRT for precise dose delivery, brachytherapy for localized treatment, appropriate fractionation schedules, and image-guided radiation therapy for precise targeting.

### Editorial row 9

Confirmed, with the same correction to the framing as Editorial findings 1 and 3: the workbook calls this a benign false positive and it is not. 6_Summary.mdx carries 12 of the chapter's 31 mojibake runs, all of them em dashes, which is the heaviest concentration in any single file. The summary is the part of a chapter most likely to be read on its own, so broken characters there are the most visible of the lot. Fold into the single chapter-wide encoding pass described in Editorial finding 1.

## Chapter 24. Hormonal Therapy

23 rows needing a change.

### Main row 2

Both figures are overstated, and the numbers are checkable to the case. The pre-check could not find the 35 percent and 50 percent values on an approved statistics domain and left the row unverified, noting only that the sentence is a near-verbatim match to a line in Holland-Frei Cancer Medicine. That is the right suspicion but it stops short of the answer: the aggregate is easy to compute from a primary source. Table 1 of Cancer Statistics 2026, the American Cancer Society's annual estimate published in CA: A Cancer Journal for Clinicians, gives estimated new cases for 2026 by sex, 1,094,070 in men and 1,020,780 in women. Taking the hormone-responsive tissues the chapter's own sections go on to cover, the male total is prostate 333,830 plus testis 9,810 plus male breast 2,670, which is 346,310, or 31.7 percent of male cancers, not more than 35 percent. The female total is breast 321,910 plus uterine corpus 68,270 plus ovary 21,010, which is 411,190, or 40.3 percent of female cancers, not almost 50 percent. Adding thyroid, which the chapter treats as hormone-responsive in section 24.2, raises those to 32.9 percent and 43.4 percent, still short of the stated values in both cases. The male figure is the larger error of the two. Prostate cancer on its own is 30.5 percent of male cancers, so the chapter's more than 35 percent would require the remaining hormone-responsive male sites to contribute another five points, and together they contribute one. The sentence should carry dated, sourced figures rather than round numbers inherited from an older edition.

**Replacement filed.**

> Neoplasia of hormone-responsive tissues accounts for a large share of the cancer burden in both sexes. Using the American Cancer Society's estimates for 2026, prostate, testicular and male breast cancers together make up about 32% of new cancer diagnoses in men, and breast, uterine corpus and ovarian cancers about 40% of new diagnoses in women; including thyroid cancer raises these to roughly 33% and 43% respectively.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC12798275/, https://seer.cancer.gov/statfacts/html/common.html

### Main row 35

Confirmed, and the pre-check's own source settles it. The sentence groups aromatase inhibitors and tamoxifen together as having response rates generally lower than progestins in endometrial cancer. The systematic review the pre-check cites, van Weelden and colleagues in Frontiers in Oncology 2019, which pooled sixteen studies of advanced and recurrent disease, reports progestins at 25 percent in an unselected population, aromatase inhibitors at 8 to 9 percent, and tamoxifen at 10 to 53 percent. So the claim holds for aromatase inhibitors, where the gap is large and consistent, and fails for tamoxifen, whose reported range spans and exceeds the progestin rate. The review's own conclusion goes further in the opposite direction: it recommends tamoxifen, or tamoxifen combined with a progestin, as the preferred choice for second-line hormonal therapy, with combination tamoxifen and progestin reported at 19 to 58 percent. Grouping the two drug classes under one comparative claim gives readers a misleading picture of where tamoxifen sits.

**Replacement filed.**

> Aromatase inhibitors and tamoxifen have also been investigated in endometrial cancer. In a systematic review of sixteen studies in advanced and recurrent disease, aromatase inhibitors produced response rates of only 8% to 9%, well below the rates reported for first-line progestins (25% in an unselected population in the same review), whereas reported response rates for tamoxifen ranged from 10% to 53% and for tamoxifen combined with a progestin from 19% to 58%, so tamoxifen remains a reasonable second-line hormonal option.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6513972/

### Main row 37

Confirmed, and with harder numbers than the pre-check had. The sentence names endometrioid and clear cell as the epithelial ovarian subtypes that frequently express estrogen and progesterone receptors. Clear cell carcinoma is the subtype in which those receptors are most often absent. The reference dataset is Sieh and colleagues in Lancet Oncology 2013, the Ovarian Tumor Tissue Analysis consortium study, which scored receptor status by immunohistochemistry in 2,933 women across twelve studies with central pathology review. In clear cell carcinoma, 307 of 381 tumors were estrogen receptor negative, 80.6 percent, and 334 of 363 were progesterone receptor negative, 92.0 percent, leaving only 19.4 percent and 8.0 percent positive. In endometrioid carcinoma the pattern is reversed: 76.6 percent estrogen receptor positive and 67.4 percent progesterone receptor positive. The same study found that receptor expression carried no survival association in clear cell carcinoma, while in endometrioid carcinoma both markers were strongly prognostic. The pre-check's cited source, a single-center series of 62 cases, points the same way but is far smaller; the consortium study is the one to cite. Note also that the sentence's closing clause on hormonal therapy activity in low-grade serous histology is correct and should be kept, since low-grade serous is in fact the subtype where endocrine therapy has the best supporting evidence, which makes the opening list of subtypes look like a transcription slip rather than a considered claim.

**Replacement filed.**

> Epithelial ovarian cancers vary widely in hormone receptor expression by subtype. Endometrioid carcinoma is the most consistently receptor-positive, at roughly 77% estrogen receptor positive and 67% progesterone receptor positive in the 2,933-patient Ovarian Tumor Tissue Analysis series, whereas clear cell carcinoma is largely receptor-negative in the same series, at about 81% estrogen receptor negative and 92% progesterone receptor negative. Estrogen exposure is associated with increased ovarian cancer risk, while oral contraceptive use reduces risk by suppressing ovulation. Hormonal therapies including aromatase inhibitors, tamoxifen, and progestins have demonstrated modest activity in recurrent, receptor-positive ovarian cancer, particularly in low-grade serous histology.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC4006367/

### Main row 40

The figure is real but attached to the wrong denominator, and the causal framing around it no longer matches the evidence. Two separate problems. First, the roughly three-fold figure is the overall, all-ages female-to-male incidence ratio, not a reproductive-years-specific one: Rahbari and colleagues give the SEER rates as 16.3 per 100,000 in women against 5.7 in men, a 2.9-fold difference, and GLOBOCAN 2022 gives age-standardized rates of 13.60 against 4.60 worldwide, a ratio of about 3.0. The chapter attaches that number specifically to the reproductive years, which is a denominator it does not come from. The pre-check also objected to this, but its supporting citation does not work: it points to Goodman and colleagues in the British Journal of Cancer 1992, which is a case-control study of body size and reproductive factors and reports no female-to-male incidence ratio at all, let alone one of 4.1 to 1 at ages 20 to 49. That specific figure should not be reused. Second, the sentence's premise that estrogen exposure is associated with higher incidence has weakened considerably. A 2026 review of sex differences in papillary thyroid carcinoma reports that the female excess is largely detection-driven: the ratio is highest for small, localized tumors, rising from 3.5 to 1 in 1983 to 4.39 to 1 in 2017 in SEER, while autopsy prevalence of subclinical papillary carcinoma does not differ significantly by sex, at 14.0 percent in women against 10.8 percent in men. A two-sample Mendelian randomization analysis published in Thyroid in 2025 found no strong evidence that reproductive factors or circulating sex hormone levels causally influence differentiated thyroid cancer risk. What does narrow with age is the female advantage in outcome rather than the incidence gap: in the registry data the review tabulates, the female-versus-male hazard ratio for disease-specific mortality is 0.33 below age 55 and 1.01 between 55 and 69. The sentence should keep the receptor and preclinical observations that follow it, which remain accurate, but state the incidence ratio and its interpretation correctly.

**Replacement filed.**

> Thyroid cancer incidence is roughly three to four times higher in women than in men, with global age-standardized rates in 2022 of 13.6 against 4.6 per 100,000, and the excess is largest for small, localized papillary tumors. The mechanism remains unsettled: autopsy series find similar rates of subclinical papillary carcinoma in both sexes, and a 2025 Mendelian randomization analysis found no strong evidence that reproductive factors or circulating sex hormone levels causally influence differentiated thyroid cancer risk, so differences in diagnostic intensity are now thought to account for much of the gap. Estrogen receptors are expressed in a subset of thyroid tumors, and preclinical evidence suggests estrogen promotes thyroid cell proliferation; however, hormonal therapy is not currently part of standard thyroid cancer management.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC13803204/, https://pmc.ncbi.nlm.nih.gov/articles/PMC3077966/

### Main row 47

The chapter has the compartment wrong, and the pre-check's framing of this as an unresolvable disagreement between sources overstates the uncertainty. The sentence says the response to estrogen begins in the cytoplasm, with estrogen binding to the alpha or beta estrogen receptor there. Estrogen receptors are the standard counterexample to that model. Levin and Hammes, reviewing steroid receptor localization in Nature Reviews Molecular Cell Biology in 2016, set out the classic model as a split: steroids bind receptors localized in the cytoplasm, for example the androgen receptor and the glucocorticoid receptor, or in the nucleus, for example estrogen receptor alpha and estrogen receptor beta. Their figure legend is explicit that glucocorticoid and androgen receptors sit primarily in the cytoplasm as monomers bound to heat shock proteins, while the estrogen receptor is located as monomers primarily in the nucleus, with only a small percentage HSP-bound in the cytoplasm. So the cytoplasmic account is not a simplified version of the classical model, it is the model for a different receptor family. The pre-check's confirming citation, Fuentes and Silveyra, does describe estradiol binding in the cytoplasm, so a secondary literature does carry the error, which is probably how it reached the chapter; but a receptor-localization review is the better authority on receptor localization, and treating this as a genuine two-sided dispute is not warranted. Getting the compartment right also matters downstream, because the nuclear-residency picture is what makes sense of the separate membrane-initiated pathway the chapter describes later in the same section.

**Replacement filed.**

> Unlike the androgen and glucocorticoid receptors, which reside primarily in the cytoplasm as monomers bound to heat shock proteins, the alpha and beta estrogen receptors are located primarily in the nucleus, with only a small fraction held in the cytoplasm. Estradiol diffuses across the plasma and nuclear membranes and binds receptor already resident in the nucleus, which then dimerizes and engages estrogen response elements in the promoters of target genes.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5649368/, https://pmc.ncbi.nlm.nih.gov/articles/PMC6533072/

### Main row 71

Confirmed. The dose is right and the attribution is wrong, and the two halves of the sentence belong to different guidelines covering different populations. Tamoxifen 20 mg daily for risk reduction comes from Visvanathan and colleagues, Use of Endocrine Therapy for Breast Cancer Risk Reduction: ASCO Clinical Practice Guideline Update, Journal of Clinical Oncology 2019. That guideline covers primary prevention in women who do not have breast cancer: it offers postmenopausal women at increased risk a choice of anastrozole 1 mg daily, exemestane 25 mg daily, raloxifene 60 mg daily or tamoxifen 20 mg daily, and states that tamoxifen 20 mg daily for five years remains standard of care for risk reduction in premenopausal women who are at least 35 years old and have completed childbearing. The guideline the chapter names, Adjuvant Endocrine Therapy for Women With Hormone Receptor-Positive Breast Cancer: ASCO Clinical Practice Guideline Focused Update, Burstein and colleagues, Journal of Clinical Oncology 2019, is about the duration of aromatase inhibitor therapy in women who already have a diagnosis, and recommends extended therapy to a total of ten years. It makes no prevention recommendation and specifies no tamoxifen dose. The population clause compounds the error: women who have completed chemotherapy have diagnosed cancer by definition, so they fall under the adjuvant guideline and not the risk-reduction one. Editorial finding 8 raises the same defect; apply this replacement once.

**Replacement filed.**

> ASCO's guideline on the use of endocrine therapy for breast cancer risk reduction recommends tamoxifen at 20 mg daily for five years for premenopausal women at increased risk who are at least 35 years old and have completed childbearing, and offers postmenopausal women at increased risk a choice of anastrozole, exemestane, raloxifene or tamoxifen. Risk reduction in women without breast cancer is a separate indication from adjuvant endocrine therapy after a breast cancer diagnosis, which ASCO covers in its guideline on adjuvant endocrine therapy for hormone receptor-positive disease.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/31479306/, https://pubmed.ncbi.nlm.nih.gov/30452337/

### Main row 96

Confirmed, and the pre-check's objection can be sourced properly rather than left on a guidelines portal page. The chapter states flatly that the switch strategy takes five years in total. ASCO's focused update on adjuvant endocrine therapy, Burstein and colleagues, Journal of Clinical Oncology 2019, reviewed six randomized trials of aromatase inhibitor treatment beyond five years and recommends that women with node-positive breast cancer receive extended therapy including an aromatase inhibitor for up to a total of ten years, and that many women with node-negative disease should consider extended therapy to a total of ten years based on recurrence risk. The update is clear about what extension buys and costs: no overall survival advantage, significantly lower risks of recurrence and contralateral breast cancer, a substantial share of the benefit coming from prevention of second breast cancers, more bone-related toxicity, and modest absolute risk reductions that warrant an individualized approach for lower-risk disease. So five years is the traditional floor, not the total, and the sentence as written would lead a reader to stop therapy at a point current guidance treats as a decision node. The surrounding description of the upfront and switch strategies is accurate and should stay.

**Replacement filed.**

> This anti-hormone treatment runs five years in total under the classic switch strategy, but five years is no longer the endpoint for everyone. ASCO's 2019 focused update recommends that women with node-positive disease continue extended therapy including an aromatase inhibitor to a total of ten years, and that many women with node-negative disease consider doing so based on recurrence risk, weighed against the greater bone toxicity and the absence of an overall survival advantage with extension.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/30452337/

### Main row 118

The conclusion is sound and the trial count is not in the source. The chapter rests its claim on the findings in 24 of 27 randomized trials and two large meta-analyses. The 27-trial meta-analysis is real and is the right reference: the Prostate Cancer Trialists' Collaborative Group, Lancet 2000, pooled individual data on 8,275 men from 27 randomized trials of maximal androgen blockade against castration alone. But it does not report a count of 24 trials showing no benefit. It reports a single pooled estimate across all 27: five-year survival of 25.4 percent with maximal androgen blockade against 23.6 percent with castration alone, a non-significant gain of 1.8 percent, standard error 1.3, logrank 2p equals 0.11. Its own interpretation is that the addition of a nonsteroidal antiandrogen improved five-year survival by about 2 or 3 percent with a range of uncertainty from about 0 to about 5 percent, and that the cyproterone acetate trials were slightly unfavorable while the nilutamide and flutamide trials were slightly favorable, 2p equals 0.005. So the chapter's overall position, that combined androgen blockade produces no clinically meaningful survival improvement, is supportable, but the specific 24 of 27 figure has no counterpart in the source and should be replaced with the pooled numbers. The reference to two large meta-analyses is also unsourced and should either name them or go.

**Replacement filed.**

> However, in the Prostate Cancer Trialists' Collaborative Group meta-analysis of individual data on 8,275 men from 27 randomized trials, five-year survival was 25.4% with maximal androgen blockade against 23.6% with castration alone, a non-significant absolute gain of 1.8% (logrank 2p = 0.11). It can therefore be concluded that combined androgen blockade is not associated with a clinically meaningful improvement in survival over surgical or medical castration alone in patients with metastatic prostate cancer.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/10801170/

### Main row 126

Confirmed on both counts, with the FDA's own application record as the source. The chapter writes relugolix as Orgovyk with a 2021 approval date. The brand name is Orgovyx, with an x, and the FDA approval date is 18 December 2020: application NDA 214621 in Drugs@FDA carries a single original submission, ORIG-1, with approval date 20201218, and the openFDA label record for relugolix gives the brand name as ORGOVYX. The drug reached the US market in January 2021, which is the likely origin of the date error, but market availability is not the approval date and the chapter's own list is of approval years. Degarelix and Firmagon in 2008 in the same sentence are correct; NDA 022201 carries ORIG-1 approved 20081224. Two edits to one line, one to the date and one to the spelling. One note on the pre-check's own citation: the FDA announcement URL it gives for relugolix returns 404, so it should not be reused; the Drugs@FDA application page is the stable record and states the approval date as 12/18/2020 on its face.

**Replacement filed.**

> degarelix (Firmagon: 2008), and relugolix (Orgovyx: 2020).

**Sources.** https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=214621, https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=022201

### Main row 157

The association is real in observational data and absent from the randomized evidence, and the sentence states it as settled fact without qualification. Two sources bracket it. On the observational side, Martin-Merino and colleagues, Drug Safety 2011, a nested case-control analysis in the UK General Practice Research Database, found that combination therapy with LHRH agonists and antiandrogens was associated with significant increases in coronary heart disease, odds ratio 4.35 with 95 percent confidence interval 1.94 to 9.75, acute myocardial infarction, odds ratio 3.57, 1.44 to 8.86, incident heart failure, odds ratio 3.19, and hospitalized heart failure, odds ratio 3.39. That study also found the opposite for single agents: current antiandrogen use alone was not associated with increased risk of incident heart failure, coronary heart disease or acute myocardial infarction, and its conclusion states that individual therapies do not appear to raise these risks. On the randomized side, Nguyen and colleagues, JAMA 2011, pooled 4,141 patients from eight randomized trials in unfavorable-risk nonmetastatic disease and found cardiovascular death no different between androgen deprivation therapy and control, 255 of 2,200 against 252 of 1,941 events, relative risk 0.93, 0.79 to 1.10, P equals 0.41, with no excess in either long-duration or short-duration trials; the same analysis found androgen deprivation therapy associated with lower prostate cancer-specific mortality, relative risk 0.69, and lower all-cause mortality, relative risk 0.86. So the honest statement is design-dependent and regimen-dependent, and the unqualified version risks reading as a reason to withhold a therapy that reduces mortality in this population. The following sentence on periodic cardiovascular evaluation is good practice and should stay.

**Replacement filed.**

> Androgen deprivation therapy has been associated with increased cardiovascular morbidity in observational data, most clearly for combined LHRH agonist and antiandrogen regimens: a UK primary-care nested case-control study reported odds ratios of 3.57 for acute myocardial infarction and 4.35 for coronary heart disease with combination therapy, while finding no significant excess with single agents. Randomized evidence does not reproduce the signal. A meta-analysis of 4,141 patients from eight randomized trials in unfavorable-risk nonmetastatic disease found no difference in cardiovascular death (relative risk 0.93, 95% CI 0.79 to 1.10) alongside lower prostate cancer-specific and all-cause mortality with androgen deprivation therapy.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/21981434/, https://pubmed.ncbi.nlm.nih.gov/22147380/

### Main row 164

The direction of the claim is right and the word consistently needs care, but not for the reason the pre-check gives. The landmark source is Moinpour and colleagues, Journal of the National Cancer Institute 1998, the quality-of-life companion to SWOG INT-0105, in 739 men randomized to orchiectomy plus flutamide or orchiectomy plus placebo. It found statistically significant differences favoring orchiectomy plus placebo for two of the five primary quality-of-life parameters, diarrhea at three months, P equals 0.001, and emotional functioning at three and six months, P less than 0.003. The pre-check reads two of five as contradicting the word consistently, but the paper's own conclusion is that the authors found a consistent pattern of better quality-of-life outcomes at each follow-up assessment, so the chapter's choice of word tracks the trial authors' language rather than departing from it. What does not hold up is the plural framing. The chapter attributes the finding to quality-of-life assessments in prospective trials, as a body of work, when the evidence rests on this single randomized companion study, and it omits the detail that only two of five prespecified measures reached significance. The fix is to name the trial and give its numbers rather than to delete the characterization.

**Replacement filed.**

> In the quality-of-life companion to SWOG INT-0105, 739 men were randomized to orchiectomy plus flutamide or orchiectomy plus placebo. Two of the five primary quality-of-life measures favored placebo significantly, diarrhea at three months and emotional functioning at three and six months, and the investigators reported a consistent pattern of better outcomes with castration monotherapy at each follow-up assessment, reflecting the reduced toxicity of single-agent therapy.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/9790546/

### Main row 176

The comparative claim is confirmed and moderately effective is not the characterization the evidence supports. The primary study is Schrader and colleagues, European Urology 2014, which followed 35 castration-resistant patients who received abiraterone after docetaxel and then enzalutamide. It confirms the second half of the chapter's sentence directly: 7 of 16 initially abiraterone-sensitive patients, 43.8 percent, achieved a greater than 50 percent PSA decline on enzalutamide, against 3 of 19 initially abiraterone-insensitive patients, 15.8 percent. On overall activity the numbers are weaker than moderately effective suggests. Across the whole cohort 16 of 35, 45.7 percent, had a greater than 50 percent PSA decline, but 17 of 35, 48.6 percent, were primarily resistant with rising PSA as best response; median duration of enzalutamide was 4.9 months and median time to progression 4.0 months; and among the 17 patients assessable radiologically only 1, 2.9 percent, attained a confirmed partial response. The authors' own conclusion is that enzalutamide achieved only a modest response rate in patients progressing after abiraterone. The radiographic figure is the one most worth adding, because a PSA-only reading of these data is what makes the activity look larger than it is. The pre-check's supporting citation does not fit: the paper it points to studies abiraterone given after enzalutamide, the reverse sequence, and reports no 15 to 30 percent response figure, so that source and that range should not be carried forward.

**Replacement filed.**

> Enzalutamide has only modest activity in castration-resistant prostate cancer after both chemotherapy and abiraterone acetate. In a 35-patient series, 16 patients (45.7%) had a greater than 50% PSA decline but 17 (48.6%) were primarily resistant, median time to progression was 4.0 months, and only 1 of 17 radiologically assessable patients (2.9%) achieved a confirmed partial response. Benefit was greater in patients who had previously responded to abiraterone, with a greater than 50% PSA decline in 7 of 16 prior responders (43.8%) against 3 of 19 non-responders (15.8%).

**Sources.** https://pubmed.ncbi.nlm.nih.gov/23849416/

### AI-Only row 158

Confirmed. The sentence is true on its own and false as a conclusion. Androgen deprivation therapy does carry a significant quality-of-life burden, so the claim itself is not in question, but Therefore presents it as following from the preceding sentence about acute myocardial infarction and cardiovascular morbidity, and it does not. The quality-of-life burden of androgen deprivation therapy comes from vasomotor symptoms, sexual dysfunction, fatigue, bone loss and metabolic change, not from cardiac events, which are comparatively uncommon and in the randomized evidence not increased at all. As written the paragraph implies a causal chain the literature does not support, in a section headed Cardiovascular Considerations where the quality-of-life claim is a separate topic. Dropping the connector fixes it without touching either fact. Editorial finding 10 raises the same defect; apply this replacement once. Note that the preceding sentence in the same paragraph needs its own correction, at main ID 157.

**Replacement filed.**

> Androgen deprivation therapy also carries a significant negative impact on quality of life, driven mainly by vasomotor symptoms, sexual dysfunction, fatigue, bone loss and metabolic change rather than by cardiac events.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/22147380/

### Editorial row 1

Confirmed, and the workbook's characterization of this as benign understates it. ERa is a UTF-8 Greek alpha read back as Windows-1252, which is a real rendering defect visible to every reader, not a false positive in the checker. A full scan of the chapter with a round-trip decoder finds 32 mojibake runs across 6 of the 11 content files: em dashes in files 2, 8, 10 and 11, en dashes in files 4 and 8, and Greek alpha and beta in files 2, 3 and 8. Every one of the 11 .mdx files, and meta.json as well, also carries a UTF-8 byte order mark at the start, which is a separate defect from the same cause and the likely reason the files were re-saved through a Windows-1252 round trip in the first place. The fix is one mechanical pass over the chapter: decode each run back to its intended character and strip the byte order mark, with no editorial judgment required and no content change. None of the five encoding findings carries a suggested phrase, because none of them is a single find-and-replace: the runs are scattered across lines and files and the repair is a character substitution applied to the whole folder at once. Findings 2, 3, 6 and 9 are the same defect in other files and should be folded into the same pass rather than handled separately. Chapter 29 is carrying the identical byte order mark problem on all six of its files, so this is worth treating as a repository-wide check rather than a per-chapter one.

### Editorial row 2

Confirmed, same defect as finding 1 in a different character. The sequence is a UTF-8 em dash read back as Windows-1252. 2_Hormone_Sensitive_Cancers.mdx carries 3 em dash runs plus one Greek alpha; the chapter total is 32 runs across 6 files. The em dash is the book's own punctuation convention and appears correctly elsewhere, so this is purely a transcoding artifact and not a style question. No suggested phrase is given because the repair is a character substitution, not an editorial change: each run decodes back to the em dash the sentence was written with. Fold into the single chapter-wide encoding pass described in finding 1.

### Editorial row 3

Confirmed, same defect as finding 1. 3_Mechanisms_of_Hormonal_Action.mdx carries one Greek alpha run and one Greek beta run. Receptor subtype names are the worst place for this to surface, because a reader who does not recognize the pattern cannot reconstruct which subtype is meant from context when both appear in the same list. Fold into the single chapter-wide encoding pass described in finding 1.

### Editorial row 4

Confirmed. The sentence is a figure caption that has been pasted into running prose without its figure, and in that position it asserts nothing: it tells the reader that relative risk varies by time since last use and then gives no risks and no times. It also sits between two sentences about the history of recognizing hormone dependence, so it reads as a non-sequitur even before the missing data is noticed. The underlying evidence is strong and quotable, which makes the data-free version an easy fix rather than a deletion. The Collaborative Group on Hormonal Factors in Breast Cancer reanalyzed individual data on 53,297 women with breast cancer and 100,239 without, from 54 studies in 25 countries, and reported relative risks of 1.24 in current users, 95 percent confidence interval 1.15 to 1.33, 1.16 at one to four years after stopping, 1.07 at five to nine years, and 1.01 at ten or more years after stopping, which is no significant excess. Replacing the caption with those numbers keeps the point the paragraph was making and gives the reader something to hold. If the figure itself is meant to be restored, the caption should move back under it rather than stay in the prose.

**Replacement filed.**

> The hormone dependence of breast cancer was first recognized through clinical observations of the relationship between reproductive factors and breast cancer risk. Exogenous hormone exposure shows the same dependence and it is reversible: in a reanalysis of individual data on 53,297 women with breast cancer and 100,239 without, relative risk of breast cancer was 1.24 in current users of combined oral contraceptives, 1.16 one to four years after stopping, 1.07 at five to nine years, and 1.01 at ten or more years, which is no significant excess. The discovery of estrogen and progesterone receptors in breast tissue provided the molecular basis for hormone-targeted therapies.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/8656904/

### Editorial row 5

Confirmed on the comma and the abbreviation style. The comma in Estradiol and, other steroid hormones separates a conjunction from the phrase it introduces, which is a clear typographical error rather than a style choice. On the abbreviation, eg, without periods is the American Medical Association house style and is not wrong in itself, but the chapter is not following it consistently: checked against the chapter's other parenthetical examples, and against the rest of the book, the prevailing form is e.g. with periods. Both corrections are mechanical and neither touches the claim, which is accurate as written. Worth noting that this sentence and the one at main ID 2 read as a pair of near-verbatim lifts from a general oncology reference work, which would also explain the stray punctuation surviving a copy; the chapter cites no source for either, so the attribution question raised at finding 7 applies here as well.

**Replacement filed.**

> Breast cancer represents the most extensively studied hormone-sensitive malignancy, with approximately 70% of breast cancers expressing estrogen and/or progesterone receptors. Estradiol and other steroid hormones (e.g., progesterone) drive breast cell proliferation, which facilitates the accumulation of random DNA copying errors in critical genes on the pathway to a malignant phenotype.

### Editorial row 6

Confirmed, same defect as finding 1 in the en dash. The byte sequence is a UTF-8 en dash read back as Windows-1252, and it lands inside the guideline title Hormone Receptor-Positive Breast Cancer, which is exactly the string a reader is most likely to copy in order to look the guideline up. 4_Anti_Estrogen_Therapies.mdx carries this single run, which decodes back to an en dash. No suggested phrase is given, for the same reason as finding 2: the repair is a character substitution and not an editorial change. Fold into the single chapter-wide encoding pass described in finding 1. Note that the sentence containing this title needs a separate factual correction, at main ID 71 and finding 8, so the two edits touch the same line and should be made together.

### Editorial row 7

Confirmed, and the problem is larger than attribution. Section 24.5.3 opens with The review found, and section 24.5.6 reports an adverse-event comparison in six studies, with no review named in either place and no reference list entry to resolve it. The British spelling of gynaecological in an otherwise American-spelled chapter suggests both sentences were lifted from a UK-authored structured abstract, which also explains the orphaned definite article. On its own that is a sourcing defect. But the claim carried by the first sentence is also wrong on current evidence. The chapter says aromatase inhibitors as adjuvant therapy had a small benefit on disease-free but not overall survival compared with tamoxifen. The definitive analysis is the Early Breast Cancer Trialists' Collaborative Group patient-level meta-analysis in the Lancet in 2015, covering 31,920 postmenopausal women with estrogen-receptor-positive early breast cancer. For five years of an aromatase inhibitor against five years of tamoxifen it reports ten-year breast cancer mortality of 12.1 percent against 14.2 percent, relative risk 0.85, 2p equals 0.009. Aggregating all three comparison types it reports breast cancer mortality relative risk 0.86, 2p equals 0.0005, and all-cause mortality relative risk 0.88, 2p equals 0.0003. So the mortality benefit is real and significant, and the but not overall clause should go. The same meta-analysis also supplies the citation the side-effects sentence in 24.5.6 is missing, and its figures match the chapter's direction: endometrial cancer ten-year incidence 0.4 percent against 1.2 percent, relative risk 0.33, and bone fractures at five years 8.2 percent against 5.5 percent, relative risk 1.42.

**Replacement filed.**

> A patient-level meta-analysis by the Early Breast Cancer Trialists' Collaborative Group, covering 31,920 postmenopausal women with estrogen-receptor-positive early breast cancer, found that aromatase inhibitors used as adjuvant therapy reduced recurrence by about 30% relative to tamoxifen while the treatments differed, and reduced ten-year breast cancer mortality from 14.2% to 12.1% (relative risk 0.85) and all-cause mortality (relative risk 0.88).

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26211827/

### Editorial row 8

Confirmed, and this is the same defect as main ID 71, where the full analysis and the replacement sentence sit. In short: the 20 mg daily tamoxifen dose belongs to ASCO's risk-reduction guideline, which covers primary prevention in women who do not have breast cancer, while the guideline the sentence names covers duration of adjuvant endocrine therapy in women who already have a diagnosis and specifies no tamoxifen dose. The population clause compounds it, since after completion of chemotherapy describes the adjuvant setting and not the prevention setting. Apply the correction once, from main ID 71. The same line also carries the en dash encoding fault at finding 6, so make both edits together.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/31479306/

### Editorial row 9

Confirmed, same defect as finding 1 and the heaviest concentration in the chapter. 8_Steroidogenesis_Inhibitors.mdx carries 9 of the chapter's 32 mojibake runs: 6 em dashes, 1 en dash and 2 Greek alphas. The two alphas are inside the enzyme name 17-alpha-hydroxylase/C17,20-lyase, which is the chapter's own subject in that section, so the defect is at its most damaging there. The runs in this file span four separate paragraphs, so there is no single find-and-replace to give; this row is one of the five folded into the chapter-wide pass. Fold into the single chapter-wide encoding pass described in finding 1. Flagging it as benign is the one part of this row to change: the characters are broken on the page as published, whatever their cause.

### Editorial row 10

Confirmed, and this is the same defect as AI-Only ID 158, where the replacement sentence sits. Therefore asserts that the quality-of-life burden of androgen deprivation therapy follows from the cardiovascular morbidity described in the preceding sentence, when the burden comes from vasomotor symptoms, sexual dysfunction, fatigue, bone loss and metabolic change. The connector is the whole problem; both facts are fine standing apart. Apply the correction once, from AI-Only ID 158. The preceding sentence in the same paragraph needs its own factual correction, at main ID 157, so the two edits are adjacent and should be made together.

## Chapter 34. Pediatric Solid Tumors

29 rows needing a change.

### Main row 9

One word is missing and it is the word the claim depends on. The chapter says neuroblastoma is the most frequently occurring extracranial childhood tumor. NCI's PDQ health-professional summary says it is the most common extracranial SOLID tumor in childhood, and that qualifier is doing real work: leukemias and lymphomas are extracranial childhood malignancies and both are more common, leukemia by a wide margin. The chapter knows this, because the third sentence of the same paragraph gets it right, calling neuroblastoma the most common extracranial solid tumor of childhood. So the two statements in one paragraph disagree with each other, and the looser one is the one to fix. The pre-check marked this unverified because it could not confirm the ranking on the approved statistics domains, but PDQ states it plainly and PDQ is the authority a pediatric oncology chapter should be citing here. The second half of the sentence, on embryonal neuroendocrine origin from neural crest progenitor cells, is accurate and should stay. Note that the rest of this paragraph needs a larger repair for redundancy and for two wrong figures: see IDs 10 and 11, which should be applied together with this one.

**Replacement filed.**

> Neuroblastoma is the most common extracranial solid tumor of childhood, an embryonal neuroendocrine tumor originating from neural crest progenitor cells.

**Sources.** https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Main row 10

Three figures, and they do not stand or fall together, so the row needs unpicking rather than a single verdict. The 15 percent of pediatric cancer deaths is correct and citable: a 2026 SEER-based population study of pediatric neuroblastoma states that it accounts for approximately 15 percent of pediatric cancer deaths, and the arithmetic supports it, since NCI estimates 1,040 cancer deaths a year among children aged 0 to 14 and roughly 150 of those are from neuroblastoma. The incidence figure is also defensible: the chapter says 10.5 per million children under 15, the same 2026 study gives 10.7 per million for ages 0 to 14, and NCI's PDQ gives 8.3 per million for children younger than 15, so the chapter sits at the top of a range the sources genuinely disagree about rather than outside it. The share of pediatric neoplasms is the figure that fails. PDQ puts the US burden at more than 650 cases a year and ACS at 600 to 800, against NCI's estimate of 9,620 cancer diagnoses a year in children aged 0 to 14, which puts neuroblastoma at about 6 to 8 percent, not 8 to 10 percent. The next sentence then states the same quantity again as 7 to 10 percent, so the paragraph gives two different ranges for one number: see ID 11. The honest version carries the case count, the computed share, and the incidence attributed to its source.

**Replacement filed.**

> Neuroblastoma accounts for roughly 6% to 8% of cancers diagnosed in children under 15, with more than 650 new cases a year in the United States, and for approximately 15% of pediatric cancer deaths. Reported incidence ranges from 8.3 to 10.7 cases per million children younger than 15 years.

**Sources.** https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq, https://pmc.ncbi.nlm.nih.gov/articles/PMC13716652/

### Main row 11

This sentence should go. It repeats both facts the two preceding sentences already give, with a different number for one of them and an unsupported ranking for the other. The share of childhood malignancy is given here as 7 to 10 percent and two sentences earlier as 8 to 10 percent; neither matches the roughly 6 to 8 percent that follows from NCI's own case counts, as set out at ID 10. The most common extracranial solid tumor claim is already made in the first sentence of the paragraph, which is where it belongs: see ID 9. That leaves the fourth most common ranking, and this is the part worth flagging on its own merits, because the chapter makes the same claim for a different tumor. Section 34.3 states that Wilms tumor is the fourth most common pediatric cancer overall, at ID 56. Both cannot be fourth. NCI's childhood cancer fact sheet does not rank either of them: the common types it lists for 2016 to 2020 are leukemias, malignant brain and other CNS tumors, lymphomas, epithelial neoplasms and melanomas, soft tissue tumors, malignant germ cell tumors and bone tumors, which are diagnostic groups rather than individual diagnoses, and where neuroblastoma or Wilms tumor lands in an ordinal list depends entirely on whether lymphoma subtypes are pooled and whether the age band is 0 to 14 or 0 to 19. An unsourced ordinal that contradicts another section of the same chapter is worse than no ordinal at all. Deleting this sentence resolves the duplication, the numeric conflict and the ranking conflict at once.

**Sources.** https://www.cancer.gov/types/childhood-cancers/child-adolescent-cancers-fact-sheet, https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Main row 12

Both figures in this sentence are wrong, and PDQ gives the correct pair in a single line. NCI's PDQ states that about 37 percent of patients are diagnosed as infants, and 90 percent are younger than 5 years at diagnosis, with a median age at diagnosis of 17 months. The chapter puts the 90 percent cutoff at age 6 and the median at 22 months. ACS independently supports the age-5 cutoff, saying most neuroblastomas are diagnosed by age 5 and that the average age at diagnosis is about 1 to 2 years. The median matters more than it looks: 17 months places the disease in infancy and early toddlerhood, which is the point the sentence is making about a striking age distribution, and 22 months pushes it past the 18-month boundary that the INRG risk classification uses as its age cutoff, so the error has a clinical flavor as well as a numeric one. The infant proportion is worth adding, since it is the single most striking number in PDQ's description and the chapter does not currently have it.

**Replacement filed.**

> The disease demonstrates a striking age distribution: about 37% of patients are diagnosed as infants, 90% are younger than 5 years at diagnosis, and the median age at diagnosis is 17 months.

**Sources.** https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq, https://www.cancer.org/cancer/types/neuroblastoma/about/key-statistics.html

### Main row 30

The percentages are exactly right and the denominator they are attached to is wrong, which makes the sentence misleading in a way that checking the individual numbers would not catch. The source is DuBois and colleagues in the Journal of Pediatric Hematology/Oncology in 1999, which analyzed all 648 patients with stage IV and stage IVS neuroblastoma registered on Children's Cancer Group protocols 3881 and 3891. It reports the incidence of metastatic sites at diagnosis as 70.5 percent in bone marrow, 55.7 percent in bone, 30.9 percent in lymph nodes, 29.6 percent in liver, 18.2 percent in intracranial and orbital sites, 3.3 percent in lung and 0.6 percent in CNS. Those are percentages of patients who already have metastatic disease, not of all neuroblastoma patients, which is how the chapter presents them: it says over half of all neuroblastoma patients have hematogenous spread and then gives these figures as if they described that whole population. Two further points. The chapter omits liver at 29.6 percent, which is almost as common as lymph nodes and more common than the lung figure it does include, and it omits intracranial and orbital sites at 18.2 percent. And the pre-check's citation for this row does not support it: the PMC paper it points to is the INRG lung-metastasis analysis, whose Table 1 gives 62.5 percent bone marrow, 49.9 percent bone, 24.5 percent lymph node and 14.3 percent liver in a different cohort, so the 70.5 and 55.7 figures are not in that paper and it should not be reused here.

**Replacement filed.**

> Approximately 70% of patients have metastatic disease at diagnosis. Among 648 children with stage IV or IVS disease on Children's Cancer Group protocols, metastases involved the bone marrow in 70.5%, bone in 55.7%, lymph nodes in 30.9%, liver in 29.6%, intracranial and orbital sites in 18.2%, and lung in only 3.3%.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/10363850/, https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Main row 34

The biomarker claim is right and the sensitivity figure is at the optimistic edge of a wide range, stated as if it were settled. A 2026 review of homovanillic acid and vanillylmandelic acid as neuroblastoma biomarkers reports that combined biochemical detection of urinary HVA and VMA allows diagnosis with sensitivity of 66 to 100 percent and specificity above 99 percent, and gives the individual point estimates behind that range: in a Vietnamese series, random spot urine sensitivity was 88 percent for HVA and 82 percent for VMA, meaning 12 and 18 percent of children with neuroblastoma had falsely negative results; in a French series, sensitivity was 82 percent for HVA and 91 percent for VMA at the stated creatinine-normalized cutoffs. So over 90 percent of cases is reachable for one analyte in one series and not supported as a general figure, and the clinically important fact the chapter currently leaves out is that a normal urinary catecholamine result does not exclude the diagnosis. Note also that NCI's PDQ uses these markers for surveillance rather than as a standalone diagnostic test, and specifies gas chromatography with mass spectroscopy on a creatinine-normalized random collection, so the assay matters to the number.

**Replacement filed.**

> Since neuroblastoma cells produce catecholamines, breakdown products including homovanillic acid (HVA) and vanillylmandelic acid (VMA) are elevated in urine in most cases. Combined measurement of the two gives a reported sensitivity of 66% to 100% with specificity above 99%, so a normal result does not exclude the diagnosis.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC13262757/, https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Main row 35

Two distinct errors in one short sentence, and the pre-check caught only the milder of them. The first is the word requires. Homer-Wright rosettes are a classic feature, not a diagnostic requirement: a 2026 review of the pathology of peripheral neuroblastic tumors describes the poorly differentiated subtype as characterized by neurite production with or without Homer-Wright rosette formation, and describes an undifferentiated subtype in which they are absent altogether, so a tumor can be a neuroblastoma with no rosettes anywhere in it. The second error is a category mistake the sentence makes by apposition. It writes small round pale blue cells, known as Homer-Wright pseudorosettes, as though the two phrases named the same thing. They do not. Small round blue cell morphology is a cytological description shared with Ewing sarcoma, rhabdomyosarcoma and lymphoblastic lymphoma, and it is precisely because it is shared that it cannot confirm anything on its own. A Homer-Wright rosette is an architectural arrangement, a ring of tumor cells around a central core of neuropil, and it is the neuropil that points to neuroblastic differentiation. In practice the diagnosis rests on immunohistochemistry, with synaptophysin, chromogranin A, PHOX2B and neuron-specific enolase, which the sentence does not mention.

**Replacement filed.**

> Histological findings include sheets of small round blue cells, a morphology shared with other childhood embryonal tumors, with Homer-Wright rosettes (tumor cells arranged around a core of neuropil) present in some but not all cases. Because the cytological appearance is not specific, confirmation rests on immunohistochemistry for neuroblastic markers such as synaptophysin, chromogranin A and PHOX2B.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC12922415/

### Main row 53

The claim cannot be sourced as written, and the reason is a terminology mismatch rather than a simple wrong number. Very low risk is an INRG category: the INRG classification, built from 8,800 children diagnosed between 1990 and 2002, sorts patients into very low, low, intermediate and high risk by 5-year event-free survival thresholds of above 85 percent, above 75 to 85 percent, 50 to 75 percent, and below 50 percent. The Children's Oncology Group scheme the chapter's surrounding treatment sections follow has no very-low-risk group, only low, intermediate and high. So a figure for the share of patients who are very low or low risk depends on which of the two systems is meant, and no accessible source states it for either. NCI's PDQ does not give a risk-group distribution at all; it frames the split as non-high risk, meaning low or intermediate risk, against high risk, and the pre-check's figures of 37 percent low, 18 percent intermediate and 45 percent high do not appear in the paper it cites, whose abstract reports only 3-year event-free and overall survival of 72.9 and 84.5 percent in 4,569 ANBL00B1 patients. What PDQ does support is the clinical point the sentence is reaching for, and in sharper numbers than the chapter gives: 5-year overall survival was 98 percent for low-risk patients among more than 5,000 enrolled, and 90 to 95 percent for intermediate-risk patients, against long-term survival below 50 percent in high-risk disease. Restating it that way keeps the message and drops the unsourceable proportion.

**Replacement filed.**

> A substantial share of newly diagnosed neuroblastomas are non-high-risk, meaning low or intermediate risk, and outcomes in this group are excellent: 5-year overall survival is about 98% for low-risk disease and 90% to 95% for intermediate-risk disease, against long-term survival below 50% in high-risk disease.

**Sources.** https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Main row 56

One of the three claims in this sentence is confirmed, and the other two should come out. The renal ranking is right and ACS states it directly: Wilms tumor, also called nephroblastoma, is the most common type of kidney cancer in children, and NCI's PDQ says it is the most frequent tumor of the kidney in infants and children. The other two are ordinals with nothing behind them. The fourth most common pediatric cancer overall claim is contradicted inside this chapter: section 34.2 says neuroblastoma is the fourth most common malignant tumor in children, at ID 11, and both cannot hold. Neither can be settled from NCI's childhood cancer fact sheet, which lists common types as diagnostic groups, leukemias, malignant brain and other CNS tumors, lymphomas, epithelial neoplasms and melanomas, soft tissue tumors, malignant germ cell tumors and bone tumors, so where an individual diagnosis falls in an ordinal list depends on how those groups are split and whether the age band is 0 to 14 or 0 to 19. The most common pediatric abdominal cancer claim has the same problem with an added one: abdominal cancer is not a category any registry reports, so the claim is not checkable even in principle. ACS gives the figure that does the same work honestly, that about 5 percent of all cancers in children are Wilms tumors.

**Replacement filed.**

> Wilms tumor, or nephroblastoma, is the most common renal cancer in the pediatric age group and accounts for about 5% of all childhood cancers.

**Sources.** https://www.cancer.org/cancer/types/wilms-tumor/about/key-statistics.html, https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq

### Main row 69

Most of the sentence is right and one locus is in the wrong list, which inverts what the chapter tells a reader to look for. NCI's PDQ is explicit: gain of chromosome 1q is associated with an inferior outcome and is the single most powerful predictor of outcome in Wilms tumor. It is a copy-number gain, not a loss of heterozygosity, it is one of the most common cytogenetic abnormalities in Wilms tumor at roughly 30 percent of tumors, and in an analysis of favorable-histology Wilms tumor from 1,114 NWTS-5 patients, 28 percent of tumors showed 1q gain with 8-year event-free survival of 77 percent against 90 percent in those without it. PDQ goes further in a way that matters for how the sentence is built: loss of heterozygosity at 16q and 1p loses significance as an independent prognostic marker in the presence of 1q gain, and retains its adverse impact only in the absence of 1q gain. So 1q is not merely in the wrong category, it is the dominant marker of the group, and the chapter currently buries it inside a list of weaker ones. The one-third figure for WT1, CTNNB1 and WTX alterations is confirmed, and TP53 mutation and loss of heterozygosity at 1p, 11p15 and 16q are correctly identified as adverse.

**Replacement filed.**

> Genetic markers including WT1, CTNNB1, and WTX gene alterations are found in about one-third of all Wilms tumors. Poorer prognosis is linked to TP53 mutations, to loss of heterozygosity at chromosomes 1p, 11p15, and 16q, and above all to gain of chromosome 1q, present in roughly 30% of tumors and the single most powerful predictor of outcome; loss of heterozygosity at 1p and 16q retains independent prognostic significance only in the absence of 1q gain.

**Sources.** https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq

### Main row 88

The percentage is close and the superlative is wrong, and the superlative is the clinically important half. NCI's PDQ states that abdominal pain is present in 40 percent of children with Wilms tumor, which sits at the top of the chapter's 30 to 40 percent range, so the figure itself is sound. But PDQ describes the characteristic presentation as a smooth, firm, large flank mass that is noted when the child is bathed or dressed, and ACS's signs-and-symptoms page says the same, that an abdominal mass or swelling is the usual first sign. The distinction is not pedantic: a painless abdominal mass found incidentally by a parent is the presentation that should prompt imaging, and a chapter that teaches abdominal pain as the most common initial symptom points the reader at the wrong trigger. PDQ adds a useful discriminator the chapter could carry, that on examination the mass does not move with respiration, in contrast to splenomegaly.

**Replacement filed.**

> - **Abdominal mass or swelling**: Most common presentation, typically a smooth, firm, painless flank mass noticed by a parent, which does not move with respiration
> - **Abdominal pain**: Present in 40% of children

**Sources.** https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq, https://www.cancer.org/cancer/types/wilms-tumor/about/key-statistics.html

### Main row 90

The range is not wrong so much as it conflates two different findings with different frequencies, and the real numbers are more useful than the band. NCI's PDQ states that gross hematuria occurs in about 18 percent of children with Wilms tumor at presentation, and that microscopic hematuria is seen in 24 percent of patients. The chapter's 12 to 25 percent happens to contain both, but it tells the reader neither, and the distinction between visible blood in the urine and a positive dipstick is exactly the distinction a clinical presentation section exists to draw. Giving the two figures separately costs one clause and makes the entry usable.

**Replacement filed.**

> - **Hematuria**: Gross hematuria at presentation in about 18% of children, microscopic hematuria in 24%

**Sources.** https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq

### Main row 91

The qualitative associations are standard and the 10 percent figure cannot be matched to what it is attached to. NCI's PDQ states that about 10 percent of children with Wilms tumor have an associated congenital malformation syndrome, which is a different quantity from congenital uterine anomalies in 10 percent of girls, and the coincidence of the number makes a transcription slip the likeliest explanation. No source found, on PDQ, ACS or in the accessible literature, gives a 10 percent figure for uterine anomalies specifically. The genitourinary associations the entry lists for boys, cryptorchidism, varicocele and hypospadias, are recognized and uncontroversial. The fix is to carry PDQ's figure, which is the one that can be cited, and to keep the anomaly list qualitative unless the editors can produce a source for the uterine percentage.

**Replacement filed.**

> - **Associated anomalies**: About 10% of children with Wilms tumor have an associated congenital malformation syndrome; genitourinary anomalies include cryptorchidism, varicocele and hypospadias in boys, and congenital uterine anomalies in girls

**Sources.** https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq

### Main row 92

The differential list is appropriate and one prognostic figure in it is wrong by a wide margin. On rhabdoid tumors of the kidney, NCI's PDQ reports a National Cancer Database series of 202 patients younger than 18 with non-CNS malignant rhabdoid tumors in which 1-year overall survival was 48.8 percent and 5-year overall survival was 35.9 percent. So mortality at one year is about 51 percent, not 80 percent, and it is 5-year mortality that approaches the chapter's figure at roughly 64 percent. PDQ's review of 142 NWTS patients gives the age and stage dependence that makes a single number misleading in any case: 4-year overall survival was 9 percent in infants younger than 6 months at diagnosis against 41 percent in patients aged 2 years and older, and 42 percent for stage I and II disease against 16 percent for higher stages. The remaining entries hold up. PDQ confirms that clear cell sarcoma of the kidney carries a higher rate of relapse and death than favorable-histology Wilms tumor, though it describes it as comprising approximately 5 percent of primary pediatric renal malignancies rather than ranking it second, so second most common should either be sourced or dropped. Congenital mesoblastic nephroma in the first year of life is right, and PDQ sharpens it: it is the most common kidney tumor in infants younger than 6 months, with a median age at diagnosis of 1 to 2 months.

**Replacement filed.**

> Differential diagnosis includes clear cell sarcoma of the kidney (about 5% of pediatric primary renal malignancies, with a higher rate of relapse and death than favorable-histology Wilms tumor), rhabdoid renal tumors (highly malignant, with 1-year overall survival of 48.8% and 5-year overall survival of 35.9%), congenital mesoblastic nephroma (the most common kidney tumor in infants younger than 6 months, median age at diagnosis 1 to 2 months), and renal cell carcinoma.

**Sources.** https://www.cancer.gov/types/kidney/hp/wilms-treatment-pdq

### Main row 99

The direction of the claim is right and neither numeric range matches the source data. ACS publishes 4-year survival rates for Wilms tumor from the National Wilms Tumor Studies, by stage and by histology. Favorable histology runs 95 to 100 percent for stages I and II, 90 to 100 percent for stages III and IV, and 95 to 100 percent for stage V, so the floor is 90 percent and not the 86 percent the chapter gives. Unfavorable histology is not one range but two, because focal and diffuse anaplasia behave differently: focal anaplastic runs 95 to 100 percent at stage I, 80 to 85 percent at stage II, 90 to 100 percent at stage III, 70 to 75 percent at stage IV and 95 to 100 percent at stage V, while diffuse anaplastic runs 95 to 100 percent at stage I, 80 to 85 percent at stage II, 60 to 80 percent at stage III, 30 to 70 percent at stage IV and 65 to 70 percent at stage V. So the chapter's 84 to 38 percent band has no counterpart in the published table, and collapsing anaplastic histology into a single range hides the distinction that drives treatment intensity. Two further points worth carrying: these are 4-year rates, not 5-year, which is the convention for this tumor and which the chapter does not state, and survival does not fall monotonically with stage in the ACS table, so depending on stage is a slightly misleading framing on its own.

**Replacement filed.**

> Prognosis varies by stage and histology. In ACS's published 4-year survival rates from the National Wilms Tumor Studies, favorable histology ranges from 90% to 100% across all stages. Anaplastic histology is lower and depends on the pattern: focal anaplasia ranges from 70% to 100%, and diffuse anaplasia from 30% to 100%, with the lowest figures in stage IV disease.

**Sources.** https://www.cancer.org/cancer/types/wilms-tumor/detection-diagnosis-staging/survival-rates.html

### Main row 119

These numbers have no source and they do not survive a look at their own arithmetic. The chapter gives three age bands, 44 percent for ages 4 to 9, 23 percent for ages 10 to 16 and 12 percent for ages 0 to 3, which sum to 79 percent, so a fifth of cases are unaccounted for and the bands themselves are unusual: 0 to 3, 4 to 9 and 10 to 16 is not a registry grouping, and it leaves ages 17 to 19 out. Extensive searching found no paper reporting this breakdown, and the pre-check reached the same conclusion. NCI's PDQ gives annual incidence rates for childhood CNS embryonal tumors by age from the National Childhood Cancer Registry: 10 cases per million for children under 5, 7 per million for ages 5 to 9, and 2 to 3 per million for ages 10 to 19. That is a rate rather than a share of cases, which is the more informative measure and also the one a registry can actually support, and it tells the same story the chapter is reaching for, that incidence is highest in the youngest children and falls through adolescence. Note that PDQ's rates point the opposite way from the chapter's percentages on the key comparison: the chapter puts ages 0 to 3 lowest at 12 percent, where PDQ has the under-5 group with the highest incidence rate of the three.

**Replacement filed.**

> Incidence is highest in early childhood and falls through adolescence. National Childhood Cancer Registry rates for childhood CNS embryonal tumors are 10 cases per million per year in children younger than 5, 7 per million at ages 5 to 9, and 2 to 3 per million at ages 10 to 19.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Main row 131

A single intermediate band is the wrong shape for this subgroup, and the chapter has the information to know it. Zhukova and colleagues, in the Journal of Clinical Oncology in 2013, report that 5-year overall survival was 41 percent plus or minus 9 percent for patients with SHH medulloblastomas with TP53 mutations and 81 percent plus or minus 5 percent for those without them. The TP53-wild-type figure falls inside the chapter's 70 to 88 percent range and the TP53-mutant figure falls far below it, so SHH survival is bimodal rather than intermediate, and the gap is 40 points. The chapter does say in the next bullet that TP53 mutations confer worse prognosis, which is why this is a presentation problem rather than an outright error: a reader who takes the 70 to 88 percent band as the subgroup's range will carry a figure that is wrong for roughly the sixth of SHH patients who are TP53-mutant, and the qualitative bullet underneath does not tell them by how much. NCI's PDQ frames it the same way, that the prognosis for SHH pathway-activated tumors is influenced by the presence or absence of TP53 variants, favorable against unfavorable respectively, and the 2021 WHO classification splits SHH-activated medulloblastoma into TP53-wild-type and TP53-altered entities for exactly this reason. Folding the numbers into the one bullet makes the chapter consistent with its own classification section.

**Replacement filed.**

> - Prognosis depends on TP53 status: five-year overall survival is 81% in TP53-wild-type and 41% in TP53-altered SHH tumors, which the 2021 WHO classification separates into distinct entities
> - Associated with desmoplastic/nodular histology in infants

**Sources.** https://pubmed.ncbi.nlm.nih.gov/23835706/, https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Main row 135

This classification is two WHO editions out of date, and two of the five subtypes it lists are no longer recognized entities. The current scheme, from the fifth edition of the WHO classification of central nervous system tumors, published in 2021, splits medulloblastoma into molecularly defined types, WNT-activated, SHH-activated with TP53-wild-type, SHH-activated with TP53-altered, and non-WNT/non-SHH, and separately into histologically defined patterns. NCI's PDQ lists those histological entities as desmoplastic nodular medulloblastoma, medulloblastoma with extensive nodularity, large cell medulloblastoma and anaplastic medulloblastoma, alongside classic morphology, and a 2023 review of the fifth edition records that the histological variants were collapsed into the single inclusive category medulloblastoma, histologically defined, while remaining four in number: classic, desmoplastic/nodular, extensive nodularity and large cell/anaplastic. Neither melanotic medulloblastoma nor medullomyoblastoma appears, and medulloblastoma with extensive nodularity, which the chapter omits, is the one pattern with a distinct clinical meaning, since PDQ names it as the exception to the rule that young age at diagnosis predicts a poor outcome. On the 70 percent figure the chapter attaches to classic histology, neither PDQ nor the 2021 WHO scheme states a share for it, and the published figure closest to it is 66 percent, so the number should either carry its own citation or come out; the replacement sentence below says only that classic is the most common pattern. Editorial finding 5 raises the same defect; apply this replacement once. The subsections that follow, on classic, desmoplastic-nodular and large-cell anaplastic morphology, remain accurate and need no change beyond the list above them, though the chapter has no subsection for MBEN.

**Replacement filed.**

> The 2021 WHO classification defines medulloblastoma molecularly as WNT-activated, SHH-activated with TP53-wild-type, SHH-activated with TP53-altered, or non-WNT/non-SHH, and separately recognizes four histological patterns: classic, which is the most common, desmoplastic/nodular, medulloblastoma with extensive nodularity (MBEN), and large cell/anaplastic.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq, https://pmc.ncbi.nlm.nih.gov/articles/PMC9911713/

### Main row 154

The number is right and the unit is wrong, and it is wrong in a way that changes what the criterion measures. The threshold in the risk-stratification literature is an area, not a length. NCI's PDQ states it four separate times as 1.5 cm squared: average risk is children older than 3 years with tumors that are totally or near-totally resected, meaning 1.5 cm squared or less of residual disease, with no metastatic disease; high risk is metastatic disease and/or more than 1.5 cm squared of residual disease; the same cutoff is applied to younger children; and PDQ cites a Hirntumor and International Society of Paediatric Oncology study of 340 children in which residual disease greater than 1.5 cm squared connoted a poorer 5-year event-free survival rate. Patients above the threshold are moved to high-risk treatment with craniospinal irradiation intensified to 36 Gy, so a reader who measures a linear dimension instead of a cross-sectional area will stratify patients wrongly in both directions. Editorial finding 4 raises the same defect; apply this replacement once. Note that the file writes the less-than sign as an HTML entity, which is a separate issue covered at Editorial finding 1; the replacement below keeps that escaping because MDX requires it.

**Replacement filed.**

> - Extent of residual disease (&lt;=1.5 cm&sup2; for average risk)

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Main row 157

The direction is right, the figure is high, and the best cohort data say something more interesting than the chapter does. Salloum and colleagues, in the Journal of Clinical Oncology in 2019, reported on 1,311 five-year survivors of medulloblastoma diagnosed between 1970 and 1999 in the Childhood Cancer Survivor Study, with a median age of 29 and median 21 years from diagnosis. Among the 997 who completed a baseline survey, the 15-year cumulative incidence of severe, disabling, life-threatening or fatal chronic health conditions was 56.5 percent for survivors treated in the 1990s against 39.9 percent for those treated in the 1970s. No source found supports up to 80 percent at that severity tier. The finding the chapter is missing is the trend: the burden rose as treatment intensified, because the multimodal regimens that improved 5-year survival also raised the risk of subsequent neoplasms and debilitating conditions, and the same paper reports 15-year all-cause late mortality falling from 23.2 percent to 12.8 percent across the same decades. That trade-off is the point of a sentence placed immediately after one about cure rates, and it is sharper than an unsourced ceiling figure.

**Replacement filed.**

> However, treatment-related sequelae are substantial and have increased as therapy has intensified: in the Childhood Cancer Survivor Study, the 15-year cumulative incidence of severe, disabling, life-threatening or fatal chronic health conditions among medulloblastoma survivors was 56.5% for those treated in the 1990s, against 39.9% for those treated in the 1970s.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/30730781/

### Main row 160

The figure cannot be sourced and a better-evidenced number is available for a closely related endpoint. No source found states that more than 40 percent of medulloblastoma patients have residual neurological deficits after surgery, and the pre-check reached the same conclusion. What is established, prospectively and at scale, is cerebellar mutism syndrome, also called posterior fossa syndrome. Robertson and colleagues, in the Journal of Neurosurgery in 2006, built a questionnaire into two Children's Oncology Group trials and surveyed 450 of the 463 enrolled children with newly diagnosed medulloblastoma: the syndrome occurred in 107 of 450, or 24 percent, judged severe in 43 percent of those affected, moderate in 49 percent and mild in 8 percent, with mutism and ataxia most often severe. Preoperative brainstem invasion was the only feature correlating with risk, and one year after diagnosis nonmotor speech and language deficits, neurocognitive deficits and ataxia persisted in a significant fraction of affected children. NCI's PDQ describes the same syndrome as affecting a significant number of patients, appearing within one or two days of surgery, with loss of speech, suprabulbar palsies, ataxia, hypotonia and emotional lability. That is the number to carry, and it belongs in a bullet about surgical caution because it is the main morbidity that caution is meant to avoid.

**Replacement filed.**

> - Care must be taken as tumors are friable and can disseminate quickly. Cerebellar mutism syndrome, which appears within one or two days of surgery with loss of speech, ataxia, hypotonia and emotional lability, occurred in 107 of 450 children (24%) in a prospective Children's Oncology Group survey, and was severe in 43% of those affected, with deficits persisting at one year in a significant fraction

**Sources.** https://pubmed.ncbi.nlm.nih.gov/17184075/, https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Main row 163

The four-week target is a real convention and the reason given for it is backwards. Chin and colleagues, in Neuro-Oncology in 2018, analyzed 1,338 pediatric and adolescent medulloblastoma patients in the National Cancer Database treated with curative-intent surgery, radiation and chemotherapy. They confirm the convention, writing that clinicians traditionally strive to start radiation therapy within 4 to 5 weeks of surgery, and then show that starting earlier is worse: patients who began radiation within 3 weeks had 5-year overall survival of 72.5 percent against 80.5 percent for 3.1 to 4 weeks, 79.4 percent for 4.1 to 5 weeks and 77.8 percent for more than 5 weeks, P equals 0.019, with an adjusted hazard ratio of 1.72, 95 percent confidence interval 1.19 to 2.48, for early against the 3.1-to-4-week interval. There was no significant difference among the three later groups, P equals 0.788. So the evidence supports a window rather than a deadline, and the phrase to maximize response points a reader toward the one choice the data penalize. Early radiation was associated with younger age, M1 to M3 disease and subtotal resection, so some of the effect may reflect who gets rushed, but the direction is the opposite of what the chapter implies either way.

**Replacement filed.**

> - Should be started 3 to 5 weeks after surgery. Starting within 3 weeks is associated with worse five-year overall survival (72.5% versus 80.5% at 3.1 to 4 weeks; adjusted hazard ratio 1.72), with no significant survival difference between the 3.1-to-4-week, 4.1-to-5-week and beyond-5-week intervals

**Sources.** https://pubmed.ncbi.nlm.nih.gov/29309676/

### Main row 168

This range does not contain the chapter's own numbers, which is the kind of defect a reader notices before an editor does. The sentence puts five-year survival at 50 to 90 percent. Four paragraphs earlier, the molecular subgroups section gives the WNT subgroup an excellent prognosis at above 95 percent five-year survival, which is above the ceiling, and Group 3 at 40 to 65 percent, which starts below the floor; Group 4 is given as 65 to 85 percent and the SHH subgroup as 70 to 88 percent, both inside. So the summary range excludes the best and worst subgroups the chapter itself describes. The fix is to bound the range with the chapter's own subgroup figures rather than to leave two numbers that contradict each other in one file. Note that the SHH figure in that list needs its own correction, since five-year survival in TP53-altered SHH tumors is 41 percent: see ID 131. Once that is applied the overall floor should reflect it. Editorial finding 3 raises the same inconsistency; apply this replacement once.

**Replacement filed.**

> Five-year survival ranges from roughly 40% to over 95% depending on multiple factors including age, presence of metastases, molecular subgroup, and extent of residual disease.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### AI-Only row 16

The destinations are right and one verb describes the wrong process. Invagination is the infolding of an epithelial sheet, which is how the neural tube itself forms; it is not how neural crest cells leave that tube. Neural crest cells delaminate, detaching from the neuroepithelium through an epithelial-to-mesenchymal transition, and then migrate actively along defined pathways. The 2024 eLife study of mammalian neural crest cell EMT and delamination puts it directly: neural crest cells are an embryonic progenitor cell population that gives rise to numerous cell types and tissues in vertebrates, and their formation and delamination is a classic example of developmental EMT. The distinction matters in a cancer chapter rather than being a pedantic point, because the same EMT program that lets neural crest cells emigrate is the one neuroblastoma reactivates to invade and metastasize, and the chapter later discusses metastatic spread without ever making that link. The anatomical list, adrenal medulla, sympathetic ganglia and the Meissner submucosal and Auerbach myenteric plexuses, is accurate and should stay.

**Replacement filed.**

> During embryogenesis, neuroblasts delaminate from the dorsal neural tube through an epithelial-to-mesenchymal transition and migrate along the neuraxis, populating the adrenal medulla, sympathetic ganglia, the Meissner (submucosal) and Auerbach (myenteric) plexuses of the gastrointestinal tract, and other sites.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11178358/

### AI-Only row 122

This sentence reverses origin and spread, and it contradicts the chapter's own clinical presentation section two paragraphs later. As written, growth starts in the fourth ventricle and then spreads to the cerebellar vermis; the clinical presentation section opens with given origin in the cerebellum with propensity for spreading into the fourth ventricle, which is the other way round. One of the two has to go. NCI's PDQ supports the cerebellar framing with a usable figure: medulloblastomas arise in the posterior fossa by definition, and in approximately 80 percent of children they arise in the region of the fourth ventricle, meaning the midline cerebellar vermis forming its roof, from where the tumor grows into the ventricular lumen and obstructs cerebrospinal fluid flow. PDQ adds that most early symptomatology is related to that blockage and the resulting hydrocephalus, which is the mechanism the chapter's symptom list depends on, and that 10 to 40 percent of patients have CNS dissemination at diagnosis, with infants highest and adolescents and adults lowest, which quantifies the seeding the sentence ends on. Fixing the direction here also removes the internal contradiction; the clinical presentation sentence can then stand as written. Editorial finding 2 is a separate issue in a different file.

**Replacement filed.**

> Tumor growth starts in the midline cerebellar vermis forming the roof of the fourth ventricle, which is the site of origin in approximately 80% of children, and the tumor grows to occupy the ventricle and obstruct cerebrospinal fluid flow, with extension to the brainstem and cerebrospinal fluid-borne seeding of the craniospinal axis in 10% to 40% of patients at diagnosis.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Editorial row 2

Agreed, and NCI's PDQ supplies both the missing detail and a correction to how the list is framed. The three bullets sit between a MYCN entry that gives a frequency and a prognostic association and a telomere entry that does the same, so the level-of-detail gap the finding describes is real. PDQ groups these alterations as segmental chromosomal aberrations and lists them with their direction of change: losses of or at chromosome arms 1p, 3p, 4p and 11q, and gains of or at chromosome arms 1q, 2p and 17q. That framing fixes a looseness in the current bullets, which label 1p36 as loss of heterozygosity and 11q as deletion without saying that both are losses in the same class, and it adds 3p, 4p, 1q and 2p, which the chapter omits. PDQ also gives the prognostic weight: segmental chromosomal aberrations are present in most high-risk and stage 4 tumors, and the Children's Oncology Group ANBL0531 trial assigned intermediate-risk treatment using an algorithm that included allelic status of 1p36 and 11q23, so these loci drive therapy and not just prognosis. Adding the aberration class and the treatment consequence brings the entry up to the detail of its neighbors without a long rewrite.

**Replacement filed.**

> **Chromosomal Abnormalities**: Segmental chromosomal aberrations are present in most high-risk and stage 4 tumors and are used to assign treatment intensity. The recurrent changes are losses of or at chromosome arms 1p, 3p, 4p, and 11q, and gains of or at 1q, 2p, and 17q; allelic status at 1p36 and 11q23 was part of the treatment-assignment algorithm in the Children's Oncology Group intermediate-risk trial ANBL0531.

**Sources.** https://www.cancer.gov/types/neuroblastoma/hp/neuroblastoma-treatment-pdq

### Editorial row 3

Confirmed, and this is the same defect as main ID 168, where the full analysis and the replacement sentence sit. In short: the stated 50 to 90 percent five-year survival range does not bound the chapter's own subgroup figures, since the molecular subgroups section puts the WNT subgroup above 95 percent and Group 3 at 40 to 65 percent. Apply the correction once, from main ID 168. One dependency to note: the SHH figure in that same subgroup list also needs correcting, because five-year survival in TP53-altered SHH tumors is 41 percent rather than the 70 to 88 percent band the chapter gives, so main ID 131 should be applied in the same pass to keep the floor of the summary range consistent with the list above it.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Editorial row 4

Confirmed, and this is the same defect as main ID 154, where the full analysis and the replacement string sit. In short: the residual-disease threshold for average-risk medulloblastoma is an area, 1.5 cm squared, which NCI's PDQ states four separate times, and the chapter gives it as a linear 1.5 cm. Because patients above the threshold are moved to high-risk treatment with craniospinal irradiation intensified to 36 Gy, measuring a length instead of a cross-sectional area misstratifies patients in both directions. Apply the correction once, from main ID 154. The replacement keeps the HTML entity for the less-than sign, which MDX requires; see finding 1.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

### Editorial row 5

Confirmed, and this is the same defect as main ID 135, where the full analysis and the replacement sentence sit. In short: the five-subtype list is pre-2016 WHO terminology, two of its entries, melanotic medulloblastoma and medullomyoblastoma, are not entities in the 2021 fifth-edition classification, and the pattern it omits, medulloblastoma with extensive nodularity, is the one with a distinct clinical meaning, since it is the exception to the rule that young age at diagnosis predicts a poor outcome. Apply the correction once, from main ID 135. Two knock-on points for the editors. The histopathology section that follows has subsections for classic, desmoplastic-nodular and large-cell anaplastic morphology but none for MBEN, so adding the entity to the list leaves a gap below it. And the 2021 classification's molecular types are already described in the preceding molecular subgroups section, so the chapter has the current scheme in one place and the superseded one in the next, which is worth reconciling in a single pass.

**Sources.** https://www.cancer.gov/types/brain/hp/child-cns-embryonal-treatment-pdq

## Chapter 35. Rare and Miscellaneous Cancers

28 rows needing a change.

### Main row 10

The counts are right for 2014 and the death share is wrong, and both problems have the same fix. ACS's 2014 estimates did give 12,020 new cases and 4,740 deaths for soft tissue including heart, so the raw figures were accurate when written. But 4,740 of the 585,720 cancer deaths ACS projected for 2014 is 0.8 percent, not approximately 2 percent, so the second share is roughly two and a half times too high and has been since the sentence was drafted. SEER's current statistics confirm the scale of the error: for 2026 SEER estimates 13,910 new soft tissue cancer cases, 0.7 percent of all new cancer cases, and 5,400 deaths, 0.9 percent of all cancer deaths. That is the other reason to rewrite rather than patch. A textbook sentence anchored to a single year twelve years in the past will keep ageing, and the current SEER figures give the same point with a live source behind it. The claim that extremity and trunk soft tissue sarcomas are more common than intraperitoneal and retroperitoneal cases is separate and not in question. Note that the figure caption below this paragraph repeats the 1 percent incidence statistic and will need the same treatment: see editorial finding 1.

**Replacement filed.**

> Soft tissue sarcomas are rare. SEER estimates 13,910 new cases and 5,400 deaths in the United States in 2026, about 0.7% of all new cancer diagnoses and about 0.9% of all cancer deaths.

**Sources.** https://seer.cancer.gov/statfacts/html/soft.html

### Main row 15

The first half of the sentence is right and the percentage has no identifiable referent. ACS states that osteosarcoma is the most common type of primary bone cancer overall, followed by chondrosarcoma and Ewing sarcoma, so the ranking stands, and the SEER-based population study by Mirabello and colleagues opens on the same statement. What the 20 percent is 20 percent of is the problem. It cannot be primary malignant bone tumors in children and adolescents, because the same SEER analysis puts osteosarcoma at 55 percent of specified malignant bone tumors in that age group, with Ewing sarcoma second at 36 percent. It cannot be all primary bone tumors across all ages either, because no approved or open source checked states a figure of that kind, and ACS notes that the ranking inverts in adults, where chondrosarcoma is the most common primary bone cancer. The replacement keeps the ranking, which is the part the chapter needs, and swaps the orphan percentage for the incidence figures NCI's PDQ actually publishes. One further point for the editors: ACS's qualifier about adults is worth carrying somewhere in this section, because the chapter's osteosarcoma text is written as though the disease were wholly pediatric and the following sentences then discuss patients aged 65 and over.

**Replacement filed.**

> Osteosarcoma, or osteogenic sarcoma, is the most common primary malignant bone tumor. NCI estimates an incidence of 5.4 cases per million per year in people aged 0 to 19 years, roughly 440 new cases a year in that age group in the United States, and osteosarcoma accounts for about 5% of childhood tumors.

**Sources.** https://www.cancer.org/cancer/types/bone-cancer/about/key-statistics.html, https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq

### Main row 17

The bimodal framing in the preceding sentence is correct and this sentence's figure is not. Mirabello and colleagues analyzed 3,482 osteosarcoma cases in SEER between 1973 and 2004 and reported the age distribution directly: ages 0 to 24 accounted for approximately 53 percent of all reported osteosarcoma cases, ages 25 to 59 for approximately 28 percent, and ages 60 to 85 and over for approximately 19 percent. So just over half of diagnoses occur under 25, not approximately 75 percent. The same study is the source for the bimodal claim, stating that osteosarcoma occurs most frequently in adolescents but that a second incidence peak exists among individuals over age 60, and ACS puts the same shape in plainer terms: most osteosarcomas occur between the ages of 10 and 30, teens are the most affected age group, and about 1 in 5 occur in people older than 60. The average age of 20 years could not be sourced at all and should come out; it is also hard to reconcile with a distribution in which nearly a fifth of cases are in people over 60. The replacement gives the shares that are published rather than a mean that is not.

**Replacement filed.**

> Just over half of osteosarcoma diagnoses occur before age 25. In a SEER analysis of 3,482 cases, ages 0 to 24 accounted for about 53% of cases, ages 25 to 59 for about 28%, and ages 60 and over for about 19%, the second peak that gives the disease its bimodal age distribution.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC2813207/, https://www.cancer.org/cancer/types/osteosarcoma/about/key-statistics.html

### Main row 26

There is a real number close to this one, but presenting it as a single average overstates what the literature supports. A 2025 systematic review of delay in the diagnosis of bone sarcoma, covering 36 studies, found that the average delay ranged from 7 weeks to 28 months depending on histology, tumor site and country, and it is within that review that the figure nearest the chapter's sits: Rougraff reported a duration of symptoms of 2.8 months for osteosarcoma, against 6.7 months for Ewing sarcoma, 9.8 months for high-grade sarcoma and 14.6 months for low-grade chondrosarcoma. The same review notes that osteosarcoma histology is associated with a shorter delay than other bone sarcomas, which is why 2.8 months is at the low end of the range. So the chapter is in the right place but is quoting one series as though it were the established average. The useful version keeps the clinical point the paragraph is making, that symptoms are present for months and are commonly misattributed to trauma, and makes the duration a range rather than a figure. Worth flagging that the sentences around this one, on pain attributed to trauma or vigorous exercise, read as older PDQ wording that the current osteosarcoma summary no longer carries, so there is no live NCI source for this part of the section.

**Replacement filed.**

> Symptoms are usually present for months before the diagnosis is made. Reported intervals vary widely by histology and health system, from about 7 weeks to 28 months across studies, with osteosarcoma at the shorter end of that range at about 2.8 months in one series.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11940577/

### Main row 32

Every condition named is genuine and the attribution to the 2020 WHO classification is not. The fifth edition of the WHO classification of soft tissue and bone tumors, published in 2020, lists secondary osteosarcoma as one entity under osteogenic tumors, with the single ICD-O code 9184/3, alongside low-grade central osteosarcoma, osteosarcoma NOS with its conventional, telangiectatic and small cell variants, parosteal osteosarcoma, periosteal osteosarcoma and high-grade surface osteosarcoma. That table is reproduced in the International Collaboration on Cancer Reporting dataset for primary bone tumors, which also places secondary osteosarcoma in the grade 3 high-grade group with the other high-grade osteosarcomas. There is no six-way subdivision of secondary osteosarcoma in the classification to cite. Paget disease, prior irradiation, bone infarction, chronic osteomyelitis, implants and fibrous dysplasia are all recognized settings in which secondary osteosarcoma arises, and the pre-check confirmed each of them individually in the literature, but they are clinical causes rather than WHO subtypes, and the pre-check was right to note that the usual clinical groupings do not come to six either. The replacement keeps the list and fixes what it is a list of.

**Replacement filed.**

> Secondary osteosarcoma arises in abnormal bone, most often in Paget disease of bone or in a previously irradiated field, and is also reported after bone infarction, in chronic osteomyelitis, around implants, and in fibrous dysplasia. The 2020 WHO classification treats secondary osteosarcoma as a single high-grade entity rather than subdividing it.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC10107487/

### Main row 36

The figures are exactly right and the passage is misleading anyway, because of what comes next in the source. PDQ's osteosarcoma summary gives precisely these numbers, that the 5-year relative survival rate increased from 40 percent to 72 percent in children younger than 15 years and from 56 percent to approximately 71 percent in adolescents aged 15 to 19 years, and the chapter reproduces the sentence verbatim. The next sentence in PDQ reads: however, there has been no substantial improvement since the 1980s. The chapter omits it, and the omission changes the meaning of the paragraph from a gain that stalled forty years ago into an ongoing improvement. That caveat is also the reason the section matters clinically, since it is why osteosarcoma is still treated with essentially the regimens of the 1980s. The pre-check could not verify the age-stratified comparison on the approved statistics domains because SEER's bone and joint statfacts page reports only a combined current figure of 68.7 percent for 2016 to 2022 with no age breakdown and no 1975 baseline; PDQ carries both. The fix is to restore the sentence rather than alter the numbers.

**Replacement filed.**

> For osteosarcoma, the 5-year relative survival rate increased over the same time from 40% to 72% in children younger than 15 years and from 56% to approximately 71% in adolescents aged 15 to 19 years. There has been no substantial improvement since the 1980s.

**Sources.** https://www.cancer.gov/types/bone/hp/osteosarcoma-treatment-pdq

### Main row 41

This is a real error and it looks like a transposition of two different statistics. The chapter says only 1 to 2 percent of rhabdomyosarcoma cases are found in adults. A 2013 analysis of 239 adolescent and adult rhabdomyosarcoma patients states the position plainly: rhabdomyosarcoma accounts for less than 1 percent of adult cancers and is reported to account for less than 4 percent of adult soft tissue sarcomas in the United States, but because cancer is a rare event during childhood, about four in 10 patients reported to have rhabdomyosarcoma are adults. In other words the small percentages belong to the denominator of adult cancer, not to the denominator of rhabdomyosarcoma, and the chapter has attached them to the wrong one. The real figure is roughly 40 percent, which is twenty to forty times the chapter's. This matters beyond arithmetic, because the paragraph is introducing rhabdomyosarcoma as a childhood disease and the correction is the reason adult rhabdomyosarcoma is a recognized clinical problem: the same paper reports 5-year overall survival of 20 to 40 percent for adults with localised disease against 60 to 80 percent in children. The pre-check marked the row unverified because the ACS rhabdomyosarcoma page is pediatric-only and does not address the adult share.

**Replacement filed.**

> Rhabdomyosarcoma accounts for less than 1% of adult cancers and fewer than 4% of adult soft tissue sarcomas, but because cancer is so uncommon in childhood, about four in ten reported rhabdomyosarcoma patients are adults, and their outcomes are substantially worse than those of children.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC3799290/

### Main row 42

Two of the three claims are confirmed and the age band on the third is wrong. ACS states that about 3 percent of all childhood cancers are rhabdomyosarcoma and that about 350 to 400 new pediatric cases occur each year in the United States, which confirms both the share and the case count the chapter gives in the next sentence; NCI's PDQ puts the same share more finely at approximately 2.7 percent of cancer cases among children aged 0 to 14 and 1.4 percent among adolescents and young adults aged 15 to 19. The most common childhood and adolescent soft tissue sarcoma is also correct. The 50 percent figure is where the sentence slips. PDQ's childhood soft tissue sarcoma summary states that rhabdomyosarcoma accounts for 50 percent of the soft tissue sarcomas in children aged 0 to 14 years, not in individuals younger than 20, and the distinction is not cosmetic: the adolescent years are when the nonrhabdomyosarcomatous sarcomas become common, which is the point the chapter itself makes two sections later. Two adjacent sentences the pre-check did not reach are worth the editors' attention. The histological subtype list that follows gives five subtypes including mixed-type, while the 2020 WHO classification distinguishes four, embryonal, alveolar, spindle cell/sclerosing and pleomorphic, and mixed-type is not among them. And the claim that pleomorphic and alveolar subtypes carry the poorest prognosis is half right at best: PDQ identifies alveolar histology as the unfavorable one, with 5-year survival of 65 percent against 82 percent for embryonal in 1,258 patients, treats pleomorphic rhabdomyosarcoma as an adult tumor whose childhood counterpart is rhabdomyosarcoma with diffuse anaplasia, and states that molecular characterization, specifically PAX3 or PAX7 fusion with FOXO1, has replaced histopathological assessment for risk assignment.

**Replacement filed.**

> RMS is a rare condition making up about 3% of all pediatric cancers and is the most common childhood and adolescent soft tissue sarcoma, comprising 50% of soft tissue sarcomas in children aged 0 to 14 years.

**Sources.** https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq, https://www.cancer.org/cancer/rhabdomyosarcoma/about/key-statistics.html

### Main row 50

The sentence is a near-verbatim lift from NCI's PDQ with the figures of an earlier edition, and the current edition has changed them. PDQ's childhood soft tissue sarcoma summary now reads that pediatric soft tissue sarcomas are a heterogenous group of malignant tumors that originate from primitive mesenchymal tissue and account for 6 percent of all childhood tumors, rhabdomyosarcomas 3 percent and other soft tissue sarcomas 3 percent. The chapter has 7 percent, 4 percent and 3 percent. That is why the chapter contradicts itself: an earlier sentence in the same file gives rhabdomyosarcoma as 3 percent of all pediatric cancers, matching both ACS and the current PDQ, and this one gives 4 percent. Updating to the current PDQ figures resolves the internal inconsistency and the external one in a single edit, which is the right way to handle editorial finding 2 as well. PDQ adds a figure the chapter could use in place of the bracketed breakdown if the editors prefer prose, that the nonrhabdomyosarcomatous soft tissue sarcomas account for approximately 3.5 percent of all childhood tumors. The following sentence, that nonrhabdomyosarcomatous sarcomas are more common in adolescents and adults, is consistent with PDQ's age-distribution table and needs no change.

**Replacement filed.**

> Pediatric soft tissue sarcomas are a heterogenous group of malignant tumors that originate from primitive mesenchymal tissue and account for 6% of all childhood tumors (rhabdomyosarcomas, 3%; other soft tissue sarcomas, 3%).

**Sources.** https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq

### Main row 57

The claim is probably in the right neighbourhood and it cannot be sourced as written, while a better and more useful figure can be. A 2019 analysis of SEER and national registry data for thymic cancer states that thymoma, although rare, is the most common anterior mediastinal tumor, accounting for up to 50 percent of all anterior mediastinal masses. That is the figure the chapter's own surrounding sentences are reaching for, since the sentence before this one says thymomas and thymic carcinomas are the most common mass of the anterior mediastinum. A share of all mediastinal neoplasms across every compartment is a different and much softer quantity, and 20 percent could not be confirmed on any approved or open source checked; the pre-check reached the same conclusion from the ACS thymus page. It is also worth noting that NCI's PDQ gives a figure numerically identical to the chapter's but for a different denominator, stating that thymic carcinomas account for approximately 20 percent of all thymic epithelial tumors, which is a plausible origin for the slip. The replacement states the anterior mediastinal share, which is both citable and the clinically relevant one, and adds PDQ's overall rarity figure.

**Replacement filed.**

> Thymic epithelial tumors account for up to 50% of all anterior mediastinal masses, although they represent only about 0.2% to 1.5% of all malignancies.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6938371/, https://www.cancer.gov/types/thymoma/hp/thymoma-treatment-pdq

### Main row 58

This is wrong by roughly two decades, and the registry data are unambiguous. The chapter says thymomas and thymic carcinomas commonly occur between the fourth and sixth decades of life. The 2019 SEER and National Program of Cancer Registries analysis of 2001 to 2015 found that the age-specific incidence of thymic cancer rose continuously to a peak in the 70 to 74 year age group at 1.06 per 100,000 and fell in older groups, with the peak for thymoma specifically at 70 to 79 years and for thymic carcinoma at 70 to 74 years. So the peak is the seventh and eighth decades, not the fourth to sixth. The pre-check called this unverified on the grounds that the ACS and SEER pages do not state an age range; the registry literature does, and it contradicts the chapter rather than merely failing to confirm it. The sentence that follows is also wrong and the pre-check did not reach it. The chapter says no sexual or racial predilection exists. The same analysis reports that the age-standardized rate of thymic cancer was higher in men than in women, that Asian and Pacific Islander patients had the highest incidence of thymoma followed by Black and then White patients, and that age-specific incidence was highest in men aged 60 to 64 and women aged 65 to 69. One further note on the opening paragraph: the chapter states that thymic epithelial tumors have the lowest tumor mutational burden of all adult cancers, where PDQ says of all solid tumors in adults, and the narrower wording is the defensible one.

**Replacement filed.**

> They occur most often in the seventh and eighth decades of life, with incidence peaking between ages 70 and 79. Incidence is higher in men than in women and varies by race, with the highest rates of thymoma reported in Asian and Pacific Islander patients.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6938371/

### Main row 83

The percentages are right, the endpoint has been dropped, and the endpoint is the part that makes the comparison meaningful. PDQ's childhood thymoma summary states that patients with thymomas who were treated in an earlier era, from 1973 to 1989, had a 10-year survival rate of 18 percent, and that patients who were treated between 1991 and 2008 had a survival rate of 75 percent. The chapter inverts the order and keeps both numbers but carries no time horizon at all, so a reader cannot tell whether 75 against 18 compares like with like. It does not quite: PDQ attaches 10-year to the earlier cohort and leaves the later one unqualified, which is unsurprising given that a patient treated in 2008 could not have ten years of follow-up when the review was published. That asymmetry is worth stating rather than hiding. PDQ also gives two qualifiers the chapter omits, that patients with thymomas had worse survival than patients with lymphomas in the same series, and that the presence of metastatic disease and treatment without surgery were associated with a worse outcome. The replacement restores the endpoint and the era-of-treatment caveat.

**Replacement filed.**

> In the same registry review, children with thymomas treated in the earlier era of 1973 to 1989 had a 10-year survival rate of 18%, compared with a reported survival rate of 75% for those treated between 1991 and 2008, a comparison limited by the shorter follow-up available for the later cohort.

**Sources.** https://www.cancer.gov/types/thymoma/hp/child-thymoma-treatment-pdq

### Main row 105

The threshold is real and the chapter has given it the wrong job. In current practice a pre-evacuation hCG above 100,000 milli-international units per milliliter is a risk marker for persistent disease after a mole has already been diagnosed, not a test that distinguishes a complete mole from a partial one. NCI's PDQ lists pre-evacuation serum beta-hCG greater than 100,000 IU/L among the features that identify patients at heightened risk of postmolar gestational trophoblastic disease, alongside age over 40, a large-for-dates uterus, a large uterine molar mass, ovarian cysts over 6 cm, preeclampsia, hyperthyroidism and hyperemesis. A 2021 review in Obstetrics and Gynecology gives the same list in the same terms. On the diagnostic question the chapter is asking, the published contrast is qualitative rather than numeric: an educational case review tabulates beta-hCG as markedly increased in complete moles and slightly increased in partial moles, and names ultrasound and p57 immunostaining as what actually separates the two. The pre-check attributed figures of 52 percent and 41 percent to that review; those figures are not in it, so the chapter's claim is not contradicted so much as misframed. The replacement states both roles.

**Replacement filed.**

> Markedly elevated hCG is characteristic of a complete hydatidiform mole, whereas levels in a partial mole are only slightly raised. A pre-evacuation level above 100,000 mIU/mL is used as a marker of heightened risk for postmolar gestational trophoblastic neoplasia rather than as a diagnostic threshold.

**Sources.** https://www.cancer.gov/types/gestational-trophoblastic/hp/gtd-treatment-pdq, https://pmc.ncbi.nlm.nih.gov/articles/PMC7813445/

### Main row 108

The low-risk half is confirmed and the high-risk figure is above every source checked. On low-risk disease NCI's PDQ states that ultimate cure rates are generally 99 percent or more and that almost all low-risk gestational trophoblastic neoplasia patients are ultimately cured, so almost 100 percent survival is accurate. On high-risk disease PDQ reports a large consecutive case series of 272 patients with up to 16 years of follow-up in which EMA/CO produced a complete remission rate of 78 percent, and more than two-thirds of those who did not respond or who relapsed could be salvaged with cisplatin-containing regimens, yielding a long-term cure rate of 86.2 percent with a 95 percent confidence interval of 81.9 to 90.5 percent. The chapter's 91 to 93 percent sits entirely above that interval, and the ACS patient guide the pre-check used gives 80 to 90 percent, so both sources put the chapter too high. PDQ adds that when cisplatin and etoposide were added to EMA/CO a 9 percent improvement in survival was reported, which may be the origin of a higher number, but that is an increment in one series rather than a standing survival rate. One terminology point: FIGO risk scoring applies to gestational trophoblastic neoplasia as a whole, not to choriocarcinoma specifically, so low-risk and high-risk gestational choriocarcinoma is loose usage.

**Replacement filed.**

> Low-risk gestational trophoblastic neoplasia is cured in 99% or more of cases with chemotherapy. For high-risk disease, multiagent chemotherapy with EMA/CO followed by cisplatin-based salvage where needed gives a long-term cure rate of about 86% (95% CI, 81.9% to 90.5%).

**Sources.** https://www.cancer.gov/types/gestational-trophoblastic/hp/gtd-treatment-pdq

### Main row 109

Three of the four elements hold and the first age peak names the wrong stage of life. The incidence is right: a 2020 open-access review of adrenocortical carcinoma gives 0.72 per million in the United States and 0.5 to 2 per million worldwide, the range the chapter uses. The bimodal shape is right too, but the same review states that adrenocortical carcinoma presents with a bimodal distribution in children younger than 5 years and adults aged 40 to 60 years. The chapter has the first peak in early adulthood, which is a different population entirely, and the second as 40 to 50 rather than 40 to 60. NCI's PDQ is consistent with the review, giving a median age at diagnosis of 46 years and noting that although the disease mainly occurs in adults, children may be affected. The female excess is confirmed in direction but the chapter's figure is at the low end: the review reports that adrenocortical carcinoma occurs 1.5 to 2.5 times more often in female than male patients, which implies a female share above 60 percent, while a Korean nationwide survey of 204 patients found 53.9 percent female. Given that spread, 55 to 60 percent is reasonable as a central estimate and worth keeping. Note for the editors that the ACS adrenal cancer key-statistics page the pre-check cited now returns a 404, so that verdict cannot be rechecked at its own URL.

**Replacement filed.**

> Adrenocortical carcinoma (ACC) is a rare disease with an annual worldwide incidence of 0.5 to 2 cases per million people, with two distinct age distribution peaks: the first in children younger than 5 years and the second between 40 and 60 years, with women more often affected (55% to 60%).

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8797314/, https://www.cancer.gov/types/adrenocortical/hp/adrenocortical-treatment-pdq

### Main row 110

The range is genuine and it has been attached to the wrong quantity. The 2020 review of adrenocortical carcinoma states that the disease has an incidence of 1.3 percent of all childhood cancers versus 0.02 percent to 0.2 percent of adult cancers. That is a share of cancer incidence, not of cancer deaths, and the chapter has turned it into the latter. The same review does report a death share, from the NIH Office of Rare Diseases, and it is a single figure rather than a range: deaths from adrenocortical carcinoma account for 0.2 percent of the deaths annually. The review does not say what that 0.2 percent is a share of, so it should not be quoted as a proportion of cancer deaths without qualification. Either way the chapter's number is the right order of magnitude only at the top of its range and wrong at the bottom by a factor of ten, and the sentence misdescribes what the figure measures. The qualitative half of the sentence is confirmed: PDQ notes that adrenal tumors are common while adrenocortical carcinomas are rare and lethal, and the review opens by stating that adrenal tumors are present in 3 to 10 percent of the population and that most are small benign nonfunctioning adenomas. The replacement keeps that comparison and gives both shares correctly labelled.

**Replacement filed.**

> ACC is far less common than cortical adenomas and pheochromocytoma, accounting for 0.02% to 0.2% of adult cancers and 1.3% of childhood cancers.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8797314/

### Main row 126

The shape is right and two of the three bands need adjusting. Based on the ENSAT staging system the 2020 review reports a 5-year survival rate of 66 to 82 percent for stage I, 58 to 64 percent for stage II, 24 to 50 percent for stage III and 0 to 17 percent for stage IV. Against that, the chapter's 60 to 80 percent for disease confined to the adrenal space is a fair summary of stages I and II combined. Its 35 to 50 percent for locally advanced disease has the right ceiling and a floor about ten points too high, since stage III runs down to 24 percent. And its 0 to 28 percent for metastatic disease has a ceiling well above the published 17 percent; NCI's PDQ independently puts 5-year survival for stage IV tumors at usually less than 20 percent, which agrees with the review and not with 28 percent. The pre-check noted that this exact figure set appears in a SEER-based conditional-survival study on PMC, which is likely where the chapter took it from, but the ENSAT-based ranges and PDQ agree with each other and should be preferred for a staging sentence. The replacement uses ENSAT stages, which is also how the chapter's own staging discussion is framed.

**Replacement filed.**

> Five-year survival rate is 66% to 82% for ENSAT stage I and 58% to 64% for stage II, 24% to 50% for locally advanced stage III disease, and 0% to 17% for metastatic stage IV disease.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8797314/, https://www.cancer.gov/types/adrenocortical/hp/adrenocortical-treatment-pdq

### Main row 138

The number traces to a real study and only reaches 17.6 percent if a variant of uncertain significance is counted as a mutation. Bandera and colleagues screened germline DNA from 17 consecutive patients with papillary serous carcinoma of the peritoneum and found that two of the 17, 11 percent with a 95 percent confidence interval of 0.07 to 0.37, carried the 185delAG germline BRCA1 mutation; both showed allelic loss of the normal BRCA1 allele in their tumor, one had a striking family history and the other a personal history of breast cancer. A third patient had a previously undescribed single base pair substitution in exon 11 producing a missense change, with no family or personal history and no loss of heterozygosity in the tumor. Three of 17 is 17.6 percent, which is almost certainly where the chapter's figure comes from, but the authors' own headline is 11 percent and the third case is precisely the kind of finding that would not be called pathogenic today. The denominator of 17 patients also makes any percentage here very soft, as the confidence interval shows. The pre-check reached the same area from different papers, citing a Thai cohort with 17.3 percent for BRCA1 and BRCA2 combined across ovarian, tubal and peritoneal cancer and an Ashkenazi Jewish cohort with 41 percent, which together show how strongly the rate depends on the population. The replacement states the finding as the study reports it.

**Replacement filed.**

> Germline BRCA1 mutations have been identified in EOPPC at a rate comparable to that in serous ovarian cancer. In a series of 17 consecutive patients with papillary serous peritoneal carcinoma, 2 (11%) carried a pathogenic BRCA1 mutation, and reported rates vary widely with the population studied.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/9764635/

### Main row 140

The direction is right and both halves are overstated. A SEER-18 analysis of 1,689 malignant peritoneal mesothelioma cases diagnosed between 2000 and 2018 found that 937 patients, 55.4 percent, were male. A 55 to 45 split is a slight majority, not a disease that primarily affects men. On age, the same cohort breaks down as 0.3 percent under 20, 4.2 percent aged 20 to 34, 15.3 percent aged 35 to 49, 31.3 percent aged 50 to 64, 36.7 percent aged 65 to 79 and 12.0 percent aged 80 and over. So patients aged 65 and over are 48.7 percent, under half, and the single largest band below that is 50 to 64, much of which falls below 60. The honest summary is that most patients are over 50, which is how the study itself puts it at 80 percent aged 50 or older. Two adjacent points for the editors. The preceding clause, that malignant peritoneal mesothelioma is associated with asbestos exposure in 33 to 50 percent of cases, is in the published range but the same study notes that recent work suggests the association between peritoneal mesothelioma and asbestos is less strong than the well-established link for pleural mesothelioma, which is worth a qualifier. And the study gives a useful figure the chapter lacks, that malignant peritoneal mesothelioma accounts for 10 to 30 percent of mesothelioma cases diagnosed in the United States.

**Replacement filed.**

> This condition affects men slightly more often than women (55% of cases) and is a disease of middle and later life, with 80% of patients aged 50 or older at diagnosis and the largest single group aged 65 to 79.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC9818958/

### Main row 151

The sentence bundles three cancers together and the evidence separates them sharply, with two of the three pointing the other way. A 2025 systematic review of 138 national and international guidelines found that HIPEC had robust positive recommendations only for pseudomyxoma peritonei, in 90.9 percent of guidelines, and for mesothelioma, in 90.0 percent. For primary epithelial ovarian cancer it was controversial at 42.3 percent and for colorectal cancer controversial at 38.0 percent, and it was contraindicated for recurrent ovarian cancer in 80.0 percent of guidelines and for gastric cancer in 62.4 percent. The underlying randomized evidence agrees: a systematic review of the eight randomized controlled trials concludes that cytoreductive surgery with HIPEC should be standard of care in women with stage III or greater epithelial ovarian cancer undergoing interval cytoreduction, that cytoreductive surgery with systemic chemotherapy should be standard for colorectal peritoneal metastases with HIPEC given only within a trial, and that the role of HIPEC in gastric peritoneal metastases is uncertain. So the only unqualified standard-of-care indications are the two the chapter does not mention, and gastric cancer, which it does, is the one guidelines most often rule out. The replacement states the indication-by-indication position. The next sentence, on cytoreductive surgery combined with HIPEC having changed the approach to peritoneal malignancy, is not in dispute and needs no change.

**Replacement filed.**

> Hyperthermic intraperitoneal chemotherapy (HIPEC) is established treatment for pseudomyxoma peritonei and peritoneal mesothelioma, and for stage III or greater epithelial ovarian cancer at interval cytoreduction. Its role in colorectal peritoneal metastases remains contested and is recommended only within clinical trials, and most guidelines do not recommend it for gastric cancer.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC12222385/, https://pmc.ncbi.nlm.nih.gov/articles/PMC7617159/

### Main row 154

Both numbers come from one study and both have been assigned to the wrong thing. The source is EVOCAPE 1, a French multicenter prospective study of 370 patients with peritoneal carcinomatosis from non-gynecologic malignancies, of which 125 were of gastric origin and 118 of colorectal origin. Its headline result is that mean and median overall survival for the whole cohort were 6.0 and 3.1 months respectively. Those are the chapter's 6 and 3, and they are a mean and a median for all 370 patients, not two medians for two primary sites. The by-site medians from the same study, as reported in the subsequent literature, are 5.2 months for colorectal and 3.1 months for gastric carcinomatosis. So the gastric figure happens to land correctly and the colorectal one is about 15 percent too high, and the sentence misrepresents what kind of statistic each is. Worth adding that EVOCAPE 1 reported survival varying strongly with peritoneal stage, from 9.8 months for stage I disease with granulations under 5 mm to 3.7 months for stage IV with masses over 2 cm, so a single figure per primary site hides the factor that matters most. These are also historical controls from conventional treatment in 2000, which is the context in which the chapter uses them and which the sentence should say.

**Replacement filed.**

> In the EVOCAPE 1 prospective study of 370 patients treated conventionally, median survival was 5.2 months for peritoneal carcinomatosis of colorectal origin and 3.1 months for gastric origin, confirming a clearly limited prognosis without cytoreductive surgery.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/10640968/, https://pmc.ncbi.nlm.nih.gov/articles/PMC2639355/

### Main row 155

Similar is doing too much work in a sentence that carries no number of its own. For diffuse malignant peritoneal mesothelioma, median survival rates of less than one year are reported in most existing studies, which is roughly twice the 5.2 and 3.1 months the preceding sentence gives for colorectal and gastric carcinomatosis rather than comparable to them. The SEER analysis of 1,689 cases shows why a flat comparison does not work: survival in this disease is dominated by histological subtype, with a median of 16.6 months for epithelioid against 2.0 months for sarcomatoid tumors, a nearly eightfold difference that no single word can stand in for. The same review that supplies the colorectal and gastric figures also notes that in selected series treated with cytoreductive surgery and HIPEC, median survival in peritoneal mesothelioma ranges between 34 and 92 months, so the prognosis depends as much on treatment and selection as on the disease. The sentence as written also does not say what it is comparing, since the chapter never states a systemic-chemotherapy-only survival figure for mesothelioma. The replacement gives the range and names the subtype effect, which is the clinically actionable part.

**Replacement filed.**

> For peritoneal mesothelioma treated without cytoreductive surgery, median survival is usually reported as under one year, but it depends heavily on histology, with a median of 16.6 months for epithelioid tumors against 2.0 months for sarcomatoid tumors.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC2639355/, https://pmc.ncbi.nlm.nih.gov/articles/PMC9818958/

### AI-Only row 112

The sanity check is right and the source settles it in one line. NCI's PDQ on adrenocortical carcinoma states that biochemical hormone testing reveals that up to 80 percent of tumors are functioning, and that symptoms related to excessive hormone secretion are the main reason patients seek medical attention, with unspecific abdominal symptoms second and incidental discovery a small percentage. So most adrenocortical carcinomas are functioning, and this sentence has it backwards. The check was also right that the chapter contradicts itself: the Clinical Presentation section and the Pediatric Considerations section both state that most adrenocortical tumors are functioning, and both are correct. This is the sentence to change, not those. A Korean nationwide survey of 204 patients supports the same direction from the clinical side, finding 81.9 percent symptomatic at diagnosis with abdominal pain the most common complaint. The corrected sentence should keep the incidental-finding point, which is real and growing, since PDQ notes that more adrenocortical carcinomas are being diagnosed at early stages because of the widespread use of high-quality imaging. See editorial finding 4, which is the same defect.

**Replacement filed.**

> Up to 80% of adrenocortical carcinomas are hormonally functioning, and symptoms of hormone excess are the commonest reason patients present. The remainder are non-functional and present as an abdominal mass or an incidental imaging finding.

**Sources.** https://www.cancer.gov/types/adrenocortical/hp/adrenocortical-treatment-pdq

### Editorial row 1

The duplication is real, the caption will go out of sync once main ID 10 is applied, and the finding is worth widening because the same risk runs through the chapter. On the narrow point: the figure caption repeats the 1 percent incidence statistic from the body text, and the body sentence is being rewritten because its companion figure, approximately 2 percent of cancer-related deaths, is wrong by a factor of about two and a half. SEER's current estimates put soft tissue cancer at 0.7 percent of new cancer cases and 0.9 percent of cancer deaths, so the caption's approximately 1 percent survives rounding but should be refreshed with the body text and attributed, not left as an orphaned copy of a 2014 figure. On the wider point, which the pre-check did not reach: a ten-word shingle sweep of the chapter against the NCI PDQ summaries and the open-access reviews it draws on finds 13 verbatim runs totalling 439 words, 12.1 percent of the chapter's 3,619 words. The longest are a 61-word run in the sarcomas file reproducing PDQ's childhood cancer mortality and osteosarcoma survival sentences, and a 59-word run in the thymic tumors file reproducing PDQ's Clinical Features paragraph. The thymic tumors file is the worst affected, with 301 of its 489 words, 62 percent, copied from the two thymoma PDQ summaries across eight separate runs. None of it is attributed in the chapter. PDQ content is in the public domain and may be reused, so this is a sourcing and voice problem rather than a rights problem, but at this density the section is a transcription rather than a synthesis, and the copied passages are also where the chapter has inherited PDQ's figures without PDQ's caveats: see main IDs 36 and 83. Chapter 34 was swept the same way and came back at 0.6 percent, so this is specific to Chapter 35.

**Replacement filed.**

> - *Figure 35.2.1: Soft Tissue Sarcoma:* Drawing showing different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves. Soft tissue sarcomas are rare, accounting for about 0.7% of new cancer diagnoses in the United States.

**Sources.** https://seer.cancer.gov/statfacts/html/soft.html

### Editorial row 2

Confirmed, and one edit fixes both figures. The chapter gives rhabdomyosarcoma as 3 percent of all pediatric cancers in the Epidemiology section and as 4 percent in the Other Soft Tissue Sarcomas section, inside a 7 percent, 4 percent, 3 percent breakdown of pediatric soft tissue sarcoma. The 3 percent is right: ACS states that about 3 percent of all childhood cancers are rhabdomyosarcoma, and NCI's PDQ puts it at approximately 2.7 percent for ages 0 to 14 and 1.4 percent for ages 15 to 19. The 4 percent comes from an older edition of PDQ's childhood soft tissue sarcoma summary; the current edition reads 6 percent of all childhood tumors, rhabdomyosarcomas 3 percent, other soft tissue sarcomas 3 percent. So the breakdown sentence should be updated to the current PDQ figures, which removes the internal contradiction and aligns the chapter with both external sources at once. The replacement sentence sits on main ID 50; apply it there rather than twice. No separate edit is needed for the Epidemiology sentence on this account, though it does need the age-band correction described at main ID 42.

**Sources.** https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq

### Editorial row 3

Confirmed, and this is the most consequential omission in the chapter. The thymic tumors section never mentions myasthenia gravis, although NCI's PDQ states that myasthenia gravis is the most common autoimmune paraneoplastic disease associated with thymoma and that in reported series approximately 30 to 65 percent of patients with thymoma have been diagnosed with it, with autoantibodies to the acetylcholine receptor and to titin. The gap is sharpened by what the chapter does include: its Clinical Presentation paragraph says that about one-third of patients present with symptoms arising from the underlying tumor or from the presence of associated autoimmune paraneoplastic diseases, so it refers to the paraneoplastic syndromes without naming the one that defines the disease clinically. PDQ also names hypogammaglobulinemia and autoimmune pure red cell aplasia as the next most common, and notes that thymoma-associated immunodeficiency raises the risk of opportunistic infection. A single sentence after the one-third sentence closes the gap. The editors should note that this section is also the most heavily copied part of the chapter, with 301 of its 489 words, 62 percent, taken verbatim from the two thymoma PDQ summaries, so adding the association in the chapter's own words is worth doing on both counts. See editorial finding 1.

**Replacement filed.**

> The most common of these is myasthenia gravis, which is diagnosed in approximately 30% to 65% of patients with thymoma and is mediated by autoantibodies to the acetylcholine receptor and to titin; hypogammaglobulinemia and autoimmune pure red cell aplasia are the next most frequent.

**Sources.** https://www.cancer.gov/types/thymoma/hp/thymoma-treatment-pdq

### Editorial row 4

Confirmed, and the literature points the same way the finding does. NCI's PDQ on adrenocortical carcinoma states that biochemical hormone testing reveals that up to 80 percent of tumors are functioning and that symptoms of hormone excess are the main reason patients seek medical attention. So of the chapter's two contradictory statements, the Clinical Presentation and Pediatric Considerations claim that most adrenocortical tumors are functioning is the correct one, and the Pathophysiology and Molecular Biology sentence saying that in most cases adrenocortical carcinoma is non-functional is the error. That is also the direction the finding proposes. A Korean nationwide survey of 204 patients found 81.9 percent symptomatic at diagnosis, consistent with a functioning majority. The replacement sentence sits on AI-Only ID 112, which is the same defect reached from the hallucination check; apply it once. One point for the editors beyond the contradiction: the corrected sentence should keep the incidental-finding clause rather than delete it, because PDQ notes that more adrenocortical carcinomas are now being diagnosed at early stages owing to the widespread use of high-quality imaging, so the non-functioning incidentaloma presentation is real and increasing even though it is the minority.

**Sources.** https://www.cancer.gov/types/adrenocortical/hp/adrenocortical-treatment-pdq

### Editorial row 5

Confirmed, and NCI uses the fuller name throughout. PDQ's thymoma and thymic carcinoma summary states that the staging system proposed by Masaoka in 1981 and modified by Koga in 1994 is most commonly used, with the modified system being recommended by the International Thymic Malignancies Interest Group, and its staging table is headed Masaoka-Koga Staging System for Thymoma, 1994. So Masaoka-Koga is the current term and the chapter's the Masaoka system names the superseded 1981 version. PDQ also notes that to establish consistency in the staging of thymic epithelial tumors a TNM classification was developed by the International Association for the Study of Lung Cancer together with ITMIG, which is the system the chapter refers to as the AJCC TNM system, so both halves of the chapter's sentence can be made more precise in one edit. For the editors' information, PDQ reports that when the Masaoka system was applied to a series of 85 surgically treated patients, 5-year survival was 96 percent for stage I, 86 percent for stage II, 69 percent for stage III and 50 percent for stage IV, which is the evidence behind the chapter's next sentence on stage being the more important indicator of overall survival.

**Replacement filed.**

> Several different systems are used for the staging of thymomas, including the AJCC TNM system developed by the International Association for the Study of Lung Cancer with the International Thymic Malignancies Interest Group, and the Masaoka-Koga system, the 1994 Koga modification of Masaoka's 1981 staging system.

**Sources.** https://www.cancer.gov/types/thymoma/hp/thymoma-treatment-pdq

## Chapter 36. Palliative and Supportive Care

13 rows needing a change.

### Main row 7

The program is real and correctly named, and the list of what it did is the part that does not hold up. On the name, the pre-check could not find it because it searched who.int; the confirmation is in the journal literature, where Stjernswaerd, Colleau and Ventafridda published The World Health Organization Cancer Pain and Palliative Care Program: past, present, and future in the Journal of Pain and Symptom Management in 1996, with the lead author's affiliation given as the Cancer and Palliative Care Unit, World Health Organization, Geneva. A second open-access review dates the establishment of the WHO Cancer Pain Relief Programme to 1984 and notes that a country's morphine consumption was taken as the indicator of progress. So the chapter has the program right. The three activities it names are a different matter. The documented WHO strategy, set out by the same author in 2007, has four components: appropriate policies, adequate drug availability, education of policy makers, health care workers and the public, and implementation of palliative care services at all levels. Education is there, and policies correspond loosely to the chapter's shared strategies, but adequate drug availability is the component the program is best known for and the chapter omits it, while developing a global network of support could not be sourced to any WHO description of the program. The replacement keeps the program and substitutes its documented components for the invented ones.

**Replacement filed.**

> The analgesic ladder was part of the WHO Cancer Pain and Palliative Care Program, whose public health strategy rested on four components: appropriate national policies, adequate availability of opioid analgesics, education of policy makers, health care workers and the public, and implementation of palliative care services at every level of the health system.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/8754982/, https://pubmed.ncbi.nlm.nih.gov/17482035/

### Main row 9

Accurate for the 1986 ladder, stated as though it were current practice, and the current sources say something different. The classic ladder does carry the rule the chapter describes: the 2020 review of the ladder lists its recommendations as by mouth, by the clock, by the ladder, for the individual and with attention to detail, and states that providers are advised to move up one step when there is persistent pain. Two problems follow. First, the chapter calls these the three main principles and quotes only by the clock, by the mouth and by the ladder, leaving out the two that matter most for individual prescribing, attention to the individual and attention to detail. Second, the present-tense framing is no longer right. WHO's 2019 guidelines are organized around the choice of analgesic when initiating pain relief rather than around a mandatory first step, and NCI's health-professional summary on cancer pain states plainly that for moderate pain, weak opioids such as codeine or tramadol or lower doses of strong opioids such as morphine, oxycodone or hydromorphone are often administered. A patient with moderate pain at presentation is therefore not required to begin on a nonopioid. The replacement keeps the five classic principles, which are worth teaching, and stops asserting the strict Step 1 start as current guidance. This sentence and the step lists below it are the same defect seen from two directions: see main ID 15 and editorial finding 1.

**Replacement filed.**

> The principles of the WHO analgesic ladder are by the mouth, by the clock, by the ladder, for the individual, and with attention to detail: analgesics should be given orally whenever possible, at regular intervals rather than on demand, and escalated by step for persistent pain, with the dose titrated to the individual patient. Current guidance is less rigid about the starting point, and patients presenting with moderate pain may be started on either a weak opioid or a low dose of a strong opioid.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC7038776/, https://www.cancer.gov/about-cancer/treatment/side-effects/pain/pain-hp-pdq

### Main row 15

The pre-check is right and the trial it could not reach is the one that settles the point. Morphine is a step III strong opioid at any dose, and the randomized trial that put low-dose morphine into this part of the ladder says so in its own opening line: Bandieri and colleagues set out to test whether moderate pain should be treated with either step II weak opioids or low-dose step III strong opioids. In their 240-patient open-label trial, 118 on low-dose morphine and 122 on a weak opioid, the primary outcome was met by 88.2 percent of the low-dose morphine group against 57.7 percent of the weak-opioid group, an odds ratio of 6.18 with a 95 percent confidence interval of 3.12 to 12.24 and P less than .001, with similar adverse effects. NCI's health-professional summary carries the same distinction, listing codeine and tramadol as the weak opioids and morphine, oxycodone and hydromorphone as strong opioids given at lower doses for moderate pain, and separately noting that low-dose morphine of up to 30 mg orally per day provided better analgesia than weak opioids. So low-dose morphine is an alternative to step II, not a member of it, and the bullet as written teaches the pharmacology wrongly. This is the same defect as editorial finding 1 and one edit fixes both: the low-dose morphine bullet should move out of the Step 2 list and become a note under it.

**Replacement filed.**

> - Low-dose morphine, which is a low dose of a step III strong opioid rather than a weak opioid, may be used in place of a step II opioid for moderate pain and gave better analgesia than codeine or tramadol in a randomized trial

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26644526/, https://www.cancer.gov/about-cancer/treatment/side-effects/pain/pain-hp-pdq

### Main row 34

The count is right and two of the four labels are narrower than the concept they stand for. The literature on Saunders' total pain describes it as multi-dimensional, with suffering that may be simultaneously physical, psychological, emotional, social, spiritual or existential; an integrative review of total pain in oncology palliative care groups the published evidence under physical, social, emotional and spiritual factors. Against that, the chapter's physical noxious stimuli and emotional discomfort map cleanly onto the physical and psychological domains, but interpersonal conflicts is a subset of the social domain and the nonacceptance of one's death is a subset of the spiritual and existential one. A reader meeting the concept here would take away a narrower framework than the one Saunders described, and would miss the two domains most often responsible for pain that does not respond to analgesia: financial and family circumstances on the social side, and loss of meaning on the spiritual side. The fix is to name the four domains as the literature does and keep the chapter's specifics as examples, which is also the shape editorial finding 2 proposes. Note for the editors that the sentence before this one, crediting Saunders with the concept, is correct and well documented.

**Replacement filed.**

> The concept of total pain encompasses 4 components: physical pain from noxious stimuli, psychological and emotional distress, social suffering such as family conflict, isolation and financial strain, and spiritual or existential distress, including the nonacceptance of one's death.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC10702238/, https://pmc.ncbi.nlm.nih.gov/articles/PMC9511321/

### Main row 118

The figure is at the low end of what the evidence supports, it is attached to the wrong population, and the pre-check's own number is not in the study it cites. NCI's health-professional summary on adjustment to cancer reports prevalence rates of distress in patients with cancer ranging from 22 percent to 58 percent, and states that pooled results from multiple studies suggest that approximately 40 percent of cancer patients report significant distress. The multicenter study the pre-check reached for is Carlson and colleagues' screening of 55 North American cancer centers, and it found that of 4,664 cases, 46 percent, 2,157 patients, experienced significant distress on a Distress Thermometer score of 4 or more; the 35.1 percent the pre-check attributed to it does not appear in the paper. Against a pooled estimate of 40 percent and a large screening study at 46 percent, approximately one-third understates the burden. The second problem is the denominator. Both of those figures are for patients with cancer, most of them in or near active treatment, while the chapter's sentence says cancer survivors, which in this chapter's own usage means people who have completed treatment. The replacement gives the range and the pooled figure and says whom they describe.

**Replacement filed.**

> Distress is common in patients with cancer, with reported prevalence ranging from 22% to 58% across studies and pooled results suggesting that approximately 40% report significant distress, and it is associated with a reduced quality of life.

**Sources.** https://www.cancer.gov/about-cancer/coping/feelings/anxiety-distress-hp-pdq, https://pubmed.ncbi.nlm.nih.gov/30592249/

### Main row 145

This is a misattribution and both sides of it are checkable. WHO's palliative care fact sheet defines the field as an approach: palliative care is an approach that improves the quality of life of patients, adults and children, and their families who are facing problems associated with life-threatening illness, and it prevents and relieves suffering through the early identification, correct assessment and treatment of pain and other problems, whether physical, psychosocial or spiritual. The words specialized medical care do not appear anywhere in it. They belong to a different organization: the Center to Advance Palliative Care and its patient-facing site both open with the sentence palliative care is specialized medical care for people living with a serious illness, followed by the same relief-of-symptoms and quality-of-life framing the chapter uses. So the chapter has taken the CAPC definition and credited it to WHO. The distinction is not cosmetic for a textbook. An approach can be delivered by any clinician in any setting, which is the whole basis of the generalist palliative care the chapter later advocates, whereas specialized medical care implies a specialist service and is the narrower American framing. The replacement states WHO's definition in WHO's terms and leaves the specialist framing to be introduced where the chapter discusses palliative care teams.

**Replacement filed.**

> The World Health Organization defines palliative care as an approach that improves the quality of life of patients and their families who are facing the problems associated with life-threatening illness, through the prevention and relief of suffering by means of early identification and impeccable assessment and treatment of pain and other problems, whether physical, psychosocial or spiritual.

**Sources.** https://www.who.int/news-room/fact-sheets/detail/palliative-care, https://www.capc.org/about/palliative-care/

### Main row 152

A one-word addition that turns a quotation into a paraphrase, and the quotation is retrievable. The full 2002 WHO definition with its nine characteristics is reproduced in the consensus paper that redefined palliative care in 2020, and the relevant bullet reads: integrates the psychological and spiritual aspects of patient care. The chapter writes integrates the physical, psychological and spiritual aspects of care. Physical care is covered by a different bullet in the same list, provides relief from pain and other distressing symptoms, which the chapter already carries as its first bullet, so the addition also makes the chapter's own list redundant. The underlying idea is not wrong, which is why this is a sourcing fix rather than a factual one: the list is presented as WHO's characteristics of palliative care and should match them. Note for the editors that the chapter gives six of WHO's nine characteristics, which is a reasonable selection for a textbook, but the three it leaves out include the two that most often need stating, that palliative care offers a support system to help the family cope during the illness and in bereavement, and that it is applicable early in the course of illness alongside treatments intended to prolong life.

**Replacement filed.**

> - It integrates the psychological and spiritual aspects of patient care

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8096724/, https://www.who.int/news-room/fact-sheets/detail/palliative-care

### Main row 153

This bullet is not WHO's, and the list it sits in is presented as WHO's. The nine characteristics of palliative care in WHO's 2002 definition are reproduced in full in the 2020 consensus paper on redefining palliative care: relief from pain and other distressing symptoms; affirming life and regarding dying as a normal process; intending neither to hasten nor postpone death; integrating the psychological and spiritual aspects of patient care; offering a support system to help patients live as actively as possible until death; offering a support system to help the family cope during the illness and in bereavement; using a team approach, including bereavement counseling where indicated; enhancing quality of life and possibly influencing the course of illness; and being applicable early in the course of illness alongside life-prolonging therapies. There is no item about giving the patient and family control or decision-making power, and the phrase does not appear in WHO's current fact sheet either. Patient and family autonomy is a real and central palliative care value, so the sentence should not simply be deleted; it should either be attributed to a source that states it or replaced by one of the WHO characteristics the chapter has omitted. The replacement does the latter, since the family-support characteristic is the one the chapter most needs and currently lacks. Two smaller points for the editors: the bullet's her family should be their family, since the surrounding list is not about a specific patient, and the same correction applies wherever the chapter uses a gendered singular for a generic patient.

**Replacement filed.**

> - It offers a support system to help the family cope during the patient's illness and in their own bereavement

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8096724/, https://www.who.int/news-room/fact-sheets/detail/palliative-care

### Main row 187

Two of the three benefits are established by the trial the sentence rests on and the third is contradicted by the cost analysis of that same trial. Temel and colleagues randomized 151 patients with newly diagnosed metastatic non-small cell lung cancer to early palliative care integrated with standard oncologic care or standard care alone, and reported better quality of life in the early palliative care group, a mean FACT-L score of 98.0 against 91.5 with P equal to .03, fewer depressive symptoms, 16 percent against 38 percent with P equal to .01, less aggressive end-of-life care, 33 percent against 54 percent with P equal to .05, and longer median survival, 11.6 months against 8.9 months with P equal to .02. The cost analysis of the same cohort, published by Greer and colleagues, found early palliative care associated with a lower mean total cost per day of 117 dollars but with a p-value of 0.13, and its stated conclusion is that the delivery of early palliative care does not appear to increase overall medical care expenses, which is a very different claim from reducing them. Within that analysis, hospice costs were higher in the early palliative care group by a mean of 1,053 dollars with p equal to 0.07 and chemotherapy costs lower by 757 dollars with p equal to 0.03, while costs for emergency department visits and hospitalizations did not differ significantly either over the study or at the end of life. That last finding also undercuts the sentence immediately after this one, which claims decreased emergency department utilization and reduced inpatient readmission rates; that evidence comes from inpatient palliative care consultation studies in mixed populations rather than from the metastatic cancer trials, and the chapter should say so or drop the claim.

**Replacement filed.**

> Early utilization of palliative care has been correlated with improved survival and improved quality of life in patients with metastatic cancer, and with no increase in the overall cost of care.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20818875/, https://pubmed.ncbi.nlm.nih.gov/27167637/

### Main row 195

The three pathways listed are real but they are the criteria for being enrolled in Medicare at all, not for electing the hospice benefit, and presenting them here makes hospice look narrower than it is. NCI's page on care choices for advanced cancer sets out what the hospice benefit actually requires: a statement from both the attending doctor and the hospice medical director that the patient has a life expectancy of 6 months or less, and a signed statement from the patient choosing hospice care, with recertification if the patient lives longer than 6 months. Age, duration of disability and end-stage kidney disease appear nowhere in it. The practical consequence of the chapter's version is a false negative inference: a 42-year-old with metastatic cancer who is covered under Medicare would read this list and conclude that hospice is unavailable to them, when the only questions are whether they hold the Part A benefit and whether the two physicians certify the prognosis. The replacement separates the two things, keeping the general enrolment pathways where they belong as context and stating the hospice-specific requirements as the eligibility criteria. Note for the editors that the Eligibility Criteria heading above this list covers the Medicare hospice benefit specifically, which is what makes the conflation visible.

**Replacement filed.**

> - Enrolled in Medicare Part A, which is reached at age 65, after 24 months of Social Security disability benefits, or with end-stage kidney disease
> - Certified as having a life expectancy of 6 months or less by both the attending physician and the hospice medical director
> - Has signed a statement electing hospice care rather than regular Medicare benefits for the terminal illness
> - Receiving care from a hospice that is Medicare certified

**Sources.** https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/hospice-fact-sheet

### Editorial row 1

Confirmed, and the resolution is not a matter of adding a nuance but of moving the drug. Morphine is a step III strong opioid at any dose, and the trial that established low-dose morphine's place in moderate cancer pain frames it that way itself: Bandieri and colleagues asked whether moderate pain should be treated with either step II weak opioids or low-dose step III strong opioids, and found the primary outcome met by 88.2 percent on low-dose morphine against 57.7 percent on a weak opioid in 240 patients, an odds ratio of 6.18 with a 95 percent confidence interval of 3.12 to 12.24. NCI's health-professional summary draws the same line, naming codeine and tramadol as the weak opioids and morphine, oxycodone and hydromorphone as strong opioids used at lower doses for moderate pain. So the finding is right that the chapter has morphine in two steps at once, and right that the low-dose-substitution nuance is what is missing, but the bullet cannot stay where it is with a qualifier attached, because a reader scanning the three lists will carry away that low-dose morphine is a weak opioid. The replacement sentence belongs on main ID 15 and should be applied there once: the bullet comes out of the Step 2 list and becomes a note beneath it. The Step 3 list, which already carries morphine, needs no change.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26644526/, https://www.cancer.gov/about-cancer/treatment/side-effects/pain/pain-hp-pdq

### Editorial row 2

Confirmed, and the replacement sits on main ID 34. The literature on Saunders' total pain describes suffering that may be simultaneously physical, psychological, emotional, social, spiritual or existential, and an integrative review of total pain in oncology palliative care organizes the published evidence under physical, social, emotional and spiritual factors. The chapter's four labels are physical noxious stimuli, emotional discomfort, interpersonal conflicts and the nonacceptance of one's death. The first two are fine. The finding is right that interpersonal conflicts and the nonacceptance of one's death are narrower than the social and spiritual domains they stand in for, and the practical cost is specific: a reader taught this version will not look for financial hardship, loss of role or isolation under social suffering, or for loss of meaning and hope under spiritual distress, and those are the components most often behind pain that does not respond to opioid titration. Keeping the count at four and the chapter's examples as examples, while naming the four domains as the literature does, fixes it in one sentence. Apply the replacement at main ID 34 rather than twice.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC10702238/, https://pmc.ncbi.nlm.nih.gov/articles/PMC9511321/

### Editorial row 3

The finding is correct and understates the problem. The chapter's two United Kingdom sentences are not merely an unflagged switch of health system; they are a 67-word verbatim run from the evidence review that supports NICE guideline NG142 on end-of-life care for adults, which reads that in 2017 Hospice UK estimated that one in four people, approximately 118,000, who require end of life care and their families are not able to access the expert care they need at the end of life, and that this is particularly true for people with conditions other than cancer and that people from economically and socially deprived areas, BAME communities and LGBT people can experience barriers to accessing end of life care services. The facts are right, as recorded at main IDs 234 and 235, so nothing needs correcting. Three things need doing. The passage should be quoted and attributed, because NICE material is under copyright and is the only non-public-domain source copied in this chapter; a ten-word shingle sweep of the whole chapter against its sources finds 11 verbatim runs totalling 249 words, 7.0 percent of the chapter's 3,551 words, and every other run comes from NCI's PDQ summaries or WHO, which are freely reusable. The paragraph needs a transition naming the jurisdiction, since everything above it is the United States Medicare hospice benefit. And BAME should be updated or marked as a 2017 quotation, since United Kingdom bodies including NHS England have moved away from the term. The replacement opens the paragraph with the attribution and the jurisdiction; the two sentences that follow it can then stand as a quotation.

**Replacement filed.**

> Access to end-of-life care is uneven in every health system, not only in the United States. In the United Kingdom, the evidence review supporting NICE guideline NG142 reports a 2017 Hospice UK analysis which estimated that one in four people, approximately 118,000, who require end-of-life care and their families are not able to access the expert care they need at the end of life.

**Sources.** https://www.nice.org.uk/guidance/ng142/evidence/c-barriers-to-accessing-end-of-life-care-services-pdf-6955526992

## Chapter 37. Survivorship

19 rows needing a change.

### Main row 3

The pre-check is right that the figure is out of date, and the size of the gap is worth stating plainly. The American Cancer Society's Cancer Atlas, drawing on IARC's 2022 estimates, says there are close to 54 million people worldwide who are currently living within five years of a cancer diagnosis. 33 million is about 39 percent below that, so the sentence reports a far older number in the present tense and gives the reader no date to judge it by. There is a second problem the pre-check did not raise. The two sentences in front of it give the United States count, more than 16.9 million Americans with a history of cancer alive on January 1, 2019, and that is a different measure: everyone alive who has ever been diagnosed, with no five-year window. The global figure is five-year prevalence only. Setting the two side by side without saying so invites the reader to treat 16.9 million as a share of 33 million, which it is not. The replacement gives the current figure, dates it, and names the measure.

One thing from the whole-workbook sweep that falls outside the flagged rows but belongs with this one. The chapter carries three different United States survivor counts, each accurate to the source the pre-check matched it against and each now out of date: more than 16.9 million alive on January 1, 2019 at main ID 2 in this file, approximately 15.5 million at main ID 83 in 37.4 Rehabilitation and Reintegration, which is the January 1, 2016 figure, and a projection to 26.1 million by 2040 in the Figure 37.1.1 caption, which NCI built on that same 2016 base. The current number from an approved domain is the American Cancer Society's: as of January 1, 2025, about 1 out of every 18 Americans, 18.6 million people, was a cancer survivor, and that number is projected to exceed 22 million by 2035. Rows 2, 11 and 83 are marked as not needing expert review, so I have not changed their decisions, but the editors should refresh all three together with this one rather than leaving 15.5, 16.9 and 18.6 million in the same chapter.

**Replacement filed.**

> Globally, close to 54 million people were living within five years of a cancer diagnosis in 2022, on IARC's estimates. That is a five-year prevalence figure, narrower than the United States count, which includes everyone alive with a history of cancer.

**Sources.** https://canceratlas.cancer.org/burden-of-cancer/cancer-survivorship/, https://www.cancer.org/research/cancer-facts-statistics/survivor-facts-figures.html

### Main row 13

The claim is accurate and I located the source the approved-domain list could not reach. Both sentences are a verbatim copy of the conclusion of the abstract of Harrington, Hansen, Moskowitz, Todd and Feuerstein, "It's not over when it's over: long-term symptoms in cancer survivors, a systematic review," International Journal of Psychiatry in Medicine 2010;40(2):163-181, which reads: "Based on longitudinal and cross-sectional evidence, cancer survivors can experience symptoms for more than 10 years following treatment. These symptoms were present in survivors of all four cancer types who underwent a wide variety of treatment." So nothing here is invented, and the pre-check's UNVERIFIED verdict reflects the restriction to cancer.org, seer.cancer.gov and gco.iarc rather than a defect in the claim. Two things do need fixing. First, "all four cancer types" has no antecedent. The four are breast, gynecological, prostate and colorectal, which the review names and which this chapter names only much later, in section 37.5; a reader of 37.2 has nothing to attach the phrase to. Second, the sentence gives no hint that it is reporting a systematic review rather than a single study, which matters because the review's scope is what makes the ten-year claim worth making. The replacement names it and the four cancers inside this sentence, which is what the next sentence needs in order to make sense. Note the cross-tab link: that next sentence, "These symptoms were present in survivors of all four cancer types who underwent a wide variety of treatment," is carried separately as AI-Only ID 14 and passed the hallucination sanity check, correctly, since it is a faithful quotation. It needs no edit of its own once this sentence names the four cancers, so the correction should be applied here and once only.

**Replacement filed.**

> Based on longitudinal and cross-sectional evidence from a systematic review of survivors of the four most common cancers (breast, gynecological, prostate, and colorectal), cancer survivors can experience symptoms for more than 10 years following treatment.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20848873/

### Main row 15

Accurate quotation, wrong population, and a figure that has since been superseded. The sentence is a word-for-word copy, punctuation and all, of a sentence in the Institute of Medicine's 2003 report Childhood Cancer Survivorship: Improving Care and Quality of Life, in the chapter on late effects of childhood cancer. The report reads: as many as two-thirds of survivors will experience a late effect of chemotherapy or radiation, defined as any chronic or late occurring outcome, physical or psychosocial, that persists or develops beyond five years from the diagnosis of the cancer. It is supported there by four citations (Garre et al., 1994; Oeffinger et al., 2000; Stevens et al., 1998; Vonderweid et al., 1996). The survivors in that report are survivors of childhood cancer, and the same chapter's summary makes the population explicit: "Estimates are that as many as two-thirds of survivors will experience a late effect, with perhaps a quarter of survivors experiencing one that is severe or life-threatening." Chapter 37 places the sentence in the opening general paragraph of 37.2, many paragraphs above the section on pediatric survivors and with nothing in or near it to limit the population, so it reads as a claim about adult survivors too. The estimate is also 23 years old and has been overtaken in its own population: the Childhood Cancer Survivor Study found that among 10,397 survivors, 62.3 percent had at least one chronic condition and 27.5 percent had a severe or life-threatening one, with the cumulative incidence of any chronic condition reaching 73.4 percent by 30 years after diagnosis. The replacement keeps the definition, which is worth teaching, restores the population, and gives the current figures. Note that this sentence is also the start of a long verbatim run; see editorial finding 1.

**Replacement filed.**

> Research on survivors of childhood cancer demonstrates that as many as two-thirds will experience a late effect of chemotherapy or radiation, defined as any chronic or late occurring outcome, physical or psychosocial, that persists or develops beyond five years from the diagnosis of the cancer. In the Childhood Cancer Survivor Study, 62.3 percent of 10,397 survivors had at least one chronic health condition and 27.5 percent had a severe or life-threatening one.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK221735/, https://pubmed.ncbi.nlm.nih.gov/17035650/

### Main row 26

The risk-factor list is right and the number inside the parenthesis is wrong. Like the sentence before it, this is copied verbatim from the National Academies' 2018 workshop proceedings, where Oeffinger's list reads "unhealthy behaviors (e.g., tobacco use, sedentary lifestyle, obesity), aging (patients 65 and older account for two-thirds of cancers), genetic factors, treatment exposures from the first cancer, and interactions among these factors," cited to Travis et al., 2018. The qualitative list is well supported and matches the American Cancer Society's own framing of second-cancer risk. The parenthetical does not survive a check against an approved domain. SEER's Stat Facts page for cancer of any site gives the distribution of new cases by age as 30.8 percent at 65 to 74, 19.9 percent at 75 to 84 and 7.3 percent above 84, which is 58.0 percent at age 65 and older, not two-thirds. Two-thirds is much closer to the share of cancer deaths in that age band, where the same page gives 29.4 percent plus 28.2 percent plus 16.9 percent, about three-quarters. Since seer.cancer.gov is one of this chapter's approved statistics domains, the right number was available and should replace the workshop's. The replacement changes only the parenthetical.

**Replacement filed.**

> The factors contributing to a subsequent primary cancer include unhealthy behaviors (e.g., tobacco use, sedentary lifestyle, obesity), aging (adults 65 and older account for about 58 percent of new cancer diagnoses in the United States), genetic factors, treatment exposures from the first cancer, and interactions among these factors.

**Sources.** https://seer.cancer.gov/statfacts/html/all.html, https://www.ncbi.nlm.nih.gov/books/NBK538366/

### Main row 38

The number is right and the label on it is wrong. Hjorth and colleagues, writing for the PanCare network in the European Journal of Cancer in 2015, state that "it is estimated that there are between 300,000 and 500,000 childhood cancer survivors in Europe," and the same paper is explicit that this is an estimate rather than a registry count, because epidemiologic data on the number of European childhood cancer long-term survivors are not available. So the figure is sourced and the pre-check's inability to find it on gco.iarc is a limitation of the approved-domain list. What needs correcting is the description. The chapter calls it "The European survivor population," which in a chapter about cancer survivorship in general reads as all European cancer survivors, a figure in the many millions. The sentence does sit under a pediatric heading, but it is the only sentence in that paragraph that names a population and it is the kind of sentence that gets quoted on its own. The replacement names the population, marks the range as an estimate, and keeps the chapter's point about follow-up care.

**Replacement filed.**

> An estimated 300,000 to 500,000 survivors of childhood cancer are living in Europe, and that population continues to expand, highlighting the growing need for specialized long-term follow-up care.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5916870/

### Main row 39

The number is right and the endpoint attached to it is not the published one. Oeffinger and colleagues' Childhood Cancer Survivor Study report in the New England Journal of Medicine in 2006 followed 10,397 adult survivors of childhood cancer diagnosed between 1970 and 1986 and found, 30 years after diagnosis, a cumulative incidence of 73.4 percent (95% CI, 69.0 to 77.9) for any chronic health condition and 42.4 percent (95% CI, 33.7 to 51.2) for "severe, disabling, or life-threatening conditions or death due to a chronic condition." The chapter's "more than 40 percent" is that 42.4 percent, so the figure is confirmed and the pre-check's UNVERIFIED verdict reflects only the approved-domain restriction. But the chapter drops two parts of a composite endpoint: "disabling," and more seriously "or death due to a chronic condition." A cumulative-incidence estimate that counts deaths is not the proportion of survivors who develop a condition, and in a textbook that distinction matters because the endpoint is what a reader will go on to cite. The replacement states the endpoint as published and adds the any-condition figure, which is the more arresting of the two and is currently missing from the chapter.

**Replacement filed.**

> In the Childhood Cancer Survivor Study, the cumulative incidence of any chronic health condition among survivors of childhood cancer reached 73.4 percent 30 years after diagnosis, and the cumulative incidence of severe, disabling, or life-threatening conditions, or death due to a chronic condition, was 42.4 percent.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/17035650/

### Main row 45

This is the chapter's clearest factual error and it has a traceable origin. The sentence is a verbatim copy of a bulleted list in the National Academies' 2018 workshop proceedings, where Barbara Andersen's presentation is summarized as "Cancer patients who are most at risk of psychological and/or behavioral difficulties include (Andersen et al., 2014): Those with a prior history of anxiety or mood disorders; Men; The aged (risk rises at age 55 and older); Those who are alone, either actually or functionally," and so on. The cited paper is Andersen and colleagues' American Society of Clinical Oncology guideline adaptation on screening, assessment and care of anxiety and depressive symptoms in adults with cancer, Journal of Clinical Oncology 2014;32:1605-1619. I read that paper in full. It contains no such risk-factor list, and the words "men," "male," "female," "gender," "age 55," "socioeconomic" and "toxic" do not appear anywhere in it, so the citation does not support the two demographic items. NCI's PDQ summaries point the other way. The health-professional summary on depression puts "female gender" in its Table 1 of risk factors for cancer-related depression, marked as a high-risk factor, and reports a study in which participants who met criteria for a depressive or anxiety disorder "were significantly younger than the other participants"; the anxiety and distress summary names younger age among the variables associated with posttreatment distress. The same depression summary says where male sex and older age do belong: under suicide risk, where "as in the general population, suicide risk is higher in male patients with cancer than in female patients." Completed suicide is a much rarer and separate outcome from psychological and behavioral difficulty, and conflating the two is the most likely source of the error. The replacement keeps the five items that hold up and reverses the two that do not.

**Replacement filed.**

> Research demonstrates that cancer patients who are most at risk of psychological and/or behavioral difficulties include those with a prior history of anxiety or mood disorders; women; younger patients; those who are alone, either actually or functionally; individuals who are unemployed or are of low socioeconomic status; patients receiving the most toxic therapies; and individuals with progressive disease or recurrence.

**Sources.** https://www.cancer.gov/about-cancer/coping/feelings/depression-hp-pdq, https://pmc.ncbi.nlm.nih.gov/articles/PMC4090422/

### Main row 47

The pre-check suspected a fabricated combination of numbers; what actually happened is that the chapter copied a workshop summary without checking it. The sentence is verbatim from the National Academies' 2018 workshop proceedings, where it is attributed to Chida et al., 2008. That paper is Chida, Hamer, Wardle and Steptoe, "Do stress-related psychosocial factors contribute to cancer incidence and survival?", Nature Clinical Practice Oncology 2008;5(8):466-475, and its own abstract does not match the chapter's description of it. It is a review of stress-related psychosocial factors in general rather than of depression; its study counts are 165 studies for cancer incidence, 330 for survival and 53 for mortality, none of them 50; and its site-specific findings report poorer survival in breast, lung, head and neck, hepatobiliary, and lymphoid or hematopoietic cancers, not in stomach or colorectal cancer. The paper itself sits behind a subscription, so I could not check whether a hazard ratio of 1.34 appears somewhere in its subgroup tables; what is checkable from the abstract is that neither the study count nor the list of four cancers matches what the paper reports. The honest fix is to use a meta-analysis that is open access and reports exactly this, by cancer type. Ungvari and colleagues, in GeroScience in 2025, pooled 65 cohort studies and found depression diagnosed after a cancer diagnosis associated with significantly higher cancer-specific mortality in colorectal cancer (HR 1.83, 95% CI 1.47 to 2.28), prostate cancer (HR 1.74, 1.36 to 2.23), lung cancer (HR 1.59, 1.36 to 1.86) and breast cancer (HR 1.23, 1.13 to 1.34), with a 38 percent increase across mixed cancer types.

**Replacement filed.**

> A meta-analysis of 65 cohort studies found that depression diagnosed after a cancer diagnosis was associated with significantly higher cancer-specific mortality, with hazard ratios of 1.83 for colorectal cancer, 1.74 for prostate cancer, 1.59 for lung cancer, and 1.23 for breast cancer, and a 38 percent increase across mixed cancer types.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC12972437/, https://pubmed.ncbi.nlm.nih.gov/18493231/

### Main row 65

Two counts are right and the clause joining them inverts the study's main finding. The sentence is verbatim from the National Academies' 2018 workshop proceedings, which attributes it to Cheville et al., 2008. The paper is Cheville, Troxel, Basford and Kornblith, "Prevalence and treatment patterns of physical impairments in patients with metastatic breast cancer," Journal of Clinical Oncology 2008;26:2621-2629. It studied a consecutive sample of 163 community-dwelling patients with metastatic breast cancer; 92 percent of them (150 of 163) had at least one physical impairment, and among the 530 impairments identified, 484 (92 percent) required a rehabilitation intervention and 469 (88 percent) required physical or occupational therapy. So not all 530 required PT or OT, as the chapter implies. The larger problem is "not detected during hospitalization." The cohort was outpatient by design, and the paper's central result runs the other way: impairments detected during hospitalization were overwhelmingly more likely to receive a rehabilitation intervention (odds ratio 87.9, 95% CI 28.5 to 271.4) and physical or occupational therapy (odds ratio 558.8, 95% CI 187.0 to 1,669.6), while overall only 30 percent of impairments requiring rehabilitation services and 21 percent of those requiring PT or OT were treated at all. The replacement states the study as published and keeps the chapter's point, which is the scale of the unmet need.

**Replacement filed.**

> In one study of 163 community-dwelling patients with metastatic breast cancer, 530 physical impairments were identified, of which 469 (88 percent) required physical therapy and/or occupational therapy, yet only 21 percent of the impairments requiring that therapy received it.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/18509174/

### Main row 66

The prevalence half is exact and the treatment half rests on the wrong denominator. Pergolotti, Deal, Lavery, Reeve and Muss, in the Journal of Geriatric Oncology in 2015, studied 529 older adults with cancer at a median age of 71 and found that 64.5 percent had at least one potentially modifiable functional deficit and 41 percent had at least two, which matches the chapter's "341 (approximately 64 percent)" precisely. The 9 percent describes a different group. Of the 529 patients, 341 had a functional deficit, 116 of those returned a completed geriatric assessment within one month of their clinic visit, and the paper reports that "9% (10/111) received OT/PT within a year after the GA." So the base is 111 patients, not the 341 that the chapter's "only 9 percent of the patients with these impairments" points at, and the numerator is 10 patients, which is thin enough that it should not be presented as a bare percentage. The replacement keeps both findings and states the base for the second. This sentence is also part of a verbatim stretch copied from the National Academies proceedings; see editorial finding 1.

**Replacement filed.**

> In another study of 529 older adults with cancer, 64.5 percent had potentially modifiable functional deficits and needed physical or occupational therapy, but among the 111 patients whose subsequent care could be followed, only 9 percent (10 patients) received such therapy within a year.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC4459887/

### Main row 69

This is the review's own conclusion with three words inserted into it. The source is Mewes, Steuten, IJzerman and van Harten, "Effectiveness of Multidimensional Cancer Survivor Rehabilitation and Cost-Effectiveness of Cancer Rehabilitation in General: A Systematic Review," The Oncologist 2012;17:1581-1593, whose abstract reads: "Studies published so far report statistically significant benefits for multidimensional interventions over usual care, most notably for the outcomes fatigue and physical functioning." The chapter reproduces that sentence word for word and inserts "quality of life," between the two named outcomes, which turns a claim the review made into one it declined to make. The review's own quality-of-life results are the reason it declined: effect sizes for quality of life ranged from -0.12 (95% CI, -0.45 to 0.20), which includes no effect at all, to 0.98 (95% CI, 0.69 to 1.29). The review also describes its evidence base as "scarce and dominated by breast cancer studies," across 16 effectiveness studies and 6 cost-effectiveness studies. Restoring the sentence and reporting the quality-of-life range separately is both accurate and more informative than the current version. The same paragraph's closing claim about strong evidence is handled at AI-Only ID 68.

**Replacement filed.**

> Studies published so far report statistically significant benefits for multidimensional interventions over usual care, most notably for the outcomes fatigue and physical functioning. Effect sizes for quality of life were inconsistent, ranging from -0.12 (95% CI, -0.45 to 0.20) to 0.98 (95% CI, 0.69 to 1.29).

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC3528391/

### Main row 85

The figure is real and sourced, and the approved-domain restriction is the only reason the pre-check could not place it. The sentence is verbatim from the National Academies' 2018 workshop proceedings, where Cathy Bradley's presentation is summarized as "Regarding treatment factors, in one study, about half of women with breast cancer reported that cancer treatment interfered with their physical efforts at work (Bradley et al., 2007b)." The reference is Bradley, Neumark, Luo and Schenk, "Employment and cancer: findings from a longitudinal study of breast and prostate cancer survivors," Cancer Investigation 2007;25(1):47-54, a study of almost 800 employed patients. That article is not open access, so I could not read the individual percentage in the original; what is verifiable is that a National Academies publication reports it and attributes it to a named study. The defect is framing. The chapter gives the figure with no study, no population and no period, so a reader cannot tell it comes from one longitudinal cohort of employed breast and prostate cancer patients surveyed in the mid-2000s, and the sentence that follows opens with "These women," which has nothing to refer back to. The replacement supplies the frame that the next sentence needs.

**Replacement filed.**

> In a longitudinal study of nearly 800 employed breast and prostate cancer patients, about half of the women with breast cancer reported that cancer treatment interfered with their physical efforts at work.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK538366/, https://pubmed.ncbi.nlm.nih.gov/17364557/

### Main row 86

Same source as main ID 85, same gap, plus a pronoun with no antecedent. The four percentages appear verbatim in the National Academies' 2018 workshop proceedings: "These women also reported difficulty with concentration (31 percent), the ability to do analysis (28 percent), keeping the pace set by others (39 percent), and learning new things (20 percent) (Bradley et al., 2007b)." So they come from the same Cancer Investigation study as the preceding sentence. That article is behind a subscription, so I could not confirm the four numbers against the original; the proceedings are a National Academies publication and do report and attribute them. What needs fixing is that "These women" in the chapter points at a group the chapter never identified, because the sentence before it names no study and no cohort. If main ID 85 is revised as suggested, this sentence can keep its numbers and simply say whose they are. The replacement does that and nothing more.

**Replacement filed.**

> The same women also reported difficulty with concentration (31 percent), the ability to do analysis (28 percent), keeping the pace set by others (39 percent), and learning new things (20 percent).

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK538366/, https://pubmed.ncbi.nlm.nih.gov/17364557/

### Main row 99

The figure was right for 2015 and has been superseded twice since. The 2015 report Caregiving in the U.S., from the National Alliance for Caregiving and AARP, states that "an estimated 43.5 million adults in the United States have provided unpaid care to an adult or a child in the prior 12 months," at an overall prevalence of 18.2 percent. Two corrections follow. The word "unpaid" is doing real work and the chapter drops it: the estimate counts family and other unpaid caregivers, not paid care, which is what makes it a statement about families rather than about the workforce. And the number is eleven years old in a 2026 textbook. The same partnership's Caregiving in the U.S. 2025, released in July 2025, reports that 63 million Americans, nearly 1 in 4 adults, provided ongoing care for an adult or a child with a complex medical condition or a disability in the past year, an increase of 20 million since 2015, of whom 59 million were caring for someone over 18. On the ranking, the 2015 report does place cancer fourth, and the editors should know how thin that ranking is: cancer is cited by 7 percent of caregivers as the recipient's main problem, behind "old age" at 14 percent, Alzheimer's or dementia at 8 percent and surgery or wounds at 8 percent, and tied with mobility at 7 percent, and the report cautions that these are caregivers' own perceptions and "may not mirror independent health statistics." Both sentences in this paragraph are part of a verbatim run copied from the National Academies 2018 workshop proceedings; see editorial finding 1.

**Replacement filed.**

> An estimated 63 million adults in the United States, nearly 1 in 4, provided ongoing unpaid care for an adult or a child with a complex medical condition or disability in the preceding 12 months, up from 43.5 million in 2015, and in the 2015 survey cancer was the fourth most commonly cited main reason a care recipient needed care, at 7 percent.

**Sources.** https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers/, https://www.aarp.org/pri/topics/ltss/family-caregiving/caregiving-in-the-united-states-2015/

### Main row 102

The source exists and the word "persist" misdescribes what it did. The sentence is verbatim from the National Academies' 2018 workshop proceedings, where it is attributed to Kim et al., 2010, that is Kim, Kashy, Spillers and Evans, "Needs assessment of family caregivers of cancer survivors: three cohorts comparison," Psycho-Oncology 2010;19(6):573-582. That article is not open access and has no PMC deposit, so I could not verify the 38 percent and 21 percent in the original. What the abstract does establish is the design, and the design settles the wording: the instrument was "developed and validated with caregivers at three different survivorship phases: at 2 months (n=162), 2 years (n=896), and 5 years (n=608) post-diagnosis." Those are three separate cross-sectional samples of different people, not one group followed over time, so 38 percent in the 2-year sample and 21 percent in the 5-year sample cannot be described as distress that "persists at 5 years." It is a lower prevalence in a different group, and the fall from 38 to 21 is as consistent with survivorship-stage differences or sample composition as with anything happening inside families over time. For the prevalence itself there is a readable and far larger estimate: a meta-analysis of 30 studies covering 21,149 caregivers of cancer patients found a pooled prevalence of depression of 42.30 percent (95% CI, 33.31 to 51.29) and of anxiety of 46.55 percent (95% CI, 35.59 to 57.52). The time dimension the chapter is reaching for does survive, in weaker form, in what the Kim abstract actually claims: unmet psychosocial need was "a consistent and strong predictor of poor mental health across all phases of survivorship," and the authors conclude that interventions will help caregivers "not only during the time of diagnosis and treatment but years after." The replacement keeps that, without the false suggestion that one cohort was followed and its distress measured twice.

**Replacement filed.**

> A meta-analysis of 30 studies covering 21,149 caregivers of cancer patients found a pooled prevalence of depression of 42.3 percent (95% CI, 33.3 to 51.3) and of anxiety of 46.6 percent (95% CI, 35.6 to 57.5), and separate cross-sectional surveys of caregivers at 2 years and at 5 years after the patient's diagnosis show that elevated distress is still present years into survivorship.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6181540/, https://pubmed.ncbi.nlm.nih.gov/19582798/

### Main row 103

The direction of the comparison is supported; the construct and the citation behind it are not. The sentence is verbatim from the National Academies' 2018 workshop proceedings, where it is attributed to Lambert et al., 2017, that is Lambert, Girgis, Descallar, Levesque and Jones, "Trajectories of mental and physical functioning among spouse caregivers of cancer survivors over the first five years following the diagnosis," Patient Education and Counseling 2017;100:1213-1221. That study has no comparison group of non-cancer caregivers at all. It followed spouse caregivers of patients with cancer only, measured SF-12 mental and physical component summary scores at 6 months and at 1, 2, 3.5 and 5 years, identified five trajectories for each, and describes itself as "the first study to document spouse caregivers' QOL over the first five years post-patient diagnosis." It therefore cannot support a comparison between cancer caregivers and caregivers of other kinds of patients. A direct comparison does exist and is readable: the National Alliance for Caregiving's 2016 Cancer Caregiving in the U.S. report found that half of cancer caregivers say they experience high levels of emotional stress, rating it 4 or 5 on a 5-point scale, "while non-cancer caregivers are significantly less likely to say that providing care is highly emotionally stressful (37%)." That is self-reported emotional stress rather than diagnosed anxiety and depression, which is the second thing the sentence needs to change.

**Replacement filed.**

> Half of cancer caregivers report high levels of emotional stress as a result of providing care, significantly more than the 37 percent of caregivers of people with other conditions who say the same.

**Sources.** https://web.archive.org/web/20190810134259/https://www.caregiving.org/wp-content/uploads/2016/06/CancerCaregivingReport_FINAL_June-17-2016.pdf, https://pubmed.ncbi.nlm.nih.gov/28089132/

### AI-Only row 68

The sanity check is right, and the review this sentence is summarizing contradicts it in its very next line. The sentence in front of this one is a near-verbatim lift from the conclusion of Sleight and colleagues, "A Systematic Review of Functional Outcomes in Cancer Rehabilitation Research," Archives of Physical Medicine and Rehabilitation 2022;103(9):1807-1826, which reads: "These findings provide evidence supporting the efficacy of rehabilitative interventions for individuals with a cancer history. The findings should be balanced with the understanding that many studies had moderate risk of bias and/or limitations in study quality by AAN criteria." The chapter keeps the first of those two sentences and drops the second, then writes its own version of the first with "strong" added and "into standard survivorship care" attached. The review supports neither addition. It covered 362 prospective, controlled trials across nine functional domains, with 71 percent reporting a statistically significant result for at least one functional outcome, and it states plainly that "most studies were categorized as class III in quality/bias" on the American Academy of Neurology scheme, which is the weakest of its controlled-study classes. The other review in this paragraph, Mewes and colleagues 2012, is no more supportive: it describes its own evidence base as "scarce and dominated by breast cancer studies." The replacement restores the caveat the chapter deleted and drops the word the sources do not carry. This row is also where the copying in this chapter turned up an extra source: Sleight 2022 was invisible to the first ten-word sweep until this sentence led me to it. See editorial finding 1, which covers the same escalation in the exercise paragraph of this file.

**Replacement filed.**

> These findings provide evidence supporting the efficacy of rehabilitative interventions for individuals with a cancer history, although the authors note that many of the studies carried a moderate risk of bias or limitations in study quality and most fell into the weakest controlled-study class.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC9339032/, https://pmc.ncbi.nlm.nih.gov/articles/PMC3528391/

### AI-Only row 75

The sanity check is right about the pattern, and the fix is better than either sentence. The sentence before this one is hedged, saying initial evidence indicates exercise "is feasible and may provide physiological and psychological benefits," and this one jumps to an unqualified endorsement with no new evidence introduced in between. What makes the leap unnecessary is that graded evidence exists and is more useful than a blanket claim: the 2018 American College of Sports Medicine International Multidisciplinary Roundtable concluded that specific doses of aerobic training, resistance training, or the two combined can improve anxiety, depressive symptoms, fatigue, physical functioning and health-related quality of life in cancer survivors, that every survivor should "avoid inactivity," and that "implications for other outcomes, such as peripheral neuropathy and cognitive functioning, remain uncertain." Naming the outcomes with sufficient evidence and the ones without it says more than "strongly supports" and is defensible against the source. One note on where the edit goes: the editorial tab's finding 1 quotes this sentence together with the hedged one in front of it, so the replacement is recorded there and should be applied once, at that finding, rather than twice. Editorial finding 1 also covers the same escalation in the rehabilitation paragraph of this file, which is handled at AI-Only ID 68.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8576825/

### Editorial row 1

The finding is correct on both counts, and while verifying it I found something larger that the editors need to decide about before this chapter ships.

On the finding itself: the escalation is real and avoidable, because graded evidence exists for both paragraphs. For exercise, the 2018 American College of Sports Medicine International Multidisciplinary Roundtable concluded that specific doses of aerobic training, resistance training, or the two combined can improve anxiety, depressive symptoms, fatigue, physical functioning and health-related quality of life, that every survivor should "avoid inactivity," and that "implications for other outcomes, such as peripheral neuropathy and cognitive functioning, remain uncertain." For the rehabilitation paragraph, the review the chapter is summarizing says of itself that "the evidence for multidimensional interventions and the economic impact of rehabilitation studies is scarce and dominated by breast cancer studies." Naming the outcomes that have sufficient evidence, and the ones that do not, is both shorter and stronger than "strongly supports." The replacement below rewrites the quoted pair. AI-Only ID 68 carries the matching correction for the rehabilitation sentence, which is a different paragraph and needs its own edit. AI-Only ID 75 is the second sentence of the pair quoted here, so its correction is the replacement below and should be applied once, here, rather than twice.

The larger issue is sourcing. A ten-word shingle sweep of all six files against the 26 sources used in this review finds 44 verbatim runs totalling 1,127 words, 32.5 percent of the chapter's 3,470 words, and 951 of those words, 27.4 percent of the chapter, come from a single document: the National Academies' 2018 workshop proceedings Long-Term Survivorship Care After Cancer Treatment. By file the copying runs 55.1 percent of 37.2 Long-Term Side Effects, 55.6 percent of 37.3 Psychosocial Challenges, 38.1 percent of 37.4 Rehabilitation and Reintegration, 18.4 percent of 37.5 Quality of Life, 6.2 percent of 37.1 Introduction and none of the Summary. That 32.5 percent is a floor, not a total: a shingle sweep can only match text against sources it has been given, and the 26 here are the ones this review had reason to open. Sleight and colleagues' 2022 functional-outcomes review is the proof of that. It was not in the first sweep at all; it entered only when AI-Only ID 68 led me to it, and it immediately accounted for another copied run. Two smaller pieces of evidence point the same way: the chapter carries the spellings 'counselling' in 37.2 and 'behaviour' in 37.4 and nowhere else uses a British spelling, which is what happens when a sentence is lifted whole out of a non-American abstract. The longest single runs are 72 words (the Hodgkin lymphoma late-mortality passage), 64 words (mediastinal radiotherapy and coronary artery disease), 57 words (estrogen receptor positive breast cancer and the insulin-resistance pathway), 56 words (the prehabilitation definition), 44 words (the components of effective psychosocial interventions) and 42 words (the subsequent-primary-cancer risk factors). Every one of these has had its citation markers stripped, and in several cases the speaker attribution has gone too, so a statement the proceedings present as what one named researcher said at a workshop reads in the chapter as established fact. Two other sources are copied at length: 81 words from the abstract of Harrington et al. 2010 and 41 words from the Institute of Medicine's 2003 childhood cancer survivorship report.

This matters for three reasons. The National Academies proceedings is published by the National Academies Press and is under copyright, unlike NCI's PDQ summaries, which the other chapters in this set reuse freely. The page carries the line "Copyright 2018 by the National Academy of Sciences. All rights reserved." A workshop proceedings is also a record of what individual speakers said, and the document says so in its own footnote: "Statements, recommendations, and opinions expressed are those of individual presenters and participants, and are not necessarily endorsed or verified by the National Academies of Sciences, Engineering, and Medicine, and they should not be construed as reflecting any group consensus." Reproducing those statements in the textbook's own voice therefore misrepresents what they are. And the specific errors found in this review are inherited errors: the reversed demographic risk factors at main ID 45, the Cheville misdescription at main ID 65, the 9 percent denominator at main ID 66, the Chida study count at main ID 47 and the two-thirds age figure at main ID 26 are all in the proceedings and all survived into the chapter because nobody went back to the primary sources. Four of those five rest on a primary source I could read in full, or on an abstract that carried the numbers in question, and in every one of those cases it says something more precise than the workshop summary did; only the Chida review is paywalled beyond its abstract, and I say so at main ID 47. The editors should decide whether to cite and quote the proceedings properly or to rewrite these sections from the primaries; this review supplies the primaries for every flagged row.

**Replacement filed.**

> Initial evidence indicates that exercise is feasible and may provide physiological and psychological benefits for cancer survivors during the rehabilitation period. The 2018 American College of Sports Medicine roundtable found sufficient evidence that specific doses of aerobic training, resistance training, or the two combined improve anxiety, depressive symptoms, fatigue, physical functioning, and health-related quality of life in cancer survivors, while noting that the implications for other outcomes, such as peripheral neuropathy and cognitive functioning, remain uncertain.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8576825/, https://www.ncbi.nlm.nih.gov/books/NBK538366/

## Chapter 38. Global and Economic Burden

46 rows needing a change.

### Main row 2

The claim is true but the sentence is not the chapter's own, and reading it as one sentence hides where each half came from. Both halves are lifted word for word from two different chapters of the same report, the Institute of Medicine's Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (National Academies Press, 2013), which records a workshop held on 8 and 9 October 2012. The first half is from the Current Challenges chapter, under the heading Inappropriate Incentives, where it reads: "The current fee-for-service reimbursement structure provides an incentive to prescribe more chemotherapy and other expensive treatments even when the patient may not be likely to benefit from them, several speakers noted." The chapter keeps every word up to "from them" and deletes "several speakers noted," which is the clause that told the reader this was a view expressed at a workshop rather than a settled finding. The second half is from the Financial Crisis in Health Care chapter: "The United States spends far more than other nations on health care, in proportion to its earnings as a nation (see Figure 1)." In the report that sentence introduces a remark by Ezekiel Emanuel, and the figure it points to is titled "Total health expenditure per capita and gross domestic product per capita, 2007." So the chapter's opening substantive sentence is a splice of a 2012 workshop remark and a reference to 2007 OECD data, presented undated and unattributed. The spending comparison is still true. CMS reports that US health spending reached $5.3 trillion in 2024, 18.0 percent of gross domestic product, which remains far above any peer nation. The replacement attributes both halves and dates the spending figure.

**Replacement filed.**

> The current fee-for-service reimbursement structure provides an incentive to prescribe more chemotherapy and other expensive treatments even when the patient may not be likely to benefit from them, as several speakers noted at the Institute of Medicine's 2012 workshop on delivering affordable cancer care. The United States also spends far more on health care than other nations in proportion to its earnings as a nation: the Centers for Medicare and Medicaid Services put national health spending at $5.3 trillion in 2024, or 18.0 percent of gross domestic product.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202475/, https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical

### Main row 8

The figure is quoted accurately, but not from the FDA, and the pre-check's UNVERIFIED verdict is right for the wrong reason: it searched fda.gov, and the sentence never came from fda.gov. It is a word-for-word lift from the Institute of Medicine's Ensuring Patient Access to Affordable Cancer Drugs: Workshop Summary (National Academies Press, 2014), where it reads: "Oncology drugs comprise about one-third of all drugs given a fast track approval by the Food and Drug Administration (FDA), and the quicker time to market via this regulatory pathway boosts the potential value of the drug, he said." The "he" is Alex Bastian, then head of the San Francisco office of the consultancy GfK Bridgehead, speaking in an overview of drug pricing practices. The chapter reproduces the sentence and deletes "he said," which converts one consultant's 2014 workshop remark into an unsourced regulatory statistic. Two things need fixing. The remark needs its speaker and its date, because a share of fast track designations in 2014 is not a current figure and the FDA publishes no such breakdown to check it against. And the phrase "the potential value of the drug" is Bastian's language about commercial value to the manufacturer, which the chapter's surrounding prose silently reads as clinical value. See AI-Only ID 9, which covers the sentence the chapter adds immediately after this one.

**Replacement filed.**

> At a 2014 Institute of Medicine workshop on patient access to affordable cancer drugs, the pharmaceutical consultant Alex Bastian reported that oncology drugs made up about one-third of all drugs granted fast track designation by the Food and Drug Administration, and that the quicker time to market via this regulatory pathway raises a drug's commercial value.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK268684/

### Main row 14

The numbers are right and I could trace them, but the sentence describes them as something they are not. Both come from the Kaiser Family Foundation's October 2016 issue brief It Pays to Shop: Variation in Out-of-Pocket Costs for Medicare Part D Enrollees in 2016, which reports a median expected annual out-of-pocket cost of $11,538 for Revlimid, of which about 76 percent, roughly $8,758, falls in the catastrophic coverage phase. Two qualifications in the brief are missing from the chapter. The $11,538 is a modelled median across Part D plans, not what any identified patient paid, and the chapter's "a patient enrolled in Part D faced total annual out-of-pocket costs of $11,538" reads as a single person's bill. The estimate also assumes the drug in question is the only one the enrollee takes, which is rarely true of someone being treated for multiple myeloma; the brief says so itself, and adds that "in the likely event that they take other drugs, the share of costs in the catastrophic phase will be even greater." The source should be named, because this is a health-policy organization's model and not a government statistic, and the year should stay attached to it, since the benefit design it describes no longer exists. See main ID 15 for what has changed since.

**Replacement filed.**

> In an analysis of 2016 Medicare Part D plans, the Kaiser Family Foundation estimated median expected annual out-of-pocket costs of $11,538 for Revlimid, about 76 percent of it falling in the catastrophic coverage phase of the benefit, assuming the drug was the only one the enrollee took.

**Sources.** https://www.kff.org/medicare/it-pays-to-shop-variation-in-out-of-pocket-costs-for-medicare-part-d-enrollees-in-2016/

### Main row 15

This one is now false, not merely dated, and it is the second place in the chapter where the Inflation Reduction Act has overtaken the text. The sentence says that in the catastrophic phase under Part D, enrollees "will pay more than $900 per month for this drug." There is no longer any coinsurance in the catastrophic phase. The 5 percent enrollee coinsurance above the catastrophic threshold was eliminated for 2024, and from 1 January 2025 Part D carries a hard annual cap on what an enrollee can be charged out of pocket: CMS's final CY 2025 Part D Redesign Program Instructions describe "a lower annual out-of-pocket (OOP) threshold of $2,000," indexed each year after. An enrollee cannot pay more than $900 per month for any drug now, because the whole year is capped at $2,000. The price claim in the first half also needs work. "The price since increasing dramatically to more than $18,000 per fill" gives no date and no source, and the word "since" has no anchor once the preceding sentence's 2016 is read as the present. The replacement keeps the point the paragraph is making, that specialty cancer drugs used to expose Part D enrollees to five-figure annual costs, and states what changed.

**Replacement filed.**

> Those costs continued to escalate until the benefit itself was redesigned. The Inflation Reduction Act removed the 5 percent catastrophic-phase coinsurance in 2024, and from January 2025 Medicare Part D has capped what an enrollee can be charged out of pocket at $2,000 a year, indexed annually thereafter, so the five-figure annual exposure described above no longer arises under Part D.

**Sources.** https://www.cms.gov/newsroom/fact-sheets/final-cy-2025-part-d-redesign-program-instructions-fact-sheet, https://www.kff.org/medicare/it-pays-to-shop-variation-in-out-of-pocket-costs-for-medicare-part-d-enrollees-in-2016/

### Main row 44

The FALSE verdict is correct and the evidence rows have it right. The remark is genuine: it appears in the Institute of Medicine's Ensuring Patient Access to Affordable Cancer Drugs: Workshop Summary (2014), where Mark Hartstein, then director of the hospital and ambulatory policy group at CMS, is recorded as noting that CMS "is prohibited from negotiating prices and interfering with the practice of medicine." It was accurate when he said it, under the Medicare Modernization Act's non-interference clause. It is not accurate now. The Inflation Reduction Act of 2022 carved an exception into that clause and created the Medicare Drug Price Negotiation Program; negotiated prices for the first ten selected drugs take effect in 2026, with further rounds phased in through the end of the decade. Presented undated and in the present tense, the sentence tells the reader something false about current law. The same paragraph also truncates the next sentence about the Affordable Care Act's quality-adjusted life year restriction; see editorial finding 3. The replacement dates the remark and states the current position.

**Replacement filed.**

> Speaking at a 2014 Institute of Medicine workshop, Mark Hartstein of the Centers for Medicare and Medicaid Services noted that CMS, the biggest payer for cancer care in the country, was then prohibited from negotiating prices and interfering with the practice of medicine. That changed with the Inflation Reduction Act of 2022, which created an exception to the non-interference clause and established the Medicare Drug Price Negotiation Program; negotiated prices for the first selected drugs take effect in 2026.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK268684/, https://www.cms.gov/newsroom/fact-sheets/final-cy-2025-part-d-redesign-program-instructions-fact-sheet

### Main row 60

The pre-check could not confirm this on GLOBOCAN and guessed that it traces to a 2007 National Academies compilation. That guess is right, and the match is word for word. The sentence is the opening sentence of chapter 3 of the Institute of Medicine's Cancer Control Opportunities in Low- and Middle-Income Countries (National Academies Press, 2007), which reads: "Each year, 5 million people in low- and middle-income countries (LMCs) die from cancer, about 10 percent of the 50 million deaths in those countries." The chapter reproduces it and expands the report's LMCs to LMICs. Every number in it is now about nineteen years out of date, and the report itself says on the same page that "of the 7 million cancer deaths in the world, 5 million are in LMCs." IARC's GLOBOCAN 2022 estimates put worldwide cancer deaths at 9,762,507 against 20,636,441 new cases, so the global total alone has risen by almost 40 percent since the figure the chapter is quoting. The replacement uses the current global estimate, attributes the older country-group comparison to the report it came from, and drops the unverifiable 50-million all-cause denominator rather than carry it forward undated.

**Replacement filed.**

> IARC's GLOBOCAN 2022 estimates put worldwide cancer deaths at about 9.8 million a year against 20.6 million new cases. An Institute of Medicine report put the figure for low- and middle-income countries at 5 million of the 7 million cancer deaths worldwide as of 2007, roughly 10 percent of all deaths in those countries at the time.

**Sources.** https://gco.iarc.who.int/media/globocan/factsheets/populations/900-world-fact-sheet.pdf, https://www.ncbi.nlm.nih.gov/books/NBK54028/

### Main row 67

The pattern is real and the pre-check's UNVERIFIED verdict is an artifact of looking in the wrong place. The claim is not an unsourced generalization: the three sentences that open this paragraph in the chapter are a continuous verbatim run from the abstract of "Cancer Control in Low- and Middle-Income Countries: Is It Time to Consider Screening?", Journal of Global Oncology 2019, which reads: "The rising prevalence of noncommunicable diseases globally, with a strikingly disproportionate increase in prevalence and related mortality in low- and middle-income countries (LMICs), is a major threat to sustainable development. The epidemiologic trend of cancers in LMICs is of particular concern. Despite a lower incidence of cancer in LMICs compared with high-income countries, total cancer-related mortality is significantly higher in LMICs, especially in people younger than 65 years of age." The chapter keeps all of it and cites none of it. The sentence immediately before this run in the chapter comes from a different paper's abstract; see editorial finding 13 and the copying note there. The claim itself stands, so this row needs attribution rather than correction, and the "significantly higher" should be read as the source means it, a higher share of cases ending in death, not a higher incidence rate.

**Replacement filed.**

> As one review of cancer control in low- and middle-income countries puts it, despite a lower incidence of cancer in those countries compared with high-income countries, total cancer-related mortality is significantly higher there, especially in people younger than 65 years of age.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6452918/

### Main row 70

Both evidence rows point at papers that do not contain this claim, and one of them is not about drug approvals at all. Evidence row 1 cites PMC6135718, which is a review of potential lymphangiogenesis therapies; its only mention of an approval rate is a sentence about "a steady approval rate of clinical trials for anti-angiogenic therapies" on ClinicalTrials.gov, which is a different thing from the approval rate of cancer treatments. The real source is a 2025 review in Cancer, Tfayli, El-Halabi and Khuri, "Global disparities in cancer care: Bridging the gap in affordability and access to medications between high and low-income countries," and the chapter reproduces three consecutive sentences of its results section verbatim: "There is a projected rise in cancer cases worldwide, particularly in low-income countries where most cancer-related deaths are expected. Although the approval rate of cancer treatments has risen, their excessive cost and lack of affordability pose significant barriers to widespread access. Disparities in the costs of crucial cancer medications are influenced by geographic location and procurement connections." The chapter keeps the first two intact and cuts "and procurement connections" off the third, which removes the half of that sentence that explains why the same drug costs different amounts in different countries. So the claim is well sourced, just not cited, and the truncation should be undone.

**Replacement filed.**

> A 2025 review of global disparities in cancer care found that, although the approval rate of cancer treatments has risen, their excessive cost and lack of affordability pose significant barriers to widespread access, and that disparities in the costs of crucial cancer medications are influenced by geographic location and procurement connections.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/39552258/

### Main row 77

The evidence row is right that the specific percentages are not in the registry-availability study it found, and right that the general thrust holds. The percentages are real, and they are nineteen years old. They come from chapter 3 of the Institute of Medicine's Cancer Control Opportunities in Low- and Middle-Income Countries (2007): "About 18 percent of low-income countries have recorded mortality data any time since 1950, and about 35 percent have published some population-based incidence data, although fewer than half of them are represented in the most recent edition of IARC's Cancer Incidence in Five Continents." The chapter reproduces the first two clauses word for word and drops the third, which is the clause that qualifies what "published some population-based incidence data" is worth. Current figures exist and are better: the 2018 study the evidence row found, "Global Availability of Cancer Registry Data," reports that only 22 percent of low-income countries had a national cancer registry against 75 percent of high-income countries, and only 31 percent had a national cancer control plan against 79 percent. The replacement uses the current measurement and keeps the older figures where they belong, in the past tense and attributed.

**Replacement filed.**

> Basic cancer surveillance remains thin where the burden is growing fastest. A 2018 survey of registry availability found that only 22 percent of low-income countries had a national cancer registry, against 75 percent of high-income countries, and that only 31 percent had a national cancer control plan, against 79 percent.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6223496/, https://www.ncbi.nlm.nih.gov/books/NBK54028/

### Main row 80

The CONTRADICTED verdict is correct and the country error is real, and there is a second error in the same sentence that the evidence row does not mention. The study is Shrime and colleagues, "Effect of removing the barrier of transportation costs on surgical utilisation in Guinea, Madagascar and the Republic of Congo," BMJ Global Health 2017. The third country is the Republic of the Congo, capital Brazzaville, not the Democratic Republic of the Congo, capital Kinshasa; they are separate countries about 1,500 kilometers apart with populations differing by a factor of twenty. The finding itself is reported as "paying for transportation drops the surgical no-show rate by 45% (OR 0.55; 95% CI 0.40 to 0.77; p<0.001)," an adjusted estimate from a cohort of patients presenting to a non-governmental surgical provider, and the chapter states the 45 percent without the adjustment or the interval. The second error is the framing: this is a study of surgical care in general, not of cancer surgery, so the chapter's placement of it as a demonstration of barriers to "essential cancer care" overstates what it shows. The paper also reports that for 28 percent of patients who still did not attend, transportation to the pick-up point remained a barrier even when onward transport was paid, which is worth keeping because it is the point about how small costs compound.

**Replacement filed.**

> In Guinea, Madagascar, and the Republic of the Congo, a study of patients presenting to a non-governmental surgical provider found that covering transportation costs reduced the surgical no-show rate by 45 percent (odds ratio 0.55, 95% CI 0.40 to 0.77), although for 28 percent of those who still did not attend, the cost of getting to the pick-up point remained a barrier.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5717941/

### Main row 89

The evidence row compares the sentence against SEER and marks it OUTDATED, but SEER is not what this sentence is about, and the mismatch it reports is not the problem. The sentence is lifted verbatim from the National Academies' Cancer Care in Low-Resource Areas: Cancer Treatment, Palliative Care, and Survivorship Care: Proceedings of a Workshop (2017), where it appears in a passage attributed to two workshop speakers and carries the citation "(Bray et al., 2012)." The chapter keeps the sentence and deletes the citation. Going back to Bray and colleagues, "Global cancer transitions according to the Human Development Index (2008-2030)," Lancet Oncology 2012, the finding is that "in the highest HDI regions in 2008, cancers of the female breast, lung, colorectum, and prostate accounted for half the overall cancer burden." Three things drift between that and the chapter. "Half" becomes "more than 50 percent," an overstatement that originates in the proceedings rather than in the chapter. The grouping is by Human Development Index, not by income, and the two do not coincide. And the data are from 2008, which makes an undated present-tense claim in a 2026 textbook a seventeen-year-old estimate. SEER's "almost 50%" figure is for the United States alone and is the wrong comparison to make here.

**Replacement filed.**

> In the regions with the highest Human Development Index, cancers of the female breast, lung, colorectum, and prostate accounted for about half of the overall cancer burden as of 2008.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/22658655/, https://www.ncbi.nlm.nih.gov/books/NBK533384/

### Main row 90

Same source as main ID 89, same deleted citation, and here the drift is larger. The sentence, em dashes included, is lifted verbatim from the National Academies' 2017 Cancer Care in Low-Resource Areas proceedings, where it reads "Middle-income countries-such as those in Latin America-have high rates of esophageal, stomach, and liver cancers (Bray et al., 2012)." What Bray and colleagues actually report is that "in medium HDI regions, cancers of the oesophagus, stomach, and liver were also common." Two changes matter. "Also common," meaning common alongside the four cancers that dominate the high-HDI profile, becomes "high rates," which is a claim about incidence rates rather than about the share of the burden. And the Latin America gloss is the proceedings' own addition, not Bray's: most of Latin America sat in the high or very high HDI tiers in the 2008 data the paper uses, not the medium tier the finding is about. Stomach cancer rates are genuinely high in parts of the Andes and Central America, but esophageal cancer's high-incidence belts are in eastern Africa and eastern Asia, not Latin America, so the example works against the sentence it is attached to.

**Replacement filed.**

> In regions with a medium Human Development Index, cancers of the esophagus, stomach, and liver were also common as of 2008, alongside the cancers that dominate in higher-income settings.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/22658655/, https://www.ncbi.nlm.nih.gov/books/NBK533384/

### Main row 97

The OUTDATED verdict is right and the corrected figure is right. The paper the evidence row cites, Smith and colleagues on progress toward the WHO Global Initiative for Childhood Cancer's 2030 survival goal, states that the childhood cancer burden "is disproportionally concentrated in low- and middle-income countries (LMICs), where 85-90% of cancer of total cancer cases" occur, and reports survival of about 20 percent in LMICs against 80 to 85 percent in high-income countries. The chapter's "nearly 80 percent" understates the concentration by five to ten percentage points. Two notes on the repair. The source sentence is itself garbled, so the figure should be quoted but the wording should not. And the chapter conflates two different ideas here: where children with cancer live, and where children with cancer are diagnosed. The 85 to 90 percent figure is about cases, which in settings with poor diagnostic access undercounts the children who are never diagnosed at all, so it is a floor. See editorial findings 11 and 12, which cover the rest of this paragraph, and AI-Only ID 98 for the sentence that follows.

**Replacement filed.**

> But 85 to 90 percent of the world's children who develop cancer are in low- and middle-income countries.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11332931/

### Main row 127

The pre-check could not confirm this on cancer.org or SEER, which is to be expected, because it is not a cancer-registry statistic: it is the opening example of an ethics paper, and the chapter reproduces it word for word. Brock DW, "Ethical and value issues in insurance coverage for cancer treatment," The Oncologist 2010;15(Suppl 1):36-42, begins: "Many new cancer drugs provide only limited benefits, but at very great cost, for example, $200,000-$300,000 per quality-adjusted life year produced. By most standards of value or cost-effectiveness, this does not represent good value." Both of the chapter's sentences are that passage, unaltered and uncited, from the same Daniel Brock whose views the earlier part of this file attributes by name. So the figure is sixteen years old, it is offered in the source as an illustrative example rather than as a measured result, and the chapter presents it as a current statistic with no range, no year, and no source. Everything it needs is attribution and a date. The sentence that follows it in the chapter comes from a different paper; see main ID 129.

**Replacement filed.**

> As Daniel Brock put it in a 2010 paper on value in cancer coverage, many new cancer drugs provide only limited benefits but at very great cost, on the order of $200,000 to $300,000 per quality-adjusted life year produced, which by most standards of value or cost-effectiveness does not represent good value.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20237216/

### Main row 129

Found it, and the chapter changed it in the one way that matters. The sentence comes from the abstract of "Importance of cost-effectiveness and value in cancer care and healthcare policy," Journal of Surgical Oncology 2016;114(3):275-280, which reads: "The cost of cancer care in the U.S. has increased by fivefold over the last three decades." The chapter drops "in the U.S.," which turns a statement about one country's spending into a statement about cancer care everywhere. It also leaves the figure undated, and "the last three decades" counted from a 2016 paper means roughly 1986 to 2016, not the three decades ending now. The three sentences that follow it in the chapter come from the same abstract, continuing "As our healthcare system shifts from volume to value, greater scrutiny of interventions with clinical equipoise is required. Traditionally, quality adjusted life years (QALYs) and incremental cost-effectiveness ratios (ICERs) have served as surrogate markers for value," so the paragraph is a run of lifted abstract text rather than a single borrowed sentence. One of those sentences is also altered: where the source says these calculations "fail to incorporate population or patient preferences," the chapter writes "fails to incorporate all stakeholders' viewpoints," which is a broader claim than the source makes. See editorial finding 13.

**Replacement filed.**

> One analysis found that the cost of cancer care in the United States increased roughly fivefold over the three decades to 2016.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5048466/

### Main row 147

The pre-check could not retrieve the source because NCBI Bookshelf serves a verification page to scripted requests. Read through the Wayback Machine, it confirms the claim exactly. The sentence appears verbatim in the Possible Solutions chapter of the Institute of Medicine's Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (National Academies Press, 2013): "Emanuel further suggested that treatment guidelines be required to rank chemotherapy by price, and recommend the least expensive treatments be used first when outcomes are similar." The speaker is Ezekiel Emanuel, identified elsewhere in the same report as the Diane v.S. Levy and Robert M. Levy University Professor and vice provost for global initiatives at the University of Pennsylvania, and the workshop was held in October 2012. The claim is accurate; what it needs is its source, its date, and its speaker's full name, because as printed the chapter gives a bare surname and presents one participant's suggestion at a thirteen-year-old workshop as a live policy proposal. The report also records the responses, including Deborah Schrag's point that developing and curating such pathways is resource intensive and difficult to keep free of commercialism, which the chapter omits.

**Replacement filed.**

> At the Institute of Medicine's 2012 workshop on delivering affordable cancer care, Ezekiel Emanuel suggested that treatment guidelines be required to rank chemotherapy by price and recommend the least expensive treatments first when outcomes are similar, although other participants noted that developing and maintaining such pathways is resource intensive and hard to keep free of commercial influence.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202467/

### Main row 150

Same source and same fix as main ID 147. The sentence is verbatim in the Possible Solutions chapter of the Institute of Medicine's Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (2013): "Emanuel also suggested supporting insurers who only pay for cancer treatments that adhere to clinical practice guidelines, standard of care, or evidence-based treatment pathways." The evidence row's note that the exact text could not be retrieved is a scripted-access problem, not a sourcing problem; the text is there. The claim is accurate and needs attribution and a date for the same reason as ID 147. The direct quotation that follows it is handled at main ID 151.

**Replacement filed.**

> Emanuel also suggested, at the same workshop, supporting insurers who only pay for cancer treatments that adhere to clinical practice guidelines, standard of care, or evidence-based treatment pathways.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202467/

### Main row 151

The quotation is exact. The Possible Solutions chapter of the Institute of Medicine's Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (2013) records: "We don't like to say no and be the bad guy, but we need to support insurers that say no," he said. Word for word, punctuation included, that is what the chapter prints, so the claim verifies and nothing in it is misattributed. What it lacks is any indication of where it was said, when, or by whom beyond a surname in the previous sentence, which for a direct quotation in a textbook is the thing a reader needs most. The replacement adds the speaker's full name and the venue, and keeps the quotation untouched. The report's next line, Lee Newcomer's "If we can shift to the less expensive medications that are equally effective, we are not harming patients, and we clearly could make a difference in the cost of treatment," is the kind of qualifying exchange the chapter drops when it lifts these passages; see editorial finding 13.

**Replacement filed.**

> "We don't like to say no and be the bad guy, but we need to support insurers that say no," Ezekiel Emanuel said at the workshop.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202467/

### Main row 168

The pre-check looked on who.int and found only similar language, which is close. The sentence is verbatim from IARC's World Cancer Report, in the chapter "The burden and prevention of premature deaths from noncommunicable diseases, including cancer: a global perspective," and it is not prose there: it is the last bullet in that chapter's summary box, which reads "Feasible, affordable, and cost-effective interventions that reduce exposure to the key causes and other risk factors for cancer and for other noncommunicable diseases, increase access to essential health-care services, and ensure the availability of effective and affordable essential medicines and vaccines are crucial for disease control globally." The chapter reproduces the bullet as a sentence of its own narrative, uncited, which is why it reads as a 72-word clause pile with three parallel infinitives and no subject in sight until the end. This is the same pattern as main ID 170 and editorial finding 14: a key-points or recommendation element copied out of a report and set in running text. The claim is sound, so this row needs attribution and, since the bullet no longer has a bulleted list to sit in, a sentence structure a reader can follow.

**Replacement filed.**

> IARC's World Cancer Report concludes that disease control globally depends on feasible, affordable, and cost-effective interventions: ones that reduce exposure to the key causes and other risk factors for cancer and other noncommunicable diseases, widen access to essential health-care services, and secure the availability of effective and affordable essential medicines and vaccines.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK606514/

### Main row 170

I could not find the source of this sentence, and I want to be plain about that rather than guess. I searched Europe PMC's full-text index for the exact phrasing, searched the web for it, and read the four National Academies and IARC reports this chapter demonstrably borrows from elsewhere; none of them contains it. What is certain is that it was copied from a report's recommendation box, because the label came with it: the chapter prints the bare word "RECOMMENDATION." immediately before this sentence, mid-paragraph, with no list and no heading around it. See editorial finding 14. That makes this row a sourcing failure rather than a factual one. The substance is unobjectionable and matches what WHO says about screening programs, that they "are far more complex and resource-intensive than early diagnosis as they require special equipment and dedicated personnel," and that mammography screening is recommended for women aged 50 to 69 "residing in settings with strong or relatively strong health systems." The chapter needs either to cite the report this recommendation came from or, if that report cannot be identified by the authors either, to make the point in its own voice with a source that can be checked. The replacement does the second, and the orphaned label goes with it.

**Replacement filed.**

> Countries and their global partners need to track the evolving evidence on newer screening approaches and judge the feasibility of adopting them against local resources and infrastructure, since WHO notes that screening programs are far more complex and resource-intensive than early diagnosis and depend on dedicated equipment and personnel.

**Sources.** https://www.who.int/news-room/fact-sheets/detail/cancer

### Main row 181

The pre-check reads this as a dated projection it could not confirm, which is right, and the source turns out to be identifiable. The sentence and the one before it in the chapter are verbatim from the abstract of Schnipper, Meropol and Brock, "Value and cancer care: toward an equitable future," Clinical Cancer Research 2010;16(24):6004-8, which opens: "Health care expenses in the United States are increasing inexorably. At the current rate of growth, it is anticipated that 20% of the gross national product will consist of health-related expenditures within the next decade." Read in its own time, "within the next decade" meant by about 2020. It did not happen. CMS reports national health spending at 18.0 percent of gross domestic product in 2024, fourteen years later, and the 19.7 percent peak in 2020 reflects a pandemic year in which the denominator fell. The sentence also writes gross national product where every current series uses gross domestic product; the two are close for the United States but they are not the same measure, and the chapter inherits the older term without comment. The replacement reports the measured figure rather than a sixteen-year-old forecast.

**Replacement filed.**

> Health care expenses in the United States keep rising. The Centers for Medicare and Medicaid Services reported national health spending of $5.3 trillion in 2024, or 18.0 percent of gross domestic product, far above any peer nation but well short of the 20 percent once projected for 2020.

**Sources.** https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical, https://pubmed.ncbi.nlm.nih.gov/21169254/

### Main row 182

Same source as main ID 181 and the same paragraph of it: "Although cancer is responsible for only 5% of the health care budget, its cost is increasing and it can be viewed as paradigmatic when contemplating the problem of equity in health care" is the chapter's sentence word for word, taken from the abstract of Schnipper, Meropol and Brock, Clinical Cancer Research 2010. Unlike the 20 percent projection in ID 181, this number has held up. The National Cancer Institute's own estimates put national costs of cancer care at $190.2 billion in 2015 and project $208.9 billion for 2020, against total national health expenditures of about $4.1 trillion in 2020, which is close to 5 percent. So the figure survives; what fails is the presentation. It is quoted from a 2010 paper with no citation, "health care budget" is not a defined quantity whereas national health expenditures is, and the judgement that follows it, that cancer is "paradigmatic when contemplating the problem of equity in health care," is the original authors' argument being reproduced as the textbook's own conclusion.

**Replacement filed.**

> Cancer care is a small share of national health spending but a rising one: the National Cancer Institute estimated national costs of cancer care at $190.2 billion in 2015 and projected $208.9 billion for 2020. As Schnipper and colleagues argued in 2010, putting cancer at about 5 percent of the health care budget at the time, its cost is increasing and it can be viewed as paradigmatic when contemplating the problem of equity in health care.

**Sources.** https://progressreport.cancer.gov/after/economic_burden, https://pubmed.ncbi.nlm.nih.gov/21169254/

### AI-Only row 9

The sanity check is right, and the reason is sharper than "plausible but oversimplified": this sentence is the chapter's own addition, and the source it is attached to does not support it. The sentence before it is lifted from the Institute of Medicine's 2014 workshop summary, where Alex Bastian said only that oncology drugs made up about a third of fast track designations and that quicker time to market "boosts the potential value of the drug," meaning its commercial value to the manufacturer. Nothing in that remark says the pathway contributes to the high cost structure of cancer therapeutics, and the literature on cancer drug prices attributes them to monopoly protection, the absence of price negotiation, and payer and reimbursement design rather than to approval speed. There is also a technical error in the sentence. Fast Track is a designation that allows more frequent FDA interaction and makes a product eligible for other expedited routes; Accelerated Approval is a separate pathway permitting approval on a surrogate endpoint. The previous sentence is about the first, and calling it "this accelerated pathway" names the second. The replacement drops the causal claim the sources do not carry and keeps the accurate part. See main ID 8.

**Replacement filed.**

> Fast Track designation is one of several routes intended to shorten the time between a promising result and a marketed product; it does not by itself determine price, which turns on patent protection, the scope for price negotiation, and how payers structure cost sharing.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK268684/, https://pubmed.ncbi.nlm.nih.gov/20237214/

### AI-Only row 46

The sanity check has it exactly right, including the identification of the source. "This paper examines the issue of prices, relative to value, for cancer drugs" is the opening sentence of the abstract of Danzon PM and Taylor E, "Drug pricing and value in oncology," The Oncologist 2010;15(Suppl 1):24-31, and the chapter prints it unchanged. It is not one borrowed sentence either: the whole paragraph is that abstract, running through "Making such outcomes-adjusted prices available in the U.S. would be helpful to physicians, payers, and patients and indirectly constrain pricing to align with value," with the middle of the abstract cut out and no citation anywhere. A textbook cannot call itself "this paper," and the fact that the phrase survived the copying is the clearest evidence in the chapter that these passages were moved across without being read. The replacement opens the paragraph in the chapter's own voice and names the source the paragraph is summarizing. See editorial finding 2, which covers the paragraph as a whole, and AI-Only ID 48 for a second problem inside it.

**Replacement filed.**

> Danzon and Taylor examined the relationship between prices and value for cancer drugs in a 2010 analysis.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20237214/

### AI-Only row 48

The sanity check is right that this is the state of evidence as of 2010 presented as a current fact, and the source confirms the date. The sentence is verbatim from the abstract of Danzon and Taylor, The Oncologist 2010, two sentences on from the "this paper examines" opening flagged at AI-Only ID 46. In 2010 there was no systematic United States requirement for evidence on price relative to value, which is what the sentence is reporting. Since then the Institute for Clinical and Economic Review has published cost-effectiveness assessments of cancer drugs, ASCO and ESMO have published value frameworks, and the Inflation Reduction Act has given CMS a negotiation process that weighs clinical benefit, so the flat statement that United States data are unavailable to test the question is no longer accurate, even though the underlying asymmetry the authors describe has not gone away. The fix is to date the observation rather than delete it.

**Replacement filed.**

> As of 2010, Danzon and Taylor noted, United States payers did not require evidence on price relative to value, so United States data were unavailable to test whether prices were higher relative to value for cancer drugs than for other drugs. Value assessment frameworks and Medicare's new negotiation process have since narrowed that gap, though not closed it.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20237214/

### AI-Only row 98

The sanity check is right on both counts: the sentence is ungrammatical, and the idea underneath it is sound. "Those without access to treatment, which is most in poor countries, do not survive" has a relative clause that attaches to nothing. "Which" cannot refer to "access to treatment," because it is the children and not the access that are concentrated in poor countries, and it cannot refer to "those," because "those" is plural and "is" is singular. What the sentence is reaching for is documented: Smith and colleagues report childhood cancer survival of about 20 percent in low- and middle-income countries against 80 to 85 percent in high-income countries, and the gap is driven by late diagnosis, interrupted or abandoned treatment, and treatment-related deaths rather than by biology. The replacement says that, with the figures. See editorial finding 10, and main ID 97 for the sentence before this one.

**Replacement filed.**

> Children who never reach treatment rarely survive, and that is the common case in the poorest countries: five-year survival for childhood cancer is about 20 percent in low- and middle-income countries against 80 to 85 percent in high-income countries, a gap driven by late diagnosis, abandoned or interrupted treatment, and deaths from treatment toxicity rather than by the cancers themselves.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11332931/

### AI-Only row 102

The sanity check spotted the dangling reference and inferred that content had been dropped or reordered. That inference is right, and the shape of what is missing is clear even though I could not pin down the exact source. "Despite this diversity" can only follow a passage that described a diversity, and the two obvious candidates both open that way: IARC's World Cancer Report chapter on cancer in Indigenous populations begins by setting out how varied the world's Indigenous peoples are before turning to the disadvantage they share, and the American Cancer Society's Cancer Atlas does the same. I searched Europe PMC's full-text index and the web for the chapter's exact wording and found no match, and the body text of the World Cancer Report chapter does not contain it, so I cannot say which document the sentence was taken from; what I can say is that the sentence in front of it in this chapter, "Indigenous populations face particular challenges in cancer care access globally," establishes nothing for the "despite" to push against. The substantive claim is well supported. The Cancer Atlas reports, from United Nations figures, more than 476 million Indigenous people in over 90 countries, about 6.2 percent of the world's population, with an estimated 5,000 distinct cultures and more than 7,000 languages, and the World Cancer Report traces the marginalization, loss of autonomy, lower incomes, worse living conditions and poorer access to services to historical and current colonialism. The sentence also carries a grammatical slip, "an ongoing marginalization and disempowerment," which the replacement fixes along with the antecedent.

**Replacement filed.**

> The world's Indigenous peoples are highly varied: more than 476 million people in over 90 countries, about 6.2 percent of the world's population, with an estimated 5,000 distinct cultures and more than 7,000 languages. Despite that diversity, many Indigenous people, in both high-income and low- and middle-income countries, continue to face substantial economic, health, and social disadvantages as a result of an enduring legacy of colonization and of ongoing marginalization and disempowerment.

**Sources.** https://canceratlas.cancer.org/the-burden/cancer-in-indigenous-populations/, https://www.ncbi.nlm.nih.gov/books/NBK606463/

### AI-Only row 156

The sanity check calls the doubled phrase a drafting artifact. It is, and the mechanism is visible once the source is in front of you. The paragraph is lifted from the abstract of Callahan R and Darzi A, "Five Policy Levers To Meet The Value Challenge In Cancer Care," Health Affairs 2015;34(9):1563-8, which reads: "Policy makers should respond with a new approach. We explore questions that policy makers will need to consider regarding objectives, barriers, and levers for policy development. We use transparency and accountability as cornerstones of a new approach to promote value-based decision making." The chapter deleted the two middle sentences and welded what was left together, which is how "a new approach" ends up twice in one sentence. The same copying drops "we suggest that" from the preceding sentence, turning the authors' suggestion that cancer care poses a "value challenge" into the chapter's own assertion, and it leaves the quotation marks around "value challenge" with nothing to mark. The replacement repairs the sentence and attributes the proposal. See editorial finding 16.

**Replacement filed.**

> Callahan and Darzi proposed transparency and accountability as the cornerstones of a new approach to value-based decision making in cancer care.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26355059/

### AI-Only row 178

The sanity check is right that nothing in the chapter supports "the evidence demonstrates," and the paragraph this sentence opens makes the problem worse: the three sentences after it are lifted from the abstract of a 2010 ethics paper and the paragraph carries no citation at all. The closest thing to a source for the claim is the Institute of Medicine's Delivering High-Quality Cancer Care, whose Accessible and Affordable Cancer Care chapter sets out new payment models that reward teams "for providing patient-centered, high-quality care and eliminating wasteful interventions." That is a committee's conceptual framework and set of recommendations, not a demonstrated result, and the report is explicit that the evidence base for linking payment design to outcomes in cancer care was then thin. So the sentence should say what the report says: that this is the direction the evidence points and the goal the committee set, not a finding. See editorial finding 17, and editorial finding 13 for the uncredited committee material elsewhere in this file.

**Replacement filed.**

> The Institute of Medicine's committee on high-quality cancer care concluded that care could be made both better and more affordable through payment models that reward patient-centered, high-quality care and eliminate wasteful interventions, though it was clear that the evidence linking payment design to cancer outcomes remained limited.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202155/

### Editorial row 1

Confirmed. The passage is the second, third and fourth sentences of the abstract of Tran G and Zafar SY, "Financial toxicity and implications for cancer care in the era of molecular and immune therapies," Annals of Translational Medicine 2018;6(9):166, reproduced without quotation marks or citation. The paragraph it sits in is worse than the finding describes, and the copy sweep identifies the other pieces. It is not one borrowed passage but three from three different documents, run together. It opens with 42 words from a 2024 paper on the 340B drug pricing program ("Cancer treatment has become increasingly expensive, partially due to the use of specialty drugs. The costs of these drugs are often passed down to patients, who may face the consequences of paying for more than they can afford, leading to financial toxicity"). Then come the three Tran and Zafar sentences. Then "People with cancer are at higher risk for bankruptcy than people without a cancer diagnosis," which is from chapter 8 of the Institute of Medicine's Delivering High-Quality Cancer Care, the same chapter the Summary and the Introduction draw on. The seams show. "Financial toxicity" is introduced in quotation marks in the first sentence of the paragraph, then introduced again in quotation marks in the last. The next paragraph defines the abbreviation "(FT)" and never uses it again, which is what happens when a sentence is cut out of an abstract that used the abbreviation throughout. The repair for this row is the Tran and Zafar passage; the orphaned abbreviation and the doubled introduction of the same term should be dealt with in the same pass.

**Replacement filed.**

> As Tran and Zafar put it in a 2018 review of financial toxicity, molecular and immune therapies have revolutionized cancer treatment and improved patient outcomes and survival, but the pricing of these drugs has become an issue as the cost of cancer care continues to rise, and cost-sharing policies have increased out-of-pocket expenses for patients, leading to poorer financial well-being, quality of life, psychosocial health, and treatment adherence.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5985271/

### Editorial row 2

Confirmed, and the source identification is exact. The paragraph is the abstract of Danzon PM and Taylor E, "Drug pricing and value in oncology," The Oncologist 2010;15(Suppl 1):24-31, with the middle removed: the chapter keeps the first sentence, then jumps to "Faced with largely price-insensitive consumers and payers, manufacturers would rationally charge high prices," then to the three closing sentences, and cites none of it. The "this paper examines" giveaway the finding points to is real and is handled as a text edit at AI-Only ID 46, and the dated claim about United States value evidence inside the same paragraph is handled at AI-Only ID 48. Two further things to note for whoever rewrites this. The paragraph as it stands is a summary of a single 2010 paper presented as the chapter's survey of value-based pricing, so a reader cannot tell that one author's analysis is doing all the work. And the Canadian Common Drug Review evidence it reports comes with the authors' own warning that "conclusions are tentative because of very small samples and non-U.S. data," which the chapter keeps, to its credit, but which sits oddly in prose that has no visible author to be tentative.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/20237214/

### Editorial row 3

Confirmed, with one correction to the sourcing and one addition. The Eisenberg and McClellan quotations are from the Institute of Medicine's Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (2013), but from its Current Challenges chapter, which the finding records under a different Bookshelf identifier. Read through the Wayback Machine, that chapter contains the Eisenberg passage word for word, including "Without selling chemotherapy, we wouldn't be in business" and "Doctors, like everybody else, respond to incentives," and the McClellan sentence word for word. The Chalkidou and Hartstein material and the Affordable Care Act language are from the Institute of Medicine's Ensuring Patient Access to Affordable Cancer Drugs: Workshop Summary (2014), as the finding says. Neither report is cited anywhere in the chapter and neither workshop is dated, which matters most for the Hartstein remark; that is handled at main ID 44. The addition is that the Affordable Care Act sentence is not only uncredited but truncated. The source reads that the Act "specifically prohibits the use of quality-adjusted life years (QALYs) or incremental cost effectiveness ratios (ICERs) or other metrics for the survival benefit of a treatment from inclusion in some of the new pilot programs it funds." The chapter stops at "or other metrics," which drops both what the restriction applies to and the fact that it covers only some federally funded programs, and so reads as a blanket national ban on cost-effectiveness analysis.

**Replacement filed.**

> In addition, the Affordable Care Act specifically prohibits the use of quality-adjusted life years (QALYs), incremental cost-effectiveness ratios (ICERs), or other metrics for the survival benefit of a treatment from being used in some of the new pilot programs it funds.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202475/, https://www.ncbi.nlm.nih.gov/books/NBK268684/

### Editorial row 4

Confirmed. The remark is genuine and was accurate when Mark Hartstein made it at the Institute of Medicine's 2014 workshop; the Inflation Reduction Act of 2022 created an exception to the Medicare Modernization Act's non-interference clause, and the Medicare Drug Price Negotiation Program's first negotiated prices take effect in 2026. As an undated present-tense sentence the chapter's text is false. The correction is written as a text edit at main ID 44, which covers rows 22 and 23 of the main tab; this row needs no separate edit. One point worth carrying into the rewrite: the same paragraph's Chalkidou sentence is also an undated 2014 workshop remark, and the paragraph gives no indication that any of it was spoken at a specific meeting twelve years ago.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK268684/, https://www.cms.gov/newsroom/fact-sheets/final-cy-2025-part-d-redesign-program-instructions-fact-sheet

### Editorial row 5

Confirmed, including the detail that gives it away. The paragraph is the closing part of the abstract of Vokinger KN and colleagues, "Prices and clinical benefit of cancer drugs in the USA and Europe: a cost-benefit analysis," Lancet Oncology 2020;21(5):664-670, and the middle dots in "2.31" and "1.79-3.17" are the Lancet's house style for decimal points, carried over intact. No textbook sets decimals that way, and the chapter does not do it anywhere else, so the notation is a fingerprint. Beyond the citation, the lifted passage has a problem the finding does not mention: the chapter reproduces the authors' recommendations, that "cancer drugs with low or uncertain clinical benefit might be prioritised for price negotiations" and that "value frameworks could help identify therapies providing high clinical benefit," as if they were the chapter's own, and reproduces the finding of "no significant associations between monthly treatment costs for solid tumours and clinical benefit" with no mention of which countries were assessed or over what period. The decimals need converting whatever else is done here.

**Replacement filed.**

> Vokinger and colleagues found in a 2020 cost-benefit analysis that monthly drug treatment costs in the United States were a median of 2.31 times as high as in the European countries assessed (interquartile range 1.79 to 3.17), with no significant association between monthly treatment costs for solid tumors and clinical benefit in any of the countries studied. They suggested that cancer drugs with low or uncertain clinical benefit might be prioritised for price negotiations, and that value frameworks could help identify therapies of high clinical benefit that should be made rapidly available across countries.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/32359489/

### Editorial row 6

Confirmed. The passage is the conclusions section of the abstract of Desai A and colleagues, "Trends in Prices of Drugs Used to Treat Metastatic Non-Small Cell Lung Cancer in the US From 2015 to 2020," JAMA Network Open 2022;5(1):e2144923, and "In this cross-sectional study" is the journal's structured-abstract phrasing, not a description of anything in the textbook. Two sentences, both lifted, both uncited. The chapter also strips the detail that makes the finding meaningful: the study covered seventeen brand-name medications available before January 2019, used list and wholesale acquisition prices from commercial databases rather than net prices after rebates, and measured correlation of prices within therapeutic classes. Without that, "prices increased without evidence of price competition" is an assertion a reader cannot weigh. And "These findings suggest that drug pricing reform is needed" is the study authors' recommendation presented as the chapter's conclusion.

**Replacement filed.**

> In a cross-sectional study of seventeen brand-name medications used to treat metastatic non-small cell lung cancer, Desai and colleagues found that list prices rose between 2015 and 2020 with no evidence of price competition within therapeutic classes, which they took as evidence that drug pricing reform is needed.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/35076701/

### Editorial row 7

Partly confirmed, and I want to be exact about which part. The sentence is substantively correct: specialty cancer drugs are routinely placed on a plan's highest tier with percentage coinsurance rather than a fixed copayment. Danzon's account of the structure is explicit, that most formularies carry at least four tiers and that specialty drugs go on tier 4 with coinsurance of 20 to 33 percent of the drug price, with most prescription drug plans and pharmacy benefit managers placing drugs costing over $600 a month there. What I could not confirm is the finding's specific claim that the chapter's wording is a verbatim match to "Protecting Patient Access to Oral Cancer Drugs in the United States." That commentary is not open access; PMC serves only its metadata, so there is no full text to compare against and the verbatim allegation should not be recorded as established. The sentence still needs a citation and a date, because tier numbering has moved on since: in current Part D plans the specialty tier is usually tier 5, and the 2025 out-of-pocket cap changes what that coinsurance can cost an enrollee in a year. See main ID 15.

**Replacement filed.**

> In practice, most plans place cancer drugs on a specialty tier, historically the third or fourth tier and now commonly the fifth, where patients pay a percentage of the drug's price as coinsurance rather than a fixed copayment, typically 20 to 33 percent.

**Sources.** https://faculty.wharton.upenn.edu/wp-content/uploads/2019/01/Drug-pricing-and-value-in-oncology.pdf, https://www.cms.gov/newsroom/fact-sheets/final-cy-2025-part-d-redesign-program-instructions-fact-sheet

### Editorial row 8

Confirmed, and there is a second error in the same sentence. The study is Shrime and colleagues in BMJ Global Health 2017, and its three countries are Guinea, Madagascar and the Republic of the Congo. The Democratic Republic of the Congo is a different country. The second error is that the study is about surgical care delivered by a non-governmental provider, not about cancer surgery, so the sentence does not support the paragraph's conclusion about barriers to essential cancer care as directly as it appears to. The correction is written as a text edit at main ID 80 and covers both problems; this row needs no separate edit.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC5717941/

### Editorial row 9

Confirmed. The finding infers from the text alone that content was dropped or reordered, and that is right: "Despite this diversity" needs a preceding passage about diversity, and nothing in front of it supplies one. I could not identify the document the sentence was copied from, which I record rather than guess at; the two reports that cover this ground, IARC's World Cancer Report chapter on cancer in Indigenous populations and the American Cancer Society's Cancer Atlas, both open their accounts with the diversity of Indigenous peoples before turning to shared disadvantage, which is the paragraph shape the chapter's sentence was cut out of. The correction is written as a text edit at AI-Only ID 102, which restores the antecedent with current United Nations figures; this row needs no separate edit. Worth handling in the same pass: the following sentence in the chapter, about Indigenous people being more likely to have cancers that are largely preventable or detectable by screening, makes the same kind of claim with no citation, so the paragraph needs one source rather than two separate repairs.

**Sources.** https://canceratlas.cancer.org/the-burden/cancer-in-indigenous-populations/, https://www.ncbi.nlm.nih.gov/books/NBK606463/

### Editorial row 10

Confirmed. The relative clause attaches to nothing and the number disagreement ("those ... which is") makes it unparseable. The correction is written as a text edit at AI-Only ID 98, which replaces the sentence with the survival figures it is gesturing at; this row needs no separate edit.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11332931/

### Editorial row 11

Confirmed. Smith and colleagues put the share of childhood cancer cases in low- and middle-income countries at 85 to 90 percent, so "nearly 80 percent" understates it. The correction is written as a text edit at main ID 97; this row needs no separate edit. One qualification for the rewrite: the 85 to 90 percent is a share of diagnosed cases, and in settings with poor diagnostic access the children never diagnosed are missing from the numerator, so it should be read as a floor rather than a ceiling.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11332931/

### Editorial row 12

Confirmed, and the redundancy is the smaller half of the problem. The two statements are three paragraphs apart in the same section and give different numbers for the same quantity: "75-80 percent of children with cancer survive for 5 years" in resource-rich countries, and "survival can be greater than 80% in high-resource settings and less than 20% in low-resource settings." Current figures favor the second: Smith and colleagues report 80 to 85 percent in high-income countries against about 20 percent in low- and middle-income countries, so the 75 to 80 percent figure is the dated one and should go rather than be reconciled. The part that needs more than tidying is the clause attached to it, that children who survive five years "most live out full lifetimes." That is not what the survivorship literature shows, and it contradicts this book's own Chapter 37, which reports that as many as two-thirds of childhood cancer survivors experience a late effect of chemotherapy or radiation and that in the Childhood Cancer Survivor Study the cumulative incidence of a chronic health condition reached 73.4 percent by thirty years after diagnosis. Surviving five years is not the same as living out a full lifetime, and a textbook that says both things in two chapters needs to say the accurate one in both.

**Replacement filed.**

> Nonetheless, in the United States and other resource-rich countries, more than 80 percent of children with cancer survive at least five years, against about 20 percent in low-resource settings, although surviving five years is not the same as being free of long-term effects.

**Sources.** https://pmc.ncbi.nlm.nih.gov/articles/PMC11332931/

### Editorial row 13

Confirmed, with the sources pinned down more precisely than the finding has them, and the problem is larger than two passages. The Summary passage is verbatim from the opening of chapter 8, "Accessible and Affordable Cancer Care," of the Institute of Medicine's consensus report Delivering High-Quality Cancer Care: Charting a New Course for a System in Crisis (National Academies Press, 2013), which reads: "The committee's vision for a cancer care delivery system is one in which all people with cancer have access to high-quality, affordable cancer care. Underpinning this system are new payment models that reward cancer care teams for providing patient-centered, high-quality care and eliminating wasteful interventions." The chapter reproduces it and names no committee, which leaves two sentences in the book's final section referring to "the committee's recommendations" and "the committee's vision" with no committee anywhere in the chapter for the reader to identify. That is the single clearest attribution failure in the chapter. The Brock and Emanuel material in file 4 comes from two different places, not one. The Emanuel passages are from the Possible Solutions chapter of Delivering Affordable Cancer Care in the 21st Century: Workshop Summary (2013) and are handled at main IDs 147, 150 and 151. The quality-adjusted life year figure attributed to the same report is in fact the opening of the abstract of Brock DW, "Ethical and value issues in insurance coverage for cancer treatment," The Oncologist 2010, and is handled at main ID 127. A ten-word shingle sweep of all five files against the 31 sources used in this review finds 40 verbatim runs totalling 1,407 words, 34.0 percent of the chapter's 4,140 words, drawn from 18 distinct documents, none of them cited anywhere in the chapter. By file: 52.0 percent of 38.1 Introduction, 53.0 percent of 38.2 Drug Pricing and Affordability, 23.4 percent of 38.3 Global Disparities, 27.4 percent of 38.4 Ethical and Policy Considerations, and 26.8 percent of the Summary. The eighteen documents are the four Institute of Medicine volumes already named here plus its 2007 Cancer Control Opportunities in Low- and Middle-Income Countries, the 2017 National Academies low-resource-areas proceedings, one chapter of IARC's World Cancer Report, and the abstracts or full texts of Danzon and Taylor 2010, Brock 2010, Schnipper 2010, Callahan and Darzi 2015, Lopes and colleagues 2016, the 2016 Journal of Surgical Oncology review, Tran and Zafar 2018, the 2019 Journal of Global Oncology review, Vokinger 2020, Desai 2022, a 2024 paper on the 340B program, and Tfayli and colleagues 2025. Two things the sweep turned up that the finding does not reach. The Introduction's second paragraph is also copied from the same chapter 8 of Delivering High-Quality Cancer Care as the Summary passage. The chapter reads "Many patients lack access to affordable, high-quality cancer care. There are major disparities in cancer outcomes among individuals who are of lower socioeconomic status, are racial or ethnic minorities, and who are underinsured or lack health insurance coverage." The report reads "In the current cancer care system, many patients lack access to affordable, high-quality cancer care," and then the same disparities sentence word for word. The chapter drops the opening clause and capitalises what is left, which is why the 171-word Introduction is 52 percent copied text. And a single 2024 paper on the 340B drug pricing program supplies 129 words across two different files, the 340B paragraph in 38.4 and the specialty-drug sentences that open the financial toxicity paragraph in 38.2. The 34.0 percent is a floor rather than a total, because a shingle sweep can only match against sources it has been given and these 31 are the ones this review had reason to open; the 340B paper is the proof of that, since it entered the sweep only after the rest of the sourcing work pointed at it. All five of the chapter's files carry at least one such passage, and the Summary is built almost entirely out of two of them.

**Replacement filed.**

> The committee's vision, set out in the Institute of Medicine's 2013 report Delivering High-Quality Cancer Care: Charting a New Course for a System in Crisis, is of a cancer care delivery system in which all people with cancer have access to high-quality, affordable care, underpinned by new payment models that reward cancer care teams for providing patient-centered, high-quality care and eliminating wasteful interventions.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202155/, https://www.ncbi.nlm.nih.gov/books/NBK202467/

### Editorial row 14

Confirmed, and it is the most telling single artifact in the chapter. The bare word "RECOMMENDATION." sits mid-paragraph with no list, no heading and no source, between a sentence of the chapter's own prose and a sentence that is plainly the recommendation itself. Labels like that exist only inside reports, in callout boxes, and the only way one reaches running text is by being copied along with the sentence under it. I could not identify the report. I searched Europe PMC's full-text index for the recommendation's exact phrasing, searched the web for it, and read the four National Academies and IARC documents this chapter borrows from elsewhere; none of them contains it. That is worth recording plainly, because it means this sentence cannot be traced to any source a reader could check, and the same chapter contains a second instance of the same pattern: main ID 168 reproduces a bullet from the summary box of an IARC World Cancer Report chapter as running prose. The label should go, and the recommendation should either carry its real citation or be rewritten in the chapter's own voice against a source that can be verified. Main ID 170 does the second and its replacement drops the label with it, so there is no separate edit to make here.

**Sources.** https://www.who.int/news-room/fact-sheets/detail/cancer

### Editorial row 15

Confirmed. "However, achieving this goal will require fundamental changes in how healthcare systems are organized, financed, and managed" and "Achieving these goals will require fundamental changes in how cancer care is organized, financed, and delivered" are eight lines apart in the Summary, and the second adds nothing the first did not say. The duplication is a symptom of how the Summary was assembled: of its five paragraphs, one is built from the abstract of Schnipper, Meropol and Brock 2010 and another from the opening of chapter 8 of the Institute of Medicine's Delivering High-Quality Cancer Care, with transition sentences written around them. Two near-identical transitions is what happens when the same connective gets written twice for two different borrowed blocks. The repair is to keep one general statement of the point and give the other sentence something of its own to say. The edit below rewrites the earlier of the two, in the third paragraph; the later sentence in the Future Directions section then stands as the single general statement and needs no edit of its own. The attribution of the committee's vision that follows it is handled at editorial finding 13.

**Replacement filed.**

> Achieving it would mean changing how cancer care is paid for and not only how it is delivered, since the incentives in current reimbursement reward volume over outcomes.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202155/, https://pubmed.ncbi.nlm.nih.gov/21169254/

### Editorial row 16

Confirmed, and the mechanism is recoverable from the source. The paragraph is lifted from the abstract of Callahan R and Darzi A, "Five Policy Levers To Meet The Value Challenge In Cancer Care," Health Affairs 2015;34(9):1563-8, which says "Policy makers should respond with a new approach," then two sentences about what the authors explore, then "We use transparency and accountability as cornerstones of a new approach to promote value-based decision making." The chapter cut the two middle sentences and joined the remains, which is why "a new approach" appears twice in one sentence. The same lift also drops "we suggest that" from the sentence before, converting the authors' proposal into the chapter's assertion, and keeps the quotation marks around "value challenge" with nothing left to attribute them to. The correction is written as a text edit at AI-Only ID 156; this row needs no separate edit.

**Sources.** https://pubmed.ncbi.nlm.nih.gov/26355059/

### Editorial row 17

Confirmed. "The evidence demonstrates that high-quality cancer care can be delivered cost-effectively when appropriate systems and incentives are in place" rests on nothing in the chapter, and the paragraph it opens cites no source at all; the three sentences after it are lifted from a 2010 ethics paper's abstract. The nearest thing to support is the Institute of Medicine's Delivering High-Quality Cancer Care, which sets out payment models intended to achieve exactly this and is clear that it is proposing a direction rather than reporting a demonstrated result. The correction is written as a text edit at AI-Only ID 178; this row needs no separate edit.

**Sources.** https://www.ncbi.nlm.nih.gov/books/NBK202155/

---

Total rows in this brief: 188.
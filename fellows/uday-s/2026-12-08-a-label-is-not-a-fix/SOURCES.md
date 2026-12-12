# SOURCES — A Label Is Not A Fix

Commissioned topic: **"having AI as Oncall to instantly address the issues and
bugs customers face"**, retitled under the standing permission to make the title
professional and correct.

Two primary sources, both from inside Microsoft's own incident system, both read
directly. No vendor page, no press release, no secondary summary.

## Primary

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | **Chen et al., "Automatic Root Cause Analysis via Large Language Models for Cloud Incidents" (RCACopilot)**, arXiv:2305.15778 | abstract page read in full; HTML v4 read in two passes (abstract through §8) | B03, B04, B07 |
| 2 | **Roy et al., "Exploring LLM-based Agents for Root Cause Analysis"**, arXiv:2403.04123v1 (Microsoft) | HTML v1 read verbatim in two chunks, full body including references | B05, B06, B07 |

### #1 RCACopilot — exactly what it states

**The figure, and its metric.** Abstract: *"RCACopilot achieves RCA accuracy up
to 0.766."* §5.3: *"RCACopilot achieves a micro F1-score of 0.766 and a macro
F1-score of 0.533 on our testing dataset."*

**The task.** §5.3: the system works *"by predicting the root cause category of
an incident based on the summarized diagnostic information."* §4.2: *"we have
identified the categorization of incident root causes as our primary downstream
task."* §1 contrasts it with other work, noting RCACopilot *"predicts root cause
categories rather than specific root causes."*

**The dataset.** §5.1: *"We collect a one-year dataset of 653 incidents from
Microsoft's Transport service."* and *"We divide the incidents into train (75%)
and testing sets (25%)."* Labels are human: *"The dataset is manually labeled
with root cause categories by experienced OCEs."*

**The figure that bounds it** (§3): *"incidents with a new root cause category
account for 24.96% (163 among 653) of all incidents."* — the basis of B04.

**Who acts.** §4: *"Subsequently, the predicted category label is presented to
experienced OCEs for review."* **Deployment.** Abstract: *"the diagnostic
information collection component of RCACopilot has been successfully in use at
Microsoft for over four years."* §1: the prediction component *"has been actively
deployed by an incident management team at Microsoft for a period spanning
several months."*

Baselines (Table 2, Micro-F1): FastText 0.076, XGBoost 0.022, fine-tuned GPT
0.103, GPT-4 Prompt 0.026, GPT-4 Embed 0.257.

### #2 Roy et al. — exactly what it states

**The task.** §2.3: *"given an incident report, we want our model to predict a
specific root cause."* — free text, not a category.

**The dataset.** §5.1: *"We collect incident data from our internal incident
portal, from 01/01/2020 to 09/30/2021."* and *"a total of 107,000 unique
incidents, which we split into a train (102,000), evaluation (2000) and test
(3000) sets."*

**Manual evaluation** (§6.1, 97 examples): *"CoT and RB (k=10) have an accuracy
of 39%, followed by ReAct S+Q BM25 at 35%."*

**Hallucination** (§6.1): *"substantially lower rate of hallucinations (4% for
ReAct vs 12% for CoT and 40% for RB (k=10))."* Table 1 defines a hallucination as
*"Contains factual errors in reasoning or prediction."*

**The trade** (§6.1): *"Overall, ReAct has the highest precision among the 3, but
this comes at the cost of lower overall accuracy."* and *"66% of ReAct's
incorrect predictions indicate lack of information."*

**Oversight** (§7.5): *"Human intervention is necessary to build trust and
provide some guardrails for LLMs for critical operations."* §1 names *"challenges
involved in implementing real world systems capable of fully autonomous RCA."*

## Deliberately NOT used

- **Any claim that either system resolves or mitigates an incident.** Neither
  paper claims it. RCACopilot's output is a label shown to an engineer;
  mitigation is described only as suggested.
- **A "what would guessing score" comparison for the 0.766.** RCACopilot does
  not state how many root-cause categories exist, so no random baseline can be
  computed. B07 says so.
- **The multi-agent SRE preprint** reporting 80–85% accuracy and a drop from ~90
  minutes to under 5 minutes to first insight. Its venue and peer-review status
  could not be confirmed, so none of its figures appear.
- **The 40,000-incident GPT-3 study.** Not read at source for this reel, so it
  is not cited or quoted.
- Any named vendor, product, or on-call tool. None tested, no claim about any.

## Recorded wording problems in the sources themselves

Both are shown on screen in B07:

1. RCACopilot's **abstract says "RCA accuracy"** where its **body says
   "Micro-F1"** for the same 0.766. The reel uses the body's term.
2. Roy et al.'s **HTML abstract says the incidents were "collected at a large IT
   corporation"**, while **§7 and §8 of the same paper say Microsoft**.

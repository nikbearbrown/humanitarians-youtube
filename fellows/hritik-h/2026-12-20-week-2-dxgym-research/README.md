# DxGym research: an RL environment for cost-aware diagnosis

**Report by Hritik H. · written 21 Dec 2026 · for Week 2, 14 – 20 Dec 2026**

- **Group project:** RL Environment Project
- **Individual project:** DxGym (approved by Dhruv)
- **Project manager:** Shilpa V., under Dhruv and Dev supervision
- **Reviewer who merges pull requests:** Dhruv
- **Week covered:** Monday 2026-12-14 to Sunday 2026-12-20
- **Role:** Software Engineer · **GitHub:** [@hritikhassaniNU](https://github.com/hritikhassaniNU)
- **Pull request for this work:** [humanitarians-youtube #664](https://github.com/nikbearbrown/humanitarians-youtube/pull/664)
- **Presentation:** No slides this week.
- **Videos:** uploaded to the shared Google Drive folder `hritik-h`
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Previous week:** [Onboarding](../2026-12-13-week-1-onboarding/README.md)

## What I worked on

1. **Got access to the Nenyax-AI GitHub org** and reviewed how the repos are organized.
2. **Compared RL environment ideas** and chose cost-aware sequential diagnosis.
3. **Reviewed prior work**, and corrected my first claim about the gap.
4. **Drafted the DxGym design**: scope, environment, reward, data and training plan.
5. **Discussed the project with Dhruv and got approval** to go ahead with DxGym.

## 1. Choosing the topic

| Area | Ideas compared |
|---|---|
| Research agents | literature review, claim verification, tool-use sandbox, reproducibility, reward-hacking tests |
| Verifiable rewards | code debugging against tests, text-to-SQL, multi-step tool workflows |
| Industry problems | SOC alert triage, ride dispatch, network defense, wearable coaching |
| Healthcare | medical coding, sequential diagnosis, prior authorization, trial matching, ED patient flow |

Sequential diagnosis won because it is truly sequential: each test result changes the next best action, and the cost-versus-accuracy tradeoff is what RL optimizes. Coding and trial matching are closer to classification.

## 2. Prior work

**Prompted-model benchmarks**
- **AgentClinic:** simulated clinical encounters with patient and measurement agents.
- **MedAgentBench:** agent tasks inside a virtual FHIR EHR.
- **SDBench (Microsoft):** interactive cases where a gatekeeper model reveals information only when asked, with test costs tracked. Closest to DxGym's design.

**Agents trained with RL**
- **LA-CDM** (ICLR 2026, [arXiv 2506.13474](https://arxiv.org/abs/2506.13474)): trains a language agent with supervised and reinforcement learning for hypothesis-driven, efficient clinical decisions. Evaluated on MIMIC-CDM (four abdominal diseases).
- **DiagGym / DiagAgent** ([arXiv 2510.24654](https://arxiv.org/abs/2510.24654)): RL-trained agents that run multi-turn diagnosis and choose exams adaptively.
- **GPAgentBench-2K** (EMNLP 2026, [arXiv 2608.30188](https://arxiv.org/abs/2608.30188)): constrained-MDP benchmark built from primary-care encounters.
- **Safe RL for multi-turn clinical agents** ([arXiv 2611.12728](https://arxiv.org/abs/2611.12728)): reports that RL can raise reward by cutting questions while making high-risk performance worse.

**Correction.** My first draft said existing work only benchmarks prompted models. That is true of the first three, not of the field. The narrower angle for DxGym:

- **Chest pain**, not abdominal or general primary care
- **Real dollar test costs** from CMS fee schedules
- **An explicit can't-miss penalty**, testing whether RL can get cheaper without getting less safe
- **Open and small-model friendly**, so it runs without large compute

## 3. Clinical scope: chest pain

| Type | Diagnoses (ICD-10) |
|---|---|
| Can't-miss | acute MI (I21), pulmonary embolism (I26), aortic dissection (I71.0), pneumothorax (J93) |
| Common | GERD (K21), costochondritis (M94.0), pericarditis (I30) |

The HEART score (History, ECG, Age, Risk factors, Troponin) is a reference for realistic test-ordering logic.

## 4. Environment design

- **State:** presenting complaint plus everything revealed so far
- **Actions:** ask a history question, examine, order a test (ECG, troponin, D-dimer, chest X-ray, CT angiography), or submit a diagnosis
- **Gatekeeper:** an LLM that holds the full case and reveals only what is asked
- **Reward:** correct diagnosis, minus total test cost, with a large penalty for missing a can't-miss diagnosis
- **Scoring:** diagnoses normalized to ICD-10 so synonyms match

## 5. Data

- Synthea synthetic patients (free, no credentialing)
- PMC open-access case reports converted into interactive cases
- First target: 100–200 chest pain cases

## 6. Training plan

- **Algorithm:** GRPO
- **Tooling:** Hugging Face TRL or verl, vLLM for rollouts
- **Model:** small open model (1.5B–3B)
- **Metrics:** accuracy, average test cost, steps per case, can't-miss recall; prompted baseline vs. RL-trained

## 7. Open questions

- How to build cases where every possible test has a defined result
- How to stop the agent learning to guess common diagnoses without investigating
- Whether this overlaps with anything the team already runs on Optimus

## Evidence

- Nenyax-AI GitHub access: org membership, checkable by the team.
- Prior-work review: the papers linked in section 2.
- DxGym design: sections 3–6 of this README, in PR #664.
- Approval from Dhruv: given in our discussion this week. Verbal, recorded here by me; ask Dhruv to confirm.

## Hours

I have no dated hour record written down here yet. It will be added in a follow-up commit.

## What was not done

- No code was committed to Nenyax-AI yet; the project was approved this week, so building starts next week.
- No cases or gatekeeper prototype were built yet.
- No slides were presented.

## Blockers

- None. DxGym was approved by Dhruv this week.

## Next week

Set up the repo in Nenyax-AI, build the first 20 chest pain cases and a gatekeeper prototype, and commit as I go.

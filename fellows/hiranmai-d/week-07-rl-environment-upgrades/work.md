### Week 7 - December 6 to December 12, 2026

## RL Environment Upgrades, Deep RL Evaluation, and Website Development

### Overview

This week focused on advancing ImmuneUnite's reinforcement learning environment to v0.3, expanding its adaptive learning capabilities, evaluating additional RL approaches, and developing the first interactive website using React and FastAPI.

### Key Contributions and Outcomes

- **Environment Enhancement:** Upgraded the environment with session time tracking, disease-confusion scenarios, delayed retention testing, quiz gating, and new teaching actions for video explanations, disease comparisons, and concept review.
- **Advanced Policy Development:** Implemented DQN and LinUCB contextual bandit approaches alongside Q-learning, extending the framework for evaluating adaptive teaching strategies.
- **Interactive Application:** Developed the first ImmuneUnite website using React and FastAPI, integrating trained teaching policies, BKT-based learner tracking, interactive quizzes, and source-grounded responses using the Claude API.
- **Educational Content Pipeline:** Organized medical explanations, examples, quizzes, and references into a structured content library. Initiated an AI video workflow with narration scripts and ElevenLabs integration.
- **Experimental Evaluation:** Conducted quick-mode experiments using 5,000 training episodes and 500 evaluation learners. Q-learning achieved a post-test score of 0.551 and DQN achieved 0.542, compared with 0.530 for the strongest rule-based comparator in this run. The differences were not conclusive.
- **Research Findings:** Identified quiz avoidance in RL policies, continued generalization challenges on shifted simulations, and baseline fairness issues requiring further experimentation.

### Hours Breakdown

| **Activity** | **Hours** |
|---|---:|
| RL environment upgrades and learner simulation | 7 |
| DQN, LinUCB, and policy evaluation | 7 |
| React and FastAPI website development | 9 |
| Educational content, video pipeline, and testing | 5 |
| Research documentation and result analysis | 4 |
| Weekly team meeting and preparation | 2 |
| **Total Estimated Hours** | **34** |

### Supporting Evidence

- [ImmuneUnite Project Repository](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/ImmuneUnite)
- [Research Progress Log](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/ImmuneUnite/lab-work-progress.md)
- [Week 7 Progress Video](https://drive.google.com/drive/folders/1tyo9otoWTRSKC4_CY079yHtnkGjy7lFM)

### Challenges

- **Policy Behavior:** RL tutors rarely selected quizzes despite quiz gating, limiting opportunities to adapt their decisions based on learner responses.
- **Model Generalization:** RL performance dropped to approximately 0.40 under distribution shift, indicating continued sensitivity to simulator assumptions.
- **Baseline Fairness:** Existing rule-based policies required updates to account for newly introduced teaching actions.
- **Application Reliability:** Website testing identified repeated explanations, mismatched quizzes, incomplete feedback, and limitations in visual explanations.
- **Experimental Validation:** DQN required additional tuning and longer training, while the current findings remained limited to quick evaluations with simulated learners.

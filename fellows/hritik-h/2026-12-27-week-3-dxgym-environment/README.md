# DxGym week 3: the core environment

**Report by Hritik H. · written 27 Dec 2026 · for Week 3, 21 – 27 Dec 2026**

- **Group project:** RL Environment Project
- **Individual project:** DxGym (approved by Dhruv)
- **Project manager:** Shilpa V., under Dhruv and Dev supervision
- **Reviewer who merges pull requests:** Professor Bear
- **Week covered:** Monday 2026-12-21 to Sunday 2026-12-27
- **Role:** Software Engineer · **GitHub:** [@hritikhassaniNU](https://github.com/hritikhassaniNU)
- **Code:** branch `hritik-dxgym` in [Nenyax-AI/team-work](https://github.com/Nenyax-AI/team-work/tree/hritik-dxgym/learning-environments/dxgym) (private)
- **Pull request for this report:** from branch `hritik-h-weeks-3`
- **Presentation:** update given at the team meeting; no slides committed this week.
- **Videos:** Google Drive folder [RL-Environment-Hritik](https://drive.google.com/drive/folders/1Avfv76XAucgd6wInsn7QNSGMy-4VAJNV)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Previous week:** [DxGym research](../2026-12-20-week-2-dxgym-research/README.md)

## What I worked on

1. **Set up the project** in `learning-environments/dxgym/` on branch `hritik-dxgym`.
2. **Built the core Gymnasium environment.** One episode is one patient: the agent sees age, sex, complaint and vitals, then takes one action per step until it commits to a diagnosis.
3. **Defined the action space:** 33 actions (13 history questions, 7 exam steps, 13 tests). History and exam are free.
4. **Built the cost table:** each test has a CPT code and an approximate Medicare price.
5. **Defined 7 diagnoses with ICD-10 codes,** 4 of them can't-miss: MI, PE, aortic dissection and pneumothorax.
6. **Wrote a case schema with validation** and 7 hand-written cases, one per diagnosis (planned: 5).
7. **Implemented the reward:** +1 correct, −1 wrong, −5 for missing a can't-miss condition, plus a small cost per step and per dollar.
8. **Wrote 45 tests,** all passing, including Gymnasium's environment checker.

## Results: random vs. scripted agents

| Agent | Accuracy | Can't-miss recall | Avg cost | Reward |
|---|---|---|---|---|
| Random | 12.6% | 12.2% | $125 | −2.93 |
| Scripted | 100% | 100% | $106 | +0.74 |
| Order everything | 100% | 100% | $918 | −0.26 |

- **Over-testing is punished.** Ordering every test is always right but scores below the scripted agent because it costs about 9 times as much.
- **Random is at chance,** about 1 in 7, and still spends more than the scripted agent.
- **Scripted is a target, not a baseline.** Its rules were written alongside these cases, so the first fair comparison comes with the LLM baseline next week.

Example trace: case `cp-005` (aortic dissection). The scripted agent finds a blood pressure difference between the arms, orders the CT, and gets the diagnosis right.

## Evidence

- Code, tests and cases: branch `hritik-dxgym`, `learning-environments/dxgym/` (private repo; ask Dhruv or Dev for access).
- Results: `scripts/evaluate.py` and `results/week3_scripted_traces.md` in that branch.

## Hours

I have no dated hour record written down here yet. It will be added in a follow-up commit.

## What was not done

- Test prices not yet checked against CMS fee schedule lookups.
- Only 7 cases, all textbook presentations.
- The gatekeeper is still a lookup table, so the agent can only ask the 33 fixed questions.

## Questions for the team

- Which LLM should the gatekeeper and baseline use, API or local? Is there GPU access for GRPO in week 6?
- Is −5 for a missed can't-miss condition right, or should it be harsher?
- Are Medicare national rates good enough, or should I use hospital or ED prices?

## Next week

LLM gatekeeper for free-text questions, a prompted LLM baseline agent with step logs, and checking test prices.

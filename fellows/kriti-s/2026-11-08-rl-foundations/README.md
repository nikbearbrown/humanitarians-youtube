# Explainer — RL Foundations: Returns, Value Functions, the Bellman Equation and Gaussian Policies

- **Week:** 2–8 Nov 2026
- **Type:** Topic explainer
- **Explainer video:** https://drive.google.com/file/d/1yj5O1pbrmni0xwaDMrMaKFrYSoGyfOYJ/view?usp=sharing
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat teardown (about 2 minutes, 16:9 and 9:16) of the reinforcement learning foundations studied alongside the week 7 build: reinforcement learning is learning from rewards, by trial and error.

The explainer walks through:
1. **The loop:** an agent sees the state of its environment, takes an action, and gets back a reward and a new state. Its rule for choosing actions is the **policy**.
2. **Return and discount:** one run of states and actions is a **trajectory**; its rewards add up to the **return**, and a discount factor $\gamma$ makes later rewards count for less. At $\gamma = 0.9$, a reward now counts × 1, one step later × 0.9, and two steps later × 0.81.
3. **Three definitions:** the trajectory (what happened during the agent's run), the **expected return** (how much reward it expects on average), and the **optimal policy** (the strategy that maximizes it).
4. **Horizons:** with an infinite horizon, rewards are discounted forever; with a finite horizon, a state's value also depends on the time left, because rewards stop when time is up.
5. **Value functions:** $V(s)$ is the expected return from a state; $Q(s, a)$ is the expected return after first taking action $a$.
6. **The Bellman equation:** a state's value is the reward now plus the discounted value of the next state. A robot moving from A to B earns 5, B is worth 20, and $\gamma = 0.9$:
$$V(A) = 5 + 0.9 \times 20 = 23$$
7. **Gaussian policies:** for continuous actions, an MLP maps the state to a mean and a standard deviation. That Gaussian is the policy: actions are sampled from it, and the log-likelihood says how probable each action was.

**Link to Carry the Couch:** the MAPPO actor built in week 7 ends in a Gaussian action head, and the finite horizon matters because every episode has a step limit (500 steps at the official check).

Sources: my RL notes (`rl/docs_self/RL Notes.docx`) and OpenAI Spinning Up, "Key Concepts in RL".

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1yj5O1pbrmni0xwaDMrMaKFrYSoGyfOYJ/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/11EoVuqe2Ex7c64GuoiO-Ytl6Bg3y4JBr/view?usp=sharing).

## Attribution and Contribution

Work by Kriti S.: RL notes structured into a 12-beat teardown (`claude-liam-rl-foundations`), narration reviewed and approved with my revisions to B04 (three definitions) and B07 (the two-part Bellman intuition), minimal math chosen (only the Bellman example typeset), voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: the RL notes on the agent–environment loop, returns, expected return, the optimal policy, horizons, value functions, the Bellman worked example and Gaussian policies. AI assistance: Claude Code built the beat sheet and Remotion scenes, fact-checked each claim against the notes and Spinning Up, and ran the Gate T / Gate V checks.

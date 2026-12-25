# FACTCHECK.md — hai-small-beats-big

Every claim that reaches the screen or the narration. Verified 2026-10-21 against the sources
linked, fetched that day.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Ouyang et al., *Training language models to follow instructions with human
feedback*, arXiv 2203.02155 (4 Mar 2022)](https://arxiv.org/abs/2203.02155), read in full
([HTML](https://arxiv.org/html/2203.02155)). The trained models are called InstructGPT.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | In 2022 OpenAI showed a model taught with people's judgement could beat one more than 100× its size | SUPPORTED (primary) | Submitted 4 Mar 2022; abstract: the 1.3B InstructGPT is preferred to the 175B GPT-3 "despite having 100x fewer parameters" |
| B01 | Start with a model trained only to predict the next word; fluent but not built to follow instructions; answers can be untruthful or unhelpful | SUPPORTED (primary) | Abstract: large language models "can generate outputs that are untruthful, toxic, or simply not helpful to the user… not aligned with their users"; the next-word objective is "different from" following instructions |
| B02 | Step one: people write good answers to real prompts; the model is trained to imitate them | SUPPORTED (primary) | Abstract: "a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning"; prompts include ones submitted through the OpenAI API |
| B03 | Step two: the model writes several answers; people rank them best to worst | SUPPORTED (primary) | Abstract: "a dataset of rankings of model outputs"; each prompt shown with 4 to 9 responses to rank |
| B03 | About forty contractors did this work | SUPPORTED (primary) | "about 40 contractors", hired through Upwork and ScaleAI |
| B04 | The rankings train a reward model that predicts which answer people prefer | SUPPORTED (primary) | §3.5: a reward model trained on the comparisons; RM dataset of 33k training prompts |
| B05 | Step three: the model practises against the reward model, earning more reward; this is RLHF | SUPPORTED (primary) | Abstract: "further fine-tune this supervised model using reinforcement learning from human feedback" (PPO against the reward model) |
| B06 | People preferred a 1.3B-parameter model's answers over GPT-3's, with 175B | SUPPORTED (primary) | Abstract: "outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3" |
| B07 | At full size the trained model was preferred 85% of the time | SUPPORTED (primary) | 175B InstructGPT outputs preferred to GPT-3 outputs 85 ± 3% of the time |
| B07 | It made things up about half as often on one set of tasks: 21% vs 41% | SUPPORTED (primary) | Closed-domain tasks: "a 21% vs. 41% hallucination rate" |
| B08 | The extra training used less than 2% of the compute it took to train GPT-3 | ARITHMETIC / SUPPORTED (primary) | 175B PPO-ptx: 60 petaflop/s-days vs 3,640 for GPT-3 pretraining; 60 / 3,640 = 1.6% |
| B09 | It still makes up facts, can be fooled by a false premise, sometimes hedges on simple questions | SUPPORTED (primary) | Limitations: models "still make simple mistakes", can make up facts, follow false-premise instructions, and over-hedge on simple questions |
| B10 | Much of what makes a chatbot helpful came from people showing it and ranking it | AUTHOR'S FRAMING | Summary of B02–B08 |
| — | Answer cards, rankings and scores on screen | ILLUSTRATION | Not the paper's data, except where a number is cited |

## Cut, and why

- **"This is how ChatGPT was made."** OpenAI said ChatGPT used the same methods with some
  differences, but its announcement page refuses automated fetching, so the reel doesn't claim it.
- **The toxicity result (about 25% fewer toxic outputs when prompted to be respectful).** True,
  but a third result would crowd B07.

Project manager: Shilpa V.

# November 2–8, 2026

**Project:** Relief Dispatch (the RL Environment project)  
**Author:** Poojith K.  
**Status:** Backfill prepared December 4, 2026

## Work and results

I built the dispatch simulator and an exact scoring reference that computes the best possible schedule for a simulated shift. The original benchmark failed validity checks. I preserved that result, investigated how event timing hid the cost of working from stale information, and tested a revised design on held-out worlds. The revised design passed the confirmation checks. [Project update source in public PR #378](https://github.com/nikbearbrown/humanitarians-youtube/blob/434ad8af968f1b4a322006bd101472039e65270d/fellows/poojith-k/2026-11-07-rl-environment-update/README.md#L1-L14)

I ran the first Qwen and Nemotron dispatch evaluations. I recovered the interrupted queue using the completed episode records and added replay and arcade views so the team could inspect the decisions behind a score. The queue closed with an interrupted Nemotron attempt outside the scored set. I planned to verify the completed episode scores offline before comparing them with scripted dispatch policies. I submitted the initial implementation to the team the following week. [Initial implementation and viewer, private team PR #19](https://github.com/Nenyax-AI/team-work/pull/19)

## Team presentation and source submissions

I presented live at the November 5 team meeting. [Dated retrospective process note](FRICTIONAL.md). On November 8, I submitted source for “RL Environment update” and “What is an RL environment?” The explainer uses CartPole to describe the reinforcement learning loop and CoinRun to illustrate the need for held-out evaluation. The project update covers the simulator, scoring and early model runs. [Public video source PR #378](https://github.com/nikbearbrown/humanitarians-youtube/pull/378/files) · [Video playback folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g)

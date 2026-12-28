# Frictional Log

## 2026-12-03: RL group meeting

- **Work and expectation:** present the test on web traffic the agents never saw, and the next steps.
- **What I presented:** the 30 trained agents, with no retraining, mostly lose to HPA on two web-server logs that are 3 to 6 times burstier than the training traffic. Next: servers that act like real servers, tests that we can trust, and newer data.
- **AI and other contributions:** Claude Code drafted the slides and speaker notes from the results; I chose what to present.
- **What I understand now:** an agent trained on one kind of traffic does not carry over to another, so the training data and the simulator have to come first.
- **Evidence:** [slides.html](slides.html), [rl-autoscaler 9ce5367](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367)

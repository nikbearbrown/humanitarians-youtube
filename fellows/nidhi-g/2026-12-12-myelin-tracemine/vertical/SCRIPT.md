# SCRIPT — From Myelin to tracemine

Narration approved by Nidhi in chat (2026-12-12). Durations are Kokoro af_bella.

**B00** (8.68 s): Hi, I'm Nidhi. The voice is Bella, an AI narrator. This is an update on Myelin: what it found, why it stalled, and what it became.

**B01** (9.17 s): Myelin tried to turn an agent's repeated decisions into plain code. Its successor, tracemine, first maps how any agent actually works.

**B02** (13.99 s): Myelin tested two hand-written functions on customer-service traces. Pulling the user ID worked every time. Pulling the reservation ID answered under half the time, and fell just short of the 98 percent bar.

**B03** (7.47 s): The surprise: most reservation IDs weren't typed by the customer. The agent copied them from an earlier tool result.

**B04** (13.33 s): Then the project stalled for a while. I lacked a clear direction, and my access to Claude was limited. When I came back, I widened the scope, so the work would apply to more agents and generalize beyond one benchmark.

**B05** (15.55 s): tracemine is process mining for AI agents. Point it at any agent's logs, and it shows the workflows the agent follows, which ones fail, and where they break the written procedure. It uses counts and statistics, not a model's summary.

**B06** (13.76 s): On the same airline traces, 120 conversations took 67 different paths. And Myelin's surprise is now one command: 73 percent of reservation IDs first appeared in a tool result.

**B07** (9.56 s): To check that it generalizes, the test plan was written before any tuning. Results are checked on new tasks, a new model, a new domain and a new dataset.

**B08** (6.21 s): Next: drawing the full workflow, checking it against written policies, and testing on more datasets.

**B09** (6.66 s): Your turn. Paste a log from your agent into Claude and ask: what are its most common paths, and which ones fail?

**B10** (4.84 s): From Myelin to tracemine: map the work first, then decide what to automate.

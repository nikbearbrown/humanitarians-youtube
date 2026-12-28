# Carry the Couch, Week Eleven — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week eleven update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week eleven moved Milestone three toward completion with a 3D demo, and researched how to deploy the project.

### B02 · body — milestone 4 goal
> Milestone four also changed its goal: instead of a skill file, it now builds production infrastructure for the simulator.

### B03 · body — 3D demo
> A public, interactive 3D demo now replays real version-sixteen episodes on all five layouts, with two to twelve robots, beside the results, and it was presented at this week's meeting.

### B04 · body — role analysis
> Do the robots settle into fixed roles? No. They switch about eight times every ten seconds, no more consistently than shuffled teams.

### B05 · body — interchangeable pushers
> So version sixteen's robots are interchangeable pushers, not specialists, which is why the same weights work for two to twelve robots.

### B06 · body — deployment research: cost
> The deployment research started with where the cost is. The policy is tiny, but the physics takes about a minute per hundred episodes with twelve robots. So the service runs whole simulations, not single actions.

### B07 · body — deployment research: design
> Comparing options, plus brainstorming with three other AI assistants, led to one design: Ray on Kubernetes through KubeRay runs each job, plain PyTorch stays, and frames stream live over WebSockets, privately and at minimum cost.

### B08 · body — simulation core
> The first piece is built: a simulation core with checked weights, and a speed test. With twelve robots, every layout runs at real time or faster, except the corner.

### B09 · verdict
> Week eleven: a live 3D demo, robots that work as a team of equals, and the first piece of a production service.

### B10 · your turn handoff
> Your turn: 'My trained policy works in simulation. How do I serve the simulation itself to many users, with live replays, without costs running away?'

### B11 · outro
> Carry the Couch, Week Eleven. At Nik Bear Brown.

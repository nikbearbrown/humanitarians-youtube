# Frictional Log

## 2026-12-06 — Week 11 Entry

**Record provenance:** Reflecting on closure of Milestone 3 and moving it towards production infrastructure

- **Work and expectation:** Close out Milestone 3 with a demo and a role analysis, and work out how to run the simulator as a production service for Milestone 4.
- **What I tried:**
  - Checked Milestone 3 against the project plan and planned the wrap-up.
  - Built and published an interactive 3D demo of v16, and presented it at this week's meeting.
  - Ran a role analysis on v16 across 40 layout × team-size cells.
  - Researched deployment, brainstormed the design with three other AI assistants, chose the stack, wrote the plans, and built the simulation core with a speed test.
- **Where it resisted, and what I did next:**
  - *VMAS is 2D:* the 3D demo replays recorded v16 episodes instead of simulating in 3D, so the motion is exactly what the policy did and the 3D view adds no physics.
  - *The demo's layout:* it took several rounds of resizing, rearranging and text-size changes before the page read well on wide screens and mobile.
  - *No roles emerged:* the plan expected pushers, steerers and anchors. Robots switch roles about 8 times every 10 seconds, no more consistently than shuffled teams, so v16's robots are interchangeable pushers.
  - *A changing direction:* Milestone 4 moved from a skill file to production infrastructure, and the service's constraints moved from public and free to private, load-tested and minimum cost, so the design was redrawn.
  - *Unsafe checkpoints:* the training checkpoints contain more than weights and cannot be loaded safely, so a weights-only copy with a fingerprint check is what the service loads.
- **AI and other contributions:** Claude Code checked Milestone 3 against the plan, built the 3D demo and applied each layout change, ran the role analysis, researched the deployment options, wrote the full and quick-start plans, built the simulation core, its tests and the speed test, compiled the 12-beat sheet, and executed the build of the video. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow chose the demo's layouts and team sizes and approved each layout change, presented the demo, asked for the role analysis, set the service's direction, brainstormed the design with ChatGPT, Gemini and a separate Claude chat, asked for the time estimates to be removed from the quick plan, and rewrote beats B01, B02, B06 and B07.
- **What I understand now:** a shared policy with no robot IDs does not need specialised roles to work; interchangeable robots are what let the same weights run with 2 to 12 of them. Serving an RL project is mostly about serving the simulation, because the policy is cheap and the physics is not.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.3](README.md#43-role-analysis) · [README.md §4.7](README.md#47-speed-test)

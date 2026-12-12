# Carry the Couch, Week Ten — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week ten update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week ten started with a surprise: the walls weren't solid.

### B02 · body — leaky walls
> The simulator's soft contacts were too weak. Version fifteen pushed the couch straight through the divider in two hundred eighty-eight of three hundred episodes, so earlier wall, gate, and corner results weren't valid.

### B03 · body — solid walls
> Solid walls now push the couch and agents back out after every physics step. Re-tested, versions thirteen and fifteen scored near zero on the wall, gate, and corner.

### B04 · body — route progress
> Progress was also measured in a straight line, right through the divider. A new route-based progress follows the shortest path around the walls.

### B05 · body — v16
> Version sixteen started from thirteen, added lidar, and trained on the layouts in stages with two agents. Then, with no retraining, it was tested with two to twelve agents on the twenty-kilogram couch.

### B06 · body — L1–L3 comparison
> Here's the full comparison on the open floor, the wall, and the corridor. The heuristic stays under twenty percent, and the scripted planner, which sees the full state, peaks at eighty-nine in the corridor with twelve agents. Version sixteen leads in every cell, and on the wall it climbs from twenty-six to eighty-four.

### B07 · body — L4–L5 comparison
> Through the gate and around the corner, the heuristic barely scores, and the planner reaches fifty-five to fifty-eight percent only with the biggest teams. Version sixteen stays at eighty-seven percent or above everywhere, and random scores zero in every cell.

### B08 · verdict
> Week ten: solid walls, a route-aware reward, and a policy that beats every baseline using only each agent's own view.

### B09 · your turn handoff
> Your turn: 'I just found my simulator let agents push objects through walls. How do I audit a simulator for physics leaks before trusting any results?'

### B10 · outro
> Carry the Couch, Week Ten. At Nik Bear Brown.

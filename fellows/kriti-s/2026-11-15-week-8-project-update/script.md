# Carry the Couch, Week Eight — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week eight update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week eight rebuilt the first MAPPO run, from zero to four percent success, into a policy that works.

### B02 · body — first fixes
> The first fixes: the contact bonus now pays only while the couch moves toward the goal, exploration noise can't collapse, and training focuses on levels one and two, with two agents.

### B03 · body — v1 to v4
> Then, short runs. Version one pushed but didn't turn. Version two turned in place. Version three did both. Version four forgot level one while learning level two.

### B04 · body — stalls
> In stalled episodes, agents pushed from the side, so their forces cancelled. A reward for getting behind the couch, and spawning there, fixed it.

### B05 · body — v10
> The breakthrough was training longer. Version ten, with twelve hundred iterations, reached seventy-three percent on level one, and was still rising.

### B06 · body — v12
> Version twelve started from version ten and kept practicing level one while learning level two: eighty and sixty-three percent at training tolerances; fifty and twenty at the stricter official ones.

### B07 · body — same test
> On the same nine hundred test episodes, version twelve matches the scripted planner: about fifty percent, official.

### B08 · body — team size
> Trained with two agents and tested with up to twelve, it works best at five or six, and eases to thirty-three percent official with twelve, partly because large teams spawn overlapping.

### B09 · verdict
> Week eight: version twelve matches the planner and learns level two without forgetting. Next: a couch too heavy for one agent, so success has to mean teamwork.

### B10 · your turn handoff
> Your turn: 'My multi-agent policy works, but one agent could do the task alone. How do I design the environment so success actually requires cooperation?'

### B11 · outro
> Carry the Couch, Week Eight. At Nik Bear Brown.

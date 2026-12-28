# Carry the Couch, Week Twelve — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week twelve update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week twelve completed Phase one of the production service: the whole system now starts with one command.

### B02 · body — job path
> Here is the path of one job. The API accepts it, PostgreSQL queues it, a dispatcher hands it to a Ray actor, and live frames stream back through Valkey.

### B03 · body — job states
> A job counts as running only when the simulation confirms it has started. If that signal is lost, the job is marked failed, not succeeded.

### B04 · body — failure recovery
> Then we broke it on purpose. With the dispatcher killed, and then a Ray actor killed, the job was picked up again as attempt two.

### B05 · body — queue bugs
> Testing also exposed two queue bugs, both now fixed: retried jobs could expire too early, and running jobs could still show an old error.

### B06 · body — web page
> A new web page lets you pick the layout, team size and episodes, watch the robots live in 3D, and see the success rate at the end.

### B07 · body — containers, final check
> Six containers run it all. In the final check, one run played live in the browser while five more were submitted, and all six succeeded.

### B08 · body — results
> Across thirty-four saved runs, the robots reached the goal in three hundred eighty-three of three hundred ninety-three episodes: ninety-seven percent.

### B09 · verdict
> Week twelve: one command starts the service, interrupted jobs recover, and you can watch the robots live.

### B10 · your turn handoff
> Your turn: 'My job queue works on my laptop. What should I break on purpose before I move it to Kubernetes?'

### B11 · outro
> Carry the Couch, Week Twelve. At Nik Bear Brown.

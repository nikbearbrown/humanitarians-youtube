# Carry the Couch, Week Fourteen — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week fourteen update on the Carry the Couch project.

### B01 · overview (BLUF)
> In week fourteen, the project moved to its own private repository, the web page was completed, and the first AWS resources were created.

### B02 · body: checks on GitHub
> GitHub now checks every pull request. The first run caught one failing test: a tiny rounding error in the test itself, not in the service. It was fixed the same day.

### B03 · body: web page
> The web page is complete. Each episode has its own tile, and a job list shows the latest twenty jobs, so you can open any job or start another while one runs.

### B04 · body: page checks
> The page now has its own checks too. A linter found two mistakes, both fixed, and a browser test submits a real job and checks the result.

### B05 · body: cloud preparation
> Next, the service was prepared for the cloud. The trained model is built into the image, replays can be stored in S3, and the metrics moved to a private port.

### B06 · body: AWS base
> Then Terraform created the AWS base: twelve resources, including a private data bucket and three image repositories. None of them is charged by the hour.

### B07 · body: finance project
> There is also a new research project, in finance. After brainstorming ideas with GPT on December twenty-third, one was chosen and shared with the team.

### B08 · body: what the project is
> It is called Risk Constrained Offline RL for Sequential Corporate Debt Restructuring. In short: learn from past data how to restructure a company's debt step by step, while keeping risk within a limit.

### B09 · verdict
> Week fourteen: checks on every pull request, a finished web page, an AWS base, and a new finance project.

### B10 · your turn handoff
> Your turn: 'My service runs well on my laptop. What should I prepare before I put it on AWS for the first time?'

### B11 · outro
> Carry the Couch, Week Fourteen. At Nik Bear Brown.

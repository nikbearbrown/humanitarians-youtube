# Carry the Couch, Week Fourteen — Beat Sheet

**Slug:** `claude-liam-couch-week-fourteen` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:54 (113.7s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.8s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, sharing the week fourteen update on the Carry the Couch project. |
| B01 | overview (BLUF) | 0:07 | 10.7s | BrutalistHesitantWriter |  | In week fourteen, the project moved to its own private repository, the web page was completed, and the first AWS resources were created. |
| B02 | body: checks on GitHub | 0:18 | 10.9s | UpdFlow |  | GitHub now checks every pull request. The first run caught one failing test: a tiny rounding error in the test itself, not in the service. It was fixed the same day. |
| B03 | body: web page | 0:28 | 10.4s | UpdConceptGrid |  | The web page is complete. Each episode has its own tile, and a job list shows the latest twenty jobs, so you can open any job or start another while one runs. |
| B04 | body: page checks | 0:39 | 9.5s | UpdChecklist |  | The page now has its own checks too. A linter found two mistakes, both fixed, and a browser test submits a real job and checks the result. |
| B05 | body: cloud preparation | 0:48 | 10.0s | UpdFlow |  | Next, the service was prepared for the cloud. The trained model is built into the image, replays can be stored in S3, and the metrics moved to a private port. |
| B06 | body: AWS base | 0:58 | 10.6s | UpdHub |  | Then Terraform created the AWS base: twelve resources, including a private data bucket and three image repositories. None of them is charged by the hour. |
| B07 | body: finance project | 1:09 | 10.7s | UpdFlow |  | There is also a new research project, in finance. After brainstorming ideas with GPT on December twenty-third, one was chosen and shared with the team. |
| B08 | body: what the project is | 1:20 | 12.8s | UpdConceptGrid |  | It is called Risk Constrained Offline RL for Sequential Corporate Debt Restructuring. In short: learn from past data how to restructure a company's debt step by step, while keeping risk within a limit. |
| B09 | verdict | 1:32 | 8.4s | PiVerdict |  | Week fourteen: checks on every pull request, a finished web page, an AWS base, and a new finance project. |
| B10 | your turn handoff | 1:41 | 8.4s | ClaudeComposerAsk |  | Your turn: 'My service runs well on my laptop. What should I prepare before I put it on AWS for the first time?' |
| B11 | outro | 1:49 | 4.5s | ClaudeTitleOutro |  | Carry the Couch, Week Fourteen. At Nik Bear Brown. |

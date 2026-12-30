# Frictional Log

## 2026-12-27 — Week 14 Entry, covering 21–27 Dec 2026 (retrospective: written 27 Dec)

**Record provenance:** Reflecting on giving the project its own repository, finishing the web page, creating the first AWS resources, and choosing the next research project

**Timing:** Written at the end of the week through the proof logs and my ChatGPT conversations of 23 Dec. The dates below show when each part was done.

- **Work and expectation:** Have GitHub check every pull request, complete the web page, and prepare the service for a first test on AWS. Alongside this, choose the next research project.
- **What I tried, by date:**
  - *23 Dec:* brainstormed ideas for a finance project with ChatGPT. Started from RL in finance in general, compared five areas around company debt, and scoped one question. Shared the final title with the project managers: Risk-Constrained Offline Reinforcement Learning for Sequential Corporate Debt Restructuring.
  - *24 Dec (early hours):* continued the same conversation, asking what an offline RL agent is.
  - *24 Dec:* reviewed AWS costs, moved the project to its own repository, and had the GitHub checks set up.
  - *25 Dec:* ran the checks on GitHub for the first time, had the one failing test fixed, and merged the pull request.
  - *26 Dec:* compared Render, AWS Amplify and AWS, approved the plan for the remaining stages, tried the finished page, and ran all checks including the new browser test.
  - *27 Dec:* merged the page work, tested the new images with Docker, and created the AWS base with Terraform.
- **Where it resisted, and what I did next, by date:**
  - *23 Dec, too many ideas:* the first search gave a long list across many parts of finance. Comparing what had already been studied narrowed it down: debt collection already had several RL studies, while little direct RL work was found on debt restructuring. This is ChatGPT's assessment.
  - *24 and 26 Dec, where to run the service:* a cluster that is always on would cost about $375 to $440 a month. I first chose one server, then changed to a Kubernetes cluster that is created for each test session and deleted afterwards.
  - *25 Dec, a test that failed only on GitHub:* it expected exactly 7.5 seconds and got 7.4999999999999964. The service was correct and the test was too strict, so it now rounds before comparing.
  - *26 Dec, tools that didn't fit together:* the newest TypeScript didn't work with the new page tools yet, so I chose TypeScript 5.9 and Node 24.
  - *26 Dec, two mistakes in the page:* ESLint found them in how the page updates its state. Both were fixed.
  - *27 Dec, metrics refused at first:* the first try to read them on the new private port was refused; after another try it worked.
  - *27 Dec, signed in as the wrong user:* the first AWS sign-in used the root account, because the browser was signed in as root. I created a separate IAM user and used that instead.
  - *27 Dec, an AWS tool error:* a `cli_binary_format` error appeared, most likely because two versions of the AWS tool on the Mac got in each other's way. Version 2 is now used directly.
- **AI and other contributions:** Claude Code set up the GitHub checks, built the page features and their tests, wrote the storage code, Terraform files, plan and run guides, diagnosed the failing test and the AWS tool error, compiled the 12-beat sheet, and executed the build of the video. ChatGPT suggested and compared the finance ideas, and proposed the wording of the title. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow chose the finance project and shared it with the project managers, moved the project to its own repository, decided how to run on AWS, chose the tool versions, tried the page, ran everything that needs Docker or AWS, merged the pull requests, and approved the narration.
- **What I understand now:** a check is only useful if it runs somewhere other than my own laptop. The rounding error had been there all along, and GitHub's machine was the first to show it. On AWS, the cost depends less on what I run than on how long I leave it running, which is why the cluster will exist only during a test session.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.2](README.md#42-checks-on-github) · [README.md §4.5](README.md#45-images-and-storage-a3-part-1) · [README.md §4.7](README.md#47-the-aws-base) · [README.md §4.8](README.md#48-new-research-project-in-finance)

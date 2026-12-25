# Frictional Log

## 2026-12-13 — Week 12 Entry, covering 7–13 Dec 2026 (retrospective: written 13 Dec)

**Record provenance:** Reflecting on completing Phase 1 of the production simulation service

**Timing:** The work was done on several days during the week but was not committed until the end. Commit dates show when it was uploaded, not when each part was built.

- **Work and expectation:** Turn the simulation core into a service that runs end to end: submit a job, queue it, run it on Ray, watch it live in the browser, and start everything with one command.
- **What I tried:**
  - Planned step 2 before any code was written, then had the API, queue, dispatcher and Ray actors built with all the reliability features of stage I1.
  - Ran the service and broke it on purpose: stopped and killed the dispatcher, killed a Ray actor, cancelled a running job and sent five jobs at once.
  - Had the live 3D web page built, then put the whole service into six containers.
- **Where it resisted, and what I did next:**
  - *Claimed is not running:* a job that has been picked up has not necessarily started, so a `starting` state was added. A job is `running` only after the simulation confirms it, and fails if that signal is lost.
  - *Two queue bugs:* a retried job could expire too early, because the 10-minute limit counted from when it was submitted, and a running job could still show an old error. The limit now counts from when the job last entered the queue, and the error clears when the job is claimed.
  - *Ray's secret token:* in containers, Ray kept crashing at start-up because this version needs a token shared between its containers. The token is now created and stored in a private volume, rather than turning the check off.
- **AI and other contributions:** Claude Code planned and built the API, dispatcher, job store, web page and containers, wrote the tests and run guides, diagnosed the Ray start-up problems and the two queue bugs, compiled the 12-beat sheet, and executed the build of the video. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow asked for the plan before the build, set the job-state rules, chose to build all of I1 with step 2, ran everything that needs Docker, the failure checks and the final six-job check, approved the two queue fixes, chose the 3D view over the flat one, and approved the narration.
- **What I understand now:** most of a job service is about what happens when something dies halfway. The simulation already worked last week; the work this week was knowing who owns a job, when it has really started, and when it is safe to run it again. Killing parts of the system on purpose is how I could tell that recovery works.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.4](README.md#44-failure-testing) · [README.md §4.5](README.md#45-two-queue-bugs-fixed)

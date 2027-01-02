# FRICTIONAL — Weekly report, week of December 21, 2026

Append-only. Newest entry at the bottom.

---

## 2026-12-22 — Where the checks run

The first question this week was where the deep checks live. Our intake already runs as Apps Script inside the Humanitarians YouTube account and needs no server. Rebuilding it in Python would mean hosting, separate logins and many more calls to Google for the same result. But Apps Script cannot run ffprobe or Whisper. We settled on keeping Apps Script for intake and having a Python script on an always-on machine read the log Sheet and write results back. Apps Script cannot call a home laptop directly, so the Python side checks the Sheet on a schedule instead of waiting to be called.

---

## 2026-12-23 — The beat sheet problem

Likhith R. read the plan as needing evidence for every video: each Fellow's beat sheet matched against what reaches the playlists. The difficulty is timing. A Fellow's beat sheet only reaches GitHub when their pull request is merged, and nothing tells us when that will be. We can trace each video to its Fellow from the Drive folder, but not reliably to the beat sheet. I have listed it as a blocker for Prof. Brown rather than guess at a fix.

---

## 2026-12-24 — A progress video that only claims what is built

*From Drive to Data* had to describe a project that is mostly still planned. The rule I held it to: show only what runs today. That means the preflight starter on synthetic test files, its 8 tests, and the channel review on the repository's fictional data. Everything else is labelled as planned, and the dates as targets. I checked each claim against the pinned repository files before adding it here.

---

## 2026-12-24 — From split to migration

Earlier in the week we planned to keep Apps Script for intake and add Python only for the checks. Prof. Brown's repository is Python, and keeping two systems means two places to fix every bug. We now recommend moving everything to Python, built alongside the running Apps Script so nothing stops, and switching after the pilot. A related lesson: the live Apps Script belongs to the channel's YouTube account, and since Sanjana left, nobody on the team can open it. Moving the code into the repository fixes that too.

---

## 2026-12-24 — The old pipeline is failing quietly

On the call with Likhith R. we traced recent submissions. Some reached the private playlist; others did not, and the log Sheet shows errors for them. Nobody noticed because, since Sanjana left, nobody has been watching the pipeline, and nobody on the team can open its Apps Script project. The first fix is not code: it is access, and an owner who checks the log.

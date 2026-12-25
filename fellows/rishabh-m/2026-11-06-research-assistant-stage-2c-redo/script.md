# Make The Checks Agree — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 4:22 (262.9s) · 9:16 Short: 1:05 (65.7s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:15)
> Hallo — this is Rishabh for Humanitarians AI. Part eight, the second half of the stage two redo. The same daily pipeline as part six, rebuilt by hand. This time the interesting part is the checks, and whether they agree with each other.

### B01 · OPEN (0:15–0:28)
> Here's the whole video. With the design already settled, the redo looked like plain typing. It was really checking: making the hooks, the linter and the tests run the same tools, and proving that a failure stays red.

### B02 · I — The Same Run, Again (0:28–0:44)
> Here's what the week rebuilt, the same design as part six. Every day at six UTC: fetch the last five days, parse a batch of PDFs, prune the cache, and report. As before, I brainstormed each step with Claude, then wrote it myself.

### B03 · I — The Same Run, Again (0:44–0:58)
> The batch size is a run parameter that may be empty. Empty means: use the setting. My first diff for this missed the parameter change and kept a dead line of code. Both were fixed before the commit. Reading the diff is a check too.

### B04 · II — The Red Path (0:58–1:14)
> Testing the red path, the run seemed to hang. It was waiting out the thirty-minute retry. I pressed Control Z, which only suspended my local client. The process inside the container kept running, and I had to kill it by its process ID.

### B05 · II — The Red Path (1:14–1:31)
> Then both paths, on purpose. A green run for September fourth saved a hundred ninety-eight papers and parsed two. A broken run stayed red, because the report raises when any task's result is missing. Its two failed papers went back to pending afterwards.

### B06 · III — The API (1:31–1:50)
> The papers API gained status, sections and stats, and tests that need no database. The repository is faked where the router uses it, not where it's defined, and the override is cleared after every test, because the app is shared. Unknown statuses get a four twenty-two, and the repository is never called.

### B07 · III — The API (1:50–2:08)
> One error that wasn't a bug. I called the API while it was still restarting, and got a JSON decode error. Now I wait until the ping endpoint answers, then call. After that: stats showed eight hundred three papers, and a paper's detail returned twenty-four sections.

### B08 · IV — The Checks (2:08–2:25)
> Now the part the redo almost lost. Pre-commit ran its own pinned copies of the tools, while make lint ran the project's own, with the project's config. So the two could disagree about the same file. The first pass had fixed that, and the redo had quietly skipped the fix.

### B09 · IV — The Checks (2:25–2:40)
> So pre-commit now uses local hooks that call uv run, the same command make lint uses. Same versions, same config. And mypy runs on the source, the DAGs and the scripts, every time, because type errors cross files.

### B10 · IV — The Checks (2:40–2:58)
> Each check covers something different. Ruff for style. Mypy, now on the DAGs and scripts too. Airflow's own import check, as make check DAGs. The tests, for the API's contract. And a live request, for what really comes back. By Friday all five were clean.

### B11 · V — Stage 2, Closed Again (2:58–3:16)
> Last, the README, rewritten for no migrations. It says when Alembic comes back: once the data is expensive to recreate. It says why: everything can be rebuilt from arXiv. And how: drop, rebuild, re-ingest. Writing that down is what makes it a decision, not an omission.

### B12 · V — Stage 2, Closed Again (3:16–3:30)
> Where the redo ends. Eight hundred three papers from four days of September. Seven parsed. A four hundred sixteen megabyte API image. Forty-two tests. And twenty-two commits, plus the two stage one fixes.

### B13 · VI — When Not To (3:30–3:43)
> When is rebuilding by hand too much? With no first pass to compare against, a redo is just a rewrite. Its value here was the comparison: it surfaced a fix the redo itself had dropped.

### B14 · VII — Verdict (3:43–3:53)
> So that's stage two, rebuilt: a daily run that misses nothing, a report that stays red, and checks that agree. Next, stage three: making all of it searchable.

### B15 · VII — Verdict (3:53–4:17)
> Your turn. Paste this into Claude, with your pre-commit config, Makefile and CI steps underneath. Here are my pre-commit config, Makefile and CI steps, below. Don't change anything. For each check, tell me which tool and version actually runs, and with which config. Then list any place where two of them could disagree about the same file. You're not asking for better checks. You're asking whether the ones you have agree.

### B16 · OUTRO (4:17–4:22)
> One set of tools, every time. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:10)
> Hallo — this is Rishabh for Humanitarians AI. I rebuilt my daily pipeline by hand. The design was done. The real work was making the checks agree.

### S01 (0:10–0:18)
> Every day at six UTC: fetch the last five days, parse a batch of PDFs, prune the cache, and report.

### S02 (0:18–0:26)
> Testing the red path, the run seemed to hang. It was waiting out a thirty-minute retry. Know the delay before you test a failure.

### S03 (0:26–0:32)
> A broken run stayed red, because the report raises when any task's result is missing.

### S04 (0:32–0:42)
> Then the part the redo almost lost. Pre-commit ran its own pinned tools. Make lint ran the project's. They could disagree about the same file.

### S05 (0:42–0:50)
> The first pass had fixed that, and the redo had skipped the fix. Now both run the same command, with the same config.

### S06 (0:50–0:56)
> And mypy now checks the DAGs and scripts too. Each check covers something the others can't.

### S07 (0:56–1:05)
> The full version has the real code and a prompt to check whether your own tools agree. Watch it next. Rishabh, for Humanitarians AI.

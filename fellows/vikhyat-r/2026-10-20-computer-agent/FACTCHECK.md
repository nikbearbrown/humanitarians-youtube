# FACTCHECK.md — hai-computer-agent

Every claim that reaches the screen or the narration. Verified 2026-10-19 against the sources
linked, fetched that day.

Verdicts: **SUPPORTED (primary)** · **SUPPORTED (vendor-reported)** — a company's own claim about
its own model · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Xie et al., *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real
Computer Environments*, arXiv 2404.07972 (Apr 2024)](https://arxiv.org/abs/2404.07972),
read in full ([HTML](https://arxiv.org/html/2404.07972)).

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | An AI agent can now use a computer the way you do: looking, clicking, typing | SUPPORTED (primary) | OSWorld §2: agents observe the screen and act with mouse and keyboard |
| B01 | It works in a loop: screenshot, decide one action, do it, look again | SUPPORTED (primary) | OSWorld §2: at each step the agent receives an observation and outputs an action, until DONE/FAIL or the step limit |
| B02 | The screenshot is what it sees, sometimes with a list of the buttons and fields | SUPPORTED (primary) | Observation settings: screenshot (1920×1080), accessibility (a11y) tree, both, or Set-of-Marks |
| B02 | Mock screen, its fields and the magnifier | ILLUSTRATION | Not a real app |
| B03 | Actions are small pieces of code: click a point, type text, press a key | SUPPORTED (primary) | Agents "must generate syntax-correct pyautogui Python code"; actions include click, write, press, hotkey, scroll, dragTo |
| B03 | `click(812, 440)`, `write("report.pdf")`, `press("enter")` | ILLUSTRATION | Example pyautogui calls in the form the paper uses |
| B04 | A test called OSWorld, 369 real tasks | SUPPORTED (primary) | Abstract: "369 computer tasks involving real web and desktop apps" (Ubuntu; 43 more on Windows) |
| B04 | In real apps like a web browser, a spreadsheet, an email program and an image editor | SUPPORTED (primary) | Chrome, LibreOffice Calc, Thunderbird, GIMP (also VLC, VS Code, Writer, Impress, OS tools) |
| B05 | Each task is checked by a script that inspects the end result, so any route counts | SUPPORTED (primary) | Execution-based evaluation scripts (134 evaluation functions), allowing alternative correct solutions |
| B06 | People completed about 72% of the tasks | SUPPORTED (primary) | Abstract: humans "accomplish over 72.36% of the tasks" |
| B06 | The best AI agent at the time managed about 12% | SUPPORTED (primary) | Abstract: "the best model achieves only 12.24% success" |
| B07 | In more than three quarters of one model's failed tasks, it clicked in the wrong place | SUPPORTED (primary) | Error analysis of 550 failed GPT-4V examples: more than 75% involved mouse-click inaccuracies |
| B07 | Often again and again, using up its steps | SUPPORTED (primary) | Clicking errors "often led to repetitive clicks", consuming the step budget (15 steps per task) |
| B08 | They lacked know-how: in an image editor one agent hunted through menus for brightness until it ran out of steps | SUPPORTED (primary) | Paper's GIMP example: the agent searched for a brightness option until it exhausted its steps; abstract names "operational knowledge" |
| B09 | By late 2025 one company reported 61% on an updated version of the test | SUPPORTED (vendor-reported) | [Anthropic, *Introducing Claude Sonnet 4.5*, 29 Sep 2025](https://www.anthropic.com/news/claude-sonnet-4-5): "Sonnet 4.5 now leads at 61.4%" on OSWorld, using "the official OSWorld-Verified framework" |
| B09 | With many more steps allowed | SUPPORTED (primary + vendor) | Original: 15 steps; Anthropic's footnote: "100 max steps, averaged across 4 runs" |
| B09 | That's close to the human mark | SUPPORTED (inference) | 61.4% vs 72.36%. The two numbers come from different test versions and step limits; the screen says so |
| B10 | Only as good as its aim and its know-how | AUTHOR'S FRAMING | From the paper's two named failure causes (GUI grounding, operational knowledge) |

## Cut, and why

- **"Agents now beat people."** Several 2026 leaderboard aggregators list scores above 72%, but they
  mix official results with self-reported ones under different harnesses and step limits, and the
  official board would not load for checking. The reel stops at the one primary, dated, vendor claim.
- **Company and model names in the narration.** On screen only.

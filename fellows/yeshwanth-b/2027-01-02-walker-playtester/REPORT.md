# Weekly Report: Walker, the Playtester, Proposed

**Name:** Yeshwanth B. ([@YeshwanthBalaji0412](https://github.com/YeshwanthBalaji0412))
**Project:** Walker (github.com/nikbearbrown/walker)
**Reports to:** Nik Bear Brown
**Week:** December 28, 2026 – January 3, 2027
**Reported in:** week 17 (Jan 4–10) of [EVIDENCE.md](../EVIDENCE.md) · **Hours for that week:** to be added
**Slides:** [slides.html](slides.html) · **Evidence:** [evidence/](evidence/) · **Video:** [Google Drive](https://drive.google.com/drive/folders/13rB188UIimvVGK3Pd09caHZunFEmldCS?usp=drive_link) · **Video record:** [README.md](README.md)

**Independent check:** Not yet. This is a proposal, so there is nothing built to check. I am the only contributor on this work, with Claude's help.

**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

1. **Playtester: proposed.** I opened [Issue #7](https://github.com/nikbearbrown/walker/issues/7) on 2 Jan for a skill that plays a finished Godot game with real key presses and clicks, then reports what to fix. Nothing in it is built yet.
2. **Why now.** Walker tells the agent to judge progress from the running game, but nothing in Walker plays the game. Seven faults in six of my own games got past their tests or boot checks.
3. **Spend budget: merged.** [PR #6](https://github.com/nikbearbrown/walker/pull/6), last week's work, went into Walker's `main` on 30 Dec.

## 1. What is missing

Walker's loop is Game brief → Build → **Playtest** → Inspect → Revise → Export. Its instructions say "Judge progress from the running game, never from a clean build" ([runtime.md](evidence/walker-8318d70/prompts/runtime.md)). Today a person has to do that step by hand.

These are the seven faults, from my game records:

| Game | Fault |
|---|---|
| Tower Defense | 56 checks passed while the keyboard did nothing (since fixed) |
| Basketball | "CLICK TO CONTINUE" ignores clicks |
| Stage Runner | Restarting from pause logs a script error |
| Knife Throw | The same script error on restart |
| Delta | No pause menu button responds to the mouse |
| Delta | The R, N and Esc shortcuts do nothing while paused |
| Night Yard | After opening Options from pause, the pause key stops pausing |

To play my games for their films, I used a separate scripted player for each one: 7 scripts and 6,197 lines in total. All seven share the same 11 core functions ([driver_count.txt](evidence/driver_count.txt)). Walker needs those functions once.

## 2. What I propose

| Part | What it does |
|---|---|
| Sweep | One command starts the game, clicks the buttons it can reach, presses every control, then pauses, resumes and restarts |
| Design tests | The agent turns a `T-xx` test from the design document into a short script and runs it in the game |
| Report | `design/PLAYTEST.md` lists each check, its result, what happened, and a screenshot of anything that needs fixing. A test without a script is listed as "not run", never as passed |

After the report, the agent fixes what it found and runs the playtester again.

**Rules:** it uses only real input, never moves the player or changes the game's state directly, and runs on a copy, so the project and saves stay untouched. It makes no paid calls and adds no dependencies. The report always says it was a scripted run, not a human playtest.

## 3. How I will test it

| Check | Passes if |
|---|---|
| Known faults: the same sweep on all seven games | At least 6 of the 7 faults are found |
| False alarms | Every reported failure is checked by hand; misses and false alarms are published |
| Fix and re-run | After one fault is fixed on a copy, the sweep goes from fail to pass |
| Fresh agent | An agent given only a published repo finds and uses the skill without being told |
| Publishing | All 6 `publish.sh` targets still work |

I already know these faults, so this can show that the sweep catches this kind of problem, not that it catches every problem. The Tower Defense fault is fixed, so I will recreate it on a copy.

## 4. Known limits of the proposal

- Menus that aren't built from Godot's button controls need a short script.
- The sweep only reaches screens it can get to without skill. Faults deep in a level need a `T-xx` script.
- Very subtle effects can show up as warnings.
- Bevy, Babylon.js, finishing whole levels, and judging whether a game is fun are out of scope. A person still decides if the game is good.

## 5. Links

| Item | Link | Status |
|---|---|---|
| Issue #7 (playtester) | https://github.com/nikbearbrown/walker/issues/7 | open |
| PR #6 (spend budget) | https://github.com/nikbearbrown/walker/pull/6 | merged 2026-12-30 (`8318d70`) |

Statuses are from GitHub on 2027-01-02.

## Presented

- [slides.html](slides.html): 14 slides. Open the file in a browser and move between slides with the arrow keys.
- The video (3:38, 16:9 and native 9:16), built with the brutalist.art toolkit from [script.md](script.md): [Google Drive](https://drive.google.com/drive/folders/13rB188UIimvVGK3Pd09caHZunFEmldCS?usp=drive_link).

## Next week

- Build the playtester on a new branch.
- Test it on my seven games and publish the results, including misses and false alarms.
- Then open the PR for Issue #7.

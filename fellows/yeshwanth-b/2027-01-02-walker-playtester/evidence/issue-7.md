# playtest: play the built Godot game with real input and report what broke

## What

Add a `playtest` skill to Godot repos published by Walker. It plays the running game through real key presses and mouse clicks, then writes `design/PLAYTEST.md` with what worked, what broke and a screenshot of each failure. The agent fixes the failures and runs it again.

It has two parts:

1. **Sweep.** One command that works on any Godot game, with no setup.
2. **Design tests.** Short scripts for the GDD's `T-xx` tests, written with the same shared functions.

## Why

Walker's loop is Game brief → Build → **Playtest** → Inspect → Revise → Export. `prompts/runtime.md` tells the agent to "judge progress from the running game", and `/gdd s4` gives every edge case a `T-xx` test ID "so playtests can reference it". Nothing in Walker plays the game or runs those tests.

I rebuilt seven games in Godot, and played each one with a scripted driver for its walkthrough films. These faults got past the games' own tests or boot checks:

| Game | Fault | Would a clean build catch it? |
|---|---|---|
| Tower Defense | 56 checks passed while the keyboard did nothing at all (since fixed) | No |
| Basketball | "CLICK TO CONTINUE" ignores clicks; a full-screen shade takes them | No |
| Stage Runner | Restarting from pause logs a script error | No |
| Knife Throw | The same script error on restart | No |
| Delta | No pause menu button responds to the mouse | No |
| Delta | The R, N and Esc shortcuts do nothing while paused | No |
| Night Yard | After opening Options from pause, the pause key stops pausing | No |

Finding them took a separate driver for each game, 508 to 1,369 lines each and about 6,200 in total. All seven share the same 11 core functions, including `key`, `click`, `move`, `wait_until`, `expect` and `snapshot`. An agent building a new game would have to write all of that again.

## How it works

### 1. Sweep

`godot --path <copy> --script <skill>/tools/sweep.gd`

| Step | What it does | What counts as a failure |
|---|---|---|
| Boot | Starts the main scene | Script error, or no scene |
| Menus | Clicks every visible button with the mouse, then tries the same buttons by keyboard | The click lands on something else, or the button never fires |
| Controls | Presses every key, mouse and gamepad input in the project's Input Map | None of them change anything. A single input with no effect is a warning |
| Pause | Pauses, opens each pause screen, resumes, pauses again | The game does not stop, or does not resume |
| Restart | Restarts from the pause and game-over menus where the sweep can reach them | Script error, or the scene does not reload |

Script errors are collected during the whole run.

### 2. Design tests

The agent writes one short script per `T-xx` test:

```gdscript
# T-04: the player can't fire while paused
await press("pause")
await press("fire")
expect(count("bullets") == 0, "T-04", "no bullet while paused")
```

### 3. Report

`design/PLAYTEST.md` has one row per check: ID, result, what happened, screenshot. `T-xx` tests without a script are listed as **not run**, never as passed.

### Rules

- It plays only through Godot's input system. It never calls game methods, moves the player or writes game state.
- It runs on a temporary copy with its own save folder, so the real project and saves are untouched.
- The report always says it was a scripted run, not a human playtest.

## Scope

| File | Change |
|---|---|
| `playtest/SKILL.md` | New: when to run it, how to read the report, how to write a `T-xx` script |
| `playtest/tools/play.gd` | New: the shared input, waiting, checking and screenshot functions |
| `playtest/tools/sweep.gd` | New: the sweep |
| `publish.sh` | Installs the skill for `--engine godot` |
| `prompts/runtime.md`, `engines/godot.md` | A short pointer to it |

The tools are written in GDScript, which the .NET build of Godot also runs, so C# games are covered. There are no new dependencies and no paid calls.

**Out of scope:** Bevy and Babylon.js, finishing whole levels automatically, judging art or difficulty, and CI.

## Why not something simpler

- **A line telling the agent to test its game.** Walker already says this, and the faults above still got through.
- **A Godot test addon.** It adds a third-party dependency to every game, and starts from tests somebody has to write first. The sweep needs none.
- **Letting the agent write a driver each time.** That is what I did seven times.

## How I'll prove it

1. **Known faults.** Run the same sweep, with no game-specific settings, on all seven games. Six of the faults above are still in the builds. For Tower Defense, I'll remove the key bindings on a copy to recreate the dead keyboard. **Target: at least 6 of 7 found.**
2. **False alarms.** Every reported failure is checked by hand. Misses and false alarms are published with the results.
3. **Fix and re-run.** Fix one fault on a copy, and confirm that the sweep goes from fail to pass.
4. **Fresh agent.** An agent that knows only a published repo is asked to check its game. It passes if it finds and uses the skill without being told.
5. **Publishing.** All 6 `publish.sh` targets still work, and only the Godot ones include the skill.

I know these faults already, so this test shows that the sweep can catch this kind of problem, not that it catches every problem.

## Known limits

- Menus that aren't built from Godot's button controls need a short script.
- The sweep reaches only the screens it can get to without skill. Faults deep in a level need a `T-xx` script.
- "Changes nothing" is measured by comparing with an idle run, so very subtle effects can show up as warnings.

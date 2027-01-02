# script — Walker: The Playtester, Proposed

Narrated by Kokoro `am_onyx` (local AI voice), speed 0.9, as Yeshwanth, @HumanitariansAI.
Tags: OBSERVED (read from Walker or from my game records), PROPOSED (the issue; not built yet), NEXT.

## B00 · ASK

Bonjour, this is Yeshwanth with a Walker update from Humanitarians AI. Walker helps an AI agent build a game. This week I'm proposing the next step: letting the agent play it.

**Screen:** WALKER UPDATE. What if the agent could play the game it built?

## B01 · BLUF

One command plays the game. A report shows what works and what to fix. Then the agent fixes it and plays again.

**Screen:** Play · Report · Fix · Play again

## B02 · CONTEXT · OBSERVED

Walker's loop has six steps: brief, build, playtest, inspect, revise, export. Its own instructions say to judge progress from the running game. The playtest step is still done by hand, so that's the one I want to support.

**Screen:** Brief → Build → **Playtest** → Inspect → Revise → Export · "Judge progress from the running game, never from a clean build"

## B03 · WHY · OBSERVED

Here's why it matters. In my tower defense game, fifty-six automatic checks passed. Then a person pressed a key, and nothing happened. Not one of those checks had ever pressed a key.

**Screen:** 56 checks ✓ → one key press → no response

## B04 · WHY · OBSERVED

I saw the same pattern in other games. In Delta, the pause menu looks perfect, but it doesn't respond to the mouse. In Night Yard, the pause key stops pausing after you open the options. You only find these by playing.

**Screen:** Delta: pause menu, mouse clicks → no response · Night Yard: Options → Back → pause key → game keeps running

## B05 · WHY · OBSERVED

To find them, I made a scripted player for each of my seven games. That's about six thousand two hundred lines, and all seven share the same eleven core functions. So the idea is simple: put it in Walker once, and every new game gets it.

**Screen:** 7 games · 6,197 lines · 11 shared functions → 1 Walker skill

## B06 · THE SWEEP · PROPOSED

It starts with a sweep. One command opens the game, clicks the buttons, presses the controls, then pauses, resumes and restarts. It works on any Godot game, with no setup.

**Screen:** Boot → Menus → Controls → Pause → Restart

## B07 · DESIGN TESTS · PROPOSED

Next come the design tests. Walker's design document already gives its tests an ID, like T-04. With this, the agent can turn each one into a short script and run it in the real game.

**Screen:** T-04: the player can't fire while paused → press pause → press fire → expect 0 bullets

## B08 · THE REPORT · PROPOSED

Everything goes into one report, with a screenshot wherever something needs fixing. If a test hasn't been run, the report says so. And it always says this was a scripted run, not a person playing.

**Screen:** `design/PLAYTEST.md` · ID · Result · What happened · Screenshot · "not run" is never "passed"

## B09 · FAIR PLAY · PROPOSED

It plays fair. It uses only real key presses and clicks, the same as a person. And it works on a copy, so your project and your saved games stay untouched.

**Screen:** Real input only · Runs on a copy · No paid calls · No new dependencies

## B10 · THE TEST PLAN · PROPOSED

How will I know it works? I'll run the same sweep on all seven games, where I already know seven things it should find. The target is at least six out of seven. I'll share the misses and the false alarms too.

**Screen:** 7 games · 7 known findings · Target: 6 of 7 · Misses and false alarms published

## B11 · WHY IT MATTERS

Think of a classroom or a small nonprofit making a learning game. They may not have a tester. This gives them a first check, and leaves people to answer the question only people can: is it any good to play?

**Screen:** The script checks that it works · A person decides if it's good

## B12 · NEXT

The proposal is written up as an issue on Walker. Next week I build it, test it on my seven games, and share the results.

**Screen:** Issue → Build → Test on 7 games → Results

## B13 · VERDICT

Recap. One command plays the game. One report shows what to fix. And a person still decides if it's good.

**Screen:** One command · One report · A person decides

## B14 · HANDOFF

Your turn. Paste this into Claude: Here is my game project. List every button and every control a player can use. For each one, tell me how you would check it with a real click or key press, and what should happen. Then mark the ones that no test covers today.

## B15 · OUTRO

Walker: The Playtester, Proposed. Humanitarians AI.

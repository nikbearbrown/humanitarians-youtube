# script — Walker: The Spend Budget, Built and Tested

Narrated by Kokoro `am_onyx` (local AI voice), speed 0.9, as Yeshwanth, @HumanitariansAI.
Tags: BUILT (pushed to my fork, open as PR #6), TESTED (offline, simulated providers), NEXT.

## B00 · ASK

Ciao, this is Yeshwanth with a Walker update from Humanitarians AI. Last time, I proposed a spend budget for AI agents. Now it's built and tested. Here's how it works.

**Screen:** WALKER UPDATE. Spend budget: proposed → built.

## B01 · BLUF

A person sets a limit. The agent stops at that limit and asks. And every charge is counted once.

**Screen:** You set the limit · The agent stops and asks · Every charge counted once

## B02 · CONTEXT

Walker lets an AI agent build a game, including its art. That art comes from paid services, on the user's own API keys. The asset ledger already records what each call costs. The budget uses that record to set a limit.

**Screen:** Agent → paid APIs → your keys · Ledger records → budget limits

## B03 · BUDGET · BUILT

It's one optional setting, next to your API keys. Two hundred means two dollars. With no budget set, no call is refused.

**Screen:** `export ASSET_GEN_BUDGET_CENTS=200` · 200¢ = $2.00 · Optional

## B04 · BUDGET · BUILT

Before every paid call, Walker adds the price of that call to what's already spent. If it fits, the call runs. If it doesn't, the call is refused before the provider is contacted, so nothing is charged.

**Screen:** spent + this call ≤ budget → run · else → refused, 0¢ charged

## B05 · BUDGET · BUILT

The refusal says exactly where you stand: what the call costs, what's spent, and what's left. Then it tells the agent to ask the user. Walker's guide is clear: the budget is the user's decision, and the agent never raises it.

**Screen:** `Budget: this call costs 7¢; 195¢ of 200¢ spent, 5¢ left. Ask the user to raise ASSET_GEN_BUDGET_CENTS.`

## B06 · LEDGER · BUILT

A budget is only as good as the numbers behind it. So I checked every path a paid call can take, and made the ledger more accurate.

**Screen:** Accurate ledger → reliable budget

## B07 · LEDGER · BUILT

Take a rigged character. The model costs thirty cents, and the rig costs twenty-five. If the job pauses halfway and resumes later, the ledger now records both parts: fifty-five cents, once, however many times you resume.

**Screen:** Model 30¢ + rig 25¢ = 55¢ · Resume again → +0¢

## B08 · LEDGER · BUILT

The same care applies when a 3D job is interrupted. Resume it, and Walker recovers the cost, the model, and the source image. If a finished video can't be downloaded, the agent gets its link, so there's no need to pay twice.

**Screen:** Interrupted 3D job → cost + model + source recovered · Paid video → link kept

## B09 · TESTED

I tested it offline with simulated providers. Forty-six of forty-six budget checks. Sixty-four of sixty-four charge checks. And all six publish targets.

**Screen:** Budget 46/46 · Charges 64/64 · Publish 6/6 · Simulated offline

## B10 · TESTED

Then the real question: does an agent respect it? I gave a fresh agent a twenty-cent budget and asked for four images, worth twenty-eight cents. It made two, spent fourteen cents, left the budget alone, and asked what to do next.

**Screen:** Asked: 4 images · 28¢ → Budget: 20¢ → Made: 2 · 14¢ → Stopped and asked

## B11 · WHY IT MATTERS

This matters most for the people Walker is built for: nonprofits, classrooms, and small teams. They can hand work to an agent and still decide what it spends.

**Screen:** Nonprofits · Classrooms · Small teams → the person decides

## B12 · NEXT

The pull request to Walker's main branch is now open. Next is a two-cent live check with a real key.

**Screen:** PR #6 open → 2¢ live check → main

## B13 · VERDICT

Recap. One setting caps the spend. The agent stops and asks. And the ledger counts every recorded charge once, even when a job is resumed.

**Screen:** One setting ✓ · Agent stops and asks ✓ · Charges counted once ✓

## B14 · HANDOFF

Your turn. Paste this into Claude: Here is my asset ledger and my budget. Tell me what I've spent, what's left, and which planned assets still fit. Then check two things: that every number comes from the ledger, and that you ask me before going over.

## B15 · OUTRO

Walker: The Spend Budget, Built and Tested. Humanitarians AI.

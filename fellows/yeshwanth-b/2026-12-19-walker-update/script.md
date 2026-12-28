# script — Walker Update: Two Updates Live, a Third Proposed

Narrated by Kokoro `am_onyx` (local AI voice) as Yeshwanth, @HumanitariansAI. Speed 0.9.
Each beat's tag is its status: LIVE (merged into Walker's main), PROPOSED (an open issue), NEXT (the next step).
On-screen text for each beat is under **Screen**.

## B00 · ASK

Ciao, this is Yeshwanth with a Walker update from Humanitarians AI. Two of my updates are now live in Walker, and I've raised a third. Here's what each one does and why it matters.

**Screen:** WALKER UPDATE. 2 live · 1 proposed.

## B01 · BLUF

The Mac install fix is live. The asset ledger is live. And a spend budget is proposed, so a person can cap what an agent spends.

**Screen:** Mac fix → live · Asset ledger → live · Spend budget → proposed

## B02 · CONTEXT

Quick context. Walker lets an AI agent build a game: it writes the design document and generates the art. That art comes from paid services, Gemini, Grok and Tripo three D, on the user's own API keys. All three updates make that asset generator easier to install, easier to account for, and safer to run.

**Screen:** Walker → AI agent builds the game · asset-gen → paid APIs · your own keys

## B03 · UPDATE 1 · LIVE

Update one: the Mac install fix. The asset generator's requirements asked for NVIDIA GPU packages, which a Mac can't install, so Mac users couldn't set it up. Now the requirements choose by platform: Macs get the standard onnxruntime, which runs on Apple's Core M L, and other machines keep the GPU packages.

**Screen:** requirements.txt · Mac → onnxruntime (CoreML) · others → GPU packages

## B04 · UPDATE 1 · LIVE

It's two files and five lines. It was merged into Walker's main branch on December seventeenth, and on a fresh Mac install it works: install complete, Core M L available.

**Screen:** PR #2 · merged 17 Dec · 2 files · +5 −2 · Mac install ✓

## B05 · UPDATE 2 · LIVE

Update two: the asset ledger. Walker's design document needs a row for every asset: where it came from, the model, the provider, the license and the cost. The generator knew all of that at the moment it ran, but kept none of it. Now every call that saves a file or spends money writes one line to a ledger file in the design folder.

**Screen:** design/asset-ledger.jsonl · time · file · provider · model · prompt · cost

## B06 · UPDATE 2 · LIVE

One free command, asset gen ledger, turns that file into the design document's sources table and the total spend. The art step fills its rows from the ledger instead of from memory, and every license stays unknown until a person confirms it.

**Screen:** asset_gen.py ledger → sources table + total spend · License: confirmed by a person

## B07 · UPDATE 2 · LIVE

It was merged on December eighteenth: seven files, one of them new, and no new dependencies. After the merge, I checked Walker's main branch again: nineteen of nineteen edge cases, six of six publish targets, and a clean Mac install.

**Screen:** PR #4 · merged 18 Dec · 7 files · +186 −9 · 19/19 · 6/6

## B08 · UPDATE 2 · LIVE

Why it matters. The game now has a permanent record of where every asset came from and what it cost. The design document copies real sources instead of writing them from memory. And before anything ships, every license question is in front of a person.

**Screen:** Every asset → a receipt · Real sources · License checked before shipping

## B09 · UPDATE 3 · PROPOSED

Update three, just raised: a spend budget. Walker's own guide says every asset call costs real money, and the agent decides how many calls to make. The ledger now records every cent, but nothing set a limit. This update adds one.

**Screen:** Issue #5 · "every call costs real money" · recorded → now limited

## B10 · UPDATE 3 · PROPOSED

Here's how it works. The person sets one optional budget next to their API keys. Before every paid call, Walker checks the money already spent, from the ledger, plus the price of this call. If it fits, the call runs. If it doesn't, it's refused before anything is charged, and the agent stops and asks the person.

**Screen:** ASSET_GEN_BUDGET_CENTS=200 · spent + this call ≤ budget → run · else → stop and ask

## B11 · UPDATE 3 · PROPOSED

It's optional. With no budget set, Walker works exactly as it does today. Resuming a job is always allowed, because it's free. And the ledger command shows how much of the budget is left.

**Screen:** No budget → no change · Resume → always free · Ledger → budget left

## B12 · NEXT

Next, I build the budget on a new branch and test it offline, the same way as the ledger. That includes a fresh agent given a small budget and asked for more than it allows, which passes if it stops and asks.

**Screen:** Next → build · test offline · fresh agent stops and asks · PR

## B13 · VERDICT

Recap. Walker now installs on a Mac. It keeps a receipt for every asset and totals the spend in one command. And the spend budget is proposed, so a person stays in control of what an agent spends.

**Screen:** Installs on Mac ✓ · Receipt per asset ✓ · Spend budget → proposed

## B14 · HANDOFF

Your turn. Paste this into Claude: Here is my project's asset ledger and my budget. Tell me how much I've spent, how much is left, and which assets cost the most. Then check two things: that every number comes from a line in the ledger, and that nothing is generated once the budget is reached.

## B15 · OUTRO

Walker Update: Two Updates Live, a Third Proposed. Humanitarians AI.

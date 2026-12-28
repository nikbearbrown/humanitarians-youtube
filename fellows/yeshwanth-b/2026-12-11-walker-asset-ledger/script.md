# script — Walker: The Asset Ledger, Built and Tested

Narrated by Kokoro `am_onyx` (local AI voice) as Yeshwanth, @HumanitariansAI. Speed 0.9.
Each beat's tag is its status: OBSERVED (seen in the code), BUILT (written this week), TESTED (a saved result in `evidence/`), NEXT (the next step).
On-screen text for each beat is under **Screen**.

## B00 · ASK

Ciao, this is Yeshwanth with a Walker update from Humanitarians AI. Last week the asset ledger was a proposal. This week it's built and tested, and here's the proof.

**Screen:** WALKER. THE ASSET LEDGER. Built + tested.

## B01 · BLUF

Every asset Walker generates now leaves a receipt. One command turns those receipts into the credits table and the total spend. Every test passed, run offline with simulated provider responses, so no paid credits were used.

**Screen:** Every asset → a receipt. · 1 command → credits + spend. · Tested offline · 0 credits used.

## B02 · BODY · OBSERVED

Here's where it started. Walker's asset generator makes images, video and 3D models through paid services: Grok, Gemini and Tripo three D, at two cents to sixty cents a call. The design document needs a row for every asset: where it came from, the model, the provider and the license. The generator has every one of those details at the moment it runs. Now it saves them, so the agent reads them from a record, and the total cost is always one command away.

**Screen:** asset-gen has: model · prompt · cost → now saved. Spend → now totalled.

## B03 · BODY · BUILT

So now, every call that saves a file or spends money appends one line of JSON to a ledger file in the design folder. The line holds the time, the file, the provider, the model, the prompt, the reference images, the settings and the cost. The file is only ever added to, so it becomes the game's history of its assets.

**Screen:** `design/asset-ledger.jsonl` (one sample record)

## B04 · BODY · BUILT

A new command, asset gen ledger, reads that file. It prints the sources table in the exact format the design document asks for, one row per file still on disk, plus the total spend. It's free; it only reads.

**Screen:** `asset_gen.py ledger` → table + "Total spend: 51¢ across 5 paid calls"

## B05 · BODY · BUILT

The design commands changed too. The art step, W four, now fills its generated rows from the ledger record. The final compile, G one, checks that every ledger file has a row, and puts the total spend in the version block. And the license column stays unknown until a person confirms the provider's terms. Walker's licensing rule stays exactly as it is.

**Screen:** /gdd w4 ← ledger · /gdd g1 → completeness check + spend · License: confirmed by a person.

## B06 · BODY · BUILT

It stays small. One new file of a hundred and six lines, six files edited, and no new dependencies. Every existing command prints exactly what it printed before.

**Screen:** 1 new file · 6 edited · 0 dependencies

## B07 · BODY · TESTED

Now the tests. Nineteen edge cases, all passing. That covers a file generated twice, a pipe character in a file name, a malformed line in the ledger, and a read-only ledger, where the asset is still saved safely. Sixty generations writing at the same time gave sixty clean lines.

**Screen:** 19 / 19 edge cases · 60 / 60 parallel writes

## B08 · BODY · TESTED

Publishing works everywhere: Godot, Bevy and Babylon, for both Claude and Codex. Six out of six, with every path filled in. And on the Mac, the install fix from last week works with the ledger in place: clean install, Core M L available, and a real background cut-out.

**Screen:** 6 / 6 publish combinations · Mac install: exit 0

## B09 · BODY · TESTED

The real test was end to end. I published a test game, filled its ledger, and gave a fresh agent one command: slash G D D, W four. Its only guide was Walker's own instructions. It found the ledger command through them, copied the four rows and the fifty-one-cent total unchanged, and logged three license decisions with deadlines, for a person to confirm.

**Screen:** Fresh agent → found the ledger by itself → 4 rows, 51¢, 3 license decisions logged

## B10 · BODY · TESTED

Testing also brought one improvement. When a rigged-character job on Tripo three D times out, the tool now reports the cost already charged, up to fifty-five cents, the same way 3D model jobs already did. So the ledger records that character with its model and its cost. It's a one-line change.

**Screen:** Rig timeout → 55¢ + tripo3d + animate_rig recorded · matches glb

## B11 · BODY · NEXT

The next step is a live check. The tests used simulated provider responses, so no paid credits were spent. Each ledger record is built from the command's own details, so the same code runs with a live key. A two-cent live check is ready to run, with the steps in the record.

**Screen:** Next: 2¢ live check · steps in RECORD.md

## B12 · BODY · NEXT

Next, it goes to a pull request against Walker's main branch. The evidence for all of this is in my Fellows folder: the record, the test scripts, their saved outputs, and the patch.

**Screen:** Next → PR · Evidence → fellows/yeshwanth-b/2026-12-11-walker-asset-ledger

## B13 · VERDICT

Recap. Walker now keeps a receipt for every asset it generates. One command gives you the credits table and the total spend. Nineteen edge cases, six publish targets, and an end-to-end run all passed, and testing brought one improvement on the way. Next come a two-cent live check and the pull request.

**Screen:** Receipt per asset. Credits + spend. Tested. 1 improvement. Next: live check + PR.

## B14 · HANDOFF

Your turn. Paste this into Claude: Here is my project's asset ledger. Build the credits table from it: one row per file, with source, model, provider, license and cost. Write unknown for any license the ledger doesn't confirm, and total the cost only from recorded numbers. Then check two things: that every license comes from a confirmed source, and that every cent in the total points back to a line in the ledger.

## B15 · OUTRO

Walker: The Asset Ledger, Built and Tested. Humanitarians AI.

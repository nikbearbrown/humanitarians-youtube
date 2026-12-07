# READ-ALOUD — Predict the Ripple (work video, long film, 16:9), signed (Gate P 2026-11-30; two words changed after the first sign-off)

Narration only, in spoken order, numbers in words; each beat's tone follows its title and is not voiced. **Signed (Gate P, 2026-11-30).** Every figure comes from our own committed audit and its self-test, rerun in a scratch copy (`FACTCHECK.md`). The "my list" figures are my own first written expectations, given as a table in `FACTCHECK.md`.

TTS notes: Mycroft is voiced "My-croft", the name "Cool-car-knee", hash as "hash". Rows are named by what they compare, never by id, so the narration carries no letter-and-number codes.

**B00 · ONE FILE OUT** (~19 s) — curious

I took one file out of a folder of five. Before I ran anything, I wrote down which four rows of my audit should react. Then I ran it, and five rows moved, and only three of them were on my list.

**B01 · WHERE THIS SITS** (~32 s) — plain

Tanmay Kulkarni, for Humanitarians AI. My-croft is an open repository of recipes. Each recipe runs as a series of steps, and each step has a script. Ours prices a five-stock portfolio. It has six steps, and over three weeks of merged changes we wrote all of them: one, three and five first, then four and six, then two. Every step checks itself and writes its own audit, a plain report of what it counted and what it turned away.

**B02 · WHAT WAS MISSING** (~22 s) — plain

What none of them did was look sideways. Step three counted what step two kept. Step four counted what step three promoted. Nothing set one step's numbers beside the next step's. That comparison is what a person does when they read the audits before deciding anything about the recipe. So this week we wrote it down as a script.

**B03 · WHAT WE ADDED** (~34 s) — measured

It is one script, and it only reads. For each of six folders of sample files it makes twenty-eight comparisons. A row names two things, shows both values, and finds one of three results: they agree, they differ, or the comparison cannot be made, because one side was never produced. It reports what it finds, and it never says pass. We added nineteen files in all, the script, its self-test, thirteen audits and some notes, and changed no file that was already there. The change was merged this week.

**B04 · THE FIRST READ** (~34 s) — curious

Run on the outputs we already had, it made one hundred sixty-eight comparisons. One hundred five agree, three differ, and sixty could not be made, because those outputs were never produced for that set. Every row that involves a number agrees, including the portfolio total, rebuilt from the shares and prices to the cent. The three that differ are in step six, in its log and its report. More on those in a moment.

**B05 · THE METHOD** (~30 s) — plain

First, how I tested it. A report that says everything agrees is easy to believe, so I tried to break it. And I added one rule: before each change, write down which rows should react. A table with three columns: what I changed, the rows I expect, and the rows that moved, and then I run it. A row that moved and was not on my list is one of two things: a dependency I had not drawn, or a check that is wrong.

**B06 · ONE FILE OUT, IN DETAIL** (~42 s) — surprised

Here is the first one. In a scratch copy, I deleted one price file. I expected four rows: the folder against its manifest, step two's files against the folder, step three's count of what it saw, and step three's total against step two's. Five moved, and I was right about three. The fourth I got wrong: that last row compares two output files, and neither reads the folder, so it still agrees. And I missed two, because step two had recorded a hash for the file and the file was gone, and step six's log names fourteen paths, one of them now missing.

**B07 · ONE FLAG OUT** (~28 s) — measured

For the second one, I deleted a single flag in step four's output, the note that a price came from yesterday's close. I expected two rows: the flag count in step four, and step six's own count of flags. Both moved, and so did a third: the report's counting sentence, which quotes the same flag count, now disagreed with step four. One deleted flag, three rows, and I had listed two.

**B08 · THE SCOREBOARD** (~32 s) — plain

I made eighteen single changes this way, each in a scratch copy. Counting a row as moved when its result changed from the committed run: three changes moved exactly one row. Fifteen moved more than one. Eleven reached a step other than the one I changed. The largest, deleting step two's output, moved nine. And my list was exactly right seven times out of eighteen. That is my first list, written before I had run anything.

**B09 · WHAT A MISS TELLS YOU** (~30 s) — warm

Eleven misses sounds like a lot, and I am glad of every one. In all eleven the audit was right and my list was wrong, so each miss was a dependency I had not drawn. I did not change the audit to make a test pass. I rewrote my expectations from the logic of the rows, and those are what the committed self-test now states. That is what the testing was for.

**B10 · THE THREE THAT DIFFER** (~34 s) — careful

Now back to the three that differ. Step six's log lists five of the six steps as completed, and its report says step two has no script yet, though the script exists. My first guess was that step six had simply run too early. I ran step six again in a scratch copy and got the same three. The cause is that step six takes each step's status from the recipe's text, and the recipe still marks steps two, four and six as open to-dos. Fixing that is a maintainer's call, and I have not tested what it would move. The audit says what it found. It does not say pass.

**B11 · WHAT THIS IS NOT** (~24 s) — careful

I want to be clear about the limits. This ran on sample files with made-up prices. It is one recipe, and the audit makes no live call. It clears no gate, since a gate is cleared by a named person. And the audit cannot say whether the numbers it compares are good ones. It only shows where one step and the next disagree, or agree, or could not be compared.

**B12 · YOUR TURN** (~28 s) — warm

So try it on a check of your own. Pick one change you could make in a scratch copy. Before you run anything, write down which checks should react, and run it. Then look at every gap between your list and the result, and ask of each: a dependency I had not drawn, or a check that is wrong? This was Predict the Ripple. I will see you next week.

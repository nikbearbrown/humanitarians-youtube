# READ-ALOUD: The Second Fault (Week 37 work video, long film, 16:9), SIGNED 2026-12-26 (Tanmay, "Gate P pass")

Narration for Gate P. Numbers in words. Every figure is in `FACTCHECK.md`. Shape of its own: ONE OUTPUT, TWO LAYERS.
Every claim card carries its source line. The two questions stay in a corner from W01 to the end.

## Say-it-right checklist
| Word | Should sound like | Where |
|---|---|---|
| Tanmay Kulkarni | TAN-may Cool-car-knee | W01, W09 |
| Mycroft | My-croft | W01 |

## The script

**W00 · THE SAME ZERO**

I fixed it, and the answer did not change. The summary email, the one this workflow would send, still said the portfolio had moved zero percent today. I had found the reason, repaired that reason, and run it again. Same zero. There was a second fault, sitting behind the first one.

_On screen: a large 0.00% on an email card marked "not sent". A "fix applied" stamp. The number does not move. Label: "Sample run."_

**W01 · WHAT I ADDED, AND TWO QUESTIONS**

I'm Tanmay Kulkarni, in for Humanitarians AI. The Mycroft repository has a portfolio agent: a workflow that prices a set of holdings, compares today with earlier days, and writes that email, with a summary from an AI model. This week I built its working steps, so it can be run and checked while nothing is called and nothing is sent. The work is merged as pull request one hundred twenty-four: a hundred and ten new files, with no existing file changed. It uses invented sample data, and a Python rewrite of the ten code steps, which matched the original on all four thousand nine hundred seventy-six outputs I compared. Out of this, I now ask two questions after any fix. What was the broken part keeping out of use? And has the fix met what the system has really written?

_On screen: four counters (110 files added, 13 sample sets, 6 steps, 4,976 outputs matched), source "nikbearbrown/mycroft#124"; then the two questions as a card. "Invented sample data. Not investment advice."_

**W02 · TWO STEPS, ONE NUMBER**

Here is the first fault. In one sample week, yesterday's total is sixteen thousand eight hundred ninety-five dollars and twenty-nine cents. Today's is seventeen thousand thirty dollars and forty-five cents. One step reads the file of earlier days and gets it right: up zero point eight percent. Then the next step works out the same number all over again. But the way the saved workflow is connected, the file never reaches that step. With no yesterday, it writes zero. And the email takes the second answer.

_On screen: the two totals; two step boxes. The first holds 0.80%; the second receives rows of figures but no file icon, and writes 0.00%. Source "workflow export, connections"._

**W03 · THE OBVIOUS REPAIR**

The repair looked easy. The right number already exists, so let the last step use it. I made that change in a copy held in memory, and ran the sample week. The email now read up zero point eight percent, just as I had hoped. Normally I would have stopped there.

_On screen: one arrow redrawn from the first box's number to the email. 0.00% becomes 0.80%. A tick. "Copy only; the repository's workflow is unchanged."_

**W04 · THE FILE THE WORKFLOW WRITES FOR ITSELF**

But I had tried it on a tidy week that I wrote myself. The workflow also has its own file of earlier days, saved in the repository, and it is built to add to that file after each run. So I gave my repaired copy that file instead. Pause and guess: what does the email say now?

_On screen: the tidy invented file slides out, the saved file slides in, named "daily_summaries.csv". Two seconds of hold._

**W05 · STILL ZERO**

Zero, with the repair in place. The step that had been right was now finding no yesterday at all. And it reported reading forty-nine days from a file that holds fifteen records: seven earlier days and eight later runs.

_On screen, side by side for the whole beat: "tidy week 0.80%" and "saved file 0.00%". Counter "days read: 49" against "records: 15"._

**W06 · WHAT WAS IN THE FILE**

I scrolled to the bottom. The last line was not a day. It was the end of a sentence: please provide more information about the specific portfolio you'd like me to analyze. That is an AI reply from an earlier run. The workflow had appended the whole reply to the file, line breaks and all. The reading step takes every line as a day, and takes the words between the first and second commas as that day's total. So yesterday's total was the words: such as its composition. You cannot subtract a phrase from today.

_On screen: the file's last line, large enough to read; the comma split shows "such as its composition" landing in the slot marked "total". Source "saved file, last line"._

**W07 · CHECKING THE CAUSE**

If that line really was the cause, then removing it should change the result. So I changed one thing. I cut the later runs off the file and kept the seven earlier days. The repaired copy found yesterday again: fifteen thousand seven hundred seventy-four dollars and twenty cents. Put the runs back, and it is lost. Had it stayed lost, my explanation would have been wrong.

_On screen, side by side: "runs removed: yesterday 15,774.20" and "runs present: yesterday none"._

**W08 · WHY IT STAYED HIDDEN**

This is what stayed with me. The second fault was there the whole time. My own quality check had even flagged stray lines in a file like this. I had not connected the two, because the number in the email never depended on that file. A broken step was covering for another broken step. The first run saved in the file fits the picture, though it cannot prove it. The record before it had a total of fifteen thousand seven hundred seventy-four, that run's total was seventeen thousand nine hundred two, and it recorded a change of zero.

_On screen: two layers, the upper one lifted to show the lower; the step four flag "summaries file has non-record lines"; then the saved run's row with 0.0000 highlighted._

**W09 · HOW FAR THIS GOES, AND YOUR TURN**

Now the limits. I did not run the workflow tool itself; I ran its code, following its own connections, so the live version may differ. Here is your turn. Take the last thing you fixed. First, write down what the broken part never used: a file, a field, a step's result. Second, find a copy of that input that your system wrote itself, not one you wrote by hand. Third, run the fix on it, and point to the exact value it read. If you can point to it, your fix has met it. If all you can say is that it passed on the sample, it has not. Sometimes there is nothing behind the first fault, and then you are done. I'm Tanmay Kulkarni, and this was The Second Fault.

_On screen: the three steps as a checklist, "good: the value it read" against "not yet: passed on the sample"; then the title card._

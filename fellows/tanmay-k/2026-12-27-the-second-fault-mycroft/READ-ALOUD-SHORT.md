# READ-ALOUD (Short): The Second Fault (Week 37 work video, 9:16), SIGNED 2026-12-26 (Tanmay, "Gate P pass")

Its own script, one continuous arc on one email card, with its own ending; not cut from the long film. A viewer who
sees only the Short gets what was added, that the data is invented and nothing is sent, both faults with their
numbers, the check on the cause, a task, and what the long film adds. About two minutes. Numbers in words. Every
figure from `FACTCHECK.md`.

## Say-it-right checklist
| Word | Should sound like | Where |
|---|---|---|
| Tanmay Kulkarni | TAN-may Cool-car-knee | S02 |
| Mycroft | My-croft | S02 |

## The script

**S01 · HOOK**
I fixed it, and the answer did not change. An email this workflow would send said the portfolio moved zero percent today. After the repair, it still did.

**S02 · WHAT THIS IS**
I'm Tanmay Kulkarni, in for Humanitarians AI. The Mycroft repository has a portfolio agent. It prices holdings, compares today with earlier days, and writes a summary email. This week I built its working steps, merged as pull request one hundred twenty-four. It runs on invented sample data, nothing is sent, and none of it is advice.

**S03 · THE FIRST FAULT**
Take one sample week. One step reads the file of earlier days and gets today's change right: up zero point eight percent. The next step works it out again, but the file never reaches it. So it writes zero, and the email takes that answer.

**S04 · THE REPAIR**
The fix looked easy: let the last step use the number already worked out. I tried it in a copy. The email now said up zero point eight percent. It looked done.

**S05 · THE FILE IT WRITES FOR ITSELF**
But I had written that sample week myself. The workflow has its own file of earlier days, saved in the repository, and it is built to add to it after each run. I gave my repaired copy that file. Zero percent again.

**S06 · WHAT WAS IN IT**
The last line was not a day. It was the end of an AI reply from an earlier run, asking for more information about the portfolio. The whole reply had been appended to the file. The reading step treats every line as a day, so yesterday's total came out as the words: such as its composition. You cannot subtract a phrase from today.

**S07 · TWO FAULTS**
I cut those later runs off the file, and the repaired copy found yesterday again. So there were two faults. The first had been hiding the second, because the email never used what the reading step found.

**S08 · YOUR TURN**
I ran the workflow's code, not the workflow tool, so the live version may differ. After your next fix, ask what the broken part never used. Then run the fix on an input your system wrote itself, and point to the value it read. The full film, The Second Fault, shows both faults in the file and gives you the three steps.

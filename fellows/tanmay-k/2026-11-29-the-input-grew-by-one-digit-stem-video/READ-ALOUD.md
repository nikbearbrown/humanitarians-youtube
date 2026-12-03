# READ-ALOUD — The Input Grew by One Digit (long film, 16:9), draft 1, signed at Gate P 2026-11-27

Narration draft. Numbers in words. Every figure comes from `experiment/knapsack.c` (our own program; results in `MEASUREMENTS.md`, rerun figures used for time) or from a source listed in `FACTCHECK.md`. Estimated seconds are from word count at about two point seven words a second.

TTS note: say the name as "Cool-car-knee" (respelled in the audio script, kept as Kulkarni on screen). Flagged words to check with Kokoro's phonemizer before audio: knapsack, pseudo-polynomial, Erickson.

Companion: the Short (`READ-ALOUD-SHORT.md`) stands alone and ends on its own line; this film adds the program's setup, the counted ladder, the timing caveat, the paper sum, the weak and strong hardness boundary and the limits.

**B00 · THE EXTRA ZERO** (~17 s) — curious

Take the number one thousand. Now write it with one more zero. You wrote one more character. That is all that changed. So how can a computer program take ten times longer, because of a single zero?

**B01 · THE SETUP** (~20 s) — hands-on

I'm Tanmay Kulkarni, in for Humanitarians AI. I wrote a small program for the knapsack problem, and I made it count. Not just the time, but every single cell of its table, so I could see exactly how much work one extra digit costs.

**B02 · THE PROBLEM AND THE TABLE** (~36 s) — plain

The knapsack problem: you have items, each with a weight and a value, and a bag that holds a fixed weight. Pick the items that fit and are worth the most. The standard method fills a table. It goes through the items in turn, and for each one it sweeps across every capacity from the bag's limit down to the item's weight. So the work is about the number of items, times the capacity, and I used fifty items. Hold one question as we go. Is the size of this problem the capacity itself, or the digits that write it down?

**B03 · THE LADDER** (~46 s) — measured

Now the runs, from small to large. Capacity one thousand: the program fills about forty-seven thousand cells. Capacity ten thousand: about four hundred seventy-three thousand. A hundred thousand: four point seven million. A million: about forty-seven million. Ten million: four hundred sixty-seven million. A hundred million: four point seven billion. Look at the count, not the speed. Each time I added one zero to the capacity, the cells went up by a factor of ten.

**B04 · HOW CLEAN IS THAT TEN** (~30 s) — careful

How clean is that ten? Between each pair of runs, the factor was within about one percent of ten. Before I trusted any of it, I checked the answers. On two hundred small random problems, three different methods gave the same best value, every time. Two hundred out of two hundred. And the number of cells the program counted matched what I predicted from the weights, at every capacity.

**B05 · THE CLOCK** (~34 s) — honest

And what did the clock say? The first run took about fifteen millionths of a second. The last took about two point two seconds. Up to a million, each zero cost close to ten times the time. After that it was nearer thirteen. My guess is that the table stopped fitting in the machine's fast memory. I did not test that. I ran everything twice, and the thirteen held.

**B06 · THE WRONG RULER** (~42 s) — diagnostic

Here is what I think the zero was hiding. When you write the capacity down, its size is the number of digits. One thousand is four digits. A hundred million is nine. But the work followed the value, not the digits. So measured against how long the problem is to write, the cost multiplies by ten for every digit. That is an exponential, in the number of digits. Computer scientists call this pseudo-polynomial: polynomial in the value, but not in the length.

**B07 · THE PAPER SUM** (~36 s) — hands-on

Here is the rule, so you can do this on paper. The work is the items times the capacity, so every extra digit in the capacity is ten times the work. Try fifty items and a capacity of ten billion. Ten billion is eleven digits. The work is fifty times ten billion: about five hundred billion cells. I did not run that. It is only multiplication, and that is the point. The pattern told me what a program I never ran would do, because I asked what the input was, not how big the number looked.

**B08 · WHAT THE TEXTBOOKS CALL IT** (~40 s) — careful

Here is where this sits. Knapsack is N P hard, but only weakly: the table method is fast when the capacity is small. Jeff Erickson's free algorithms textbook gives the test. A problem like this is easy if you write the numbers as rows of ones, and hard in binary. Three-partition is a different kind of problem. It stays hard even when every number is small. Unless P equals N P, no table trick like this one exists for it.

**B09 · WHAT THIS IS NOT** (~28 s) — careful

Here is what this measurement does not show. It is one program, one machine, one thread, fifty items. I made the weights grow with the capacity, so the table was about ninety-four percent of items times capacity. I tried no other number of items. I did not test any shortcut that trades accuracy for speed. I am saying nothing about which real problems are hard.

**B10 · YOUR TURN** (~26 s) — handed over

So here is your task. Pick an algorithm someone has called fast. Find its input, and count the digits of its numbers, not their size. Then ask what one more digit does to the work. When you hear fast, ask: fast against what? The input grew by one digit. The work grew by ten.

---
Signed text. Any later edit reopens Gate P.

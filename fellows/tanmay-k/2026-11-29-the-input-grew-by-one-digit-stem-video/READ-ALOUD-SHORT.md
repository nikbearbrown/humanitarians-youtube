# READ-ALOUD-SHORT — The Input Grew by One Digit (Short, 9:16), draft 2, signed at Gate P 2026-11-27

Own script, not a cut of the long film: one continuous arc with its own ending. It gives a first-time viewer the three things the long film assumes (what the knapsack problem is, what a "cell" is, why we count cells and not seconds) and stops on a complete idea. The long film adds the timing caveat, the paper sum, the weak and strong hardness boundary and the limits; the Short points to it once, at the end, as more, not as the missing half.

Pacing: draft 1 was 223 words (about 83 s) and read as a list of numbers. This draft is slower on purpose: fewer figures (three rungs instead of six, the rest summarised), a breath after each idea, short sentences. Numbers in words; every figure from `experiment/knapsack.c` / `MEASUREMENTS.md`. TTS note: "Cool-car-knee" respelling for the name.

**S00 · THE EXTRA ZERO** (~12 s) — curious

Take the number one thousand. Now write it with one more zero. That is one more character on the page. And it can make a computer program ten times slower. How can one zero do that?

**S01 · THE PROBLEM** (~24 s) — plain

The program solves the knapsack problem. You have a bag that holds a fixed weight, and a pile of items. Each item has a weight and a value. You want the most valuable load that still fits in the bag. It is simple to say, and not simple to solve.

**S02 · THE TABLE** (~28 s) — hands-on

The standard method fills in a table, one cell at a time. Each cell answers a small question: what is the best value so far, at this much weight? I'm Tanmay Kulkarni, in for Humanitarians AI. I wrote the program, and I made it count its cells. The cells are the work. Counting them tells the truth, and a stopwatch can blur it.

**S03 · THE LADDER** (~38 s) — measured

Here is a bag that holds one thousand. The program fills about forty-seven thousand cells. Now give the bag one more zero: ten thousand. That is about four hundred seventy-three thousand cells, ten times more. Again, a hundred thousand: about four point seven million, ten times more, again. I kept going, up to a hundred million, and the cells reached four point seven billion. Every zero, ten times the work.

**S04 · THE WRONG RULER** (~34 s) — diagnostic

Why does it do that? Because the work follows the value of the bag's number: how big it is. But the size of the problem, the part you actually write down, is how many digits it takes. A hundred million is only nine digits. So against digits, the work multiplies by ten with every single one. Computer scientists call this pseudo-polynomial. It looks gentle, until you measure it against the right thing.

**S05 · THE CHECK** (~18 s) — careful

I did not just trust the count. On two hundred small problems, I solved each one three different ways, and the answers matched every time. This is one program on one machine, so I claim no more than that.

**S06 · THE ENDING** (~28 s) — handed over

When you hear that an algorithm is fast, ask: fast against what? The value, or the digits? The input grew by one digit. The work grew by ten. The full video shows the clock, does one sum on paper, and says where this idea stops. It is called The Input Grew by One Digit.

---
Signed text. Any later edit reopens Gate P.

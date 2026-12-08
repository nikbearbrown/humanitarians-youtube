A LeetCode pattern is fast because it assumes something about its input. We ran one against brute force to see what happens when that assumption is false.

LeetCode tags its problems by pattern: two pointers, sliding window, binary search and more. Each one needs a shape. Two pointers needs sorted input. A sliding window on sums needs positive numbers. Binary search needs a yes-or-no answer that flips once. BFS needs unweighted edges, Dijkstra needs no negative edges, and prefix sums need an array that doesn't change. We broke each of these on purpose with a small input.

The sliding window from LeetCode 209 (Minimum Size Subarray Sum), measured in Python:
- On 1,000 numbers, brute force checked 500,500 subarrays. The window took 1,979 steps.
- On 1,000 random arrays of positive numbers, the window never gave a wrong answer.
- On 1,000 random arrays with negative numbers allowed, it gave the wrong answer 284 times.

Why: brute force checks every subarray, n(n+1)/2 of them. The window moves each end at most n times, so 2n moves at most. That shortcut is only safe because, with positive numbers, dropping one from the left always lowers the sum, so the left end never has to come back.

One case where it breaks: 84, −37, 32, 40, 95, with a target of 167. The window drops the 84, falls to 130 and stops. Dropping the −37 as well reaches 167 with three numbers (32, 40, 95). LeetCode 862 (Shortest Subarray with Sum at Least K) allows negative numbers. It is solved with prefix sums and a monotonic deque, which matched brute force on all 1,000 arrays.

Try it yourself: paste a LeetCode problem's constraints into an assistant. Ask which patterns they allow, what each one assumes, and for one small input that breaks the wrong one. Then run it and check the answer.

Links
LeetCode 209, Minimum Size Subarray Sum: https://leetcode.com/problems/minimum-size-subarray-sum/
LeetCode 862, Shortest Subarray with Sum at Least K: https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/
LeetCode 167, Two Sum II – Input Array Is Sorted: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
This week's other reel: Test It Before Apple Does

Chapters
0:00 Check the shape first
0:11 Every pattern needs a shape
0:26 The window, measured
0:41 Why it works
0:55 Where it breaks
1:12 Verdict
1:22 Your turn

Production note: every number comes from one seeded Python script (window_check.py, Python 3.11.5) run on Sai's Mac. It compares brute force, the 209 sliding window and the 862 deque solution, and counts operations rather than timing them. The random arrays are 1–30 numbers long with values from −20 to 20, so 284 of 1,000 describes those arrays and is not a general rate. LeetCode's problem facts were read from leetcode.com on 2026-12-08. Narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: LeetCode, coding interview, algorithms, sliding window, two pointers, binary search, BFS, Dijkstra, prefix sums, monotonic deque, time complexity, Python, Humanitarians AI, Computational Skepticism

HASHTAGS: #LeetCode #Algorithms #HumanitariansAI

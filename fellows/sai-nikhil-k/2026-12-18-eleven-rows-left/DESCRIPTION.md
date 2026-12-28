Last week Gavia 0.7.0 passed 56 of its 67 hand checks. Eleven are left. Here is the plan to finish them, and why in this order.

Gavia is a free, offline Mac app from Humanitarians AI. It checks photos for common loons (Loonet) or invasive lake plants (Vegnet), and recordings for loon calls.

The plan:
1. Fix the storage failure first, because it touches people's data. Opening the library folder in Finder leaves a hidden .DS_Store file; choosing the default location again then finds a folder that isn't empty and nests the library one level deeper. Fix: ignore that file, and add a test for it.
2. Measure Vegnet before changing it. In a drone photo of open water it finds common reed at 43% and 30%, and its cutoff is 25%. Measure it on open-water photos, then either train it with water as a negative or raise the cutoff.
3. Ship the three small fixes with the storage fix as 0.7.1: arrow keys in the model menu after a click, a new page that keeps the old scroll position, and a clearer message when an audio file has moved.
4. Test the last six by hand: the update banner (it needs a release newer than 0.7.0), dragging in photos and a recording, the empty-history button, and storage locked at launch. The narrow-window menu can't appear (the window never gets that narrow), so its unit test covers it.
5. Re-run all 67 checks and all 15 automated suites on the new version, not just the rows that changed.

Every screen in the video is Gavia 0.7.0's own interface, showing the real output of its own model.

Try it yourself: paste your own test checklist into an assistant, and ask it to put what's left in order: what to fix first, what to test next, and why.

Gavia: https://github.com/nikhil-kunapareddy/gavia

Chapters
0:00 Eleven rows left
0:09 Where it stands
0:20 Eleven left
0:31 First: storage
0:47 Second: Vegnet
1:04 Then: three catches
1:19 The last six
1:35 Last: re-run everything
1:45 Verdict
1:54 Your turn

Credits
Screens and sample photo: Gavia 0.7.0 (AGPL-3.0); drone photo from the Gavia drone survey, 22 August 2026; Vegnet's real output (browser preview build).
Checklist: Gavia test checklist, 14 December 2026.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: Gavia, software testing, test plan, manual testing, test checklist, QA, regression testing, bug fixing, prioritization, macOS, loons, invasive plants, Humanitarians AI, Computational Skepticism

HASHTAGS: #SoftwareTesting #Gavia #HumanitariansAI

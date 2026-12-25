Gavia 0.7.0 is out. Before anyone counts loons with it, how do you know every button still does what it says? This week we tested all of it, by hand in the real app and by machine, and logged every result.

Gavia is a free, offline Mac app from Humanitarians AI. It checks photos for common loons (Loonet) or invasive lake plants (Vegnet), and recordings for loon calls. Version 0.7.0 ships a folder of sample files so anyone can try every part.

What was done:
1. By hand. The test drove the real app window (clicks, keys, the Mac's own file dialogs), then checked what landed on disk: the database rows, the saved photos and thumbnails, the log. 67 features in 8 areas, each logged with how it was tested, what should happen, and what did.
2. The count. 56 passed. 3 worked with a caveat (the model menu's arrow keys, a page that kept the last page's scroll, an audio player that lost its file). 2 failed. 6 could not be tested by a tool: drag and drop, the update banner (it needs a release newer than 0.7.0), and three more, all covered by unit tests.
3. What worked, for example: four sample photos at once (loons in 3 of 4, as the readme says), 26 photos turned away (the limit is 25), a stopped batch that resumed, both loon calls in the sample recording, and every invasive plant named.
4. Ticked off is not passed. The checklist's headline is "ticked off": (56 + 3 + 2) / 67 ≈ 91%. That counts the failures too. Passed alone is 56 / 67 ≈ 84%.
5. Two failures. Vegnet, the plant model, called open water "common reed" at 43% and 30% in a drone photo of two loons. And moving storage back to its default put the library one folder too deep, because a hidden .DS_Store file Finder had left made the default folder look full. We reproduced that one in code.
6. The machine half. We re-ran all 15 automated suites on a fresh copy of the code: 340 interface tests and 165 Rust tests, including parity with the Python pipeline the app replaced. Zero failures.

Every screen in the video is Gavia 0.7.0's own interface showing the real output of its own model for that file.

Try it yourself: give an assistant your app's feature list, and ask which checks only a person clicking the real app can do.

Gavia: https://github.com/nikhil-kunapareddy/gavia

Chapters
0:00 How do you know every button works?
0:09 The test
0:25 The count
0:40 What worked
0:56 Ticked off is not passed
1:07 Two failures
1:23 The machine half
1:35 Verdict
1:45 Your turn

Credits
Screens: Gavia 0.7.0's interface (AGPL-3.0), showing the real output of its own models (browser preview build).
Sample photos: U.S. Fish and Wildlife Service and BLM Oregon & Washington (public domain); Gavia drone survey, 22 August 2026; iNaturalist observation 118291029 (CC0). Sample recording: iNaturalist observation 383513539, Mount Desert, Maine (CC0).
Checklist: Gavia test checklist, 14 December 2026.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: Gavia, software testing, manual testing, test checklist, QA, desktop app, macOS, Tauri, Rust, regression testing, bug report, loons, invasive plants, Humanitarians AI, Computational Skepticism

HASHTAGS: #SoftwareTesting #Gavia #HumanitariansAI

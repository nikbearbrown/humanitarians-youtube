Apple's App Review sets no speed target. It rejects apps that crash, drain the battery or break the Mac rules. So we tested Gavia for both before submitting anything.

This week's Gavia reel covers how to test a Mac app before the Mac App Store sees it. We timed Gavia 0.6.0, the free offline loon app, on 26 real field photos. We checked the released download against App Review's Mac rules. Then we turned the App Sandbox on ourselves to see what changes.

Speed (MacBook Pro M2 Pro, CPU, median of 3 runs):
- One pass over a photo: 0.17 s median, 0.65 s worst.
- With tiling on: 2.8 s median, 5.5 s worst.
- Peak memory for the whole test: about 580 MB.
The tiled time follows from Gavia's code. A 4282 × 2335 photo is cut into 640-pixel tiles every 512 pixels, which gives 9 columns × 5 rows = 45 tiles. At 76 ms a tile that predicts 3.4 s, and the run took 3.35 s.

The Mac App Store rules, checked on the real 0.6.0 download:
- Fails: no App Sandbox (guideline 2.4.5(i)), a DMG rather than a signed installer package (2.4.5(ii)), and its own updater pointed at GitHub (2.4.5(vii): updates must come from the Mac App Store).
- Passes: the models ship inside the app, the store category is set, and it links no private frameworks.

The sandbox test: we signed a copy of the app ad hoc with the sandbox entitlement, which is free and needs no Apple account. It still runs, and its library moves into its own container. Pointed at a storage folder outside that container, it crashes at launch with "Operation not permitted", and App Review rejects apps that crash (2.1).

After that comes TestFlight. It puts the store build in front of up to 10,000 outside testers before review.

Try it yourself: run "codesign -d --entitlements -" on any Mac app, paste the output to an assistant, and ask which Mac App Store rule it would fail first and how to test the fix locally.

Links
Gavia: https://github.com/nikhil-kunapareddy/gavia
Apple: App Review Guidelines (2.1, 2.4.2, 2.4.5, 2.5.1, 2.5.2): https://developer.apple.com/app-store/review/guidelines/
Apple: TestFlight: https://developer.apple.com/testflight/
Tauri: App Store: https://v2.tauri.app/distribute/app-store/
Last week: More Than a DMG (how to publish a Mac app)

Chapters
0:00 Test it before Apple does
0:08 What App Review checks
0:20 Speed, measured
0:33 Where the time goes
0:50 The rules, checked
1:04 Turn the sandbox on yourself
1:19 Verdict
1:32 Your turn

Production note: every number was measured on Sai's Mac (macOS 27.0.1) from the released Gavia 0.6.0 and its source at tag v0.6.0. The sandbox tests used ad-hoc signed copies under separate app IDs, so the real Gavia's data was never touched. Narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: macOS, Gavia, Mac App Store, App Review, App Sandbox, performance testing, TestFlight, Tauri, codesign, entitlements, Rust, ONNX, desktop app, Humanitarians AI, Computational Skepticism

HASHTAGS: #macOS #AppStore #HumanitariansAI

Gavia shipped seven versions in ten weeks. Almost everything on screen changed. The loon model did not change at all.

This week's Gavia reel is the whole story in one video: every release of the offline loon app, from the first Mac build on September 15 to last week's new look on November 24. For each one we show what changed on screen and why.

0.1.0 (Sep 15). The first Mac build. Upload a photo and Gavia boxes the loon with a confidence score. A small Python server ran inside the app to do the detecting.
0.2.0 (Sep 23). The Python server is gone. The detector was rewritten in Rust and runs inside the app, so Gavia also runs on Windows and Linux. Swara Joshi contributed the Windows changes and the loon count. This version added Settings with a dark theme, and a Help page. The Mac download went from 87.9 MB to 47.2 MB, about half.
0.3.0 and 0.3.1 (Sep 29). Gavia updates itself and asks before it restarts. One switch in Settings turns updates off. You can check up to 25 photos at once, with a progress bar and a Stop button.
0.4.0 (Oct 30). Check an audio marks every three-second stretch of a recording where a loon calls.
0.5.0 (Nov 1). A Model menu. Vegnet looks for four invasive lake plants and names the species on every box.
0.6.0 (Nov 24). A new look in the Humanitarians AI style: one typeface (Inter), warm white, near-black and one deep red. The font now ships inside the app, so headings no longer fall back to Times. The icon changed too.

The one thing that never changed is the loon model. It is the same 37.9 MB file in all seven releases. We ran one photo through 0.1.0's Python server and through the Rust core of 0.2.0 and 0.6.0. All three gave the same box at 89%, and the confidences differ by less than two hundredths of a point. The Mac download grew back to 105.3 MB by 0.6.0, because each new skill brought its own model file.

How the screens were made: each release's own interface code, checked out at its release, installed and run in a headless browser at the app's window size. Every box on those screens is real. 0.1.0 ran its own Python backend. From 0.2.0 on, the boxes come from Gavia's Rust detector at that release. The 0.3.1, audio and plant screens are screenshots of the installed app from earlier weekly videos. The audio screens were taken in version 0.5.0.

Try it yourself:
Gavia (free, offline, AGPL-3.0): https://github.com/nikhil-kunapareddy/gavia
Releases and changelog: https://github.com/nikhil-kunapareddy/gavia/releases

Chapters
0:00 Seven versions in ten weeks
0:12 The front page, release by release
0:30 0.1.0: the first Mac build
0:46 0.2.0: rewritten in Rust
1:04 The download: about half, then double
1:20 0.3: updates and batches
1:37 0.4.0: it learned to listen
1:52 0.5.0: a second subject
2:08 One loon: same photo, three engines
2:26 0.6.0: a new look
2:44 Verdict
2:59 Your turn

Credits
Loon photo on the result screens: "Eistaucher (Gavia immer)", Jens Freitag, CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Eistaucher_(Gavia_immer).jpg
Purple loosestrife (0.5.0 screen): Brian Finzel, CC BY-SA, iNaturalist — https://www.inaturalist.org/observations/145993585
Photos in the 0.3.1 batch screen (Wikimedia Commons):
photo-01.jpg — “Common Loon (Gavia immer) (16332756641)” — Andrew C, CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Common_Loon_(Gavia_immer)_(16332756641).jpg
photo-02.jpg — “Common Loon (Gavia immer) in the Morro Bay” — Mike Baird from Morro Bay, USA, CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Common_Loon_(Gavia_immer)_in_the_Morro_Bay.jpg
photo-03.jpg — “Common Loon - Gavia immer, Delaware Seashore State Park, Rehoboth Beach, Delaware (24937761707)” — Judy Gallagher, CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Common_Loon_-_Gavia_immer,_Delaware_Seashore_State_Park,_Rehoboth_Beach,_Delaware_(24937761707).jpg
photo-04.jpg — “Shoreline - Fanshawe Lake (20907396514)” — WabbitWanderer from London, Canada, CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:Shoreline_-_Fanshawe_Lake_(20907396514).jpg
photo-05.jpg — “Common Loon - Gavia immer, Ocean City Inlet, Ocean City, Maryland” — Judy Gallagher, CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Common_Loon_-_Gavia_immer,_Ocean_City_Inlet,_Ocean_City,_Maryland.jpg
photo-06.jpg — “Common Loon - Gavia immer (20902253322)” — GlacierNPS, Public domain — https://commons.wikimedia.org/wiki/File:Common_Loon_-_Gavia_immer_(20902253322).jpg
photo-07.jpg — “Common Loon head sideways” — Art Weber/U.S. Fish and Wildlife Service, Public domain — https://commons.wikimedia.org/wiki/File:Common_Loon_head_sideways.jpg
photo-08.jpg — “Common Loon in Flight - Gavia immer (27909754751)” — GlacierNPS, Public domain — https://commons.wikimedia.org/wiki/File:Common_Loon_in_Flight_-_Gavia_immer_(27909754751).jpg
0.1.0's app icon is Tauri's default placeholder, as shipped.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: Gavia, app history, release notes, changelog, loon detection, common loon, Rust, Tauri, desktop app, offline AI, object detection, YOLO, BirdNET, invasive plants, UI redesign, Humanitarians AI, Computational Skepticism

HASHTAGS: #Gavia #OfflineAI #HumanitariansAI

# Frictional Log — 2026-12-06-progress-week-of-11-30

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-06

"Work and expectation", "What I try", "What I do next", "AI and other contributions" and "Evidence" were drafted by Claude from the build record and my review notes, then reviewed by me. I wrote the other fields.

- **Work and expectation:** Make this week's Brutalist video ([README](README.md)) to the fellows submission standard: native 4K, the required opening line, AI narration disclosed.
- **What I try:**
  - Reused my proposal reel's pipeline: beat sheet, Pillow cards, Kokoro narration, `./art run` / `./art final`, sidecar captions.
  - Reviewed the narration and cards and applied fixes before audio; redrew the cards natively at 3840×2160 after reading the submission guide.
- **Where it resists:** Getting the narration exactly right. My first draft said the labels "can be used as they are", but I had only checked that each label points to the right text, not that it's correct. "74% of subtle labels" also said too much: the 74% covers only the subtle unsupported type. Late at night I also learned the standard is Drive, 4K, vertical versions and a fixed opening line, not YouTube.
- **What I do next:** build the native 9:16 vertical version next week; move the file to the shared fellowship Drive folder once I have the link.
- **AI and other contributions:** see "Human and AI work" in the [README](README.md): Claude Code drafted the narration and scripts and ran the renders; I chose the content, corrected the lines listed there, and approved the result. Kokoro `am_onyx` voiced the narration.
- **What I understand:** Checking where a label points is not the same as checking whether it's right. GitHub holds the recipe (beat sheet, scripts), Drive holds the video, and the professors decide what gets published. 4K means drawing the cards at 4K, not stretching 1080p ones.
- **Still unresolved:**
  - The vertical 9:16 version (next week).
  - The shared fellowship Drive folder (waiting on Tanmay).
  - My reading of the VeriGray paper (not checked yet).
  - Whether the exact test-split counts go into the report.
- **Evidence:** [README](README.md), [beat_sheet.json](beat_sheet.json), [FACTCHECK.md](FACTCHECK.md), [make_cards.py](make_cards.py).

## 2026-12-13

"Work and expectation", "What I try", "What I do next", "AI and other contributions" and "Evidence" were drafted by Claude from the build record. "Where it resists", "What I understand" and "Still unresolved" were drafted by Claude at my request from the build record.

- **Work and expectation:** Add the native 9:16 vertical version listed as missing on 2026-12-06.
- **What I try:** Claude added a portrait layout for every card (`make_cards.py --portrait`) and rendered the vertical with `./art vertical`; the landscape cards stayed byte-identical.
- **Where it resists:** A vertical isn't a crop. The bar chart and the two papers side by side had to be restacked for a tall frame without changing what they show.
- **What I do next:** get my PM's review; move both files to the shared fellowship Drive folder when I have the link.
- **AI and other contributions:** Claude Code wrote the portrait layouts and ran the renders and checks; I asked for the verticals and uploaded them.
- **What I understand:** The toolkit uses a hand-made 9:16 card from pantry/ instead of an automatic crop, so a native vertical means drawing each card twice from the same content.
- **Still unresolved:** Nothing new for this video.
- **Evidence:** [README](README.md) (Update 2026-12-13), [make_cards.py](make_cards.py).

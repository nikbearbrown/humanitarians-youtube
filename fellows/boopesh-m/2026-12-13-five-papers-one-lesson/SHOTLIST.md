# SHOTLIST — Five Papers, One Lesson (16:9, 3840×2160)

Audio-first: beat length = measured Kokoro `am_onyx` narration (speed 0.94). Narration total
153.2 s (2:33.2; B60 re-voiced on 13 Dec, 19.70 → 19.97 s). All Manim beats: cream ground `#FAF9F5`, mono kicker over an EB Garamond
headline at top-left, PANEL `#EEEADF` cards, teal `#1F4E5F` data. ACCENT `#A64B2A` marks only
"not read directly" and the SUBSCRIBE pill. Structure appears first as dim ghost outlines and
fills on its narration cue. Every number is read from `code/results.json` at render time.

| Beat | Len (s) | Renderer | What is on screen | Data |
|---|---|---|---|---|
| B00 INTRO | 14.45 | Remotion `ClaudeComposerAsk`, greeting “Hi, Boopesh”, folder chip @HumanitariansAI, model chip Claude | The ask typed into the composer, answered: 5 papers · 5 seed-locked replications, all on synthetic data / one number each: 42% · 99.8% · −0.37 · 2 of 3 · 18% / main sources read directly: 2 of 5 | series, headlines |
| B10 OVERVIEW | 8.11 | Remotion `BrutalistHesitantWriter` | “Five papers taught five lessons.” — “five lessons” turns accent, is deleted, “one lesson” typed; three context cards (five papers · five replications · one lesson). Last frame shows the corrected line fully landed | — |
| B20 THE SERIES | 17.09 | Manim `B20_TheSeries` | Timeline OCT 24 → NOV 22: five stations (topic, main source, year); method band “one paper or rule each · a small Python experiment · fixed seed · synthetic data”; read-status chips land on “Only two…” (2 teal “read”, 3 accent “not read directly”); muted on-screen note (added 13 Dec, not spoken) “Not in this review: 2 backfill explainers, made Dec 7”, read from the two backfill folders' READMEs | dates, read status |
| B30 WHAT THEY ARGUED | 22.73 | Manim `B30_Argued` | Five-row table: source (authors, year, venue) · what it argued (two serif lines) · read status + where the claim came from; footnote “Also cited, not read directly: Lundberg & Lee 2017 · Nevmyvaka, Feng & Kearns 2006” | read status |
| B40 ONE NUMBER EACH | 30.46 | Manim `B40_Numbers` | 3×2 card grid: Deep hedging **42%** less in fees (results spread wider) · Card fraud **99.8%** accurate yet caught no fraud · Backtests **−0.37** Sharpe on unseen years · Credit reasons **2 of 3** top reasons shared · Big orders **18%** lower bad-day cost (a bit more on average); sixth card “ALL 5: fixed random seed · synthetic data · scored on held-out data” | papers.*.headline |
| B50 THE SHARED LESSON | 18.19 | Manim `B50_Lesson` — the one dark beat (#2B2A26) | “Data are noisy and scarce / so a model can overfit, or mislead you, unless you:” then four checkbox rows tick on cue — Hold data out (chip: all 5, on held-out data) · Count your trials (Backtests) · Judge by cost and risk (Deep hedging, Card fraud, Big orders) · Explain each decision (Credit reasons) | lesson.habits |
| B60 MY PART, AND NEXT | 19.97 | Manim `B60_Next` | Left card: GitHub mark, “Merged into main”, fellows/boopesh-m/, 10 earlier video folders, pull request #446 · Nov 24, 2026. Right card: THIS WEEK'S PAPER — DeMiguel, Garlappi & Uppal (2009), “1/N portfolios”, chip “being built · not shown here” (changed 13 Dec from “being built · no results yet”) | merge_check |
| B80 YOUR TURN | 15.02 | Remotion `ClaudeComposerAsk`, greeting “Your turn.” | The four-way check prompt (PROMPTS.md), read aloud and explained | — |
| B90 OUTRO | 7.13 | Manim `B90_Outro` | Title, HAI mark (PNG) + @HumanitariansAI, SUBSCRIBE pill, “Boopesh M. · Humanitarians AI Fellow · Brutalist team”, “Narration: AI voice (Kokoro am_onyx)”, data lines | — |

No footer text, no channel_title overlay (metadata.channel_title is empty). No person icons; the
GitHub mark is the toolkit's own `icons/logos/github/github-01.png`; the HAI mark is rasterised from
`logos/humanitarians/humanitarians-logo-1.svg` by `code/hai_logo_png.py` (unchanged paths).

# SHOTLIST — Why a Like Count Looks Different on Two Phones

Typed work order. Twelve beats. Narration is `SCRIPT.md` verbatim. Beat IDs B01–B09 match script sections 1–9, so "beat 5" and "beat 8" mean the same thing here as in the script. BVDT, BHTF and BOUT are sections 10, 11 and 12.

**Status: audio regenerated for the edited beats and waiting for your listen-check. `beat_sheet.json` is written. No Manim scenes (`scenes.py`) are written yet, nothing is rendered, and nothing is published.**

## Rules for every visual

- Simple illustrative graphics only: two drawn phones with a heart and a count, database cylinders on a plain outline map, a cut network line, a cinema seat map, stacked cache tiers, bars and a stopwatch.
- **No Facebook, Instagram, YouTube or other app logos, and no screenshots of real apps.** No ticket-site look-alikes and no copy of any product's look or colours. "TAO" and "Facebook" appear as plain text only, where the narration says them. The phones and the post are generic drawings.
- **No person icons.** The person who likes a post is a cursor; the two people after the same seat are two cursors. No avatars, no portraits. The phones, cylinders, tiers and stopwatch are plain geometric shapes.
- Every example is an illustration, not data. The only figures on screen are those in `SCRIPT.md`: a billion reads, millions of writes, 0.2%, less than one second. Counts on phones and copies are the symbols N and N+1, never real numbers. The bars for a billion and millions show an order-of-magnitude contrast, not scale.
- On-screen-only text from `SCRIPT.md` is shown but not narrated: the typed-then-corrected overview (beat 3) and the prompt (beat 11).
- **Portrait (9:16):** all text sits above 86% of the frame height (y < 0.86 × H); the bottom 14% stays empty. 9:16 gets its own native layouts, not a crop of 16:9: one idea at a time, stacked, bigger type.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat; it marks the thing being questioned or struck), teal `#1F4E5F` (marks the kept, passing or correct thing), ground `#F3EBDD`.
- No dates on screen or in files.
- Un-highlighted elements never fade below about 40% opacity.
- Math: none. Figures are drawn as bars, a sliver and a stopwatch; no formula is shown. N and N+1 are labels, not equations.

## Library check

`./art scenes` was searched first for: two phones showing the same post with a heart and a like count; database copies of data in different places on a map; a network split into two halves that cannot reach each other; a cinema seat map with one seat chosen twice; cache tiers or layers; a typed-then-corrected overview sentence; two readings of one sentence old versus new; a number catching up over time between copies; a bar showing a small fraction of requests are writes. `./art scenes --check` confirmed the four bookend compositions and their 9:16 variants are renderable.

| Need | Result |
|---|---|
| Typed and corrected overview | **Hit:** `BrutalistHesitantWriter` and `BrutalistHesitantWriter916` |
| Cold open, Your Turn | **Hit:** `ClaudeComposerAsk` and `ClaudeComposerAsk916` |
| Verdict page | **Hit:** `ClaudeVerdictArtifact` and `ClaudeVerdictArtifact916` |
| Outro | **Hit:** `LogoOutro` and `LogoOutro916` (same as Keya's earlier films) |
| Two phones with a heart and a like count | **Miss.** The top candidates were unrelated (`BrandMetricsTimeline`, `BrutalistAdaptCLI`). Custom Manim. |
| Database copies on a map, copies catching up | **Miss.** Lead judged from its description and rejected: `ExecutedData` (measured rows from an executed record; no figure here is executed). Custom Manim. |
| Network cut into two halves | **Miss.** Lead judged from its description and rejected: `HaiBrutalistE02Reach` (fixed content for another film). Custom Manim. |
| Cinema seat map | **Miss.** The top candidates were unrelated (`BrandAgentMapper`, `CCHarnessMap`). Custom Manim. |
| Cache tiers | **Weak match only.** Lead judged from its description and rejected: `ClaudeScienceLayerStack` (a layer stack built for another film's content; beat 9 needs tiers a like travels through). Custom Manim. |
| Request-share bar and order-of-magnitude bars | **Miss.** Lead judged from its description and rejected: `BarChart` (single-value bars; beat 8 needs a thin sliver against a whole). Custom Manim. |

A genuine miss is a design card, not a licence to slate. The misses are custom scenes for this reel's own `scenes.py` and `vertical/scenes.py`. This time the search did not log anything to the toolkit's `TEMPLATE-MISSES.md`; the file was checked before and after and is unchanged. `./art scene-index` is not needed because no component is added to the library. The candidates were judged from their names and, for the leads named above, their search descriptions; no component file was opened.

## Audio (the master clock)

Kokoro `af_bella`, generated. Pronounce: `Keya` only (`kˈeɪjɛə`); see `PROMPTS.md`. Seconds are from the generated files. Total about 2 minutes 36 seconds.

Pronunciation entries added after your listen: **TAO** as the word "tau" (B08) and **CAP** as the word "cap" (B06). B04, B06, B08, B09, BVDT and BHTF were regenerated after your script edits and the pronunciation fix; the other six beats are byte-identical to the first pass. Waiting for your listen-check of the regenerated beats, including **zero point two percent** (B08).

**B03 timing:** 9.69 s, at the length you asked for (about 9 s) with the narration unchanged and no speed change. Still check after rendering that the correction finishes typing before the cut. The correction is two swaps (the writer splits its lists on commas), so it types in two stages.

| Beat | s | Beat | s |
|---|---|---|---|
| B01 | 9.43 | B08 | 21.14 |
| B02 | 11.46 | B09 | 11.65 |
| B03 | 9.69 | BVDT | 12.89 |
| B04 | 12.61 | BHTF | 17.07 |
| B05 | 13.21 | BOUT | 5.78 |
| B06 | 18.01 | | |
| B07 | 13.31 | | |

The `go()` times inside each Manim scene must come from word timings measured on these files, not from estimates.

## Beats

### B01 · INTRO · 9.43 s · Remotion `ClaudeComposerAsk`
Greeting "Hi, Keya", topic "Irreducibly Human", segment is the title, folder chip `@HumanitariansAI`. Typed ask: "Explain why a like count can look different on two phones." Result lines: "Many copies of one count"; "Each phone sees a different moment"; "Neither phone is broken".

| At | Event |
|---|---|
| 10% | the ask types in under 'Hi, Keya' |
| 55% | three result lines land: many copies of one count, each phone sees a different moment, neither phone is broken |
| 85% | the AI-voice disclosure is spoken while the answered composer holds |

### B02 · HOOK · 11.46 s · Manim `B02_Hook`
Two plain drawn phones side by side, each showing the same generic post (a grey rectangle and a drawn heart) and a count. On 'when someone likes a post' a cursor taps the heart on the left phone and its count goes from N to N+1. The right phone keeps showing N. A small refresh arrow appears beside the right phone on 'until that person refreshes'. The two counts sit side by side on 'two different numbers'. A question mark settles between the phones on 'which one is right?'. The counts are the symbols N and N+1, not real numbers. Generic drawing: no app logo, no screenshot, no person icon (the liker is a cursor). Labelled 'illustrative'.

*Note:* Keya's own experience (tagged in SCRIPT.md). The counts are the symbols N and N+1, not invented figures. No person icon: the person who likes is a cursor. Generic phones, no app logo.

| At | Event |
|---|---|
| 5% | two plain phones draw in, each with a generic post and a heart; both counts read N |
| 25% | a cursor taps the heart on the left phone and its count steps to N+1, on 'when someone likes a post' |
| 50% | the right phone still reads N; a small refresh arrow appears beside it, on 'until that person refreshes' |
| 75% | N+1 and N sit side by side, on 'two different numbers' |
| 92% | a question mark settles between the phones, on 'which one is right?' |

### B03 · OVERVIEW · 9.69 s · Remotion `BrutalistHesitantWriter`
Typed text on screen, not narrated. Typed: "One of the phones is wrong." Corrected to: "That phone is just behind."

*Note:* On screen only, not narrated: typed 'One of the phones is wrong.' then corrected to 'That phone is just behind.' as in SCRIPT.md. There are no commas on screen, so the writer makes one swap of the whole sentence and the correction finishes typing early. 'One of the phones is wrong' is the viewer's likely misconception. Narration audio is set to about 9 s to give the typing room; verify after render that the correction finishes typing before the cut.

| At | Event |
|---|---|
| 5% | the writer types the first sentence in ink: 'One of the phones is wrong.' |
| 30% | the whole sentence turns terracotta, pauses, and is deleted |
| 50% | 'That phone is just behind.' types in ink in its place |
| 90% | the corrected sentence holds while the voice says 'Let's see how, step by step' |

### B04 · MANY COPIES · 12.61 s · Manim `B04_ManyCopies`
One drawn count card (a heart and N) on the left, then the same card copied onto several small drawn database cylinders spread across a plain outline map (rounded blobs for land, no real country borders). The word 'replication' draws under the copies. On 'helps keep it from being lost if one copy fails' one cylinder greys out with a cross while the others keep showing the count. Everything is a drawn illustration. No logo.

*Note:* Sources: IBM and Wikipedia on replication. The map is a generic outline, not a claim about where any company keeps data.

| At | Event |
|---|---|
| 5% | one count card (heart and N) draws in on the left |
| 25% | the card is copied onto several database cylinders spread across a plain outline map, on 'many copies in different places' |
| 50% | the word 'replication' draws under the copies, on 'This is called replication' |
| 75% | 'availability' tags the whole set, on 'It keeps the data available' |
| 90% | one cylinder greys out with a cross while the others still show the count, on 'if one copy fails' |

### B05 · CATCHING UP · 13.21 s · Manim `B05_CatchingUp`
Three drawn copies in a row, all reading N. A new like arrives at the first copy and it steps to N+1. A ripple travels along to the second copy and then the third, each stepping to N+1 a little later. While the ripple is mid-way, the first and third copies show different numbers, held for at least two seconds. When all three read N+1 the words 'eventual consistency' draw in, under the line 'if no new changes are made, all the copies eventually return the latest value'. Numbers are N and N+1 only.

*Note:* The slow ripple is a drawing of the idea, not a measured delay; the only timing on screen in this film is the paper's 'less than one second' in beat 8.

| At | Event |
|---|---|
| 5% | three copies draw in, all reading N |
| 20% | a new like lands on the first copy; it steps to N+1, on 'But copies take time to update' |
| 40% | the ripple is mid-way: first copy N+1, third copy still N, held, on 'two copies can show different numbers' |
| 65% | the ripple reaches the third copy and all three read N+1 |
| 85% | 'eventual consistency' draws in under 'if no new changes are made, all the copies eventually return the latest value' |

### B06 · THE TRADE-OFF · 18.01 s · Manim `B06_TradeOff`
Two groups of drawn copies joined by a line. The line is cut (a drawn break), so the groups cannot reach each other: 'part of the network can't reach the rest'. A question arrives at one group. Two plain answer cards slide in as the choice: 'the most recent answer, even if that sometimes means no answer at all' and 'an answer, even if it's a little old'. The label 'CAP theorem' sits small at the top. No third option is drawn.

*Note:* Listen-check CAP theorem (CAP said as the word "cap", via the pronounce entry). 'Even if it's a little old' is a simplification (see FACTCHECK.md). The scene shows a choice, it does not rank the two.

| At | Event |
|---|---|
| 5% | 'CAP theorem' lands as plain text; two groups of copies draw in, joined by a line |
| 30% | the line breaks and the two groups sit apart, on 'part of a network can't reach the rest' |
| 55% | a question arrives at one group; two answer cards slide in, on 'a system has to choose' |
| 80% | the cards read 'the most recent answer, even if that sometimes means no answer at all' and 'an answer, even if it's a little old', held side by side |

### B07 · TICKETS AND LIKES · 13.31 s · Manim `B07_TicketsAndLikes`
Left: a plain cinema seat map, a grid of small rounded squares with one highlighted. Two cursors reach for the same seat; the seat shows a double mark and 'sold twice' in terracotta, then the two cursors are shown as one being turned away so 'exactly right' appears in teal. Right: the like card (heart and a count) one step behind, labelled 'a moment behind' and marked 'fine' in teal. 'Keya's example' reads small beneath the seat map. No real ticket site, no logo.

*Note:* Keya's own example (tagged in SCRIPT.md), not a claim about any specific ticket system. The two cursors are people; no person icons.

| At | Event |
|---|---|
| 5% | a plain seat map draws in with one seat highlighted |
| 25% | two cursors reach for the same seat and it shows 'sold twice', on 'sold twice' |
| 50% | 'exactly right' lands in teal over the seat map, on 'has to be exactly right' |
| 75% | the like card draws in on the right, a step behind, on 'a like count that's a moment behind' |
| 92% | 'fine' marks the like card, on 'That's fine' |

### B08 · A REAL SYSTEM · 21.14 s · Manim `B08_RealSystem`
Plain text 'TAO' and 'a research paper' at the top. Three figures draw in one at a time: 'a billion reads' and 'millions of writes' as two bars of very different length each marked 'every second', then a single thin sliver for writes against the whole of requests labelled '0.2% of requests are writes', then a small stopwatch face whose hand sweeps to 'less than 1 second' beside the words 'copies usually catch up'. 'favoured availability over strong consistency' sits as a plain line. The only figures on screen are those in SCRIPT.md. No Facebook logo.

*Note:* Listen-check TAO (said as the word "tau", via the pronounce entry) and zero point two percent. Figures are the paper's own and described as the paper describes its system, not as how it works today. The bars show 'a billion' against 'millions' as an order-of-magnitude contrast only, not to scale. Company name as plain text only, no logo.

| At | Event |
|---|---|
| 5% | 'TAO' and 'a research paper' appear as plain text |
| 25% | two bars, 'a billion reads' and 'millions of writes', draw in marked 'every second', on 'it handled a billion reads and millions of writes every second' |
| 50% | a thin sliver against the whole bar of requests is labelled '0.2% of requests are writes', on 'zero point two percent' |
| 70% | 'favoured availability over strong consistency' lands as a plain line, on 'explicitly favoured availability' |
| 90% | a stopwatch hand sweeps to 'less than 1 second' beside 'copies usually catch up' |

### B09 · SEEING YOUR OWN LIKE · 11.65 s · Manim `B09_OwnLike`
Simplified cache tiers drawn as stacked layers: a top layer for the phone that likes, a middle layer for its nearby copy, a bottom layer for the database, and a second set of copies off to the side. On 'I see my own like' the like travels down, a note comes straight back up to the phone's own copy, and the phone's count steps to N+1 at once. The side copies are still N and catch up afterwards. 'read-after-write consistency' draws in as a label. 'Simplified' reads small in a corner.

*Note:* SIMPLIFIED, see FACTCHECK.md: the paper says read-after-write consistency holds 'within a single tier' in normal operation, and can be violated when a request fails over between tiers. The scene draws only the normal case and is labelled 'Simplified'.

| At | Event |
|---|---|
| 5% | stacked tiers draw in: the phone, its nearby copy, the database; a second set of copies sits to the side, all reading N |
| 30% | the like travels down and a note returns up to the phone's own copy, which steps to N+1 at once, on 'sees it right away' |
| 60% | the side copies still read N, held, on 'even before every copy has caught up' |
| 80% | 'read-after-write consistency' draws in as a label, on 'what's called read-after-write consistency' |
| 92% | the side copies step to N+1 as they catch up |

### BVDT · VERDICT · 12.89 s · Remotion `ClaudeVerdictArtifact`
Artifact page. Heading "It's just catching up". Lines are the spoken verdict, word for word.

| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 45% | the heading lands: It's just catching up |
| 80% | the closing line lands: I think every app has to choose what it can afford to get slightly wrong |

### BHTF · YOUR TURN · 17.07 s · Remotion `ClaudeComposerAsk`
Greeting "Your turn.", topic "YOUR TURN", segment is the title, folder chip `@HumanitariansAI`. Typed ask: "Explain eventual consistency using a like count on two phones, and why a ticket site might need every copy to agree."

| At | Event |
|---|---|
| 20% | the suggested prompt types into the composer |
| 70% | the prompt holds on screen while the voice discusses it |

### BOUT · OUTRO · 5.78 s · Remotion `LogoOutro`
Humanitarians AI mark and `@HumanitariansAI` handle. Card length set to the measured 5.78 s.

| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |

## Not yet done

- Scenes: `scenes.py` (16:9) and `vertical/scenes.py` (9:16, native layouts) for B02 and B04–B09.
- Gates, previews, renders, QC frames, 4K exports, README, SHA-256 records.
- Your listen-check of the regenerated beats.
- Your remaining decisions on `FACTCHECK.md`: any change to `SCRIPT.md` means regenerating the beats that change.

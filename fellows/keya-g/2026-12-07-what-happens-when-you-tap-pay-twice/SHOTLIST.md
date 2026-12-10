# SHOTLIST — What Happens When You Tap Pay Twice?

Typed work order. Twelve beats. Narration is `SCRIPT.md` verbatim. B01–B09 are script sections 1–9; BVDT, BHTF and BOUT
are sections 10–12.

**Status: landscape scenes and previews made, waiting for your look at the stills. No review cut yet; no vertical scenes.**

## Rules for every visual

- Simple illustrative shapes only: phone, Pay button, dotted network line that breaks, server box, key tag, saved-answer
  card, calendar for the key's lifetime.
- No company logos, screenshots or look-alikes of real apps, or MBTA logos or photos. Company names are plain text. This
  follows your instruction over the toolkit's logo rule. The Humanitarians AI mark on the outro and the Claude-styled
  bookends are the same as your earlier films.
- No person icons.
- Only figures on screen, all in B08: 24 hours, 7 to 14 days, up to 45 days.
- Typed on-screen text is short and has no commas.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat), teal `#1F4E5F`, ground `#F3EBDD`.
- 9:16 gets native layouts; all text above 86% of frame height.
- No dates on screen or in files. The calendar is blank.

## Library check

`./art scenes` was searched first. `./art scenes --check` confirmed the four bookend compositions and their 9:16 variants.
Candidates were judged from search names and descriptions; no candidate file was opened.

| Need | Result |
|---|---|
| Cold open, Your Turn | Hit: `ClaudeComposerAsk` |
| Typed and corrected overview | Hit: `BrutalistHesitantWriter` |
| Verdict page | Hit: `ClaudeVerdictArtifact` |
| Outro | Hit: `LogoOutro` |
| Transit tap, phone and Pay button, breaking line, server box | No fitting candidate. Custom Manim. |
| Key tag, saved-answer card, amount mismatch | No fitting candidate. Custom Manim. |
| Provider comparison, key-lifetime calendar | No fitting candidate. Custom Manim. |

The searches left `TEMPLATE-MISSES.md` unchanged, so there was no line to undo.

## Audio (the master clock)

Kokoro `af_bella`, pronounce `Keya` and `Adyen`. Total 135.59 s.
B03 runs at speed 0.86 (set on the beat) to meet your 9 s minimum: normal speed gave 8.32 s and 0.87 gave 8.98 s. All
other beats are at speed 1.0.

| Beat | Seconds |
|---|---|
| B01 | 8.58 |
| B02 | 17.07 |
| B03 | 9.02 |
| B04 | 10.24 |
| B05 | 11.11 |
| B06 | 11.48 |
| B07 | 7.98 |
| B08 | 20.69 |
| B09 | 10.54 |
| BVDT | 7.57 |
| BHTF | 16.34 |
| BOUT | 4.97 |

## Beats

Event times are approximate shares of the beat; the scenes follow measured word timings.

### B01 · INTRO · 8.58 s · Remotion `ClaudeComposerAsk`

| At | Event |
|---|---|
| 10% | the short ask types in under 'Hi, Keya' |
| 55% | three result lines land: a network can drop, a unique key marks the payment, the server remembers it |
| 80% | the AI-voice disclosure is spoken while the answered composer holds |

### B02 · HOOK · 17.07 s · Manim `B02_Hook`
A plain drawn phone and a plain drawn reader box with 'Green Line in Boston' above. The phone taps once, then touches again by mistake. A card reads 'paid once'. A faint closed box with a question mark: 'how the T caught it? unknown'. Then a small phone with a Pay button and a key tag: 'online payments'. 'my experience' stays at the bottom. Nothing shows how the fare system works. No MBTA logo, photo, map or train livery.

*Note:* Keya's own experience (tagged in SCRIPT.md). The video does not explain the MBTA fare system.

| At | Event |
|---|---|
| 2% | phone and reader draw in; 'Green Line in Boston' |
| 16% | the phone taps the reader |
| 30% | it touches again; 'by mistake' |
| 45% | 'paid once' |
| 62% | a closed box with a question mark |
| 82% | phone with a Pay button and a key tag; 'online payments' |

### B03 · OVERVIEW · 9.02 s · Remotion `BrutalistHesitantWriter`

*Note:* On screen only, not narrated: a shortened form of the typed and corrected lines in SCRIPT.md, so the correction finishes before the 50% frame. One swap of the whole sentence. Beat must run at least 9 s.

| At | Event |
|---|---|
| 0% | the writer types 'The app ignores your second tap.' in ink |
| 12% | the whole sentence turns terracotta, pauses and is deleted |
| 34% | 'A unique key says it's the same payment.' types in ink and is finished before the half-way frame |
| 90% | the corrected sentence holds while the voice says 'Let's see how it works, step by step' |

### B04 · WHY IT HAPPENS · 10.24 s · Manim `B04_BrokenLine`
A phone with a Pay button on the left, a server box on the right, joined by a dotted network line. A request dot travels across and the server shows 'payment done'. The reply starts back and the line breaks: 'Wi-Fi drops', 'app freezes'. The phone shows 'no confirmation', then the Pay button pulses: 'try again?'.

| At | Event |
|---|---|
| 2% | phone, server and dotted line; 'networks are unreliable' |
| 20% | the line flickers; 'Wi-Fi drops' |
| 33% | 'app freezes' |
| 48% | a request reaches the server; 'payment done' |
| 68% | the reply meets a break; 'no confirmation' |
| 86% | the Pay button pulses; 'try again?' |

### B05 · THE KEY · 11.11 s · Manim `B05_KeyTag`
A request card leaves the phone for the server. A key tag clips onto it, labelled 'payment 1'. The request fails to arrive, is sent again, and the identical tag goes with it: 'same key'.

*Note:* SIMPLIFIED, see FACTCHECK.md: the client that makes the key may be a shop's server, not the phone. 'payment 1' is a label, not how keys are formatted.

| At | Event |
|---|---|
| 2% | phone and a request card |
| 20% | a key tag clips on; 'unique key' |
| 55% | the tag reads 'payment 1' |
| 75% | a second try leaves the phone |
| 88% | the identical tag; 'same key' |

### B06 · THE SERVER REMEMBERS · 11.48 s · Manim `B06_SavedAnswer`
A server box with an empty shelf. A request with key tag 'payment 1' arrives: 'first time', a coin moves once, 'processed', and a saved-answer card lands on the shelf beside the key. The same tag arrives again: no coin moves, 'no second charge', and that one card goes back.

*Note:* SIMPLIFIED, see FACTCHECK.md: what comes back differs by provider.

| At | Event |
|---|---|
| 2% | server box and empty shelf |
| 10% | first request with its key; 'first time' |
| 28% | 'processed'; one coin moves |
| 40% | the saved-answer card is filed |
| 55% | the same key comes back |
| 70% | the coin stays put; 'no second charge' |
| 85% | the one saved-answer card goes back |

### B07 · SAME KEY DIFFERENT AMOUNT · 7.98 s · Manim `B07_Mismatch`
Two request cards with the same key tag: one reads 'amount A', the next 'amount B'. The server compares them, shows a card 'error' and does not process the second. 'one key means one payment'. No money figures.

*Note:* Illustrative: amounts are letters, not figures.

| At | Event |
|---|---|
| 4% | 'amount A' with key tag |
| 20% | 'amount B' with the same tag |
| 42% | the server holds both; 'does not guess' |
| 60% | an 'error' card goes back |
| 78% | 'one key means one payment' |

### B08 · SAME IDEA DIFFERENT RULES · 20.69 s · Manim `B08_Providers`
Four equal plain-text cards: Stripe, PayPal, Square, Adyen, each with the same small key tag: 'same idea', 'rules differ'. Then 'how long is a key kept?'. Stripe's card gets 'removable after 24 hours or more'; Adyen's gets '7 to 14 days'; PayPal's gets 'up to 45 days'. Square's card reads 'not listed'. A page below stamped 'draft': 'draft internet standard'. Names in plain type; no logos or brand colours.

*Note:* SIMPLIFIED, see FACTCHECK.md: Stripe states its 24 hours for API v1; PayPal says lifetimes can be per API.

| At | Event |
|---|---|
| 2% | four name cards draw in |
| 18% | a key tag on each; 'rules differ' |
| 30% | 'how long is a key kept?' |
| 47% | Stripe: '24 hours or more' |
| 60% | Adyen: '7 to 14 days' |
| 72% | PayPal: 'up to 45 days' |
| 86% | a page stamped 'draft'; 'draft internet standard' |

### B09 · KEYS EXPIRE · 10.54 s · Manim `B09_Calendar`
Left: a blank calendar with no month, numbers or dates and a key tag inside it. Right: an empty server box from the start. 'not forever'; 'safe only while remembered' as the tag fades. Then a Pay button is tapped again, a different key tag appears ('new key') and the server box takes it as 'new payment'.

*Note:* No figures on screen. SIMPLIFIED, see FACTCHECK.md: other safeguards may still stop a double charge.

| At | Event |
|---|---|
| 2% | blank calendar and key tag |
| 12% | 'not forever' |
| 30% | the tag fades; 'safe only while remembered' |
| 58% | a second tap on the Pay button |
| 70% | a different key tag; 'new key' |
| 86% | the server files a separate card; 'new payment' |

### BVDT · VERDICT · 7.57 s · Remotion `ClaudeVerdictArtifact`

| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 40% | the heading lands: Usually you pay once |
| 80% | the closing line lands: It's the key behind it |

### BHTF · YOUR TURN · 16.34 s · Remotion `ClaudeComposerAsk`

*Note:* On-screen prompt is the SCRIPT.md prompt with its one comma removed; the words are unchanged. Narration keeps the script text.

| At | Event |
|---|---|
| 15% | the suggested prompt types into the composer |
| 75% | the prompt holds while the voice says to check your account before tapping again |

### BOUT · OUTRO · 4.97 s · Remotion `LogoOutro`

| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |

## Review cut checks

| Check | Landscape (3840×2160) | Vertical (2160×3840) |
|---|---|---|
| `./art run` build state | review | review |
| Gates A, W and B (7 Manim scenes) | pass | pass |
| Gate L | pass | pass |
| Gate V on the compiled cut (24 frames) | 0 blocker, 0 major | 0 blocker, 0 major |
| Gate T, full, with pixel checks | pass, one advisory (verdict narration reads its card) | pass, same advisory |
| Frames checked by eye | yes | yes |

## Vertical layout

Same words and narration as landscape. What changes is layout:

- B01, BHTF: the title breaks after "When".
- B03: same two lines of text, set in five lines each.
- BVDT: the heading and lines break differently.
- B02, B04, B05, B06, B07, B09: diagrams stack top to bottom.
- B08: the four companies are rows instead of columns. At the end "internet standard" and "draft" take the heading's place instead of sitting under the cards.

## Not yet done

- Drive upload and links in README.md.

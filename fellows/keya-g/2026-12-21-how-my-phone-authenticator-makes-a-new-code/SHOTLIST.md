# SHOTLIST — How Does My Phone Authenticator Make a New Code Every 30 Seconds?

Typed work order. Thirteen beats. Narration is `SCRIPT.md` verbatim. B01–B10 are script sections 1–10; BVDT, BHTF and BOUT are sections 11–13.

**Status: audio approved. Landscape scenes written (`scenes.py`) and previewed at 50% and 85% of every beat; gates below. No review cut yet; no vertical scenes.**

## Rules for every visual

- Simple illustrative shapes only: phone, laptop with a login box, a drawn QR-style icon, key, a clock cut into 30-second slots,
  two matching rows of six boxes, airplane icon, notification bubble.
- No company logos and no screenshots of real apps or websites. Company names (GitHub, Google, Microsoft) are plain text.
  This follows your instruction over the toolkit's logo rule. The Humanitarians AI mark on the outro and the
  Claude-styled bookends are the same as your earlier films.
- No real codes, secrets or QR codes. Code boxes hold "#" marks, never digits. The QR-style icon is three corner squares
  and a few blocks, drawn so it cannot be scanned. Keys are plain shapes with no characters on them.
- No person icons. No figures on screen. No numbers other than 30 and 6, and no dates.
- Typed on-screen text is short and has no commas. The one exception is the composer greeting "Hi, Keya", which always
  has the form "cue, name" and is kept as in your earlier films.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat), teal `#1F4E5F`, ground `#F3EBDD`.
- 9:16 gets native layouts; all text above 86% of frame height.
- Beat 3 is the hesitant writer: typed "The website sends my phone the code.", corrected to "My phone makes the code itself."

## Library check

`./art scenes` was searched first. `./art scenes --check` confirmed the four bookend compositions as renderable.
Candidates were judged from search names and descriptions; no candidate file was opened.

| Need | Result |
|---|---|
| Cold open, Your Turn | Hit: `ClaudeComposerAsk` |
| Typed and corrected overview | Hit: `BrutalistHesitantWriter` |
| Verdict page | Hit: `ClaudeVerdictArtifact` |
| Outro | Hit: `LogoOutro` |
| Phone with a QR code and a secret key; a key shared between phone and laptop | No fitting candidate (a mascot grid, Codex UI chrome, a few figure scenes). Custom Manim. |
| Clock cut into 30-second slots | Nearest: `CoworkHourClock`, a sixty-minute pie clock with six wedges for a setup plan. Not a fit for 30-second slots and a lit step. Custom Manim. |
| Two matching 6-digit code boxes | No fitting candidate (two-column figure scenes from other films). Custom Manim. |
| Airplane-mode phone; laptop with a login box; notification bubble; phone clock out of step with a server clock | No fitting candidate. Custom Manim. |

The searches left `TEMPLATE-MISSES.md` unchanged, so there is no line to undo. B02 and B04–B10 are shapes that the next
reel could reuse, so each is a design card for a library scene rather than a one-off.

## Audio (the master clock)

Kokoro `af_bella`, pronounce `Keya` and `TOTP` (letter by letter). Total 162.79 s.

B03 meets your 9 s minimum at normal speed (10.22 s), so no slow-down is set. Every beat is at speed 1.0.

| Beat | Seconds | Speed |
|---|---|---|
| B01 | 10.84 | 1.0 |
| B02 | 18.11 | 1.0 |
| B03 | 10.22 | 1.0 |
| B04 | 13.35 | 1.0 |
| B05 | 11.61 | 1.0 |
| B06 | 13.08 | 1.0 |
| B07 | 12.82 | 1.0 |
| B08 | 12.05 | 1.0 |
| B09 | 9.13 | 1.0 |
| B10 | 11.69 | 1.0 |
| BVDT | 15.94 | 1.0 |
| BHTF | 16.68 | 1.0 |
| BOUT | 7.27 | 1.0 |

B03: on screen the typing and correction are planned to finish near a quarter of the beat (about 2 s of 10.22 s, from the writer's timeline settings), well before 50%. That is an estimate from the settings, not a measurement; it is checked on the rendered frames.

## Beats

Event times are approximate shares of the beat; the scenes will follow measured word timings.

### B01 · INTRO · 10.84 s · Remotion `ClaudeComposerAsk`
| At | Event |
|---|---|
| 10% | the short ask types in under 'Hi, Keya' |
| 55% | three result lines land: a shared secret, the same 30-second steps, the same 6 digits |
| 80% | the AI-voice disclosure is spoken while the answered composer holds |

### B02 · HOOK · 18.11 s · Manim `B02_Hook`
A plain drawn laptop titled 'GitHub': a 'password' card, then 'new browser' and 'one more thing' cards. A plain phone with a ring and six boxes holding '#' marks; the ring completes and the boxes change shading each time: 'every 30 seconds'. A plain airplane icon lands on the phone and the ring and the boxes keep going. 'my experience' stays at the bottom until the large question: 'where do they come from?'. 'GitHub' is plain text. The boxes hold '#' marks, never digits. No logos, no screenshots, no real codes or QR codes, no person icons.

*Note:* Keya's own experience (tagged in SCRIPT.md). The video does not claim why GitHub asks. Boxes show '#' marks only; no digits.

| At | Event |
|---|---|
| 3% | laptop with a login box: 'password' |
| 20% | a second box: 'one more thing' with six empty boxes; 'new browser' |
| 38% | a phone with six boxes; a ring completes and the boxes refill: 'every 30 seconds' |
| 62% | an airplane icon lands on the phone; the ring and the boxes keep going |
| 84% | a large question mark: 'where do they come from?' |

### B03 · OVERVIEW · 10.22 s · Remotion `BrutalistHesitantWriter`
*Note:* On screen only, not narrated: the typed and corrected lines of SCRIPT.md. One swap of the whole sentence, typed in three short lines and corrected in two, all comma-free. Beat must run at least 9 s at normal speed (speed 1.0, no slow-down). Measured on the rendered preview, the corrected text is complete at 43.5% of the beat (4.45 s of 10.22 s). The narration starts 'With an authenticator app' because GitHub also offers a text-message option. The lead_silence_s field is only a marker; the audio script does not read it.

| At | Event |
|---|---|
| 0% | the writer types 'The website sends my phone the code.' in three short lines |
| 12% | the whole sentence turns terracotta, pauses and is deleted |
| 20% | 'My phone makes the code itself.' types in ink and is finished before the half-way frame (about 43%) |
| 90% | the corrected sentence holds while the voice says 'Let's see how it works, step by step' |

### B04 · THE QR CODE · 13.35 s · Manim `B04_TheQRCode`
A plain laptop titled 'GitHub' shows a drawn QR-style icon (three corner squares and a few blocks, not scannable) and, beside it, a key shape captioned 'secret key'. An arrow runs to a plain phone holding an 'authenticator app' card; a copy of the key moves into the phone: 'saved'. A card 'the same secret' sits between them and 'the website' is written under the laptop. 'one scan' lands near the arrow. The key has no characters on it. No logos, no real QR code, no real secret.

*Note:* SIMPLIFIED, see FACTCHECK.md: 'The website keeps the same secret' rests on RFC 6238, not on GitHub Docs. The QR icon is not scannable and the key has no characters.

| At | Event |
|---|---|
| 3% | laptop 'GitHub' with a drawn QR-style icon |
| 20% | a key shape inside it: 'secret key' |
| 40% | an arrow scans it to the phone; the key lands in the app box: 'saved' |
| 62% | a matching key in the laptop: 'the same secret' |
| 84% | 'one scan' stamps between the two keys |

### B05 · THE 30-SECOND CLOCK · 11.61 s · Manim `B05_TheClock`
A clock ring cut into 12 equal slots with '30 seconds' at its centre; one slot is lit. The text 'TOTP' with 'time-based one-time password' under it. A card of six boxes with '#' marks; each time the lit slot moves on, the boxes change shading: 'a new code'. A tag: '30 seconds by default'. No digits other than 30. No logos, no real codes.

*Note:* 'TOTP' is read letter by letter by the voice (pronounce lexicon).

| At | Event |
|---|---|
| 3% | a clock cut into equal slots; one lit: '30 seconds' |
| 28% | the lit slot moves on and the code box changes: 'a new code' |
| 52% | the text 'TOTP' with 'time-based one-time password' |
| 78% | a tag: '30 seconds by default' |

### B06 · SECRET PLUS TIME · 13.08 s · Manim `B06_SecretPlusTime`
Two plain panels. 'my phone': a key ('secret') plus a small clock ('time step') flow into a 'mix' card and out come six '#' boxes. 'the website': the same, drawn the same way. Both keys turn teal ('same secret'), both clocks light the same slot ('same time step'), and a 'same code' card with a check mark lands between the panels. 'mix' stands in for the calculation. No digits. No logos, no real codes or secrets.

*Note:* SIMPLIFIED, see FACTCHECK.md: 'mixes' stands in for HMAC; 'The website does the same calculation' rests on RFC 6238's verifier, not on GitHub Docs.

| At | Event |
|---|---|
| 3% | phone: key and a lit time slot flow into 'mix' |
| 25% | six boxes come out: '6 digits' |
| 45% | laptop 'the website' does the same on its side |
| 70% | the two rows of boxes slide together; a check mark lands |
| 88% | 'same secret' 'same time step' 'same code' |

### B07 · NO INTERNET NEEDED · 12.82 s · Manim `B07_NoInternet`
A plain phone with an airplane icon and a plain cloud on the right joined by a dashed line that is cut: 'no internet'. The phone's six '#' boxes keep refilling. Two plain-text cards under it: 'Google says' and 'Microsoft says', each with the same short line: 'codes without the internet'. Company names are plain text, no logos. No screenshots, no real codes.

*Note:* Each company speaks for its own app. The cards restate the sources and add no figure.

| At | Event |
|---|---|
| 3% | phone with an airplane icon; a cut dashed line to a cloud: 'no internet' |
| 20% | the phone's boxes keep refilling |
| 45% | card: 'Google says' codes still work without internet or mobile service |
| 70% | card: 'Microsoft says' codes don't need the internet either |

### B08 · A BIT OF SLACK · 12.05 s · Manim `B08_ASlack`
A strip of six equal time slots labelled 'each slot is 30 seconds', one lit. A plain phone ('my phone') holds a box of six '#' marks; it travels along a plain line labelled 'on its way' to a laptop titled 'a site', and the lit slot moves on while it travels. A card 'at most one step' lands, then 'may accept it' with a check mark. A second box of '#' marks marked with a cross: 'two steps back'. Nothing is drawn about typing. No logos, no real codes.

*Note:* SUPPORTED, see FACTCHECK.md rows 28 to 30: RFC 6238 gives 'at most one step' as a ceiling for network delay, and the picture now shows delay on the way to the site, not slow typing. 'A site may' depends on each site's policy. The two-step turn-away is an illustration of 'at most one'.

| At | Event |
|---|---|
| 3% | a strip of equal time slots; a code box made in one slot |
| 25% | the box travels along the line: 'on its way' (network delay) |
| 50% | it arrives in the next slot and the laptop may accept it: 'at most one step back' |
| 78% | a code from two slots back is turned away |

### B09 · WHEN IT GOES WRONG · 9.13 s · Manim `B09_WhenItGoesWrong`
Two plain panels side by side: a phone ('my phone') and a laptop ('the website'), each with a small clock and six '#' boxes. The same slot is lit on both and an equals sign sits between them. A card: 'Google says the codes depend on the correct time on an Android phone'. The phone's clock slips one slot, the boxes no longer match and a cross replaces the equals sign; a card 'might not work' lands. No digits or times of day. No logos, no screenshots, no Time sync settings screen.

*Note:* Do NOT show the Time sync steps: Google's main page says the time correction setting is no longer available in version 7.0. The Time sync page is about Android, so the narration says 'an Android phone'.

| At | Event |
|---|---|
| 3% | two plain clocks, phone and laptop, the same slot lit; boxes match |
| 30% | 'the phone's clock matters' |
| 50% | the phone's clock slips one slot; the boxes no longer match |
| 72% | a cross: 'might not work' |
| 88% | card: 'Google says' the codes depend on the correct time on an Android phone |

### B10 · CODES OR A TAP · 11.69 s · Manim `B10_CodesOrATap`
Split in two by a thin line. Left: a plain phone ('my phone') with a 'notification' card, a cloud above joined by two arrows, one down and one back up: the response. Right: the phone with six '#' boxes and a cloud above with a cut dashed line and a cross. Left card: 'Microsoft says a response needs the internet'; right card: 'the codes don't need the internet'. No tap is drawn. No logos, no real notification text, no real codes.

*Note:* Keya decided to keep this beat. The narration names Microsoft's app, the only listed source for this, and says 'respond to', matching Microsoft's 'send your response'; there is no 'tap' in the source, so no tap is drawn.

| At | Event |
|---|---|
| 3% | split frame: a notification bubble on the left; six boxes on the right |
| 25% | the reply arrow sends a response and a line to the cloud lights: 'needs the internet' |
| 55% | the right side: the line is cut and the boxes keep refilling: 'codes don't' |
| 80% | 'Microsoft says' under the left side |

### BVDT · VERDICT · 15.94 s · Remotion `ClaudeVerdictArtifact`
| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 40% | the heading lands: It's calculated |
| 80% | the closing line lands: both sides get the same 6 digits |

### BHTF · YOUR TURN · 16.68 s · Remotion `ClaudeComposerAsk`
*Note:* On-screen prompt is the 'Prompt shown on screen' line of SCRIPT.md, unchanged. Narration keeps the script text, with its comma.

| At | Event |
|---|---|
| 15% | the suggested prompt types into the composer |
| 75% | the prompt holds while the voice says to save your recovery codes |

### BOUT · OUTRO · 7.27 s · Remotion `LogoOutro`
| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |

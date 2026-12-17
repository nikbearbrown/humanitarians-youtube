# SHOTLIST — How Concert Ticket Sites Hold a Million Fans in a Waiting Room

Typed work order. Twelve beats. Narration is `SCRIPT.md` verbatim. B01–B09 are script sections 1–9; BVDT, BHTF and BOUT
are sections 10–12.

**Status: both final masters (16:9 and 9:16) are exported, verified and copied to the weekly submission folder. Nothing is
published. The vertical verdict card changed after review (heading now on two lines) and the Drive links are still to be added.**

## Rules for every visual

- Simple illustrative shapes only: drawn queue counter, stadium, crowd of dots, waiting-room door, cookie tag, raffle drum,
  membership card, seat map.
- No BTS photos, member images, album art, company or app logos, or screenshots or look-alikes of real sites. Names are
  plain text. This follows your instruction over the toolkit's logo rule. The Humanitarians AI mark on the outro and the
  Claude-styled bookends are the same as your earlier films.
- No person icons. Visitors are dots or cursors.
- Only figures from `SCRIPT.md` (about 1.1 million). Queue counts are the symbol N.
- Typed on-screen text is short and has no commas.
- Palette `humanitarians`: ink `#2F2A26`, terracotta `#E4572E` (one accent per beat), teal `#1F4E5F`, ground `#F3EBDD`.
- 9:16 gets native layouts; all text above 86% of frame height.
- No dates on screen or in files. No formulas.

## Library check

`./art scenes` was searched first. `./art scenes --check` confirmed the four bookend compositions and their 9:16 variants.
Candidates were judged from search names and descriptions; no candidate file was opened.

| Need | Result |
|---|---|
| Cold open, Your Turn | Hit: `ClaudeComposerAsk` |
| Typed and corrected overview | Hit: `BrutalistHesitantWriter` |
| Verdict page | Hit: `ClaudeVerdictArtifact` |
| Outro | Hit: `LogoOutro` |
| Queue counter, stadium, crowd of dots, waiting-room door | No fitting candidate. Custom Manim. |
| Cookie tag, line versus raffle drum | No fitting candidate. Custom Manim. |
| Membership card and email match, seat map | No fitting candidate. Custom Manim. |

The searches returned candidates for every query and left `TEMPLATE-MISSES.md` unchanged, so there was no line to undo.

## Audio (the master clock)

Kokoro `af_bella`, pronounce `Keya`, `Weverse`, `allkpop` and `presales`. Total 153.90 s.
B03 runs at speed 0.87 (set on the beat) because at normal speed it was 8.02 s, under your 9 s minimum. All other beats are
at speed 1.0.

| Beat | Seconds |
|---|---|
| B01 | 10.47 |
| B02 | 15.00 |
| B03 | 9.11 |
| B04 | 12.76 |
| B05 | 15.25 |
| B06 | 6.27 |
| B07 | 20.63 |
| B08 | 20.12 |
| B09 | 12.37 |
| BVDT | 8.90 |
| BHTF | 16.02 |
| BOUT | 7.00 |

## Beats

### B01 · INTRO · 10.47 s · Remotion `ClaudeComposerAsk`

| At | Event |
|---|---|
| 10% | the short ask types in under 'Hi, Keya' |
| 55% | three result lines land: too many visitors at once, a queue lets a few through, it decides who goes first |
| 85% | the AI-voice disclosure is spoken while the answered composer holds |

### B02 · HOOK · 15.00 s · Manim `B02_Hook`
Left: a drawn clock whose hand reaches the top, labelled 'sale time'. Right: a plain queue panel with a progress bar under 'how far along', then 'ahead of you' with the symbol N, then a 'your turn' button; a cursor darts to it with 'fastest fingers first'. 'seen through friends' stays at the bottom. No real site, logo or person icon.

*Note:* Keya's own experience through friends (tagged in SCRIPT.md). N is a symbol, not a figure.

| At | Event |
|---|---|
| 1% | clock and empty queue panel draw in |
| 31% | the clock hand reaches the top; 'sale time' |
| 45% | 'how far along' and a progress bar |
| 62% | 'ahead of you: N' |
| 76% | the bar fills; 'your turn' |
| 89% | a cursor darts to the button; 'fastest fingers first' |

### B03 · OVERVIEW · 9.11 s · Remotion `BrutalistHesitantWriter`

*Note:* On screen only, not narrated: the typed and corrected lines from SCRIPT.md. One swap of the whole sentence. Beat must run at least 9 s; verify after render that the correction finishes typing before the cut.

| At | Event |
|---|---|
| 5% | the writer types 'The fastest click wins.' in ink |
| 25% | the whole sentence turns terracotta, pauses and is deleted |
| 45% | 'The queue decides who goes first.' types in ink in its place |
| 90% | the corrected sentence holds while the voice says 'Let's see how, step by step' |

### B04 · A MILLION AT ONCE · 12.76 s · Manim `B04_Crowd`
A drawn stadium with 'Mexico City'. 'about 1.1 million' across the top. A crowd of dots moves up to a drawn waiting-room door and packs together on 'at the same time'. 'Ticketmaster as reported by allkpop' along the bottom. No tour name, show count, photo or logo. Dots are not one per user.

*Note:* The only figure drawn is about 1.1 million. Keya confirmed the allkpop article in a browser (see FACTCHECK.md).

| At | Event |
|---|---|
| 1% | stadium draws in |
| 19% | 'Mexico City' |
| 32% | 'about 1.1 million' and a crowd of dots |
| 43% | the crowd moves to the waiting-room door |
| 65% | the crowd packs together; 'at the same time' |
| 78% | the attribution line |

### B05 · THE WAITING ROOM · 15.25 s · Manim `B05_Door`
General idea only, no company named. Dots rush a drawn website box with six open slots; 'too much traffic'. A door drops in front and the dots line up in a 'waiting room'. A few dots go through into the slots; two leave, 'spots open up', and more go in.

*Note:* Visitors are plain dots, not person icons.

| At | Event |
|---|---|
| 6% | dots rush the website box |
| 20% | 'too much traffic'; the box wiggles |
| 32% | a door drops in; dots line up in the waiting room |
| 65% | a few dots pass into the slots |
| 80% | two slots free up |
| 90% | 'spots open up' and more dots are let in |

### B06 · YOUR PLACE IN LINE · 6.27 s · Manim `B06_Cookie`
General idea only. A plain drawn browser box and a line of dots labelled 'the queue'. A 'cookie' tag appears under the browser, then 'first arrived' and 'place in queue' on it; one dot is ringed 'you'. No times or numbers.

*Note:* SIMPLIFIED, see FACTCHECK.md: the blog says arrival time and status.

| At | Event |
|---|---|
| 2% | browser box and queue |
| 29% | the cookie tag |
| 56% | 'first arrived' |
| 75% | 'place in queue'; one dot ringed |

### B07 · WHO GOES FIRST · 20.63 s · Manim `B07_LineOrRaffle`
General idea only. Left panel 'first in first out': numbered dots pass a counter in order. Right panel 'random queue': a drum of numbered dots; one is picked out of order. Then 'early: more tries', 'no guarantee', replaced by 'a fair chance'.

*Note:* Numbers on dots are arrival order only, an illustration.

| At | Event |
|---|---|
| 1% | two panels |
| 14% | numbered line and counter |
| 28% | dots pass in arrival order |
| 41% | the raffle drum |
| 55% | one dot is picked |
| 70% | 'early: more tries' |
| 79% | 'no guarantee' |
| 90% | 'a fair chance' |

### B08 · CHECKING WHO'S IN LINE · 20.12 s · Manim `B08_Membership`
'BTS presales', a drawn queue door and a plain 'ARMY Membership' card with blank number blocks. 'helps stop bots' appears with the IBTimes line, then two boxes 'Weverse email' and 'Ticketmaster email' below it. A teal link: 'must match'. It breaks: 'no match', 'cannot join'. It is restored, the blocks light up and 'tickets unlocked' appears. Names are plain text.

*Note:* SIMPLIFIED, see FACTCHECK.md: presale rules differed by region.

| At | Event |
|---|---|
| 1% | title and queue door |
| 20% | the membership card |
| 30% | 'helps stop bots' |
| 54% | the two email boxes |
| 59% | link and 'must match' |
| 74% | link breaks; 'no match' |
| 78% | 'cannot join' |
| 88% | link restored; number blocks light |
| 93% | 'tickets unlocked' |

Vertical: Stacked: 'BTS presales', the 'ARMY Membership' card with blank number blocks, and the queue door below. 'helps stop bots' shows in the middle while that line is spoken, then gives way to 'Weverse email' and 'Ticketmaster email'. A teal link: 'must match'. It breaks: 'no match', 'cannot join'. It is restored, the blocks light up and 'tickets unlocked' takes the queue row. Names are plain text.

### B09 · FASTEST FINGERS · 12.37 s · Manim `B09_SeatMap`
A drawn queue door, a dot coming through, a generic seat map under a plain stage bar. A cursor appears, seats fill, 'choose quickly'; one seat is picked. 'no extra tickets', then 'the queue decides who gets to try'. 'seen through friends' at the top.

*Note:* Keya's own experience through friends; the last two sentences are framing.

| At | Event |
|---|---|
| 1% | door and seat map |
| 8% | a dot comes through |
| 35% | a cursor appears |
| 41% | seats fill; 'choose quickly' |
| 52% | one seat is picked |
| 65% | 'no extra tickets' |
| 79% | 'the queue decides who gets to try' |

### BVDT · VERDICT · 8.90 s · Remotion `ClaudeVerdictArtifact`

| At | Event |
|---|---|
| 10% | the artifact page opens on the title |
| 40% | the heading lands: Keeping the site alive |
| 80% | the closing line lands: I think every site has to choose |

### BHTF · YOUR TURN · 16.02 s · Remotion `ClaudeComposerAsk`

*Note:* On-screen prompt is the SCRIPT.md prompt with its one comma removed; the words are unchanged. Narration keeps the script text.

| At | Event |
|---|---|
| 15% | the suggested prompt types into the composer |
| 80% | the prompt holds while the voice asks which kind of queue it might be |

### BOUT · OUTRO · 7.00 s · Remotion `LogoOutro`

| At | Event |
|---|---|
| 15% | the Humanitarians AI mark springs in |
| 60% | the @HumanitariansAI handle settles beneath it |

## Review cut checks

| Check | Landscape | Vertical |
|---|---|---|
| Gates A, W, B (7 Manim scenes) and L | pass | pass |
| Gate V on the compiled cut (24 frames) | pass | pass |
| Gate T, full, with pixel checks | pass | pass |

Gate SHAPE is not applicable. One advisory on both: the verdict narration reads its card.

## Final masters

| Format | Submission file | Size and length | SHA-256 |
|---|---|---|---|
| 16:9 | `week-8/landscape/TicketQueue_KeyaG.mp4` | 3840×2160, 154.08 s | `2fef4330e5e477de884ac1fa78bc358254d6d34938c96b536339aa43978e94e4` |
| 9:16 | `week-8/vertical/TicketQueue_KeyaG.mp4` | 2160×3840, 154.08 s | `bca33210947e072d77d248e96db59c19cc56b11706cf1ad1bd26d22a9ae8a5a1` |

The first vertical export was refused by Gate V: the verdict card filled 54% of the safe area (minimum 55%). The review cut
had passed because faint card-shadow pixels sit right at the detection threshold. The vertical heading "Keeping the site
alive" now breaks onto two lines (same words), and both the review cut and the final pass.

## Not yet done

- Your look at the two-line vertical verdict heading.
- Drive upload and links in README.

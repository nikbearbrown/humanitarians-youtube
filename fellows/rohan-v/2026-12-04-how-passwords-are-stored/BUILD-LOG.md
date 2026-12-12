# BUILD-LOG — "How Passwords Are Stored"

What broke, what it cost, and what changed because of it. Built 3–4 Dec 2026 for the week of 30 Nov–4 Dec (dated
2026-12-04, on time), alongside this week's vinyl records reel. Rohan V. asked for variety this week, audio topics
included, picked this topic, asked for HyperFrames + three.js again, and asked to skip the slides for now. Hours:
20 for the week (Rohan's own figure, given 2026-12-03). B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the
channel's Remotion cards.

## 1 — Evidence: a pretend site, stored two ways, attacked three

Defensive and educational: `passwords.py` invents everything it attacks. A made-up site has 1,000 made-up accounts
(seed 20261204). Each account either picks a word + suffix pattern from a built-in list of 1,296 (52 everyday words
× 12 suffixes × lower-case or capitalised), weighted by a popularity curve (a few patterns very common, most rare:
weight 1/rank^0.9), or, with probability 12%, gets 16 random characters from 62 letters and digits and 11 symbols,
as a password manager would make. The run got 877 pattern accounts and 123 random ones. The site is stored as
unsalted SHA-256 and as salted SHA-256 (16 random bytes per account); one account's record is also made with
PBKDF2-HMAC-SHA256 × 600,000, and logging in is checked against it. Speeds are timed on this laptop, one CPU core,
Python's `hashlib` (2 s loops for MD5 and SHA-256, 3 calls for PBKDF2 and scrypt). The attacker's list is the same
1,296 patterns, tried in order. NumPy for the random draws; no cracking tool, no real list, no breach data.

What the run measured (`evidence/run.log`):

- **Speeds**: MD5 887,976 guesses a second; SHA-256 870,589; PBKDF2-HMAC-SHA256 × 600,000 2.24; scrypt (N=2^17,
  r=8, 128 MiB) 2.15. The slow hash is 389,341 times slower than SHA-256.
- **Unsalted**: 516 distinct fingerprints for 1,000 accounts; 611 accounts (61.1%) share one with someone; the
  biggest group is 82 accounts with one fingerprint.
- **Salted**: 1,000 distinct fingerprints; 0 accounts sharing one.
- **One character**: maple2019 → maple2018 flips 127 of 256 fingerprint bits. Logging in: right password True, one
  letter off False.
- **The attack**: unsalted SHA-256, 877 of 1,000 cracked in 2 ms (1,296 hashes: one pass covers everybody); salted
  SHA-256, 877 cracked in 705 ms (681,480 hashes: every account needs its own pass); salted PBKDF2, the same 681,480
  guesses at 2.24 a second would take 3.5 days on this laptop (projected, not run); the 123 random passwords were
  never cracked by the list.
- **Length** (on screen in B06, not spoken): the time to try every random password of a shape at the laptop's
  SHA-256 speed: 8 lowercase 2.8 days, 8 from the whole keyboard 241 years, 12 lowercase 3,473 years, 16 lowercase
  1,587,169,031 years.

What the run can and can't show, and what that changed (FACTCHECK):

- **The 100% is by construction.** Every pattern password was drawn from the attacker's own list, so every pattern
  account was always going to fall, and no random one could. The narration now says the list is "the same ones my
  pretend users chose from", and that the random passwords "weren't on the list".
- **The 3.5 days is a projection.** The slow salted attack was never run; it is the salted attack's guess count
  divided by the measured PBKDF2 rate (681,480 ÷ 2.236 = 304,768 s = 3.53 days). The narration now says "would
  take".
- **The laptop is not an attacker.** One core in Python is far slower than one graphics card (FACTCHECK's
  arithmetic, MED: about 25,000 times for SHA-256; the 3.5 days would be about a minute). "On my laptop" stays in
  B04 and B05, and the lesson the video leans on is the ratio.
- **The sharing is the model's.** The 61.1%, the 82-account group and 877/123 are set by the popularity curve, the
  list size and the 12% random share; the video says "on my pretend site".
- **Bits, not hex.** 127 of 256 bits flip, but 60 of the 64 hex characters a viewer would see change; B01 now says
  "the whole fingerprint looks different: about half of its bits flip".
- **Not repeatable to the digit.** The accounts are seeded, so the counts repeat; the timings, the salts and the
  stored record come from the clock and the operating system's randomness and change on every run.

## 2 — Script

Nine beats, authored by `author_sheet.py` (with `week-15/_kit/author.py`) into `beat_sheet.json` and `cues.json`;
later edits went into the sheet. Every spoken number is the run's (B00–B05) or from
`week-15/_research/facts-passwords.md` (OWASP's 600,000; 2012; fifteen characters). The measured numbers are
framed as the pretend site's or the laptop's ("on my pretend site", "my laptop", "my thousand accounts", "my
pretend users"). Organisations are named (OWASP, LinkedIn,
US government guidance); no person is (fellows-repo rule). The name is spelled phonetically in the narration,
"Row-Haan"; "Rohan V." on screen. The title is plain: "How Passwords Are Stored"; the slug is
`passwords-explainer` and the handoff name `Passwords_RohanV`.

The fact-check pass (an independent Claude agent, against the fact sheet, `passwords.py` and `evidence/`, plus two
CISA pages for the advice card; FACTCHECK) held six claims; all six were re-worded as proposed and are now
CORRECTED. GATE F (`factcheck_check.py`) is clean.

- **B01.** "and half the fingerprint changes" → "and the whole fingerprint looks different: about half of its bits
  flip". The `half` cue was re-anchored ("about half").
- **B02.** "Crack one, and you've cracked them all" → "Crack one, and you've cracked every account that shares it".
- **B05.** "Now an attacker with a list of thirteen hundred common patterns" → "Now an attacker with a list of
  thirteen hundred patterns, the same ones my pretend users chose from."
- **B05.** "With salt and a slow hash, about three and a half days, on my laptop" → "With salt and a slow hash, the
  same guesses would take about three and a half days on my laptop."
- **B05.** "The random sixteen-character passwords never fell" → "The random sixteen-character passwords weren't on
  the list, so none of them fell."
- **B07 (on screen only).** Lede "Long, unique, and backed up." → "Long, unique, plus a second step."

## 3 — Audio and the word clock

- **Narration**: Kokoro `af_bella`, nine beats, 365 words, all aligned by `align.py` with 0 fallbacks
  (`_audio.log`). Nine beats, 131.91 s in all; B05 is the longest at 22.85 s.
- **Two cue anchors not found.** The first `sync_cues.py` pass left two of the 45 anchors unresolved: B05's "The
  random sixteen" (the aligner writes "sixteen-character" as one word) and B06's "LinkedIn" (written
  "LinkedIn's"). In `cues.json` (and `author_sheet.py`) the first was cut to "The random" and the second moved to
  "twenty twelve", the words just before it; `sync_cues.py` was run again, and all 45 cues now resolve
  (`beat_sheet.json`).
- `run_audio.sh` writes `props.durationSeconds` into every beat, so each scene plays on its measured clock.

## 4 — HyperFrames + three.js build

Rohan asked for HyperFrames with three.js again. three.js 0.187.0 (MIT; the version approved in week 12) is
vendored in `week-15/_vendor` and ships inside this folder as `hyperframes/assets/three.module.min.js` and
`three.core.min.js`, with its licence as `three-LICENSE.txt`.

- **One composition per beat and aspect**: `hyperframes/B0x-l.html` (3840×2160) and `B0x-v.html` (2160×3840),
  written by `build_hf.py` with the shared week kit (`week-15/_kit/`: `hfkit.py`, `hfparts.py`, `kit3.js`,
  `author.py`, `add_qc.py`, `inkfloor.py`, `vertical_strings.py`, all carried over unchanged from week 14);
  `build_hf.py` copies `kit3.js` into `hyperframes/assets/` only when it has changed (file times drive re-renders).
  Each page has a WebGL canvas drawn by `hyperframes/scenes/B0x.js` through `assets/kit3.js` and this reel's
  `scenes/_pw.js` (stage, account field, group colours, camera), and an HTML HUD revealed by a paused GSAP timeline
  on the beat's word-clock cues.
- **Seek-safe**: every three.js frame is drawn from timeline time alone: no clocks, no `requestAnimationFrame`,
  seeded randomness only.
- **The field had to be rebuilt to be drawn.** `evidence/scene.json` holds only a 40-account sample and the top 12
  fingerprint groups, which is not enough to draw 1,000 tiles coloured by fingerprint. `build_hf.py` re-derives all
  1,000 accounts with `passwords.py`'s own `make_users` and seed 20261204, hashes them, and asserts the counts
  against `results.json` (1,000 accounts, 516 distinct, 611 shared, 877 on the list) before writing a page; it also
  checks that maple2019's and maple2018's fingerprints from `results.json` differ in exactly 127 bits. Only each
  account's group size, group rank, on-list flag and kind go into the pages; no account's password is written into
  them.
- **Design decisions**: "the vault at night" (blue-black); the accounts are tiles, never people; fingerprint blue,
  salt peach, slow hash violet, cracked red and safe mint throughout, in 3D and in the HUD. B04's coil is drawn,
  not to scale; its ratio is the run's. B05's third sweep (the slow hash) barely starts before the beat ends, since
  it stands for 3.5 days.
- **Data**: every HUD number comes from `evidence/results.json`.
- Rendered by `build_hf.py --render` (or `week-15/render_hf.sh`) into `media/B0x.mp4` (16:9) and
  `pantry/B0x-916.mp4` (9:16), where the Brutalist compiler picks them up like any beat clip. Temporary frames go to
  `D:/Rohan/Claude/HyperFrames/tmp`, never C:.

## 5 — Snapshot review fixes

Snapshots of every beat in both aspects (`_snap/`, `../snap.sh`) were looked at before the 4K renders. What they
found, and the fix:

- **The field was cropped in landscape.** The 1,000-tile field ran into the stage's soft mask at the edges. The
  shared camera (`_pw.js` `orbit`) now stands back ×1.22 in landscape (×0.92 on the phone).
- **Phone B01: the login line and the bit count.** "LOGGING IN" ran outside its panel, and the bits-flipped number
  sat past the safe band. The wrong-password label is now "WRONG · NO", and the "127 OF 256 BITS FLIPPED" count sits
  inside the "ONE CHARACTER CHANGED" panel.
- **B04's counter had not finished.** At the 97% sample "389,341× SLOWER THAN SHA-256" was still counting. It now
  starts earlier and counts faster, finishing before the beat ends.
- **B06's towers had no labels.** Each of the four towers now carries a label that tracks it ("8 LOWERCASE", "8 ANY
  KEY", "12 LOWERCASE", "16 LOWERCASE").
  On the QC sheet of the first finals, those one-line labels ran into each other (the phone worst). They now sit on
  two lines (the length above, "LOWERCASE" or "ANY KEY" below), pinned under each tower's front edge, and on the
  phone the towers stand further apart (2.5 units, not 1.6) with a smaller label; landscape spacing went from 1.6 to
  1.85. The scene also sets the camera before placing the labels, so each frame's labels use that frame's view.
- **Phone text too long.** B02, B05 and B06 labels were trimmed for the phone ("DIFFERENT FINGERPRINTS", "SHARE ONE
  WITH SOMEONE", "PATTERNS ON THE ATTACKER'S LIST", "123 RANDOM ONES · NONE FELL", "LINKEDIN, STOLEN", "US GUIDANCE",
  "TRY ALL · SHA-256 · MY LAPTOP"). B05's column was still 0.003 of the frame's height too low, so its row padding was
  tightened on the phone.
- **B03's close-up missed.** On "beside" the camera closes in on the one stored account (user0000) and its salt; it
  was aimed off the tile, and now aims at that tile's own position.

The phone layout follows Rohan's rule from week 11: no overlapping panels or text on the phone; if it doesn't fit,
remove text from the bottom and use the room to space the panels.

## 6 — Renders and gates

All six body beats are rendered with HyperFrames 0.8.43 (`hfkit.render`: `-q delivery --workers 2`, frame cache on
D:): `media/B0x.mp4` at 3840×2160 and `pantry/B0x-916.mp4` at 2160×3840. B00, B07 and B08 are the Remotion cards
in both aspects. The clip gate's exemption list was extended for this reel's six composition names as for week 14
(added locally, not pushed). GATE F is clean; Gate V and GATE T run on the finals.

## Finals (filled after ./art final)

**Fixes found by Gate V on the finals and by the clip pre-check (each re-rendered):**
- B03, both cuts: the clip pre-check found the HUD region empty at 50% of the beat; the salted-record panel now
  appears 0.5 s after "every".
- B06 phone: the lessons column fills on its cues (LinkedIn card on "LinkedIn", length panel on "length", guidance
  card on "fifteen"), so at 50% only the first card is up (fill 55%, flagged as underfill; 84% by 85%). It is
  declared sparse by design, with that reason; the contrast-region checks are not waived and pass.
- B06, both cuts: the first finals passed every gate, but their QC sheets showed the four tower labels running into
  each other (on the phone they overlapped outright). The labels were rebuilt on two lines and pinned under each
  tower (see §5), B06 was re-rendered in both aspects and both finals were run again.
- **Stale phone clips.** `./art vertical` copies the pantry clips into `vertical/media/` once, when it builds the
  phone sheet; a pantry clip re-rendered later is not copied again. The QR phone final was the first to be refused
  for it: Gate V reported the B03 and B05 problems that had already been fixed, because `vertical/media/` still held
  the 18:08 and 18:23 clips. Every pantry clip of the four reels was then compared byte for byte with its
  `vertical/media/` copy; the five that differed (QR B03 and B05, MIDI B02, passwords B03, vinyl B01) were copied
  across, their prepared `vertical/clips/` copies deleted, and the phone finals run again. Landscape clips are
  written straight into `media/`, so they were not affected.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `passwords-explainer.mp4` | 98.5 MB | 132.12 s | `3816a0a5c67820a68b9a6a086a215e1177d5c25a592a51de67321da03fea9e29` | ready, 2026-12-04 04:23 UTC |
| 9:16 | `vertical/passwords-explainer-vertical.mp4` | 81.4 MB | 132.12 s | `5e9396f76f2ffcff533cf5dd9c51cf5c59e748c1288662da3979867a849e1b46` | ready, 2026-12-04 04:29 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`), with title + HUD contrast regions declared on B01–B06; phone B06 is declared sparse by design (`qc.sparse_by_design`, reason in the beat sheet). QC sheets (one frame per beat at 85%
of the beat): [`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).

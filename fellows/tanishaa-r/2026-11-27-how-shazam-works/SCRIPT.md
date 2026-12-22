# How Shazam Finds a Song (script draft for approval, v1)

**Fellow:** Tanishaa · **Channel:** @HumanitariansAI · **Narrator:** Bella (Kokoro `af_bella`, an AI voice; disclosed on screen and aloud)
**Target length:** about 2½ minutes (about 400 spoken words) · **Exports:** 16:9 at 3840×2160, plus a native 9:16 at 2160×3840
**Audience:** students new to the topic.
**Hook:** in a loud café, your phone names a song from a few seconds of sound. It doesn't recognise the song by ear. It matches a fingerprint.
**Sync rules (from your earlier notes):**
- Every on-screen phrase uses Bella's own words and appears as she says it.
- Each scene shows its layout faintly from her first word, so the screen is never empty.
- No self-typing text.
**Logo note:** the toolkit has no Shazam logo. Shazam is named only in speech and on screen as the topic, with the Apple mark (Apple owns Shazam) on the hook beat.

Each beat lists what's **on screen** first, then what Bella **says**. **Bold** on-screen words are the exact words she says when they appear.

---

### B00 · Cold open: the ask (~12 s)
**On screen:**
- The Claude app with the greeting "Hi, Tanishaa".
- The composer shows *"How does Shazam name a song from a few seconds in a noisy café?"*, and the first lines of the answer appear.
- A label reads "AI narration: Bella".

**Says:** "Hi, I am Tanishaa, and this video is about how Shazam finds a song. The voice you're hearing is Bella, an AI narrator reading a script Claude drafted and I approved."

### B01 · The hook (~12 s)
**On screen:** a phone listening, with the Apple mark and "Shazam". Two key points appear on their words: **names the song** · **matching a fingerprint**.
**Says:** "You hold your phone up in a noisy café, and a few seconds later it names the song. It isn't listening the way you do. It's matching a fingerprint."

### B02 · Sound as a picture (~14 s)
**On screen:** a real spectrogram of four seconds of "Ode to Joy" from `demo/fingerprint_demo.py`. Axis labels appear on their words: **time →** and **pitch ↑**, then **brighter means louder**.
**Says:** "First, it turns sound into a picture called a spectrogram. Time runs left to right, pitch runs bottom to top, and brighter means louder."

### B03 · Keep only the peaks (~15 s)
**On screen:** the spectrogram fades away, and only its strongest points stay as dots (the demo's real peaks). Labels appear: **the loudest points** · **constellation map**.
**Says:** "Then it throws almost all of that away. It keeps only the loudest points, a few each second, like stars in the sky. Shazam's inventor called this a constellation map."

### B04 · Pairs become codes (~15 s)
**On screen:** two dots get joined by a line. A code card fills in as Bella names each part: **the first pitch** · **the second pitch** · **the time between them**. Then: **the fingerprint**.
**Says:** "One star alone is too common, so it pairs them up. Each pair becomes a short code: the first pitch, the second pitch, and the time between them. Thousands of these codes are the fingerprint."

### B05 · Why noise doesn't ruin it (~11 s)
**On screen:** the same dots with grey noise sprinkled over them. Most dots survive, outlined. Key point: **the loudest notes stay loudest**.
**Says:** "Café chatter adds sound everywhere, but the loudest notes in the music usually stay the loudest. So many of the same stars survive."

### B06 · Matching means lining up (~16 s)
**On screen:** hits from the clip get sorted by song. The wrong songs show a few scattered bars. The right song shows one tall bar (the demo's real offset histogram). Labels: **land at random times** · **line up at the same moment**.
**Says:** "To search, it looks up every code from your clip. Hits on the wrong songs land at random times. Hits on the right song line up at the same moment, and that tall line is the answer."

### B07 · Worked example, run for real (~17 s)
**On screen:** real output.
- **Four tunes** go in, then **sixteen hundred codes**.
- A **four-second clip** of Ode to Joy.
- **119 hits lined up**, against **next best: 3**.

**Says:** "I built a tiny version. Four public-domain tunes went in, about sixteen hundred codes. A four-second clip of Ode to Joy got a hundred nineteen hits that lined up. The next best song got three."

### B08 · The noise test (~19 s)
**On screen:** three result rows appear in turn.
- **noise as loud as the music**: Ode to Joy, 38 to 4.
- **noise louder than the music**: 26 to 1.
- **a tune that wasn't in the database**: 2 hits, **no match**.

**Says:** "Then I buried the clip in noise as loud as the music. Still Ode to Joy, thirty-eight to four. With noise louder than the music, twenty-six to one. And a tune that wasn't in the database got just two hits, so the answer was no match."

### B09 · The limit (~15 s)
**On screen:** "Ode to Joy, played higher and faster" → **4 hits** → **no match**. Key point: **one exact recording**.
**Says:** "That's also its limit. It matches one exact recording. When I played the same tune higher and faster, like a cover, it got four hits and no match. Humming won't work either."

### B10 · Verdict (~10 s)
**On screen:** a Claude-style card titled "How Shazam Finds a Song". Three lines appear, each on its words:
1. Sound becomes a picture.
2. Keep only the loudest points.
3. Matches line up in time.

**Says:** "Three things to keep. Sound becomes a picture. Keep only the loudest points. And the right matches line up in time."

### B11 · Your turn (~15 s)
**On screen:** "Your turn." The prompt is shown whole in a "paste into Claude" card, with no self-typing. Three steps appear as Bella names them: **1. a song you know** · **2. draw its spectrogram** · **3. quiz me on noise**.
> *"Act as my tutor. Pick a song I know and describe what its spectrogram would look like. Then quiz me on why an audio fingerprint still works in a noisy room."*

**Says:** "Your turn. Ask Claude to pick a song you know and describe what its spectrogram would look like. Then have it quiz you on noise."

### B12 · Outro (~4 s)
**On screen:** "Finding Songs." in serif with a terracotta period, and @HumanitariansAI below. It's short enough to fit on one line.
**Says:** "How Shazam finds a song. At Humanitarians AI."

---

## Fact-check notes
**Real results** (`demo/fingerprint_demo.py`, output in `demo/fingerprint_output.json`):
- Four tunes, made in code (Twinkle Twinkle, Ode to Joy, Frère Jacques, Row Your Boat), each in its own key, tempo and timbre. Together they make 1,631 codes.
- Query: a 4 s clip of Ode to Joy, starting at 5.28 s.
  - Clean: 119 hits line up, against 3 for the next best.
  - White noise at SNR 0 dB: 38 to 4.
  - White noise at SNR −6 dB: 26 to 1.
  - Mary Had a Little Lamb (not in the database): 2 hits, no match.
  - Ode to Joy 3 semitones higher and faster: 4 hits, no match.
- The decision rule is mine: at least 10 lined-up hits, and 3× the runner-up.

**Sources to confirm before the build:**
- Avery Wang (Shazam), *An Industrial-Strength Audio Search Algorithm* (ISMIR 2003). It covers:
  - spectrogram peaks, the "constellation map"
  - hashes made from peak pairs (freq 1, freq 2, time difference)
  - matches found as a diagonal or a histogram peak of time offsets
  - robustness to noise
  - matching a specific recording, not a live performance
- Apple completed its purchase of Shazam in 2018.

**Simplifications:**
- The tunes are synthesized, not real recordings.
- Shazam's real system uses far bigger tables and its own peak and hash settings.
- Ode to Joy repeats its first half, so the video doesn't claim *where* in the song the clip came from.
- "Humming won't work either" is about fingerprinting. Hum-to-search features use a different method.

---

## Changes after approval (2026-12-12)
- **B03:** "Shazam's inventor called this a constellation map" became **"Shazam's own paper calls this a constellation map."** The paper (Wang 2003) uses the term, but no source calls Wang the inventor.
- **B06:** "and that tall line is the answer" became **"and that line is the answer"**. The screen shows the demo's real hits as dots on a line.
- **On screen:** "Shazam" appears in text with the Apple mark (no Shazam logo in the toolkit). "owned by Apple" was dropped because Bella doesn't say it.

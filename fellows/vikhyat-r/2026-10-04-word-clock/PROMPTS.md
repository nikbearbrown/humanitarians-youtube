# PROMPTS — hai-word-clock

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “how do the pictures line up with the voice?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** script → Kokoro (82M, Apache-2.0, local) → one MP3 per beat
- **Cues:** “It starts” → title: 1 · the voice; a script page; “Kokoro” → the script feeds a model box: Kokoro; “eighty two million” → caption: 82M parameters · open weights · runs locally; “one audio file” → a stack of waveform strips, one per beat; “the clock” → a clock badge lands on the strips
- **9:16:** script, model and waveforms stack top to bottom

## B02

- **Shows:** beat ≠ word: a scene stretched ×1.5 drifts off its words
- **Cues:** “But a beat's” → a beat bar with word ticks above it; a shorter scene bar below; “stretches it” → the scene bar stretches to the beat's length; “one and a half” → label: ×1.5; “out of time” → the scene's event ticks slide off the word ticks, marked red
- **9:16:** bars stacked; ticks above and below

## B03

- **Shows:** MP3 → faster-whisper → a start time for every word · Whisper: 680,000 h
- **Cues:** “So the system” → a waveform feeds back into a model box: faster-whisper; “every word starts” → word ticks appear under the waveform, each with a time; “reimplementation” → caption: reimplementation of Whisper (CTranslate2); “six hundred and eighty” → a counter: 680,000 hours
- **9:16:** flow runs downward

## B04

- **Shows:** script (known) aligned onto transcript (timed); missing words interpolated
- **Cues:** “Speech recognition makes” → a transcript row with timings; “misspelled” → one transcript word is wrong: ArtVark for Aardvark, marked red; “already known” → the script row appears above it, correct; “lines the script up” → links join each script word to its transcript match; “interpolating” → a missed word gets a dashed time between its neighbours
- **9:16:** script row above transcript row, both wrapping to two lines

## B05

- **Shows:** word → frame table · 24 fps
- **Cues:** “The result” → a table: word | frame; “every word” → rows fill in; “twenty four frames” → a frame ruler at 24 fps under the table
- **9:16:** table narrower, ruler beneath

## B06

- **Shows:** ask the clock → hold → play on the word
- **Cues:** “Each animation” → a timeline with spoken words marked; “asks the clock” → a query arrow from a scene marker to its word; “holds until” → a hold bar grows up to the word's tick; “only then plays” → a box appears exactly on the tick; “when the voice says it” → the word and the box highlight together
- **9:16:** timeline vertical

## B07

- **Shows:** scene + pad = beat, to the frame · nothing to stretch
- **Cues:** “Finally” → a scene bar just short of its beat bar; “pads itself” → a hatched pad extends the scene to the beat; “whole frame” → a frame grid; the end snaps to a frame line; “nothing left to stretch” → label: ×1.0
- **9:16:** bars stacked

## B08

- **Shows:** scheduled vs actual · 198 cues · 0 frames late
- **Cues:** “And it's checked” → a log card; “when it did” → two columns: scheduled | actual; “one hundred and ninety eight” → a counter climbs to 198; “not one late” → result: 0 frames late
- **9:16:** log above, counter below

## B09

- **Shows:** the voice starts · the screen stays empty for up to 2 s · caught by looking
- **Cues:** “It didn't catch” → a timeline: voice track and picture track; “empty” → the picture track's first 2 s shade empty; “halfway into” → the anchor word marked mid-sentence; “Looking at” → a frame strip with an eye icon; the gap is circled
- **9:16:** tracks stacked

## B10

- **Shows:** voice → words timed → pictures · sync is a measurement
- **Cues:** “So the order” → three steps in a row: voice · words timed · pictures; “a setting” → “a setting” greys out, with a cross beside it; “a measurement” → “a measurement” appears with a ruler
- **9:16:** steps stacked

## B11

- **Shows:** The Word Clock. · @HumanitariansAI · Narration: AI voice
- **9:16:** portrait outro card

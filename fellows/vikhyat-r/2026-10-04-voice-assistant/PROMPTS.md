# PROMPTS — hai-voice-assistant

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “how does a voice assistant answer so fast?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** 10 languages · overlap avoided · most common gap < 200 ms
- **Cues:** “In ordinary conversation” → two speakers' turns on a timeline, with a gap between them; “ten languages” → ten small timelines, one per language; “talking over” → an overlap region, crossed out; “a fifth of a second” → a bracket on the gap: ≈ 200 ms
- **9:16:** timelines stacked

## B02

- **Shows:** end-of-turn detection → speech-to-text → language model → text-to-speech
- **Cues:** “The classic assistant” → four empty boxes in a row, linked; “stopped talking” → box 1: end of turn; “speech into text” → box 2: speech → text; “writes a reply” → box 3: language model; “back into speech” → box 4: text → speech
- **9:16:** the four boxes stack top to bottom

## B03

- **Shows:** pause or end? · default wait 0.55 s vs human gap ≈ 0.2 s
- **Cues:** “Deciding you've finished” → a speech waveform with two pauses; “just a breath” → the short pause is labelled: a breath?; “zero point five five” → a bar: 0.55 s of silence before deciding; “typical human gap” → a shorter bar beside it: ≈ 0.2 s
- **9:16:** waveform on top, bars beneath

## B04

- **Shows:** delays stack · ChatGPT Voice Mode before GPT-4o: 2.8 s (GPT-3.5), 5.4 s (GPT-4)
- **Cues:** “Then each stage” → delay blocks stack end to end; “three models” → three boxes: speech → text, text model, text → speech; “two point eight” → a bar: 2.8 s; “five point four” → a longer bar: 5.4 s, beside a sliver for the human gap
- **9:16:** bars horizontal, stacked

## B05

- **Shows:** text streams into speech · first words play before the last are written
- **Cues:** “Pipelines win” → the language model box and the speech box, side by side; “starts speaking” → a waveform begins while text chunks still arrive; “the last ones exist” → the final chunks are still grey, unwritten
- **9:16:** model above speech

## B06

- **Shows:** speech → text drops emotion, laughter, hesitation
- **Cues:** “The bigger problem” → a speech wave flows into a text box; “the emotion” → chips fall away: emotion · laughter · hesitation; “only ever reads” → the model box receives plain words only
- **9:16:** flow downward

## B07

- **Shows:** audio → one model (GPT-4o) → audio · 320 ms average
- **Cues:** “Newer models” → audio in → one model → audio out; “end to end” → the four old boxes collapse into the one; “three hundred and twenty” → a bar: 320 ms, beside ≈ 200 ms for people; “similar to a person” → the two bars bracketed together
- **9:16:** flow downward; bars beneath

## B08

- **Shows:** Moshi (Kyutai, 2024) · full duplex: listening and speaking at once · 200 ms in practice
- **Cues:** “Some go further” → two parallel tracks: you · model; “at the same time” → both tracks active at once; “two hundred milliseconds” → label: 200 ms in practice
- **9:16:** tracks stacked

## B09

- **Shows:** pipeline: swappable · inspectable · leaves a transcript
- **Cues:** “Speed isn't everything” → the four-box pipeline returns; “swapped” → one box slides out and a new one slides in; “inspected” → a magnifier over a box; “a record” → a transcript page drops out of the middle
- **9:16:** boxes stacked

## B10

- **Shows:** the budget: ≈ 200 ms
- **Cues:** “So when an assistant” → a stopwatch; “racing a budget” → a pipeline bar racing toward a line; “about a fifth” → the line: ≈ 200 ms
- **9:16:** stopwatch above the race

## B11

- **Shows:** Two Hundred Milliseconds. · @HumanitariansAI · Narration: AI voice
- **9:16:** portrait outro card

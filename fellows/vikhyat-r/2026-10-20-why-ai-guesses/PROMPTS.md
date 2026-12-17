# PROMPTS — hai-why-ai-guesses

Per-beat record; the cue-by-cue version is `SCRIPT.md`.

## B00

- **Shows:** Composer: “why does AI make things up instead of saying it doesn't know?”
- **9:16:** ClaudeComposerAsk916 — same props

## B01

- **Shows:** a test question · right +1 · wrong 0 · blank 0
- **Cues:** “Picture a multiple” → a question with four options; “right answer earns” → right: +1; “wrong answer earns” → wrong: 0; “leaving it” → blank: 0
- **9:16:** the scoring rows stack under the question

## B02

- **Shows:** guess vs blank · four options → expected 0.25 vs 0
- **Cues:** “So when you're” → two columns: guess, blank; “four options” → four options, one picked at random; “a quarter of” → guess: 0.25 points on average; “A blank never” → blank: 0
- **9:16:** the two bars stack

## B03

- **Shows:** 10 leaderboard tests · 9 give no credit for “I don't know” · 1 partial (WildBench)
- **Cues:** “Language models are” → the title; “ten of the” → ten test names; “Nine give no” → nine crossed: no credit; one: partial credit
- **9:16:** the list is one column

## B04

- **Shows:** model → score · right guesses add · wrong guesses cost nothing
- **Cues:** “So models are” → a model and its score; “raises the score” → right guesses push the score up; “costs nothing” → wrong guesses: the score doesn't move
- **9:16:** stacked

## B05

- **Shows:** SimpleQA · o4-mini: right 24% · wrong 75% · “I don't know” 1%
- **Cues:** “Here's what that” → an empty bar and its key; “answered almost every” → “I don't know”: 1%; “twenty-four percent” → right: 24%; “seventy-five percent” → wrong: 75%
- **9:16:** bar narrower

## B06

- **Shows:** gpt-5-thinking-mini: “I don't know” 52% · right 22% · wrong 26%
- **Cues:** “A newer model” → a second bar under the first; “more than half” → “I don't know”: 52%; “twenty-two percent” → right: 22%; “twenty-six percent” → wrong: 26%
- **9:16:** the two bars stack

## B07

- **Shows:** by accuracy: 24 vs 22 → the guesser first · by errors: 75 vs 26 (2.9×)
- **Cues:** “Rank them by” → two ways to rank the same two models; “on top” → accuracy: the guesser first; “Count the wrong” → wrong answers: 75 vs 26; “three times as” → 2.9× as many
- **9:16:** two small tables stack

## B08

- **Shows:** 20 birthdays · 4 seen once → at least 20% wrong
- **Cues:** “Part of it” → twenty birthday cards, each with how often it was seen; “seen only once” → four were seen only once; “at least a fifth” → those four: likely wrong · ≥ 20%
- **9:16:** the grid is 4 × 5

## B09

- **Shows:** new rule: right +1 · wrong −9 · “I don't know” 0 → answer only above 90% sure
- **Cues:** “The authors' fix” → a new scoring card; “ninety percent sure” → the bar to clear: 90%; “costs nine points” → wrong: −9; “costs nothing” → “I don't know”: 0
- **9:16:** stacked

## B10

- **Shows:** expected points vs confidence: below 90%, “I don't know” wins
- **Cues:** “Then confident guessing” → expected points of answering, by confidence; “a sensible answer” → below 90%: “I don't know” scores more; “So when an” → the closing line; “knowing when to” → “knowing when to stop” underlined
- **9:16:** chart narrower

## B11

- **Shows:** Why AI Guesses. · @HumanitariansAI · Narration: AI voice (Kokoro am_onyx)
- **9:16:** title on two lines

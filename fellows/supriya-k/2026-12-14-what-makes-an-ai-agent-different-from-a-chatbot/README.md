# Week 20: What Makes an AI Agent Different from a Chatbot

**Date:** 2026-12-14

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot.mp4 (16:9) | 181f7e44ca023fccd7c1d5249888e210baf9bb4e8b57693c6e7aafb9e6e31a65 |
| 2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot-vertical.mp4 (9:16) | ced7b6589a72df2bf6877e6af574cf4f70d2b2df921ed2fa3e8efaeddb1b3f6c |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: the same local llama3.2 model asked once with no tools, the same
model wrapped in a minimal agent loop with one calculator tool through
Ollama's own tool-calling API, the first stricter calculator that choked
on a dollar sign, the model calling the calculator for "What is the
capital of France?", a two-step question with a bike purchase, and
ten-run reliability tallies for both questions with their per-run logs),
PLAN.md, PEDAGOGY.md (signed), FACTCHECK.md, NARRATION-SCRIPT.md,
FRICTIONAL.md.

What makes an AI agent different from a chatbot: the same model, wrapped
in a loop. One question -- "If I save $23.75 every week for 47 weeks, how
much will I have saved?" (true answer $1,116.25). Asked once, llama3.2
picks the right method and writes $1,118.25; across ten runs it is right
0 times, with ten wrong answers scattered from $1,113.25 to $1,122.25.
Given a calculator tool and a loop -- the model asks for a tool, our code
runs it, the real result goes back, the model decides again -- the same
model calls calculator("$23.75 * 47"), gets 1116.25, and answers
$1,116.25: right 10 times out of 10. The model never runs the calculator
itself; it can only ask. The honest limit: on a two-step question (add a
$389.99 bike), the tool returned the right 726.26 and the model ignored
it, did the sums itself and wrote $728.26 -- this small 3-billion-
parameter model got it right twice in ten. Every claim is checked
against its source (the ReAct paper, Anthropic's "Building effective
agents", Ollama's docs), and every demo actually runs -- verified
deterministic and reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))

# SHOTLIST — DQN: How One AI Learned to Play Atari

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` at speed 1.25 · @HumanitariansAI · 60.000 s.
Every number from our run comes from `evidence/dqn_toy.py` via the generated `runtime/remotion/src/dqnData.ts`. Games are drawn natively: no Atari screenshots, no game logos.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · ask · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "One AI learned Atari from the rules alone." → "pixels" |
| B02 | HOOK | DqTunnel | drawn brick wall: ball digs up the left column, gets behind the wall, clears bricks from behind · 3 numbered steps · "nobody taught it this" |
| B03 | SETUP | DqInputs | paper card (Mnih et al. · DeepMind · arXiv · 2013) · pixels / score / buttons cards · "the rules", "hints" struck out |
| B04 | FRAMEWORK | DqQValues | Q-learning + neural network = DQN · our game's screen → network → LEFT 0.78 / STAY 0.31 / RIGHT 0.14 (our run) |
| B05 | WORKED EXAMPLE | DqTrial | our run: balls caught per game rising, random-move rate 100% → 5%, random 1.3 vs trained 9.6 of 10, LEFT worth 0.78 three moves before the point |
| B06 | MECHANISM | DqTricks | replay grid (5,000 moments, random 32 light up) · learner line vs frozen copy stepping every 250 steps |
| B07 | EVIDENCE | DqResult | Nature 2015 paper card · 49 tiles, 29 light (≥ 75% of a human tester) · Hassabis tunnel card (paraphrase) |
| B08 | FALSIFIABILITY | DqSparse | drawn level: start, ladders, key far away; random moves stay near the start · Montezuma's Revenge: DQN 0 vs human tester 4,367 |
| B09 | CLOSE | DqClose | one learner → six drawn game glyphs → AlphaGo 2016 (drawn Go board) |
| B10 | YOUR TURN | ClaudeComposerAsk | prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · title · Subscribe · "Narrated by an AI voice." |

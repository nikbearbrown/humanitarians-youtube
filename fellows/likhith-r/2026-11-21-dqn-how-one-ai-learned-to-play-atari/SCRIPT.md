# SCRIPT — DQN: How One AI Learned to Play Atari

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about DQN, the AI that learned to play Atari.

**B01 · BLUF** — The idea: one AI learned Atari from just pixels and score.

**B02 · HOOK** — It digs a tunnel up the side and bounces the ball behind the wall. Nobody taught it that.

**B03 · SETUP** — In 2013, DeepMind gave one AI just the pixels, the score, and the buttons. No rules, no hints.

**B04 · FRAMEWORK** — A Deep Q-Network pairs Q-learning with a neural network. For each move, it predicts a Q-value: the future score it earns.

**B05 · WORKED_EXAMPLE** — It starts out random, then trusts its own predictions. Points pull values toward moves that pay off later.

**B06 · MECHANISM** — Two tricks kept it stable: replaying random past moments, and aiming at a slowly updated copy, not a moving target.

**B07 · EVIDENCE** — In 2015, one network, same settings, learned 49 games, at human level on more than half. Hassabis said it found the tunnel after a few hundred games.

**B08 · FALSIFIABILITY** — But in Montezuma's Revenge, where points are rare, DQN scored zero. Score alone can't teach long plans.

**B09 · CLOSE** — One general learner mastered many games from raw experience: the path to AlphaGo.

**B10 · YOUR_TURN** — Your turn. Ask Claude: teach me Q-learning with a game I already play.

**B11 · OUTRO** — DQN. At Humanitarians AI.

# PEDAGOGY — rl-learning-by-trial

**Audience:** general, no machine-learning background.

**Goal:** the viewer can explain that an RL agent learns from scores, not answers. It tries moves, remembers which ones paid off, and explores less as it learns. They also see this happen in a real run with real numbers.

**Length:** under 1:20 by request, so the vocabulary is folded into the demo beat instead of a card of its own.

**Order and why:**
1. **Hook (B00):** "nobody gives it the answers" sets up the puzzle.
2. **My demo (B01):** a concrete world with its rewards as numbers, so "learns to hurry" makes sense.
3. **The loop (B02):** the whole algorithm as four steps. The score table is named here, because B04 depends on it.
4. **Explore, then exploit (B03):** real numbers from games 1–10 show how bad it is at first.
5. **Rewards spread back (B04):** answers the natural question (how does a far reward teach the first move?) using two real table values.
6. **Result (B05):** the payoff chart: 71.9 → 15.0 → 8.6 steps, and the shortest path found.
7. **The point (B06):** score change, plus the link to robots and game agents.
8. **Your turn (B07):** the viewer asks for the update rule and why exploration still matters.

**Executable evidence:** the result is not a diagram of an idea. It's the output of code run for this video, saved next to it.

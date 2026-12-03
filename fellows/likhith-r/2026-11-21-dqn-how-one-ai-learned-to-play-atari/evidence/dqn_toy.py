"""dqn_toy.py — a real, seeded numpy DQN behind every number from "our run" in claude-hai-dqn.

Game: a mini paddle game drawn on an 8-row x 7-column pixel screen. A ball enters at a random column on
the top row with a random sideways direction (-1, 0, +1), falls one row per step and bounces off the side
walls. The paddle (1 pixel) sits on the bottom row and can move LEFT, STAY or RIGHT. When the ball reaches
the bottom row it is caught (+1 point) or missed (0). The only reward is that point, so every move before
the catch earns nothing right now: the agent has to learn which moves pay off LATER.
One episode = 10 balls (70 steps). Score per episode = balls caught, 0-10.

Like DQN, the agent sees only pixels and the score:
  input  = the last 2 screens (2 x 8 x 7 = 112 binary pixels; two frames so motion is visible)
  output = one Q-value per action (LEFT, STAY, RIGHT) = predicted future score for that move
  network: 112 -> 64 (ReLU) -> 3, hand-written backprop, Adam, Huber loss.

The pieces from Mnih et al. 2013/2015, scaled down:
  - epsilon-greedy: random move with probability epsilon, linearly 1.0 -> 0.05 over EPS_DECAY steps
  - experience replay: a buffer of the last REPLAY moments; each update learns from a random batch of 32
  - target network: a frozen copy used for the learning target, synced every SYNC steps
  - target: r + GAMMA * max_a' Q_target(s', a'), with no bootstrap past the end of a ball, so a Q-value
    reads as "the discounted chance this move ends in a catch" (0 to 1).

Logged: score per episode, epsilon per episode, and the Q-values for one fixed showcase situation at
checkpoints. After training: greedy evaluation (epsilon = 0) over EVAL_EPS episodes with a fixed seed, and a
uniformly random player over the same balls. Hyperparameters were fixed before the first full run.

Writes dqn_toy.json (for the scenes), dqn_toy.out.txt (summary). Every number on screen comes from those.
"""
import json
import pathlib
import sys
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 2013
ROWS, COLS = 8, 7
BALLS = 10
EPISODES = int(sys.argv[1]) if len(sys.argv) > 1 else 600
HID = 64
GAMMA = 0.9
LR, B1, B2, AEPS = 5e-4, 0.9, 0.999, 1e-8
BATCH, REPLAY, SYNC, WARMUP = 32, 5000, 250, 500
EPS_START, EPS_END, EPS_DECAY = 1.0, 0.05, 20000
EVAL_EPS = 200
ACTIONS = ["left", "stay", "right"]
QSNAP_EVERY = 25


class Game:
    def __init__(self, rng):
        self.rng = rng

    def new_ball(self):
        self.bx = int(self.rng.integers(COLS))
        self.by = 0
        self.vx = int(self.rng.integers(-1, 2))

    def reset(self):
        self.px = COLS // 2
        self.balls = 0
        self.score = 0
        self.new_ball()
        self.prev = self.screen()
        return self.obs()

    def screen(self):
        s = np.zeros((ROWS, COLS), np.float32)
        s[self.by, self.bx] = 1.0
        s[ROWS - 1, self.px] = 1.0
        return s

    def obs(self):
        return np.concatenate([self.prev.ravel(), self.screen().ravel()])

    def step(self, a):
        self.prev = self.screen()
        self.px = int(np.clip(self.px + (a - 1), 0, COLS - 1))
        nx = self.bx + self.vx
        if nx < 0 or nx >= COLS:
            self.vx = -self.vx
            nx = self.bx + self.vx
        self.bx, self.by = nx, self.by + 1
        r = 0.0
        if self.by == ROWS - 1:
            r = 1.0 if self.bx == self.px else 0.0
            self.score += int(r)
            self.balls += 1
            done = self.balls == BALLS
            if not done:
                self.new_ball()
                self.prev = self.screen()   # a new ball: no motion yet
            return self.obs(), r, done, True
        return self.obs(), r, False, False


def init(rng):
    return {
        "W1": rng.normal(0, np.sqrt(2 / (2 * ROWS * COLS)), (2 * ROWS * COLS, HID)).astype(np.float64),
        "b1": np.zeros(HID),
        "W2": rng.normal(0, np.sqrt(1 / HID), (HID, 3)),
        "b2": np.zeros(3),
    }


def forward(p, x):
    h = np.maximum(0, x @ p["W1"] + p["b1"])
    return h @ p["W2"] + p["b2"], h


def train():
    rng = np.random.default_rng(SEED)
    game = Game(np.random.default_rng(SEED + 1))
    net = init(rng)
    tgt = {k: v.copy() for k, v in net.items()}
    m = {k: np.zeros_like(v) for k, v in net.items()}
    v = {k: np.zeros_like(v_) for k, v_ in net.items()}
    t_adam = 0
    D = 2 * ROWS * COLS
    S = np.zeros((REPLAY, D), np.float32); A = np.zeros(REPLAY, np.int64)
    R = np.zeros(REPLAY, np.float32); S2 = np.zeros((REPLAY, D), np.float32); T = np.zeros(REPLAY, np.float32)
    n_stored, ptr, step = 0, 0, 0

    # showcase situation: ball 3 rows above the paddle row, column 1, falling straight down; paddle at
    # column 4. Only LEFT, LEFT, LEFT catches it, and the point arrives 3 moves later
    # (ideal values: LEFT = GAMMA**2 = 0.81, STAY = RIGHT = 0).
    show = Game(np.random.default_rng(0)); show.reset()
    show.px, show.bx, show.by, show.vx = 4, 1, ROWS - 4, 0
    show.prev = np.zeros((ROWS, COLS), np.float32); show.prev[show.by - 1, 1] = 1; show.prev[ROWS - 1, 4] = 1
    show_obs = show.obs()
    show_desc = {"ball_col": 1, "ball_rows_above_paddle": ROWS - 1 - show.by, "paddle_col": 4, "ball_vx": 0}

    scores, epsilons, qsnaps = [], [], []
    for ep in range(EPISODES):
        o = game.reset(); done = False
        while not done:
            eps = max(EPS_END, EPS_START - (EPS_START - EPS_END) * step / EPS_DECAY)
            if rng.random() < eps:
                a = int(rng.integers(3))
            else:
                a = int(np.argmax(forward(net, o[None])[0][0]))
            o2, r, done, ball_end = game.step(a)
            S[ptr], A[ptr], R[ptr], S2[ptr], T[ptr] = o, a, r, o2, float(ball_end)
            ptr = (ptr + 1) % REPLAY; n_stored = min(n_stored + 1, REPLAY)
            o = o2; step += 1
            if n_stored >= WARMUP:
                idx = rng.integers(n_stored, size=BATCH)
                q, h = forward(net, S[idx])
                q2, _ = forward(tgt, S2[idx])
                y = R[idx] + GAMMA * (1 - T[idx]) * q2.max(1)
                err = q[np.arange(BATCH), A[idx]] - y
                g = np.clip(err, -1, 1) / BATCH            # Huber gradient
                dq = np.zeros_like(q); dq[np.arange(BATCH), A[idx]] = g
                grads = {"W2": h.T @ dq, "b2": dq.sum(0)}
                dh = (dq @ net["W2"].T) * (h > 0)
                grads["W1"] = S[idx].T @ dh; grads["b1"] = dh.sum(0)
                t_adam += 1
                for k in net:
                    m[k] = B1 * m[k] + (1 - B1) * grads[k]
                    v[k] = B2 * v[k] + (1 - B2) * grads[k] ** 2
                    net[k] -= LR * (m[k] / (1 - B1 ** t_adam)) / (np.sqrt(v[k] / (1 - B2 ** t_adam)) + AEPS)
            if step % SYNC == 0:
                tgt = {k: w.copy() for k, w in net.items()}
        scores.append(game.score); epsilons.append(round(eps, 4))
        if ep % QSNAP_EVERY == 0 or ep == EPISODES - 1:
            qsnaps.append([ep + 1] + [round(float(x), 4) for x in forward(net, show_obs[None])[0][0]])
    return net, scores, epsilons, qsnaps, show_desc, step


def evaluate(net, policy, seed):
    g = Game(np.random.default_rng(seed)); rng = np.random.default_rng(seed + 7)
    out = []
    for _ in range(EVAL_EPS):
        o = g.reset(); done = False
        while not done:
            a = int(rng.integers(3)) if policy == "random" else int(np.argmax(forward(net, o[None])[0][0]))
            o, _, done, _ = g.step(a)
        out.append(g.score)
    return out


if __name__ == "__main__":
    t0 = time.time()
    net, scores, epsilons, qsnaps, show_desc, steps = train()
    greedy = evaluate(net, "greedy", 99)
    rand = evaluate(net, "random", 99)
    sc = np.array(scores, float)
    roll = [round(float(sc[max(0, i - 24):i + 1].mean()), 3) for i in range(len(sc))]
    first = next((i + 1 for i, r in enumerate(roll) if r >= 9.0 and i >= 24), None)
    res = {
        "seed": SEED, "numpy": np.__version__, "episodes": EPISODES, "steps": steps, "balls_per_episode": BALLS,
        "rows": ROWS, "cols": COLS, "gamma": GAMMA, "replay": REPLAY, "batch": BATCH, "sync": SYNC,
        "eps_start": EPS_START, "eps_end": EPS_END, "eps_decay_steps": EPS_DECAY, "actions": ACTIONS,
        "scores": scores, "epsilons": epsilons, "rolling25": roll,
        "first10_mean": round(float(sc[:10].mean()), 3), "last50_mean": round(float(sc[-50:].mean()), 3),
        "first_ep_rolling25_ge_9": first,
        "greedy_eval_mean": round(float(np.mean(greedy)), 3), "random_eval_mean": round(float(np.mean(rand)), 3),
        "eval_episodes": EVAL_EPS, "qsnaps": qsnaps, "showcase": show_desc,
        "seconds": round(time.time() - t0, 1),
    }
    (HERE / "dqn_toy.json").write_text(json.dumps(res))
    lines = [
        f"dqn_toy.py  seed {SEED}  numpy {np.__version__}  {EPISODES} episodes x {BALLS} balls  {steps} steps  {res['seconds']} s",
        f"epsilon {EPS_START} -> {EPS_END} over {EPS_DECAY} steps; replay {REPLAY}, batch {BATCH}, target sync every {SYNC} steps, gamma {GAMMA}",
        f"score per episode (of {BALLS}): first 10 episodes mean {res['first10_mean']}, last 50 mean {res['last50_mean']}",
        f"25-episode rolling mean first >= 9 at episode {first}",
        f"evaluation over {EVAL_EPS} episodes (same balls): random player {res['random_eval_mean']}, trained greedy {res['greedy_eval_mean']}",
        f"showcase {show_desc}: Q(left, stay, right)",
    ] + [f"  episode {q[0]:4d}: " + "  ".join(f"{a} {x:+.3f}" for a, x in zip(ACTIONS, q[1:])) for q in qsnaps]
    (HERE / "dqn_toy.out.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

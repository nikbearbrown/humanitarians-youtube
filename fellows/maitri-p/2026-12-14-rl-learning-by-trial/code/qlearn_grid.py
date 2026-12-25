"""Tabular Q-learning on a 5x5 grid world. Pure Python, seeded, reproducible.

Grid: start top-left (0,0), goal bottom-right (4,4), two walls.
Rewards: goal +10, bump into wall/edge -1, every step -0.1.
"""
import json
import random

random.seed(7)
N = 5
START, GOAL = (0, 0), (4, 4)
WALLS = {(1, 1), (2, 3), (3, 1)}
ACTIONS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
ALPHA, GAMMA = 0.5, 0.9
EPISODES, MAX_STEPS = 300, 200
EPS_START, EPS_END = 1.0, 0.05

Q = {(r, c): {a: 0.0 for a in ACTIONS} for r in range(N) for c in range(N)}


def step(s, a):
    dr, dc = ACTIONS[a]
    n = (s[0] + dr, s[1] + dc)
    if not (0 <= n[0] < N and 0 <= n[1] < N) or n in WALLS:
        return s, -1.0, False
    if n == GOAL:
        return n, 10.0, True
    return n, -0.1, False


log = []
for ep in range(1, EPISODES + 1):
    eps = max(EPS_END, EPS_START - (EPS_START - EPS_END) * (ep - 1) / 200)
    s, total, steps, explored = START, 0.0, 0, 0
    for _ in range(MAX_STEPS):
        if random.random() < eps:
            a = random.choice(list(ACTIONS)); explored += 1
        else:
            best = max(Q[s].values())
            a = random.choice([x for x, v in Q[s].items() if v == best])
        n, r, done = step(s, a)
        target = r if done else r + GAMMA * max(Q[n].values())
        Q[s][a] += ALPHA * (target - Q[s][a])
        s, total, steps = n, total + r, steps + 1
        if done:
            break
    log.append({"episode": ep, "steps": steps, "reward": round(total, 2),
                "epsilon": round(eps, 3), "reached_goal": s == GOAL,
                "explore_pct": round(100 * explored / steps, 1)})

# Greedy path after training
s, path = START, [START]
while s != GOAL and len(path) < 50:
    a = max(Q[s], key=Q[s].get)
    s, _, _ = step(s, a)
    path.append(s)


def avg(key, lo, hi):
    xs = [e[key] for e in log[lo - 1:hi]]
    return round(sum(xs) / len(xs), 2)


summary = {
    "episode_1": log[0],
    "episode_300": log[-1],
    "avg_steps_ep1_10": avg("steps", 1, 10),
    "avg_steps_ep291_300": avg("steps", 291, 300),
    "avg_reward_ep1_10": avg("reward", 1, 10),
    "avg_reward_ep291_300": avg("reward", 291, 300),
    "first_goal_episode": next(e["episode"] for e in log if e["reached_goal"]),
    "goal_rate_last_50": sum(e["reached_goal"] for e in log[-50:]),
    "greedy_path_len_steps": len(path) - 1,
    "shortest_possible_steps": 8,
    "greedy_path": path,
    "q_start": {a: round(v, 2) for a, v in Q[START].items()},
    "q_next_to_goal_(3,4)": {a: round(v, 2) for a, v in Q[(3, 4)].items()},
}
json.dump({"summary": summary, "log": log}, open("results.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
for e in (1, 2, 3, 10, 25, 50, 100, 150, 200, 250, 300):
    print(log[e - 1])

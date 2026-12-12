# B03 — The Bottleneck

- The row of encoder hidden states funnels into a single gold context vector
- For a short input (five tokens), the vector captures meaning well — compact fit
- For a long input (fifty tokens), information overflows — early tokens fade
- The vector stays the same size regardless of input length — the funnel narrows aggressively
- Label: "one vector, no matter how long the input — something has to give"

# B05 — Splitting Data Without Cheating

- Three split strategies stacked vertically
- Top: random split — data points colored randomly as train/test, works for standard tabular data
- Middle: stratified split — same class proportions in both halves, needed for imbalanced data
- Bottom: time-aware split — everything before a cutoff is train, everything after is test, mandatory for sequential data

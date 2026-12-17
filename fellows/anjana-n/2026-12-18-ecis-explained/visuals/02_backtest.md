# B02 — Walk-Forward Backtesting

- Timeline of quarters with a blue training window expanding rightward one quarter at a time
- Gold test window always sits one step ahead of training — no peeking forward
- Multiple model curves (tree, LSTM, TFT, multi-task, GNN) draw across the timeline
- Label: "train on the past, predict the next quarter, roll forward"

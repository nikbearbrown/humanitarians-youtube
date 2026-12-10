# FACTCHECK — policy-decompilation-baseline

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Network is 4 inputs → 16 → 8 → 2 actions (B02) | TRUE | `src/policy.py` (`obs_dim=4`, `hidden_dims=(16, 8)`, `act_dim=2`) |
| 2 | 234 parameters, 24 hidden neurons (B02) | TRUE: 4·16+16 + 16·8+8 + 8·2+2 = 80 + 136 + 18 = 234; 16 + 8 = 24 | Arithmetic from `src/policy.py` |
| 3 | Trained with REINFORCE, learning from the game's reward (B02) | TRUE: batched policy gradient with discounted returns | `src/train.py`; Williams 1992 |
| 4 | A ReLU neuron is either off (0) or a straight line; the network's decisions are linear rules switched by which neurons are on (B03) | TRUE: ReLU networks are piecewise linear | Montúfar et al. 2014 |
| 5 | The tracer saves state, action and all 24 activations at every step to `data/trajectories.npz` (B04) | TRUE | `src/tracer.py` (`save_dataset`, `np.savez_compressed`) |
| 6 | State = cart position, speed, pole angle, spin (B04) | TRUE | Gymnasium CartPole-v1 docs |
| 7 | Some neurons never switched during recorded play (B05) | As reported by the fellow from `src/correlations.py` output; no count is stated | Fellow's analysis |
| 8 | No rules extracted yet; retraining does not reproduce the saved checkpoint because a fine-tuning pass was not recorded (B06) | As reported by the fellow | Fellow's notes |

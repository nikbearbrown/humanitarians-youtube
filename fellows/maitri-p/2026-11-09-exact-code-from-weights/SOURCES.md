# SOURCES — policy-decompilation-exact

- Project code and results: https://github.com/maitripasale/policy-decompilation — `src/exact_decompiler.py`, `src/evaluate.py`, `benchmark.py`, `results/CartPole-v1_legacy-reinforce/results.json`
- Interval bound propagation: S. Gowal et al., "On the Effectiveness of Interval Bound Propagation for Training Verifiably Robust Models", arXiv:1810.12715 (2018).
- ReLU networks are piecewise linear: G. Montúfar, R. Pascanu, K. Cho, Y. Bengio, "On the Number of Linear Regions of Deep Neural Networks", NeurIPS 2014.
- Decision-tree extraction from policies (the behaviour-copying baseline): O. Bastani, Y. Pu, A. Solar-Lezama, "Verifiable Reinforcement Learning via Policy Extraction" (VIPER), NeurIPS 2018.
- CartPole-v1: Gymnasium documentation, https://gymnasium.farama.org/environments/classic_control/cart_pole/

Week 06 — Sep 29, 2026 – Oct 2, 2026

Work that was done:
- Identified a circularity risk in the independent synthetic-data generation plan — testing a generator on the same data it was built from is not a valid test.
- Designed an 80/20 train/test split as the fix, and derived that the held-out portion is statistically large enough to trust.
- Set an explicit leakage boundary for the next (not-yet-made) decision on generative method.
- Submitted the design to Gru.

Next steps:
- Build the generator against the training split and validate only against the held-out split.

Placeholder for evidence:
- [Project Progress — Code file](https://github.com/asheeshnellutla92/surveymind-response-realism-study/blob/main/SurveyMind%20Response%20Analysis.ipynb)
- [Project Progress video](https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/asheesh-n/SurveyMind%20-%203)
- [AI Topic — Why Language Models Hallucinate](https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/asheesh-n/LLM%20Hallucinations%20-%20AI%20Topic)
- [Drive](https://drive.google.com/drive/folders/1ZrBY5hKfTi5Iwr8dSk3f_hi8cFpMnbOS)


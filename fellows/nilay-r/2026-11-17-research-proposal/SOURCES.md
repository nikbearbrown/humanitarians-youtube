# SOURCES — hai-research-proposal

Every source the narration relies on. Checked 2026-11-16. Papers were checked against arXiv and the ACL Anthology, not from memory.

## My own work

1. **Aegis LLM Gateway**, Nilay R.
   https://github.com/NilayRaut/aegis-llm-gateway
   An LLM gateway that routes prompts by complexity and flags potential hallucinations. It is where the paraphrase-consistency check (B02–B04) was built and piloted.
   Status: **verified** (repo exists; the description matches).

2. **Aegis PR #62: "docs: audit Tier 3 pilot set"**
   https://github.com/NilayRaut/aegis-llm-gateway/pull/62
   A documentation-only audit of the pilot set. It is the evidence for B05: labels describe the prompt rather than the response; some "misses" were correct refusals of a false premise (`docs/PILOT_SET_AUDIT.md`, labeling-method section); and per-prompt results were never committed. The PR is **open (not merged)** as of 2026-11-16. No figures from it are quoted in this reel.
   Status: **verified** (PR exists; its content matches the claims it supports).

## Papers

3. **RAGTruth**. Cheng Niu, Yuanhao Wu, Juno Zhu, Siliang Xu, KaShun Shum, Randy Zhong, Juntong Song, Tong Zhang. "RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models." *Proceedings of the 62nd Annual Meeting of the ACL (Volume 1: Long Papers)*, ACL 2024, pp. 10862–10878.
   - ACL Anthology: https://aclanthology.org/2024.acl-long.585/
   - arXiv: https://arxiv.org/abs/2401.00396
   - Supports B07: responses are manually annotated "at both the individual cases and word levels".
   Status: **verified** (title, authors and venue match both pages).

4. **FActScore**. Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis, Wen-tau Yih, Pang Wei Koh, Mohit Iyyer, Luke Zettlemoyer, Hannaneh Hajishirzi. "FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation." EMNLP 2023 (main conference).
   - arXiv: https://arxiv.org/abs/2305.14251
   - Prior work for B06's claim-level split: FActScore "breaks a generation into a series of atomic facts".
   Status: **verified** (title, authors and venue match the arXiv page).

5. **SelfCheckGPT**. Potsawee Manakul, Adian Liusie, Mark J. F. Gales. "SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models." *Proceedings of EMNLP 2023*, Singapore, pp. 9004–9017.
   - ACL Anthology: https://aclanthology.org/2023.emnlp-main.557/
   - arXiv: https://arxiv.org/abs/2303.08896
   - Supports B02's "close in spirit": SelfCheckGPT samples several responses to the *same* prompt and treats facts that diverge across them as likely hallucinations ("stochastically sampled responses are likely to diverge and contradict one another"). Aegis varies the *phrasing* of the prompt instead. Both rely on consistency, hence "in spirit" rather than "the same method".
   Status: **verified** (title, authors and venue match both pages).

## Humanitarians AI projects

6. **Medhavy**: hub.medhavy.com, an AI textbook platform with an "Ask this textbook" tutor that cites its sources. The only source found is the brutalist.art toolkit doc `skills/make/medhavy-walkthrough/SKILL.md`. No official product page was checked.
   Status: **UNVERIFIED** (toolkit doc only).

7. **Popper**: the Humanitarians AI project named in B09. No public or toolkit source was found.
   Status: **UNVERIFIED**.

## Toolkit

8. **brutalist.art**, the render toolkit (local `~/Projects/brutalist.art`). Kokoro TTS voice `am_onyx`.
9. **Layout reference**: nikbearbrown/humanitarians-youtube PR #352. This folder copies that PR's reel-folder layout (beat_sheet.json, SOURCES, FACTCHECK, FRICTIONAL, README, SHOTLIST, PROMPTS).

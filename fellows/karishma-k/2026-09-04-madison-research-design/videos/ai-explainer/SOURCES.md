# SOURCES AND FACT CHECK — What Is LLM Visibility?

Status: **DRAFT SOURCE REVIEW**

## Source supplied by Karishma

The user-provided source text is the editorial basis for the definition, examples, and Madison-project connection. It is treated as a project-source statement, not as independent evidence.

## Independent sources

### S1 — Generative Engine Optimization

- Aggarwal et al., “GEO: Generative Engine Optimization,” KDD 2024 / arXiv:2311.09735.
- URL: https://arxiv.org/abs/2311.09735
- Supports: generative-engine responses create a distinct visibility problem; visibility metrics can examine how source content appears within generated responses.
- Caution: this paper studies content/source visibility in its own experimental setting. It does not establish one universal industry definition of “LLM visibility,” nor does it prove that search ranking and AI visibility are generally uncorrelated.

### S2 — LLM-driven product recommendations can vary in rate and rank

- Filandrianos et al., “Bias Beware: The Impact of Cognitive Biases on LLM-Driven Product Recommendations,” EMNLP 2025.
- URL: https://aclanthology.org/2025.emnlp-main.1140/
- Supports: product recommendation rate and ranking can vary under changes to product framing; LLM-driven recommendations can behave unpredictably.
- Caution: the study tests particular manipulations and products. It does not validate the four-part Madison measurement framework as a standard.

### S3 — User identity can affect recommendations

- Kantharuban et al., “Stereotype or Personalization? User Identity Biases Chatbot Recommendations,” Findings of ACL 2025.
- URL: https://aclanthology.org/2025.findings-acl.1254/
- Supports: revealed user identity can significantly influence LLM recommendations, and personalization can be difficult to distinguish from stereotyping.
- Caution: the video uses need-based personas—student, developer, creative professional, enterprise buyer—not protected demographic identities. The paper supports the warning about persona effects and bias, not the laptop example itself.

## Claim ledger

| Claim | Status | Treatment |
|---|---|---|
| Generative responses create a visibility problem distinct from a ranked list | Supported by S1 | Keep, using careful language |
| LLM visibility can track mentions and prominence | Supported as an operational definition by S1; terminology remains heterogeneous | Say “can track,” not “is universally defined as” |
| Competitor share and prompt coverage belong in the measurement | Proposed Madison framework / editorial convention | Present as a useful framework, not a settled standard |
| Strong traditional-search performance can coexist with weak generated-answer visibility | Plausible but not established by the supplied evidence as a general empirical law | Keep as “can,” not as a quantified or universal claim |
| Recommendation rate and ranking can vary with inputs | Supported by S2 | Keep |
| Different personas or user cues can receive different recommendations | Supported broadly by S3 | Keep with the bias warning |
| A single aggregate percentage can hide subgroup differences | Statistical reasoning; depends on the sampling design | Keep as an explanatory principle |
| Results vary with wording, model version, context, and repeated runs | Partly supported by the research literature, but exact magnitude is system- and protocol-dependent | Keep without numbers; require repeated testing |
| Karishma is exploring this through Madison at Humanitarians AI | USER-SUPPLIED; externally unverified | Requires Karishma’s explicit approval |

## Corrections applied during scripting

- Removed any claim that LLM visibility has one universally accepted formula.
- Avoided claiming that user behavior has shifted by a specific amount or rate.
- Reframed “Google success does not translate” as a possibility rather than a guaranteed mismatch.
- Made repeated prompts/runs and model documentation part of the method.
- Added a full bias/stereotyping limitation rather than treating persona differences as automatically beneficial personalization.


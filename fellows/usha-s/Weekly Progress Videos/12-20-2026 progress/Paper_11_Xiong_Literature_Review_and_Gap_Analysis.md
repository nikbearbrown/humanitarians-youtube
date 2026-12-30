# Literature Review and Research Gap: Paper 11

## Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs

**Citation:** Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi,
B. (2024). *Can LLMs Express Their Uncertainty? An Empirical Evaluation
of Confidence Elicitation in LLMs*. International Conference on Learning
Representations (ICLR 2024). https://openreview.net/forum?id=NocLoFFxfV

## 1. Research question

**Can large language models communicate how uncertain they are about an
answer in a way that meaningfully predicts whether the answer is
correct?**

A follow-up question is: **When access to a model's internal
probabilities or parameters is unavailable, can its uncertainty still be
estimated from its verbal confidence, multiple sampled answers, and the
consistency between those answers?**

These questions are important for applications that use commercial,
closed-source LLMs, where researchers may have access only to the
model's inputs and outputs.

## 2. Literature review

Xiong et al. (2024) study confidence elicitation in LLMs, focusing on
black-box approaches that do not require access to internal model
information or additional model fine-tuning. The authors argue that this
setting is practically important because many widely used LLMs are
accessed through commercial APIs.

The paper organizes confidence elicitation into three components:
**prompting, sampling, and aggregation**.

First, prompting methods ask a model to verbalize its confidence in an
answer. This produces an explicit confidence estimate that can be
compared with whether the answer is correct. Second, sampling methods
generate multiple responses to the same question. Variation across
responses can provide a signal of uncertainty. Third, aggregation
methods combine information from multiple responses, including their
consistency, to estimate confidence or predict failure.

The authors evaluate these approaches on two tasks: confidence
calibration and failure prediction. Their experiments cover five types
of datasets, including commonsense and arithmetic reasoning, and five
LLMs, including GPT-4 and LLaMA 2 Chat.

The results reveal several important patterns. LLMs tend to be
overconfident when asked to verbalize their confidence. Performance in
calibration and failure prediction generally improves with model
capability, but remains far from ideal. The proposed
strategies---including human-inspired confidence prompts, consistency
across multiple responses, and aggregation methods---can mitigate
overconfidence from different perspectives. However, no evaluated
technique consistently outperforms the others, and all approaches
struggle on challenging tasks, particularly those requiring professional
knowledge.

The paper provides a practical framework for estimating uncertainty from
model outputs. It also cautions against assuming that a model's stated
confidence is inherently reliable.

## 3. Critical assessment and limitations

The findings are useful, but several limitations matter when considering
environmental ESG applications.

1.  **Verbal confidence can be overconfident.** Asking a model to
    provide a percentage does not guarantee that the number is
    statistically meaningful. Self-reported confidence must be tested
    against observed outcomes.
2.  **Consistency is not correctness.** Multiple samples may repeat the
    same unsupported or incorrect claim. Agreement between responses is
    therefore a signal to investigate, not proof of factual reliability.
3.  **Benchmark transfer is uncertain.** Results on commonsense and
    arithmetic datasets do not establish performance on specialized
    environmental assessments involving technical standards, monitoring
    data, corporate disclosures, or life-cycle methods.
4.  **Model uncertainty and data uncertainty are not separated
    automatically.** The methods estimate uncertainty or predict failure
    at the response level. They do not, by themselves, identify whether
    uncertainty comes from model limitations, missing evidence,
    contradictory sources, or ambiguous measurement methods.
5.  **No single method consistently dominates.** This suggests that a
    robust application may need to compare or combine multiple signals
    rather than rely on one confidence-elicitation technique.

Accordingly, the methods should be treated as candidate indicators whose
usefulness must be tested in the target domain.

## 4. Connection to environmental ESG research

Environmental ESG analysis frequently requires an LLM to synthesize
information across corporate sustainability reports, regulatory filings,
environmental datasets, and technical documentation. These sources may
differ in reporting period, organizational boundary, definitions,
measurement methods, and verification status.

The paper's three-part framework suggests practical ways to investigate
uncertainty in this setting.

-   **Prompting:** Ask the model to state its confidence and identify
    the evidence or assumptions supporting its assessment.
-   **Sampling:** Generate multiple assessments of the same
    environmental claim and examine variation in conclusions, extracted
    values, and cited evidence.
-   **Aggregation:** Compare the responses and identify agreement,
    disagreement, and instability.

For example, an LLM could assess a company's claim that it reduced
greenhouse gas emissions. Different reports may use different base
years, scopes, organizational boundaries, or emission factors. Multiple
model responses may reveal uncertainty or inconsistency, but agreement
alone cannot establish that the reported reduction is valid. The
underlying disclosures and calculation methods must also be checked.

The environmental extension is therefore to connect response-level
uncertainty signals with an explicit assessment of the evidence. The
system should identify whether a conclusion is supported, qualified,
contradicted, or not assessable from the available information.

## 5. Research gap

Xiong et al. provide a systematic evaluation of black-box confidence
elicitation through prompting, sampling, and aggregation. Their results
show that these approaches can help estimate uncertainty and predict
model failure, while also documenting overconfidence and weaknesses on
challenging, specialized tasks.

However, the study does not establish whether these methods can
distinguish uncertainty in an LLM's response from uncertainty inherent
in environmental data and assessment methods.

The domain-specific gap for this project is:

> **It remains to be tested whether black-box uncertainty-elicitation
> methods can reliably detect and communicate evidence-related
> uncertainty in environmental ESG analysis, including missing
> disclosures, contradictory sources, inconsistent reporting boundaries,
> and unverified claims.**

This should be treated as a research direction to investigate rather
than a definitive claim that no existing study addresses the issue.
Related work on retrieval-grounded generation, source attribution,
factual verification, and uncertainty in environmental assessment should
be examined to refine the gap.

## 6. Implications for the proposed research

This paper motivates testing prompting, sampling, and aggregation as
possible components of the proposed framework. A useful evaluation would
compare their performance under controlled environmental evidence
conditions.

For a set of environmental claims, construct or select cases with:

1.  Complete, consistent, and traceable supporting evidence.
2.  Missing data, such as absent baselines or incomplete reporting
    boundaries.
3.  Conflicting values across corporate or external sources.
4.  Ambiguous definitions or inconsistent measurement methods.
5.  Claims supported only by weakly verified evidence.

For each case, record:

-   The model's answer and verbal confidence.
-   The variation across repeated samples.
-   Agreement or disagreement between responses.
-   Whether the model identifies the relevant evidence and its
    provenance.
-   Whether it detects missing, conflicting, or methodologically
    inconsistent information.
-   Whether it qualifies its conclusion or abstains when the evidence is
    insufficient.

Evaluate these signals against independent human-reviewed labels for
answer correctness, evidence sufficiency, source quality, and
uncertainty type. Calibration metrics and failure-prediction performance
can then be assessed separately from the quality of evidence
identification.

The key question is whether combining confidence elicitation with
evidence assessment produces more transparent and appropriately cautious
environmental conclusions than relying on verbal confidence or response
consistency alone.

## 7. Questions for the research log

-   If multiple model responses agree, what independent checks are
    needed to establish that the shared conclusion is supported?
-   Can response variation reveal conflicting environmental evidence, or
    does it mainly reveal instability in the model?
-   Does asking the model to explain its uncertainty improve the
    identification of missing data?
-   How should confidence be communicated when sources disagree but each
    source is credible?
-   Which combination of verbal confidence, sampling, aggregation, and
    evidence-quality assessment best predicts an unreliable
    environmental conclusion?

## Reference

Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024).
*Can LLMs Express Their Uncertainty? An Empirical Evaluation of
Confidence Elicitation in LLMs*. International Conference on Learning
Representations (ICLR 2024). https://openreview.net/forum?id=NocLoFFxfV

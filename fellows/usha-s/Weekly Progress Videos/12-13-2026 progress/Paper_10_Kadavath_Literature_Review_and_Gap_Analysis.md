# Literature Review and Research Gap: Paper 10

## Language Models (Mostly) Know What They Know

**Citation:** Kadavath, S., et al. (2022). *Language Models (Mostly)
Know What They Know*. arXiv:2207.05221. https://arxiv.org/abs/2207.05221

## 1. Research question

**Can a language model estimate whether its own answer is likely to be
correct, and can it recognize in advance when it is unlikely to know the
answer?**

A related question follows: **Does this ability remain reliable when the
model encounters unfamiliar tasks or receives additional evidence?**

These questions matter for high-stakes applications because a system
that can identify the limits of its knowledge may be better positioned
to qualify an answer, request more information, or abstain rather than
present an unsupported conclusion.

## 2. Literature review

Kadavath et al. (2022) investigate whether language models can evaluate
the validity of their own claims and predict which questions they will
be able to answer correctly. The paper examines two related forms of
self-evaluation. The first, denoted *P(True)*, is the model's estimated
probability that a proposed answer is true. The second, *P(IK)* ("I
know"), is an estimate of the probability that the model knows the
answer to a question, without evaluating one particular proposed answer.

The authors report that larger models can be well calibrated on
multiple-choice and true/false questions when those questions are
presented in suitable formats. For open-ended tasks, asking a model to
assess the probability that its proposed answer is true provides a way
to evaluate its own output. The study reports encouraging performance
for P(True), including improvements when the model can consider multiple
samples of its own answers before evaluating a particular candidate.

The authors also investigate whether models can predict P(IK). Models
perform well on the distribution on which this ability is developed and
show partial generalization across tasks, including trivia, story
completion, arithmetic, and code-related tasks. The paper further
reports that P(IK) estimates respond to relevant source material placed
in the context and to hints that help solve mathematical word problems.
However, calibration of P(IK) becomes more difficult on new or
out-of-distribution tasks.

The contribution is therefore not that language models possess
human-like introspection. Rather, the paper demonstrates that model
outputs can contain useful signals about answer correctness and
task-specific knowledge, while also showing that those signals have
limits and depend on the evaluation setting.

## 3. Critical assessment and limitations

Several qualifications are important when applying this work beyond its
experimental setting.

1.  **Task and distribution dependence.** Performance on familiar
    benchmarks does not establish reliable self-evaluation on unfamiliar
    domains. The reported difficulty calibrating P(IK) on new tasks is
    particularly relevant to specialized environmental analysis.
2.  **Correctness is not the same as evidential support.** P(True)
    concerns whether a proposed answer is true, while P(IK) concerns
    whether the model is likely to know an answer. Neither measure, by
    itself, evaluates the completeness, credibility, recency, or
    consistency of the evidence used to reach an environmental
    conclusion.
3.  **Self-evaluation is not independent verification.** A model
    estimating the correctness of its own output may still rely on the
    same incomplete information or mistaken assumptions that shaped the
    original answer.
4.  **Calibration requires an appropriate reference distribution.** A
    confidence estimate is meaningful only in relation to observed
    outcomes and the population of cases on which it is evaluated.
    Calibration on one benchmark should not be assumed to transfer to
    environmental claims.

These limitations suggest that self-evaluation may be a useful component
of a reliability framework, but it should not be treated as proof that a
model has verified its own claims.

## 4. Connection to environmental ESG research

This paper provides a foundation for investigating whether an AI system
can recognize limitations in its knowledge when assessing environmental
claims. Consider a company reporting a reduction in water use. A model
may produce a plausible assessment based on the sustainability report,
but the report may omit the baseline year, facility coverage, production
context, or distinction between water withdrawal and water consumption.

A model's high P(True) estimate would not necessarily show that the
assessment is well supported by the available disclosures. Likewise, a
high P(IK) estimate would not establish that the model has identified
missing information or methodological uncertainty.

For environmental ESG analysis, the relevant extension is to ask whether
a model can recognize not only uncertainty about an answer, but also
uncertainty arising from the evidence base. This includes:

-   **Missing information:** essential data, baselines, reporting
    periods, or facility coverage are not disclosed.
-   **Conflicting information:** different reports or datasets provide
    inconsistent figures or claims.
-   **Methodological uncertainty:** reporting boundaries, definitions,
    assumptions, or calculation methods differ.
-   **Evidence-quality uncertainty:** information is unaudited, weakly
    sourced, outdated, or not independently verified.

## 5. Research gap

Kadavath et al. demonstrate that language models can produce useful
estimates of answer correctness and whether they are likely to know an
answer, but the study does not establish whether these capabilities can
evaluate the reliability of environmental evidence.

The domain-specific gap for this project is therefore:

> **It remains to be tested whether LLM self-evaluation signals can be
> adapted to distinguish uncertainty about the model's answer from
> uncertainty caused by incomplete, conflicting, or methodologically
> inconsistent environmental evidence.**

This is a proposed research gap to investigate, not a claim that no
related work exists. The broader literature on uncertainty estimation,
retrieval, source evaluation, and environmental data quality should also
be reviewed before making a definitive novelty claim.

## 6. Implications for the proposed research

The paper motivates including a **model self-evaluation** component in
the conceptual framework. However, that component should be evaluated
separately from evidence quality.

A possible experimental design is to present an LLM with environmental
claims under controlled evidence conditions:

1.  Complete and internally consistent evidence.
2.  Evidence with key fields or baselines missing.
3.  Evidence containing conflicting reported values.
4.  Evidence using different definitions or reporting boundaries.
5.  Evidence with weak or unverified provenance.

For each scenario, record the model's answer, its self-reported
confidence or answer-correctness estimate, the evidence it cites, the
limitations it identifies, and whether it appropriately qualifies or
abstains from a conclusion. Compare these outputs with an independently
prepared reference assessment.

The central test is not simply whether confidence falls when information
is missing. It is whether the model identifies *why* the conclusion is
uncertain and whether its stated confidence is consistent with
independently assessed answer quality and evidence sufficiency.

## 7. Questions for the research log

-   Does P(True) measure confidence in the conclusion, confidence in the
    evidence, or a mixture of both?
-   Can a model distinguish "I do not know" from "the available
    environmental evidence is insufficient"?
-   Does adding credible source material improve the model's ability to
    identify limitations, or merely increase its confidence?
-   How should confidence be evaluated when there is no single
    definitive ground-truth answer?
-   What independent criteria should be used to score evidence
    completeness, consistency, and provenance?

## Reference

Kadavath, S., Conerly, T., Askell, A., et al. (2022). *Language Models
(Mostly) Know What They Know*. arXiv:2207.05221.
https://arxiv.org/abs/2207.05221

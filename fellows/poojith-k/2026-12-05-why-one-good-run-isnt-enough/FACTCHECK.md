# Claim ledger

| ID | Beat | Claim | Source and scope |
| --- | --- | --- | --- |
| T1 | B00 | The presenter introduces the topic and discloses AI narration. One observed demo supplies one observation. | Series intro convention and current Kokoro production plan. The repeated-run question motivates the example. |
| T2 | B01 | In the invented task, five scores are 100, 100, 100, 100 and 0. A pass is a fully correct calendar copy. | Original teaching example. Score is the percentage of appointments copied correctly. Each complete run scores 100, and the missed batch scores 0. No benchmark data. |
| T3 | B02 | Agent A has mean 80 and observed minimum 0. Agent B has five scores of 80, so its mean and observed minimum are both 80. | Arithmetic from the invented scores. A: (100+100+100+100+0)/5 = 80, min = 0. B: (80+80+80+80+80)/5 = 80, min = 80. |
| T4 | B02 | Only Agent A passes in this sample under the full-completion threshold. | Original example with pass defined as 100. A passes four times and B passes zero times. A minimum is only the lowest score in the observed sample. |
| T5 | B03 | Pass^k (spoken “pass-hat-k”) is the probability all k independent, identically distributed trials of one task succeed, averaged over tasks. Pass@k uses the event that at least one succeeds. | Yao et al. (2024), §3, “Pass^k metric” paragraphs, including the definition and displayed estimator. |
| T6 | B04 | With four successful runs out of five, six of ten distinct pairs both pass. The example estimate of pass^2 is 60%, compared with 80% for a single trial. | Yao et al. (2024), §3, “Pass^k metric” estimator, applied to the invented sample. C(5,2)=10 total pairs and C(4,2)=6 passing pairs. Single-trial estimate = 4/5. The pairs are chosen from the observed runs without replacement, so the estimate is not (4/5)^2. The calculation is task-specific and illustrative. The spoken name is “pass-hat-two.” |
| T7 | B05 | Set a pass condition, repeat the task and report the mean, observed minimum and all-pass rate when relevant. | Evaluation recommendation drawn from T3–T6 and the purpose of the metric in Yao et al. §3. No guarantee about future runs. |

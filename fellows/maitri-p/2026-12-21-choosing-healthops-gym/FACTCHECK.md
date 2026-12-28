# FACTCHECK — healthops-gym-plan

This week is research and planning. Nothing is built, and no number in the video comes from my own experiments. Every number below is from a published source, checked on 28 Dec 2026.

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | On ITBench, AI agents solved only about 11–14% of on-call (SRE) incidents (B01) | TRUE: 13.8% of SRE scenarios in the arXiv version (Feb 2025); 11.4% in the ICML 2025 version | Jha et al., ITBench, arXiv:2502.05352; ICML 2025 / PMLR v267 |
| 2 | On AIOpsLab, fixing the problem (mitigation) was among the hardest steps (work report only) | TRUE as a finding: agents did well on detection and localization and worse on root cause analysis and mitigation | Chen et al., AIOpsLab, arXiv:2501.06706 |
| 3 | After the July 2024 CrowdStrike update, 759 of 2,232 hospitals studied (34%) lost internet-facing services (B01; narrated as "hit 34% of hospitals studied") | TRUE: measured as network responsiveness of internet-facing services; the study did not assess patient harm, and CrowdStrike disputed the analysis | Dameff, Tully et al., *JAMA Network Open* (2025), doi:10.1001/jamanetworkopen.2025.30226 |
| 4 | Ransomware outages kept hospital systems down for about 17–19 days on average (work report only) | TRUE as an industry estimate: about 17 days across 2018–2024 and 18.71 days for Jan–Oct 2023 | Comparitech, via Healthcare IT News and Statista |
| 5 | Learning Environments has 9 projects, none on incident response or healthcare IT; Security has 1; Compute & Execution and Formal Proof have none (B02 card: none on incident response or healthcare IT) | As reported by me from reviewing the team repo this week | Team repo review |
| 6 | Earliest-deadline-first is a very strong baseline for GPU scheduling (work report only) | TRUE: EDF is optimal for preemptive single-processor deadline scheduling (Liu & Layland, 1973), which makes it a hard baseline to beat | Liu & Layland, *J. ACM* 20(1), 1973 |
| 7 | HealthOps Gym system, failures, observations, actions, reward and 8-week plan (B03–B04) | A plan, not a result, as described in my notes | Project proposal (this week) |

**Length:** cut to 1:00 by request. The full detail is in the work report.

**Corrected from the notes:** the notes said "21–27 Nov". Week 14 is 21–27 Dec 2026, so the video and files use Dec.

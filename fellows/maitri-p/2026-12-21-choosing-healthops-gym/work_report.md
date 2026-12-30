# Week 14: Choosing the Next Project — HealthOps Gym: Industry Mapping, Healthcare Infrastructure Research, Overlap Check and an 8-Week Plan

- **Week:** 21 – 27 Dec 2026
- **Group:** RL Environment
- **Project:** HealthOps Gym (Learning Environments vertical), proposed, awaiting approval
- **Primary systems investigated:** AIOps Benchmarks (AIOpsLab, ITBench, Cloud-OpsBench), Agent Security (MCP Tool Poisoning, AgentDojo), Data Shared Tasks (CheckThat! 2026, BioASQ 2026, TREC RAG), Hospital Outage Studies, Healthcare IT Tooling (Orthanc, HAPI FHIR, Synthea, Chaos Mesh, kind / k3d)
- **Previous project:** Policy Decompilation, finished (see [Week 13](../2026-12-14-small-copies-exact-code/))
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

Last week (14 – 20 Dec) wrapped up Policy Decompilation with the final report, the smaller-network results, and the updated app and demo.

This week was about choosing and planning the next project. Five streams:

1. **Industry mapping:** where AI is creating lasting demand.
2. **Healthcare infrastructure research:** real problems in hospital IT.
3. **Literature review:** benchmarks for AI agents in IT operations, agent security, and data shared tasks.
4. **Overlap check:** all 12 research verticals and every existing team project.
5. **Ideas, shortlist and plan:** about 10 ideas, 5 shortlisted, HealthOps Gym chosen, requirements gathered and an 8-week plan written.

**Chosen project, HealthOps Gym:** a simulator of a hospital's IT system where an AI agent learns to find and fix outages. It is scored on how much an outage delays patient care, not just on whether the service comes back.

## 2. Where AI Is Creating Lasting Demand

- AI infrastructure and inference
- Cloud and data platforms
- AI safety and evaluation
- Cybersecurity
- Healthcare and biotech
- Energy

**Narrowed to:** where cloud, DevOps and AI infrastructure meet healthcare.

## 3. Healthcare Infrastructure Problems Studied

- Hospital outages hurting patient care.
- Hospitals depending on cloud vendors they can't control.
- Clinical AI getting worse without anyone noticing.
- Running imaging AI inside hospitals with limited GPUs.
- Keeping cloud setups HIPAA-safe.

## 4. Literature Reviewed

| Group | What was reviewed |
| :--- | :--- |
| AI agents in IT operations | AIOpsLab, ITBench, Cloud-OpsBench |
| Agent security | MCP tool poisoning, AgentDojo |
| Data shared tasks | CheckThat! 2026, BioASQ 2026, TREC RAG |

**Key numbers (from published research, not my experiments):**

| Finding | Number | Source |
| :--- | :--- | :--- |
| On-call (SRE) incidents solved by AI agents on ITBench | about 11–14% (13.8% arXiv version; 11.4% ICML version) | Jha et al., 2025 |
| Hardest step for agents on AIOpsLab | fixing the problem (mitigation), after root cause analysis | Chen et al., 2025 |
| Hospitals that lost internet-facing services after the July 2024 CrowdStrike update | 759 of 2,232 studied (34%) | *JAMA Network Open*, 2025 |
| Average hospital downtime from ransomware | about 17–19 days (industry estimates) | Comparitech |

The CrowdStrike study measured network responsiveness only. It did not assess patient harm, and CrowdStrike disputed the analysis. Full references are in [SOURCES.md](SOURCES.md).

## 5. Overlap Check: 12 Verticals and Existing Team Projects

| Vertical | Existing projects | Relevant gap |
| :--- | :---: | :--- |
| Learning Environments | 9 | none on incident response or healthcare IT |
| Security | 1 | very little coverage |
| Compute & Execution | 0 | open |
| Formal Proof | 0 | open |

## 6. Ideas and Shortlist

About 10 ideas were explored.

**Dropped (overlap with existing work):** server autoscaling, medical diagnosis, medical chatbot reliability.

**Shortlisted (each with full scope and milestones):**

| Idea | Note |
| :--- | :--- |
| Checking AI-written cloud setups for HIPAA gaps | |
| Keeping hospital AI running during cloud outages | |
| GPU scheduling for hospital imaging AI | riskier than it looked: earliest-deadline-first is a very strong baseline |
| Safe rollout of clinical model updates | |
| **HealthOps Gym** | **chosen** |

## 7. HealthOps Gym: Requirements

| Part | Requirement |
| :--- | :--- |
| **System** | imaging store, health-data API and database, AI inference service, queue, network |
| **Failures** | crashes, memory leaks, bad deployments, full disks, slow database, network cuts, expired certificates, traffic spikes, plus a hidden set for testing |
| **Observations** | alerts, metrics, logs, time of day |
| **Actions** | restart, roll back, scale, fail over, reroute, pause routine jobs, page a human |
| **Reward** | biggest penalty for late urgent scans (e.g. stroke CTs); penalties for lost results and unsafe actions |
| **Agents compared** | scripted runbooks, a prompted LLM agent, a reinforcement learning agent |

## 8. 8-Week Plan (if approved)

| Weeks | Work |
| :--- | :--- |
| 1–2 | Build the simulator |
| 3–4 | Baseline agents (runbooks, prompted LLM agent) |
| 5–6 | RL training and tests on unseen failures |
| 7–8 | Analysis, report and demo |

**Tools explored:** Gymnasium, Stable-Baselines3, Orthanc (open-source imaging store), HAPI FHIR (health-data server), local Kubernetes (kind, k3d), Chaos Mesh (failure injection), Synthea (synthetic patients), and public de-identified CT datasets.

## 9. What This Does NOT Prove

- Nothing is built yet, so there is no evidence that an RL agent will beat scripted runbooks.
- The project is still waiting for approval.
- Whether the simulator is realistic enough has to be shown later.

## 10. Risks

- **Simulator too simple:** results may not transfer to real systems. The plan includes a check on a small real Kubernetes setup.

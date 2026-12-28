# Friction Log: Week 14 — Choosing the Next Project: HealthOps Gym

**Project:** HealthOps Gym (Learning Environments vertical), proposed, awaiting approval  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Dec 21 to Dec 27, 2026

---

## 1. Focus of the week

- **Industry mapping:** where AI is creating lasting demand (AI infrastructure and inference, cloud and data platforms, AI safety and evaluation, cybersecurity, healthcare and biotech, energy), narrowed to where cloud, DevOps and AI infrastructure meet healthcare.
- **Healthcare infrastructure research:** hospital outages, dependence on cloud vendors, clinical AI drift, imaging AI on limited GPUs, HIPAA-safe cloud setups.
- **Literature:** AIOpsLab, ITBench, Cloud-OpsBench; MCP tool poisoning, AgentDojo; CheckThat! 2026, BioASQ 2026, TREC RAG.
- **Overlap check:** all 12 research verticals and every existing team project.
- **Choosing and planning:** about 10 ideas, 5 shortlisted, HealthOps Gym chosen, requirements gathered, 8-week plan written, tools explored.

## 2. What was tried, and what was expected

- **Start from demand, then narrow.** Expectation: a project at the meeting point of cloud, DevOps, AI infrastructure and healthcare would be both useful and in demand.
- **Check every vertical and project before choosing.** Expectation: avoid repeating work the team already has, and find an open gap.
- **Write full scope and milestones for each shortlisted idea.** Expectation: a fair comparison, so risks show up before committing.
- **Score the agent on patient care, not uptime.** Expectation: a reward that reflects what matters in a hospital (late urgent scans, lost results, unsafe actions) makes the environment different from existing AIOps benchmarks.

## 3. Points of resistance, and next steps taken

### Early ideas overlapped existing team projects
- **Resistance:** several first ideas (server autoscaling, medical diagnosis, medical chatbot reliability) overlapped work already in the team repo.
- **Next step:** dropped them and focused on the gaps found in the overlap check. Learning Environments has 9 projects, but none on incident response or healthcare IT.

### GPU scheduling was riskier than it looked
- **Resistance:** for scheduling imaging AI on limited GPUs, a classic rule (earliest-deadline-first) is a very strong baseline, so a learned scheduler might not beat it.
- **Next step:** kept it on the shortlist with that risk written down, and chose HealthOps Gym instead.

### The simulator might be too simple
- **Resistance:** if the simulated hospital system is too simple, results may not transfer to real systems.
- **Next step:** the plan includes a check on a small real Kubernetes setup (kind / k3d with Chaos Mesh failure injection).

### Unresolved
- Whether an RL agent can beat scripted runbooks and a prompted LLM agent. Nothing is built yet.
- Whether the simulator is realistic enough for results to transfer.
- Approval of the project.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md)
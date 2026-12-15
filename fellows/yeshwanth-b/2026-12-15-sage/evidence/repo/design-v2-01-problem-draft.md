# 01 · Problem statement

Status: **draft, for review** · Branch: `design/v2` · Date: 2026-12-14
Next: [02-requirements.md](02-requirements.md) (not started)

## In one sentence

Companies have to check documents and messages against rules before they sign or send them. Today people do this by hand, which is slow and inconsistent, and nobody trusts an AI check whose reasoning they can't see. **SAGE checks an artifact against a rule pack and returns findings that cite their evidence: the exact text in the artifact and the exact rule it is measured against. It runs inside the tools where the review already happens.**

## The work SAGE takes on

An **artifact** is something a person produced and someone has to approve: a contract, a marketing email, a social post, a chatbot reply.
A **rule pack** is the set of rules it must meet: a regulation, an internal policy or a negotiation playbook. It is versioned, because rules change.

Before an artifact goes out or gets signed, a reviewer:

1. **Searches**: works out which rules apply to it.
2. **Audits**: decides for each rule whether the artifact complies, violates it, or doesn't address it.
3. **Verifies**: points to the clause or sentence behind each decision, so that someone else can check it.
4. **Records**: keeps the decision and its reason, in case anyone asks later (an auditor, a regulator, a court).

SAGE does steps 1 to 4 as a first pass. A person makes the final decision.

## Who is involved

| Role | Example | What they want |
|---|---|---|
| **Requester** | Sales rep sending an NDA; marketer drafting a campaign | A fast "OK or not, and what to fix" without waiting in a queue |
| **Reviewer** (the user) | In-house counsel, legal ops, compliance analyst | Fewer items to read in full; every flag explained; no false alarms |
| **Buyer** | General counsel, chief compliance officer | Throughput, consistency, an audit trail, lower risk |
| **Platform buyer** (the "cog" case) | A contract-management, marketing-approval or AI-chatbot product | A check API to build into their own product, so they don't build one themselves |

## Why now, and why trust is the hard part

- The market is paying for this. Norm Ai, the closest match, raised a $120M Series C in July 2026 and runs inside Microsoft 365 Copilot. Contract review is a crowded, well-funded field (Harvey, Spellbook, Ivo; Microsoft's Legal Agent in Word), and GRC automation raised large rounds in 2026 (Complyance $20M, Comp AI $34M).
- Regulators expect review of AI-written content. FINRA holds AI-generated communications to the same supervision rules as any other communication. Its Regulatory Notice 26-14 (July 2026) proposes modernizing how communications are reviewed and approved.
- Trust is the bottleneck. In surveys, only 42% of compliance staff trust what AI tools produce, and 58% require a person to validate AI output. 45% of APAC compliance teams cite high false-positive rates. A check that can't show its evidence just adds one more thing to re-review.

**So the differentiator is verifiability, not fluency.** Every finding must be checkable in seconds by a person who looks at two highlighted spans.

## What a wrong answer costs

| Error | Example | Cost | Design consequence |
|---|---|---|---|
| **Missed violation** (false negative) | An NDA lets the other side keep confidential information after termination; SAGE says it complies | A bad term gets signed; regulatory exposure | Favor recall on violations; when unsure, send to a person instead of passing it |
| **False alarm** (false positive) | Compliant marketing copy flagged as promissory | Reviewer time; people learn to ignore flags | Measure the false-alarm rate as a first-class metric next to recall |
| **Unsupported finding** | Right verdict, but the cited clause doesn't say that | Trust is lost, and the evidence is what the buyer is paying for | Every quoted span is checked against the source text; a finding that fails the check is never shown as verified |
| **Silent rule drift** | The rule pack was updated, and old results cite the old version | Audit trail no longer holds up | Every finding records the rule-pack version it was checked against |

Escalating to a person (**NEEDS_REVIEW**) counts as a correct outcome when the evidence is unclear, not as a failure.

## How it fits into existing workflows

Reviewers already work in Word, email, chat tools and AI assistants. SAGE should be one more step inside those tools, not a new app to open.

- **One engine, thin adapters:** `check(artifact, rule_pack) → findings` behind an API.
- **First adapter: an MCP server.** One integration reaches Claude, ChatGPT and Microsoft Copilot Studio.
- **Second adapter: a Word add-in.** Each finding appears as a comment on the exact clause.
- **The platform buyer** calls the same API directly.

## Order of rule packs: start with what can be checked

| Stage | Rule pack | Why at this point | Ground truth |
|---|---|---|---|
| 1 | **NDAs against a fixed set of standard terms** | One document type, a closed rule set, public expert labels with evidence spans | [ContractNLI](https://stanfordnlp.github.io/contract-nli/): 607 NDAs × 17 hypotheses, labelled entailed / contradicted / not mentioned, with evidence spans |
| 2 | **Commercial contracts against a playbook** | Longer documents, more clause types, company-specific rules | [CUAD](https://www.atticusprojectai.org/cuad): 510 contracts, 41 clause types, expert-labelled |
| 3 | **Marketing communications against FINRA Rule 2210 and the SEC Marketing Rule** | A second domain with no code changes proves the engine is general; rules need interpretation | Built by us: statements quoted in public SEC/FINRA enforcement actions plus written compliant/non-compliant pairs. Labels and method published |
| Later | Harder cases | A rule pack updated mid-stream, conflicting rules, checks that span several documents | Defined once stages 1 to 3 have numbers |

Licences for ContractNLI and CUAD are confirmed in step 5 (evals) before either is used.

## How it makes money (the unit of value)

The unit is **one check**: one artifact against one rule pack. It is priced per check, or per seat with a monthly check allowance. The two kinds of buyer pay differently:

- Teams pay through the plugins, for reviewer time saved and the audit trail.
- Platforms pay through the API, to get a verified check without building one.

This is a model of how the product would be sold, not a claim of revenue or users.

## Out of scope for v2

- **Final approval or legal advice.** SAGE produces findings; a person decides.
- **Drafting or redlining** (suggested replacement text). This could be a later step, built on top of the findings.
- **Customer and transaction monitoring** (KYC/AML). It needs structured data and personal data, and it is a different engine.
- **Multi-tenant billing and self-serve sign-up.** Authentication per caller is in scope; billing isn't.
- **Uploading arbitrary rule documents through the UI.** v2 rule packs are curated and versioned in the repo.

## How we'll know it works (filled in by step 2)

- **Findings:** precision and recall of violations, and the false-alarm rate.
- **Evidence:** the share of findings whose evidence spans match the labelled spans, and the share whose quotes exist verbatim in the source.
- **Abstention:** how often a check goes to NEEDS_REVIEW, and accuracy on the checks that don't.
- **Operations:** latency and cost per check, and integration effort (lines of adapter code per host).

## Open questions

1. **NOT_ADDRESSED:** if an NDA doesn't mention a term the playbook requires, is that a separate verdict or a VIOLATES? ContractNLI keeps "not mentioned" separate. My proposal: keep the four verdicts COMPLIES, VIOLATES, NOT_ADDRESSED and NEEDS_REVIEW, and let each rule pack decide whether NOT_ADDRESSED counts as a violation.
2. **What happens to question answering:** SAGE v1 answers free-form questions such as "Can I…?". My proposal: treat a question as one more artifact type (a scenario). It keeps the v1 eval set usable and shares one engine.
3. **Demo story for a founder:** the 90-second demo is either the Word add-in commenting on an NDA, or an AI assistant calling the MCP tool. This is decided in the build plan (step 7).

## Sources

- [Norm Ai: $120M Series C](https://www.under30ceo.com/compliance-software-norm-ai-series-c/)
- [Norm Ai: compliance agent for Microsoft 365 Copilot](https://fintech.global/2026/05/22/norm-ai-launches-compliance-agent-for-microsoft-365/)
- [FINRA Regulatory Notice 26-14](https://www.finra.org/sites/default/files/2026-07/Regulatory-Notice-26-14.pdf)
- [FINRA guidance on AI tools (Bloomberg Law)](https://news.bloomberglaw.com/esg/finra-guides-firms-to-build-investor-protections-around-ai-tools)
- [Kiteworks: compliance teams' trust in AI output](https://www.kiteworks.com/regulatory-compliance/ai-compliance-challenges-data-trust/)
- [Corporate Compliance Insights news roundup, July 16, 2026](https://www.corporatecomplianceinsights.com/news-roundup-july-16-2026/)
- [Fenergo: APAC compliance teams' manual workload](https://www.fenergo.com/newsroom/66ofapaccomplianceteamsremainheavilymanualdespitegrowingaiintent)
- [Best AI contract review tools in 2026](https://dynamicbusiness.com/featured/tech-tuesday/tech-tuesday-the-best-ai-contract-review-tools-in-2026.html)
- [Complyance raises $20M](https://techcrunch.com/2026/02/11/complyance-raises-20m-to-help-companies-manage-risk-and-compliance)
- [Comp AI raises $34M](https://siliconangle.com/2026/09/17/compliance-automation-startup-comp-ai-raises-34m-to-push-into-security/)

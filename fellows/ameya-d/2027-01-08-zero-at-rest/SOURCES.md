# SOURCES — A Production RAG That Costs $0 at Rest (Donor-Assistant Ep. 11)

Primary (repo: donor-assistant):
- DECISIONS.md — D40 (deploy target: Neon + Lambda container with Function URL; 89 MB / 512; cold 18.9 s; warm 1.9 s $0.0003; gate PASS 0.890; e2e 3/3; rejected RDS/Aurora/App Runner and the VPC-to-Bedrock reason), D42 (gate wired into deploy.sh), D43 (monitoring/ops; three deploy-script bugs; secrets, versioned tags, rollback).
- PANEL_NOTES.md — line 17 (Deploy: "$0 at rest; warm answer about 2 s, $0.0003").
- deploy/ — deploy.sh, deployer-policy.json, IaC.
- RUNBOOK.md — deploy + rollback runbook.

External:
- Neon (Postgres + pgvector), AWS Lambda / ECR / Secrets Manager / Bedrock — the deploy targets. Cost figures ($14 / $44 / $5+) are the repo's own estimates recorded in D40.

No external numbers introduced beyond D40's recorded estimates. No "trained model" claim.

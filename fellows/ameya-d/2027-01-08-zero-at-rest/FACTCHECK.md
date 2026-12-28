# FACTCHECK — A Production RAG That Costs $0 at Rest (Donor-Assistant Ep. 11)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| Neon (Postgres + pgvector) for data | DECISIONS.md D40 | "Neon free tier (AWS us-east-1) for the database" |
| AWS Lambda container (ECR image, Lambda Web Adapter, Function URL) for the app | DECISIONS.md D40 | "Lambda (container image from ECR, Lambda Web Adapter, Function URL) for the FastAPI app" |
| Both scale to zero = $0 at rest | DECISIONS.md D40; PANEL_NOTES.md line 17 | "both scale to zero ($0 at rest)"; "$0 at rest" |
| Neon holds 20,253 orgs + 19,466 vectors in 89 MB | DECISIONS.md D40 | "Neon holds 20,253 orgs and 19,466 vectors in 89 MB" |
| Free-tier limit 512 MB | DECISIONS.md D40 | "(free tier limit 512 MB)" |
| Cold start 18.9 s | DECISIONS.md D40 | "Cold start 18.9 s (first call after deploy)" |
| Warm answer 1.9 s, $0.0003 | DECISIONS.md D40 | "Warm answer 1.9 s, $0.0003" |
| Gate against Neon PASS, groundedness 0.890 | DECISIONS.md D40 | "Gate against Neon: PASS, groundedness 0.890" |
| End-to-end tests on live URL: 3/3 | DECISIONS.md D40 | "End-to-end tests on the live URL: 3/3 pass" |
| Rejected RDS ~$14/mo | DECISIONS.md D40 | "RDS (about $14/month ...)" |
| Rejected Aurora Serverless v2 ~$44/mo | DECISIONS.md D40 | "Aurora Serverless v2 (about $44/month at its minimum ...)" |
| Rejected App Runner ~$5+/mo idle | DECISIONS.md D40 | "App Runner (about $5+/month even idle)" |
| All rejected need VPC plumbing to reach Bedrock | DECISIONS.md D40 | "a VPC: Lambda in a VPC needs a NAT gateway ... or VPC endpoints to reach Bedrock"; "same VPC issue" |
| 3 deploy-script bugs: Git Bash path rewrite, Windows CLI /tmp, AWS CLI 2.30 missing function-URL-permission flag | DECISIONS.md D43 | "Git Bash rewrote /aws/lambda/... into a Windows path; the Windows CLI could not read a /tmp file; AWS CLI 2.30 lacks the flag for the second function URL permission (added with boto3; the URL returned 403 until then)" |
| IaC, secrets in Secrets Manager, versioned tags, rollback, gate before build | DECISIONS.md D43; D42 | "Secrets in Secrets Manager"; "Immutable, versioned image tags ... rollback script"; "deploy.sh runs unit tests and the gate before building" |

## Honesty guards applied
- No "trained model" claim (shipped path has none; this is a deployment episode).
- All figures are the first-cloud-deploy D40 measurements (image v20261022-1630-aec6429).
- "$0 at rest" is the measured scale-to-zero claim, not a projected cost.

## Could NOT confirm / notes
- D40 states cold start is "the first call after a deploy"; narration matches. No number was unconfirmed.

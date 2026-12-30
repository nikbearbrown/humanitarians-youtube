# Frictional Log — aws-services

## 2026-12-27 — Build Explainer Video on AWS Services in 16:9 format

Drafted by Claude Code from the video build folder (`claude-liam-aws-services`).

- **Work and expectation:** I turn my notes on eleven AWS services into a 12-beat explainer (voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain what each service does and how they fit together to run an application.
- **What I try, by date:**
  - *27 Dec:* open by correcting a simple picture of AWS: it is not one product, but a set of services.
  - *27 Dec:* group the services by what they are for: storage, computing, networking, security and cost.
  - *27 Dec:* pair services that are easy to confuse, such as S3 with EBS, EC2 with EKS, and IAM with STS.
- **Where it resists, and what I do next, by date:**
  - *27 Dec, a list is not an explanation:* my notes describe the services one by one, in a different order. The video groups them, and links ECR to EKS by showing that EKS pulls its images from ECR.
  - *27 Dec, details missing from the notes:* that link, comparing EBS to a disk, and S3 as the Pod Identity example are general knowledge. They were pointed out to me before I approved the narration.
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, and traced each claim to the notes in `FACTCHECK.md`. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the source notes and approved the narration with pauses kept.
- **What I understand:** the services answer separate questions: where the data lives, where the containers run, who may use what, and what it costs. For Carry the Couch, S3, ECR and IAM came first because they can stay in place cheaply, while EKS is only needed during a test session.
- **Evidence:** [beat_sheet.json](beat_sheet.json)

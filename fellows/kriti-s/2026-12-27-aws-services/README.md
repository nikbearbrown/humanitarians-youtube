# Explainer — AWS Services: What Each One Does

- **Week:** 21 – 27 Dec 2026
- **Type:** Topic explainer
- **Explainer video:** [Explainer video](https://drive.google.com/file/d/11UvwkpaJzZzzluHEsOR1u66_bMVFeD7s/view?usp=drive_link)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat explainer (about 1 minute 57 seconds, 16:9) of **Amazon Web Services (AWS)**, a set of cloud services for computing, storage, networking, security and managing applications.

The explainer walks through eleven services:

| Area | Service | What it does |
|---|---|---|
| **Storage** | Amazon S3 | Stores and retrieves files and data as objects |
| | Amazon EBS | Gives a virtual server its own persistent block storage |
| **Computing** | Amazon EC2 | Provides scalable virtual servers |
| | Amazon EKS | Managed Kubernetes for applications packed in containers |
| | Amazon ECR | Stores and distributes Docker images |
| **Networking** | Amazon VPC | An isolated virtual network that you control |
| | Elastic Load Balancing | Spreads incoming traffic across several targets, so the service stays available |
| **Security** | AWS IAM | Manages identities, roles and permissions |
| | AWS STS | Hands out temporary credentials instead of permanent ones |
| | EKS Pod Identity | Lets an application in Kubernetes use AWS resources without credentials stored inside it |
| **Cost** | AWS Budgets | Watches spending and sends an alert at a limit you set |

**Link to Carry the Couch:** in [week 14](../2026-12-27-week-14-project-update/README.md), the first AWS resources were created for the simulation service: a private S3 bucket, three ECR image repositories, and an IAM role that lets GitHub publish images. The plan is to run the service on EKS, in a cluster created for each test session.

Source: my own notes on AWS services.

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- Explainer video: [Explainer video](https://drive.google.com/file/d/11UvwkpaJzZzzluHEsOR1u66_bMVFeD7s/view?usp=drive_link)
- Progress video: [Progress video](https://drive.google.com/file/d/1rq2tpUA4ZZVMXER2tz-G5NvSmm3hfVv4/view?usp=sharing)

## Attribution and Contribution

Work by Kriti S.: my notes on AWS services structured into a 12-beat explainer (`claude-liam-aws-services`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: writing the source notes on the eleven services. AI assistance: Claude Code built the beat sheet and Remotion scenes and traced each claim to the notes.

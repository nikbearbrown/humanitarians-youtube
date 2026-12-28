# AWS Services, Explained — Beat Sheet

**Slug:** `claude-liam-aws-services` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:57 (116.9s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 5.8s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, explaining AWS services. |
| B01 | overview (BLUF) | 0:06 | 10.9s | BrutalistHesitantWriter |  | Amazon Web Services is not one product. It is a set of cloud services for computing, storage, networking, security and managing applications. |
| B02 | body: storage | 0:17 | 12.0s | UpdCompare |  | Start with storage. Amazon S3 stores and retrieves files and data as objects. Amazon EBS gives a virtual server its own persistent block storage, like a disk. |
| B03 | body: compute | 0:29 | 12.7s | UpdCompare |  | For computing, Amazon EC2 provides virtual servers that scale with your workload. Amazon EKS is managed Kubernetes: it deploys and runs applications packed in containers. |
| B04 | body: ECR | 0:41 | 9.6s | UpdFlow |  | Those containers start as Docker images. Amazon ECR stores the images, and EKS pulls them from there to run your application. |
| B05 | body: networking | 0:51 | 12.6s | UpdFlow |  | For networking, Amazon VPC gives you an isolated virtual network that you control. Elastic Load Balancing spreads incoming traffic across several targets, so the service stays available. |
| B06 | body: IAM and STS | 1:04 | 12.3s | UpdCompare |  | For security, IAM decides who you are and what you may do, through identities, roles and permissions. AWS STS hands out temporary credentials instead of permanent ones. |
| B07 | body: Pod Identity | 1:16 | 11.9s | UpdFlow |  | Applications need access too. EKS Pod Identity lets an app in Kubernetes use AWS resources through IAM permissions, with no credentials stored inside it. |
| B08 | body: Budgets | 1:28 | 7.8s | UpdFlow |  | Finally, AWS Budgets watches what you spend, and sends an alert when spending reaches a limit you set. |
| B09 | verdict | 1:36 | 7.3s | PiVerdict |  | AWS services: store the data, run the containers, control the access, and watch the cost. |
| B10 | your turn handoff | 1:43 | 9.2s | ClaudeComposerAsk |  | Your turn: 'I want to run a containerized web app on AWS. Which of these services do I need, and in what order should I set them up?' |
| B11 | outro | 1:52 | 4.9s | ClaudeTitleOutro |  | AWS Services, Explained. At Nik Bear Brown. |

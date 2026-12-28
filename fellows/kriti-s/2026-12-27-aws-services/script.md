# AWS Services, Explained — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, explaining AWS services.

### B01 · overview (BLUF)
> Amazon Web Services is not one product. It is a set of cloud services for computing, storage, networking, security and managing applications.

### B02 · body: storage
> Start with storage. Amazon S3 stores and retrieves files and data as objects. Amazon EBS gives a virtual server its own persistent block storage, like a disk.

### B03 · body: compute
> For computing, Amazon EC2 provides virtual servers that scale with your workload. Amazon EKS is managed Kubernetes: it deploys and runs applications packed in containers.

### B04 · body: ECR
> Those containers start as Docker images. Amazon ECR stores the images, and EKS pulls them from there to run your application.

### B05 · body: networking
> For networking, Amazon VPC gives you an isolated virtual network that you control. Elastic Load Balancing spreads incoming traffic across several targets, so the service stays available.

### B06 · body: IAM and STS
> For security, IAM decides who you are and what you may do, through identities, roles and permissions. AWS STS hands out temporary credentials instead of permanent ones.

### B07 · body: Pod Identity
> Applications need access too. EKS Pod Identity lets an app in Kubernetes use AWS resources through IAM permissions, with no credentials stored inside it.

### B08 · body: Budgets
> Finally, AWS Budgets watches what you spend, and sends an alert when spending reaches a limit you set.

### B09 · verdict
> AWS services: store the data, run the containers, control the access, and watch the cost.

### B10 · your turn handoff
> Your turn: 'I want to run a containerized web app on AWS. Which of these services do I need, and in what order should I set them up?'

### B11 · outro
> AWS Services, Explained. At Nik Bear Brown.

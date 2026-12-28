# SOURCES — One File, Four Services

## Provenance (what Sai supplied)

- 2026-12-18: "lets work on the blog part first. for first video, lets make a short video simply explaining
  aws s3, sqs, lambda and step function. use images from aws blog, do not use equations"
- No specific post was named. I searched the AWS blogs (aws.amazon.com/blogs) for posts whose figures explain
  these four services, downloaded six candidate posts and 23 figures, and picked by contact sheet. The pages
  fetched without a block (HTTP 200).

## Source table

| What | Where | Used for |
|---|---|---|
| "Building scalable serverless applications with Amazon S3 and AWS Lambda", AWS Compute Blog, James Beswick, May 26, 2020 | https://aws.amazon.com/blogs/compute/building-scalable-serverless-applications-with-amazon-s3-and-aws-lambda/ | B01, B02 |
| Figure "S3 passes event details to Lambda" | `images/src/aws00.png` (919×319) | B01 |
| Figure "Lambda scaling up as events queue grows" | `images/src/aws01.png` (659×455) | B02 |
| "Get Started with Amazon S3 Event Driven Design Patterns", AWS Architecture Blog, Micah Walter, Aditya Pendyala, Divyesh Sah, September 27, 2021 | https://aws.amazon.com/blogs/architecture/get-started-with-amazon-s3-event-driven-design-patterns/ | B03 |
| Figures 4 and 5 (point-to-point; queued point-to-point) | `images/src/aws02.jpg` (1028×290), `aws03.jpg` (1254×301) | B03 |
| "Build an ETL process for Amazon Redshift using Amazon S3 Event Notifications and AWS Step Functions", AWS Big Data Blog, Ziad Wali, August 31, 2023 | https://aws.amazon.com/blogs/big-data/build-an-etl-process-for-amazon-redshift-using-amazon-s3-event-notifications-and-aws-step-functions/ | B04, B05, the evidence port |
| The workflow in Workflow Studio (4th image) | `images/src/aws04.jpg` (1011×639) | B04 |
| The solution workflow (1st image) | `images/src/aws05.jpg` (841×451) | B05 |
| AWS mark | `icons/logos/aws/aws-01.png` (existing) | plate kickers (LOGO LAW) |
| Our laptop run | `evidence/pipeline.py` → `pipeline.out`; versions in `requirements.lock` | B06, the verdict's counts |

Figure licence: every page's footer reads "© 2026, Amazon Web Services, Inc. or its affiliates. All rights
reserved." Used credited on Sai's instruction ("use images from aws blog"), the terms he set for the Netflix
reels. One sidecar per figure (post, URL, original file name, size, sha256).

## Week-scope commits

None. This reel's source is three blog posts, not a repository.

## Honesty log

- **Order.** Sai listed S3, SQS, Lambda, Step Functions. The reel teaches S3 → Lambda → SQS → Step Functions,
  because the SQS figure (Walter's Figure 5) is "add a queue in front of the function" and needs the function
  first. All four are covered.
- **B05 simplifies one hop.** In Wali's pipeline an EventBridge schedule starts the workflow, and the workflow
  runs a Lambda function that pulls the SQS messages. The narration says "Step Functions starts a workflow that
  collects those messages" and leaves EventBridge, SNS (the rejected-file email) and Redshift's name out, to
  keep the reel to the four services. All three are visible on the figure.
- **The laptop run is a port, not AWS.** moto answers every S3, SQS and Step Functions call locally, and its
  Step Functions interpreter really executes the state machine. The verify function runs as plain Python fed
  the real S3 events (moto runs Lambda code only inside Docker); the workflow reads SQS with Step Functions'
  own SQS call instead of a Lambda; no Redshift. The title says "with moto standing in for AWS".
- **A step that did not run.** Deleting the read messages from a Step Functions Map state failed under moto
  5.2.7 (`QueueDoesNotExist` inside the Map); the port leaves messages in the queue. Not claimed on screen.

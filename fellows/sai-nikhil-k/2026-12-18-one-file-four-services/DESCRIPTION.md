Upload one file to the cloud and a lot can happen with nobody pressing a button. Four AWS services do most of that work. Here is what each one does, using AWS's own diagrams.

The four services:
1. Amazon S3 stores files, called objects, in buckets. When a file arrives, S3 can send an event: a short note naming the bucket, the file and its size, not the file itself.
2. AWS Lambda runs your code when something happens. You write the steps for one file; when many arrive, Lambda runs more copies at once, and there is no server for you to keep running.
3. Amazon SQS is a queue. When many files land at once, events sent straight to a function can pile up and some can fail. With a queue in between, each event waits as a message and the function takes work at its own pace.
4. AWS Step Functions runs a workflow of several steps. The example here calls a function, branches when there is nothing to load, waits and checks again, and ends in success or failure.

All four together, from an AWS Big Data Blog example: a file lands in S3, a Lambda function checks it, accepted files send a message to SQS, and every five minutes a scheduled Step Functions workflow collects those messages and loads the data into Amazon Redshift.

We ran a small copy of that chain on a laptop, with moto (a free Python library that stands in for AWS) instead of a real account. Five files went in. The check rejected one with the wrong columns. Four messages waited in the queue, and the Step Functions workflow listed all four. (In our copy the check runs as plain Python rather than on Lambda, and there is no Redshift.)

Try it yourself: describe a task you repeat every time a file arrives, and ask an assistant which part would be storage (S3), code (Lambda), a queue (SQS) and a workflow (Step Functions).

Read the posts:
- Building scalable serverless applications with Amazon S3 and AWS Lambda: https://aws.amazon.com/blogs/compute/building-scalable-serverless-applications-with-amazon-s3-and-aws-lambda/
- Get Started with Amazon S3 Event Driven Design Patterns: https://aws.amazon.com/blogs/architecture/get-started-with-amazon-s3-event-driven-design-patterns/
- Build an ETL process for Amazon Redshift using Amazon S3 Event Notifications and AWS Step Functions: https://aws.amazon.com/blogs/big-data/build-an-etl-process-for-amazon-redshift-using-amazon-s3-event-notifications-and-aws-step-functions/

Chapters
0:00 One file, four services
0:09 Amazon S3
0:20 AWS Lambda
0:32 Amazon SQS
0:43 AWS Step Functions
0:55 All four together
1:09 Our laptop run
1:21 Verdict
1:32 Your turn

Credits
Diagrams: AWS Compute Blog (James Beswick, May 26, 2020); AWS Architecture Blog (Micah Walter, Aditya Pendyala, Divyesh Sah; September 27, 2021); AWS Big Data Blog (Ziad Wali, August 31, 2023). © Amazon Web Services, used with credit.
AWS mark: Amazon Web Services' trademark.
Our run: evidence/pipeline.py with moto 5.2.7 and boto3 1.45.3, no AWS account.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: AWS, Amazon S3, Amazon SQS, AWS Lambda, AWS Step Functions, serverless, event-driven architecture, cloud computing, message queue, workflow orchestration, moto, Humanitarians AI, Computational Skepticism

HASHTAGS: #AWS #Serverless #HumanitariansAI

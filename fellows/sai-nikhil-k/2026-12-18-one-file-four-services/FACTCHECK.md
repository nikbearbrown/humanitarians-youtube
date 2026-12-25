# FACTCHECK — One File, Four Services

Sources: [Beswick 2020] AWS Compute Blog, "Building scalable serverless applications with Amazon S3 and AWS
Lambda"; [Walter 2021] AWS Architecture Blog, "Get Started with Amazon S3 Event Driven Design Patterns";
[Wali 2023] AWS Big Data Blog, "Build an ETL process for Amazon Redshift using Amazon S3 Event Notifications
and AWS Step Functions". Full citations in SOURCES.md.

| # | Claim | On screen | Verified by | Result |
|---|---|---|---|---|
| 1 | S3 stores files (objects) in buckets | B01 narration, note | Beswick: "S3 is a highly durable, highly available object store"; figure labels "Amazon S3 bucket", "Objects" | ✅ |
| 2 | When a file arrives, S3 can send an event naming the bucket, the file and its size, not the file itself | B01 figure + note | Beswick: "S3 passes details of the event, not the object itself, to the Lambda function in a JSON object"; the figure's JSON shows `bucket.name`, `object.key`, `object.size` | ✅ |
| 3 | Lambda runs your code when something happens | B02 narration | Beswick: "Lambda runs custom code in response to events" | ✅ |
| 4 | You write the steps for one file; when many arrive, Lambda runs more copies at once | B02 figure + narration | Beswick: "focus on building business logic for a single item of data, and the execution at scale is handled by the Lambda service"; figure "Lambda scaling up as events queue grows" (8 objects → 8 function instances) | ✅ |
| 5 | With no server to keep running | B02 narration | Beswick contrasts "a script running on a server must scale up across multiple instances" with "the Lambda-based approach, which scales on-demand" | ✅ (paraphrase) |
| 6 | When many files land at once, events can pile up and some fail | B03 narration, Figure 4 | Walter: "If this application sends too many requests to Lambda, events can start to pile up. This can cause a failure to process some of the images." | ✅ |
| 7 | SQS adds a queue in between; the function takes work at its own pace | B03 Figure 5 + narration | Walter: "adding an Amazon SQS queue would help"; "the Lambda function can retrieve work from the SQS queue at its own pace" | ✅ |
| 8 | Each event waits as a message | B03 caption + narration | Walter: S3 Event Notifications with "an SQS queue as a destination"; "the message payload arriving from SQS" | ✅ |
| 9 | The workflow calls a function, branches when there's nothing to load, waits and checks again, ends in success or failure | B04 figure + narration | Wali, the workflow image: `Lambda: Invoke` "Generate Manifest File" → Choice "Verify Results" (`$.manifestfilepath == "none"` → "No data to load") → ELT → "Verify ELT status" → Choice → Success / Fail / Wait (loops back) | ✅ |
| 10 | A file lands in S3 and a Lambda function checks it | B05 | Wali: "A Lambda function is triggered by an S3 event whenever a source file arrives … does the necessary verifications and then classifies the file" | ✅ |
| 11 | Good files send a message to SQS | B05 | Wali: "If the file is moved to the accepted Amazon S3 prefix, an Amazon S3 event is triggered and sends a message with the file path to Amazon SQS." | ✅ ("good" = accepted) |
| 12 | Every five minutes, Step Functions starts a workflow that collects those messages and loads the data | B05 | Wali: "An Amazon EventBridge scheduled event triggers the AWS Step Functions workflow"; the stack creates "an Amazon EventBridge scheduled rule with a 5-minute rate"; "a Lambda function that pulls out the messages from the Amazon SQS queue and generates a manifest file"; then the ETL loads Redshift | ✅ (EventBridge does the scheduling; the narration names only the four services) |
| 13 | Our run: 5 files in, 1 rejected, 4 messages queued, the workflow listed all 4 | B06 rows + narration | `evidence/pipeline.out` (SUMMARY line); parsed and asserted by `build_beats.py check_figures()`: 5 − 1 = 4 = queued = in manifest; execution SUCCEEDED | ✅ |
| 14 | moto is a free tool standing in for AWS | B06 title + narration | moto 5.2.7 (Apache-2.0), `requirements.lock`; no AWS account or network used | ✅ |

## Math

None. Sai asked for no equations (2026-12-18). No beat carries mathematical notation; the one sum spoken
(five in, one rejected, four left) is plain counting, shown as table rows, not an equation.

## Rendered-frame review (16:9 master, 2026-12-18)

Frames at 15/50/85% of every beat, read on a contact sheet, plus B06 at 97%:
- B00/B08: composer, typed ask and three result lines (B00) legible; `@HumanitariansAI` chip present.
- B01–B05: each figure whole, nothing cropped; AWS mark + kicker top left; caption and credit line legible.
  B01's two notes land on "into a bucket" and "S3 can send an event". B03's second figure (with SQS) appears
  on "Amazon SQS". B04's state labels (Success, Fail, Wait, No data to load) read at 1080p (checked on a
  full-resolution crop of the preview).
- B06: title on screen from 0 s; rows 5 / 1 / 4 / 4 land on their words (the fourth at ~86%); all four at 97%.
- B07: four lines, none starting with a number; B09: mark and handle.

## Gates

`./art run` (16:9): GATE V frames=20 BLOCKER=0 MAJOR=2 on the first build (B04 `low-contrast` 0.29: the
Workflow Studio canvas). Fixed with B04 `qc.contrast_regions` (kicker, caption, credit) and a written reason;
re-run BLOCKER=0 MAJOR=0. `./art final`: GATE T PASS. Master 3840×2160, 103.56 s.

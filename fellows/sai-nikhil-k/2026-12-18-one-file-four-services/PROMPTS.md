# PROMPTS — One File, Four Services

**No open generation slots.** No image model, no paid API, no AWS account.

## B00 — the on-screen typed ask
> Explain Amazon S3, AWS Lambda, Amazon SQS and AWS Step Functions simply. What does each one do, and how do they work together?

## B08 — the handoff the viewer can paste
> Every week I get a spreadsheet by email, check it, fix the bad rows and load it into a database. If I built this on AWS, which part would be S3, Lambda, SQS and Step Functions, and why?

## Evidence command
```bash
uv venv /tmp/awsvenv && uv pip install --python /tmp/awsvenv/bin/python -r weekly_updates/2026-12-18-one-file-four-services/evidence/requirements.lock
cd weekly_updates/2026-12-18-one-file-four-services/evidence && /tmp/awsvenv/bin/python -I pipeline.py > pipeline.out 2> pipeline.err
```

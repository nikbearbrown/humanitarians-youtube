# FACTCHECK — Week 9: Sizing the Medhavy Pilot on AWS

Every on-screen and spoken claim, traced to its source. Medhavy paths are relative to `~/Desktop/medhavy/medhavi-hub`. Code outputs are copied verbatim from `code/*.out.txt`.

## B00 · ASK
- Source: bookend (no factual claim beyond the film summary)
- Narration: Hi, I am Shubham L. and this video is about what Chaitanya and I are working out this week: what the Medhavy two point oh pilot will cost on A W S, how to cut that cost, and how often to take snapshots. The voice you're hearing is Liam, an A I narrator, reading my script. This week Chaitanya and I are costing the pilot on A W S. It's still in progress.

## B01 · BLUF
- Source: bookend (no factual claim beyond the film summary)
- Narration: We expected that putting the pilot on the same server would save money. With list prices, it costs about the same either way. Doubling the prod instance costs almost exactly what a separate small instance does, so the cheap option and the safe option turn out to be the same.

## B02 · FRAMEWORK
- Source: docs/handoff/15-gaurav-handover-answers.md (verified from the servers and AWS, 2026-11-10)
- Narration: Here's the starting point, from the handover notes. Medhavy runs on two t3 large E C two instances in Ohio, each with two virtual C P Us and eight gigabytes of memory. The prod disk is eighty-nine percent full. And there are no automated E B S snapshots. The last manual one is from March. So before any pilot, prod already needs disk and backups.

## B03 · WORKED_EXAMPLE
- Source: AWS on-demand list prices, us-east-2 Linux, 730 h/month; 50 GB gp3 volume assumed
- Narration: Here's the math at A W S list prices. Prod today is a t3 large at about sixty-one dollars a month, plus about four for a fifty gigabyte g p three volume. A separate pilot box with the same setup costs the same, about sixty-five. Scaling prod up to a t3 x large doubles the instance and the disk, to about one hundred twenty-nine. That's about sixty-five more, the price of a second box.

## B04 · MECHANISM
- Source: AWS EC2 and EBS documentation: Savings Plans, Instance Scheduler, gp3, CPU credits
- Narration: How do we pay less? The biggest easy win is the dev server. It runs all day, every day. With the A W S Instance Scheduler running it twelve hours on weekdays, it costs about twenty-two dollars instead of sixty-one, saving about thirty-nine a month. Next, a one-year Savings Plan or Reserved Instance lowers the hourly rate once the size is settled. Keep volumes on g p three. And watch C P U credits, because t3 Unlimited bills extra for long bursts.

## B05 · FALSIFIABILITY
- Source: Amazon Data Lifecycle Manager + EBS snapshot docs; proposal, not yet approved
- Narration: For snapshots, our proposal is an Amazon Data Lifecycle Manager policy. It takes an E B S snapshot every day at three in the morning and keeps the last seven. We'd add one extra snapshot before each deploy, so a bad release can be rolled back. Snapshots are incremental, so after the first full copy each one stores only what changed, about two to four dollars a month. And we test a restore, because a backup you've never restored isn't a backup yet.

## B06 · MECHANISM
- Source: AWS docs: change instance type (stop/start), Elastic Volumes; medhavy-2.0/README.md Pilot isolation rule
- Narration: So, scale up or split? Scaling up is simple in A W S terms. Stop the instance, change its type to t3 x large, and start it again. The Elastic I P stays. Then grow the E B S volume with Elastic Volumes, without detaching it, and resize the file system. But the pilot would share the prod host, and our own isolation rule says the pilot gets its own server. Since the cost is about the same, we'll recommend a separate box, and sharing would need the Professor's approval.

## B07 · VERDICT
- Source: bookend (no factual claim beyond the film summary)
- Narration: Week nine, so far. Prod is a t3 large with a nearly full disk and no automated snapshots. Scaling it up costs about the same as giving the pilot its own box, which is what the isolation rule asks for. Stopping dev off-hours saves about thirty-nine dollars a month. And we're proposing daily snapshots, kept for seven days, plus one before every deploy.

## B08 · YOUR_TURN
- Source: bookend (no factual claim beyond the film summary)
- Narration: Your turn. Give Claude your servers: instance types, region, disk size, how full they are, and their hours. Ask it to price each at list rates and show the math. Then ask for the three cheapest safe savings and a snapshot schedule with its cost. Check every price in the A W S Pricing Calculator before you budget.

## B09 · OUTRO
- Source: bookend (no factual claim beyond the film summary)
- Narration: That was Week 9: Sizing the Medhavy Pilot on AWS. Shubham L., for Humanitarians A I. Thanks for watching.

## Limits stated in the film
- Claims are limited to what the cited files say; opinions are labelled as proposals on screen.

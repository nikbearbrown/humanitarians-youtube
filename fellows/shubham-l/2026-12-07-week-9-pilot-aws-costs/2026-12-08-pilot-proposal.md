# Pilot proposal — 2026-12-08

Chaitanya and I are costing the Medhavy 2.0 pilot together. On 2026-12-08 we sent this plan to the
Professor and Sri as two emails: Chaitanya's proposal, then my additions on keeping the data safe.
Prices are AWS list prices as quoted in the emails; they are estimates, not a bill.

## Where to run the pilot (Chaitanya)

Cheapest option: add an extra disk (EBS volume) to the **dev** server.

| Option | Approximate cost |
|---|---|
| Extra EBS disk on the dev server | about $0.08 per GB a month |
| Hetzner test server | $38.09 a month |
| New AWS server | about $68 a month |

Steps:

1. Take new snapshots of both servers.
2. Add the disk to the dev server.
3. Run the pilot there with test data and its own database.
4. Remove the disk after testing.

The live (prod) server has three manual snapshots, dated 9 Dec, 25 Jan and 23 Mar. Asked: are the
older ones still needed, and should we take a new snapshot of the live server before the pilot?

## Keeping the data safe (Shubham)

- **Automate snapshots:** monthly snapshots of both servers with Amazon Data Lifecycle Manager,
  keeping the last 3, with a copy in a second AWS region.
  - Data Lifecycle Manager itself is free.
  - EBS snapshots cost about $0.05 per GB a month and are incremental: after the first, only
    changed blocks are stored. Each server uses roughly 48 GB, so both come to about $5 a month.
  - The cross-region copy costs about the same again, plus a one-time transfer of about $2.
- **Back up uploaded files:** copy cover images to S3 as well. They are small, so under $1 a month
  (S3 Standard is about $0.023 per GB a month).
- **Test a restore once,** so we know recovery works. A temporary instance for a few hours costs about $1.

## Waiting on

- The Professor's approval. The pilot isolation rule (PR #29) says to stop and ask before using the
  existing servers; running the pilot on the dev server, even with test data and its own database,
  needs that sign-off.
- A decision on the three old prod snapshots, and on a fresh prod snapshot before the pilot.

## How this relates to the film

The Week 9 film was made on 2026-12-07, before these emails. It compares a separate t3.large with
scaling prod up, and proposes daily snapshots keeping 7. The plan above supersedes both: the pilot
goes on the dev server with an extra volume, and snapshots are monthly, keeping 3, copied to a
second region.

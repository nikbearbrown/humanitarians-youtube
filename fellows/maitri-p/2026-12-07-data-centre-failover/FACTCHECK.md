# FACTCHECK — data-centre-failover

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Cloud providers group data centres into regions (e.g. Virginia, Ireland, Mumbai) (B01) | TRUE: e.g. AWS us-east-1 (N. Virginia), eu-west-1 (Ireland), ap-south-1 (Mumbai) | AWS Regions and Availability Zones docs |
| 2 | Each region has several availability zones: separate facilities, physically apart, with independent power, cooling and networking (B01) | TRUE: AWS describes AZs as one or more discrete data centres with redundant power, networking and connectivity, physically separated by a meaningful distance (many km) | AWS docs; Google Cloud and Azure use the same model (zones) |
| 3 | One outage (fire, flood, power cut) affects one zone, not the others (B01) | TRUE as the design goal: zones are isolated to limit correlated failures | AWS Well-Architected, Reliability pillar |
| 4 | Stateless app servers can run as identical copies in every zone (B02) | TRUE: standard practice; state lives in the database or cache | AWS Well-Architected, Reliability pillar |
| 5 | Synchronous replication: a write is committed only when the replicas have it; no data loss on failover, higher write latency; used across nearby zones (B03) | TRUE: e.g. Amazon RDS Multi-AZ uses synchronous replication to a standby in another AZ | Amazon RDS Multi-AZ docs |
| 6 | Asynchronous replication: write locally, copy later; fast, but recent writes can be lost; used across regions (B03) | TRUE: e.g. cross-region read replicas are asynchronous; replication lag means recent writes may be lost | Amazon RDS / Aurora Global Database docs |
| 7 | A load balancer runs health checks every few seconds and stops sending traffic to unhealthy targets (B04) | TRUE: e.g. AWS ELB health-check interval is configurable, 5–300 s (default 30 s for ALB); "every few seconds" is a configurable, common setting | Elastic Load Balancing docs |
| 8 | If a whole region fails, DNS is updated to send users to another region; a replica database is promoted (B04) | TRUE: DNS failover (e.g. Route 53 health-checked failover routing); promoting a read replica / secondary to primary | Route 53, RDS docs |
| 9 | Active-passive vs active-active trade-offs (B05) | TRUE: standard disaster-recovery strategies (backup/restore, pilot light, warm standby, multi-site active-active) | AWS whitepaper, "Disaster Recovery of Workloads on AWS" |
| 10 | RTO = how long the app may be down; RPO = how much recent data may be lost; lower targets cost more (B06) | TRUE | AWS DR whitepaper; NIST SP 800-34 |
| 11 | Apps in only one region go down in a regional outage, multi-region apps keep running (B07) | TRUE in general; kept general, no specific incident named | General |

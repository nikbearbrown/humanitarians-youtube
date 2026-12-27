# Shotlist: How Raft Consensus Keeps Clusters Consistent

| Beat | Act | Scene / Pattern | Visual Summary |
|---|---|---|---|
| B00 | PROBLEM | `B00_SplitBrainChaos` | Network partition splits cluster: Node A (`X=1`) vs Node B (`X=2`) -> Split-Brain |
| B01 | CONCEPT | `B01_RaftNodeRoles` | Three Raft states: Follower -> Candidate -> Leader |
| B02 | ELECTION | `B02_RandomizedElection` | Randomized timers (`150ms`, `240ms`, `290ms`) prevent split votes; Term 2 election |
| B03 | QUORUM | `B03_MajorityQuorumVote` | 5-node cluster: `3/5` majority elects one leader; minority `2/5` cannot |
| B04 | HEARTBEATS | `B04_LeaderHeartbeats` | Leader sends `AppendEntries` heartbeats to reset follower timers |
| B05 | LOG_REPLICATION | `B05_TwoPhaseLogReplication` | Client `SET x=42` -> Leader log -> Followers ACK `3/5` -> Committed |
| B06 | SAFETY | `B06_TermLogSafety` | Stale `Term 1` rejected by `Term 3`; log completeness check |
| B07 | PRODUCTION_PATTERN | `B07_ProductionRaftSystems` | Production Raft: `etcd`, `Consul`, `CockroachDB` |
| B08 | OUTRO | `ClaudeTitleOutro` | Remotion Humanitarians AI closing card |

# Fact Check: How Raft Consensus Keeps Clusters Consistent

1. **Split-Brain Problem (B00):**
   - Without a consensus protocol, a network partition can cause two nodes in a cluster to both accept writes as primary/leader, producing divergent, conflicting state.
2. **Raft Node States (B01):**
   - As defined by Diego Ongaro and John Ousterhout ("In Search of an Understandable Consensus Algorithm", 2014), every Raft server is in one of three states: **Leader**, **Follower**, or **Candidate**.
3. **Randomized Election Timeouts (B02):**
   - Raft uses randomized election timeouts (typically 150ms–300ms) so that when a leader fails, one follower times out first, increments its `currentTerm`, transitions to Candidate, and sends `RequestVote` RPCs before others start an election.
4. **Majority Quorum (B03):**
   - A candidate wins an election only if it receives votes from a strict majority (`N/2 + 1`) of servers in the cluster (e.g., 3 out of 5). Because any two majorities overlap in at least one node, at most one leader can be elected in a given term.
5. **Heartbeats (B04):**
   - The leader sends periodic empty `AppendEntries` RPCs as heartbeats to all followers to maintain authority and reset their election timers.
6. **Two-Phase Log Replication (B05):**
   - All client writes go to the leader, which appends the command to its local log and replicates it via `AppendEntries` RPCs. Once a majority of servers have written the entry, the leader commits it and applies it to its state machine.
7. **Term Numbers & Log Completeness (B06):**
   - Raft divides time into monotonically increasing terms. Servers reject RPCs with stale term numbers, and voters deny votes to any candidate whose log is less up-to-date than their own.
8. **Production Systems (B07):**
   - Raft is used in production by `etcd` (Kubernetes control plane store), HashiCorp `Consul` (service discovery and KV store), and `CockroachDB` (multi-Raft consensus groups per range).

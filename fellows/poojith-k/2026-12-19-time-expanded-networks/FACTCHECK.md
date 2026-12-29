# Planning when time matters: time-expanded networks — Claim ledger

| Beat | Claim | Source and scope |
| --- | --- | --- |
| B00INTRO–B02CAPS | Capacities and traversal times define a maximum-throughput problem over a time horizon. | Ford and Fulkerson (1958), publisher abstract. [Operations Research 6(3), 419–433](https://doi.org/10.1287/opre.6.3.419). |
| B01LAYERS–B03PLAN | A copy per place per time step, wait edges between successive copies and travel edges from departure to arrival create a static network. | Skutella (2009), §4 Definition 4.3, Lemma 4.4 and Figure 7. [Chapter record](https://doi.org/10.1007/978-3-540-76796-1_21) · [Author manuscript §4](https://www3.math.tu-berlin.de/Vorlesungen/SS08/NetOpt/flows_over_time.pdf#page=18). |
| B02CAPS | The two depots start with three units each. Trip capacities are 2, 1 and 2. Each shelter accepts up to three units by its own deadline. | Invented graph. The only delivery edges are A₀ → North₁ (2), A₀ → South₁ (1) and B₁ → South₂ (2). Supply enters at time zero. The two deadline nodes have capacity-three edges to the delivery tally. Wait edges have capacity six. |
| B03PLAN | The schedule delivers two to North and three to South, with one unit unused at B. | Invented graph. Ship 2 and 1 from A, hold 2 at B from time zero to one and then ship them. Hold the early South unit until time two. Feasible supply, ride, wait and acceptance capacities. |
| B04CUT–B05TAKEAWAY | A cut with capacity five certifies the five-unit schedule is optimal. | Ford and Fulkerson (1956), §1, Theorem 1 p. 400 and upper bound p. 402. For this example, the three trip arcs alone cross the depot-to-shelter cut. [Canadian Journal of Mathematics 8, 399–404](https://doi.org/10.4153/CJM-1956-045-5). |

All example data are invented. Each truck arc represents a separately scheduled trip. The 1958 citation is limited to the verified publisher abstract.

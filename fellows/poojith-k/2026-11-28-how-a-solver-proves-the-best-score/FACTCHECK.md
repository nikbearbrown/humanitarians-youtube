# Claim ledger

## Exact source evidence

- S1, printed p. 400, section 1, Theorem 1: "The maximal flow value obtainable in a network N is the minimum of v(D) taken over all disconnecting sets D."
- S2, original printed p. 117, Theorem: "The maximum possible flow from left to right through a network is equal to the minimum value among all simple cut-sets."
- S3, Examples introductory sentence: "maximum_flow returns both the value of the maximum flow and a dictionary with all flows."

## Narration and visual claims

| ID | Beat | Claim | Source and precise location | Check |
| --- | --- | --- | --- | --- |
| C1 | B01 | A flow obeys edge capacities and conservation at internal nodes. | S2 p. 117, network definitions before theorem. S1 pp. 399-400, section 1. | Supported. Source and sink are exempt from internal balance. |
| C2 | B02 | The example carries 3 on the upper path and 2 on the lower, for 5. | E1 edges, edge_flow, capacity_check and conservation_check. | Executed, not an empirical finding. |
| C3 | B02 | A feasible flow establishes a lower bound on the maximum. | Definition of maximum, S1 section 1 and S3 Returns. | Logical consequence. |
| C4 | B03 | Every route crosses any source/sink separating cut, and its forward capacity bounds the flow. | S2 p. 117, cut definition and first proof paragraph after theorem. | Forward direction only for a directed network. |
| C5 | B03-B04 | Example cut capacity is 3+2=5; matching flow/cut proves optimality. | E1 forward_crossing, cut_value, flow_value. S1 Theorem 1; S2 Theorem. | Arithmetic and feasibility independently asserted in example.py. |
| C6 | B04 | Both named author teams published proofs in 1956. | S1 publication year and Theorem 1; S2 publication year and Theorem. | No priority or sole-inventor claim. |
| C7 | B05 | maximum_flow returns a value and edge-flow dictionary. | S3 Returns: flow_value and flow_dict. | Supported. Explicit edmonds_karp avoids a changing default. |
| C8 | B05 | minimum_cut returns value and node partition. | S4 Returns: cut_value and partition. | E1 records both sets. |
| C9 | B05 | Backward crossing arrows are not included in directed cut capacity. | S2 p. 117, directed-cut definition. | Supported. The toy graph contains no backward crossing arrow. |
| C10 | B06 | A proof for a network cannot certify constraints absent from that network. | Scope inference from the mathematical problem definition; not attributed to a measured experiment. | Explicitly labelled logical limitation. |

## Corrections and boundaries

The toy numbers are illustrative, not copied from a study. No project names, measurements, experiment claims or results appear in narration or visuals. The lesson proves a maximum flow for a specified network, not every possible scoring objective. Only short, unambiguous arithmetic appears on screen. No raw TeX or ambiguous fractional notation is used. Voice recognition differences will be listed in full rather than silently normalized.

C11, B03: The source-adjacent cut has capacity 8+7=15. Direct sum of E1 source outgoing edges. It is a weaker valid upper bound than 5. The B04 unmatched-bounds sentence is conditional logic, not an extra experiment.

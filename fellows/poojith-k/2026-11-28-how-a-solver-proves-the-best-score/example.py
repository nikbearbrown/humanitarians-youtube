import json
import networkx as nx
from networkx.algorithms.flow import edmonds_karp

edges = [("S", "A", 8), ("S", "B", 7), ("A", "T", 3), ("B", "T", 2)]
g = nx.DiGraph()
g.add_weighted_edges_from(edges, weight="capacity")
value, flow = nx.maximum_flow(g, "S", "T", flow_func=edmonds_karp)
cut, (left, right) = nx.minimum_cut(g, "S", "T", flow_func=edmonds_karp)
crossing = [(a,b,c) for a,b,c in edges if a in left and b in right]
assert value == cut == 5
assert all(0 <= flow[a][b] <= c for a,b,c in edges)
assert all(sum(flow[a].get(n,0) for a in g) == sum(flow[n].values()) for n in ["A","B"])
assert sum(c for _,_,c in crossing) == cut
print(json.dumps({"label":"illustrative network; executed local example",
 "networkx_version":nx.__version__,"algorithm":"edmonds_karp","edges":edges,
 "flow_value":value,"edge_flow":flow,"cut_value":cut,
 "source_partition":sorted(left),"sink_partition":sorted(right),
 "forward_crossing":crossing,"capacity_check":True,"conservation_check":True}, indent=2))

# check_counts.py -- VERIFICATION ONLY (T4).
# networkx's triadic_census is used here only to cross-check our own counts.
# Our real counts come from triads.py (written by us).
import networkx as nx
from data_loader import load_edges, load_departments, clean_edges, subgraph
from triads import count_triads

# Our class number -> networkx label (networkx uses a different order)
NX_LABEL = {1: "021D", 2: "021C", 3: "111U", 4: "021U", 5: "030T",
            6: "120U", 7: "111D", 8: "201", 9: "030C", 10: "120C",
            11: "120D", 12: "210", 13: "300"}

edges = clean_edges(load_edges("data/email-Eu-core.txt"))
node_dept = load_departments("data/email-Eu-core-department-labels.txt")

for dept in (4, 13):
    sub_edges, sub_nodes = subgraph(edges, node_dept, dept)
    mine = count_triads(sub_edges)

    G = nx.DiGraph()
    G.add_nodes_from(sub_nodes)          # include isolated members too
    G.add_edges_from(sub_edges)
    census = nx.triadic_census(G)
    theirs = [census[NX_LABEL[k]] for k in range(1, 14)]

    assert mine == theirs, f"Dept {dept}: counts differ"
    print(f"Dept {dept}: all 13 classes match networkx")
#====================================== T1 ========================================= 
# Loading and cleaning the email-Eu-core network, and finding the top 20 departments with the most internal edges.
#  Then, based on the number R, it identifies a specific pair of departments from the top 20 and prints various parameters related to the network and randomization process.

# R = 1017 + 0911 = 1928

# ---------- LOADING ----------
def load_edges(edge_file):
    edges = []
    for line in open(edge_file):
        parts = line.split()
        u = int(parts[0])
        v = int(parts[1])
        edges.append((u, v))
    return edges

def load_departments(dept_file):
    node_dept = {}                      # node -> department
    for line in open(dept_file):
        parts = line.split()
        node_dept[int(parts[0])] = int(parts[1])
    return node_dept

# ---------- CLEANING ----------
def clean_edges(edges):
    seen = set()
    for (u, v) in edges:
        if u == v:                      # rule 1: skip self-loops
            continue
        seen.add((u, v))                # rule 2: a set drops duplicates
    return list(seen)

# ---------- TOP 20 DEPARTMENTS ----------
def top20_departments(edges, node_dept):
    count = {}                          # department -> internal edges
    for d in node_dept.values():
        count[d] = 0
    for (u, v) in edges:
        if node_dept[u] == node_dept[v]:
            count[node_dept[u]] += 1
    # sort by (-edges, dept ID): most edges first, ties -> smaller ID
    ranked = sorted(count, key=lambda d: (-count[d], d))
    return ranked[:20], count

# ---------- PAIR ----------
def find_pair(pair_number):
    number = 0
    for i in range(20):
        for j in range(i + 1, 20):
            if number == pair_number:
                return i, j
            number += 1



#===================================== T2 ==========================================

# ---------- T2: INDUCED SUBGRAPH ----------
def subgraph(edges, node_dept, dept_id):
    # Step 1: collect the members of the department (V_D)
    members = set()
    for node in node_dept:
        if node_dept[node] == dept_id:
            members.add(node)

    # Step 2: keep only edges whose BOTH ends are members
    sub_edges = []
    for (u, v) in edges:
        if u in members and v in members:
            sub_edges.append((u, v))

    return sub_edges, members


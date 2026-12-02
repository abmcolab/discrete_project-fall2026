#============================= T5 ===========================
# R = 1928 | Seed = 1928 | Random networks = 26 | Swap attempts = 7 x edges
import random


# ---------- DEGREE HELPER ----------
def degrees(edges):
    out_deg = {}                              # node -> emails sent
    in_deg = {}                               # node -> emails received
    for (u, v) in edges:
        out_deg[u] = out_deg.get(u, 0) + 1
        in_deg[v] = in_deg.get(v, 0) + 1
    return out_deg, in_deg


# ---------- T5: ONE RANDOM NETWORK ----------
def randomize(edges, attempts, seed):
    rng = random.Random(seed)                 # own generator, reproducible
    edge_list = list(edges)                   # copy: the original is never changed
    edge_set = set(edge_list)                 # for fast "does this edge exist?"
    m = len(edge_list)

    for _ in range(attempts):
        # pick two edges at random from the current edge list
        i = rng.randrange(m)
        j = rng.randrange(m)
        a, b = edge_list[i]
        c, d = edge_list[j]

        # rejection rules (a rejected attempt still counts as an attempt)
        if a == d or c == b:                  # would create a self-loop
            continue
        if (a, d) in edge_set or (c, b) in edge_set:   # would create a duplicate
            continue

        # do the swap: (a,b),(c,d)  ->  (a,d),(c,b)
        edge_set.remove((a, b))
        edge_set.remove((c, d))
        edge_set.add((a, d))
        edge_set.add((c, b))
        edge_list[i] = (a, d)
        edge_list[j] = (c, b)

    # ---------- REQUIRED CHECKS ----------
    assert degrees(edges) == degrees(edge_list)         # every in/out-degree unchanged
    assert len(edge_list) == len(edges)                 # same number of edges
    assert len(set(edge_list)) == len(edge_list)        # no duplicate edges
    for (u, v) in edge_list:
        assert u != v                                   # no self-loops

    return edge_list


# ---------- ALL RANDOM NETWORKS FOR ONE DEPARTMENT ----------
def make_random_graphs(edges, attempts, seed, num_graphs):
    graphs = []
    for k in range(num_graphs):
        # every graph starts from the ORIGINAL edges; seed + k gives each its own seed
        graphs.append(randomize(edges, attempts, seed + k))
    return graphs


# ---------- QUICK TEST ON A TOY GRAPH ----------
if __name__ == "__main__":
    toy = [(1, 2), (1, 3), (2, 3), (3, 1), (4, 1), (4, 2), (2, 4), (5, 3), (5, 4)]
    new = randomize(toy, 7 * len(toy), 1928)
    print("Original:", sorted(toy))
    print("Random  :", sorted(new))
    print("Same seed gives same result:", new == randomize(toy, 7 * len(toy), 1928))
    print("All checks passed.")
    
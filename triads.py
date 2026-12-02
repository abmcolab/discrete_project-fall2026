from itertools import permutations

# Mapping from canonical 6-bit integer to Triad Class (1 to 13)
CANONICAL_TO_CLASS = {
    3: 1,
    6: 2,
    7: 3,
    10: 4,
    11: 5,
    15: 6,
    21: 7,
    23: 8,
    25: 9,
    27: 10,
    30: 11,
    31: 12,
    63: 13
}


def triad_class(a, b, c, adj):
    """
    Determines the isomorphism class (1..13) of the induced sub-graph on {a, b, c}.
    
    Args:
        a, b, c: Integer node IDs.
        adj: A set of (u, v) directed edge tuples or dict mapping u -> set of out-neighbors.
    Returns:
        int (1..13) if {a, b, c} is a connected triad, or None if disconnected.
    """
    def has_edge(u, v):
        if isinstance(adj, dict):
            return v in adj.get(u, ())
        return (u, v) in adj

    min_code = 64

    for x0, x1, x2 in permutations((a, b, c)):
        code = 0
        if has_edge(x0, x1):
            code = code | (1 << 0)  # Bit 0: 0 -> 1
        if has_edge(x0, x2):
            code = code | (1 << 1)  # Bit 1: 0 -> 2
        if has_edge(x1, x0):
            code = code | (1 << 2)  # Bit 2: 1 -> 0
        if has_edge(x1, x2):
            code = code | (1 << 3)  # Bit 3: 1 -> 2
        if has_edge(x2, x0):
            code = code | (1 << 4)  # Bit 4: 2 -> 0
        if has_edge(x2, x1):
            code = code | (1 << 5)  # Bit 5: 2 -> 1

        if code < min_code:
            min_code = code

    return CANONICAL_TO_CLASS.get(min_code, None)


def count_triads(edges):
    """
    Counts all connected triads across classes 1..13 in a directed graph
    using neighbor pairs and a set of sorted 3-tuples to avoid duplicates.
    
    Args:
        edges: List of (u, v) integer tuples.
    Returns:
        List of 13 integers where index 0 = Class 1, ..., index 12 = Class 13.
    """
    counts = [0] * 13
    if not edges:
        return counts

    directed_adj = {}
    undirected_neighbors = {}

    for u, v in edges:
        if u == v:
            continue
        directed_adj.setdefault(u, set()).add(v)
        undirected_neighbors.setdefault(u, set()).add(v)
        undirected_neighbors.setdefault(v, set()).add(u)

    seen_triads = set()

    for center, nbrs in undirected_neighbors.items():
        nbr_list = list(nbrs)
        n = len(nbr_list)
        for i in range(n):
            v = nbr_list[i]
            for j in range(i + 1, n):
                w = nbr_list[j]
                triad = tuple(sorted((center, v, w)))
                if triad not in seen_triads:
                    seen_triads.add(triad)
                    t_cls = triad_class(triad[0], triad[1], triad[2], directed_adj)
                    if t_cls is not None:
                        counts[t_cls - 1] += 1

    return counts

# ==============================================================================
# GROUP PARAMETERS (R = 1928)
# Pair number: 1928 mod 190 = 28 -> (i, j) = (1, 11)
# Department A: Dept 4 | Department B: Dept 13
# Number of random networks: 26
# Swap attempts per network: 7 * number of edges
# Seed: 1928
# ==============================================================================

from data_loader import (
    clean_edges,
    find_pair,
    load_departments,
    load_edges,
    subgraph,
    top20_departments,
)
from randomize import make_random_graphs
from triads import count_triads
from stats_plot import compute_z, plot_z


def run_null_model(edges, num_graphs, attempts, base_seed):
    """Generates num_graphs randomized networks and counts triads for each."""
    random_graphs = make_random_graphs(edges, attempts, base_seed, num_graphs)
    return [count_triads(rand_edges) for rand_edges in random_graphs]


def main():
    R = 1928
    edge_file = "data/email-Eu-core.txt"
    dept_file = "data/email-Eu-core-department-labels.txt"

    # T1: Use the existing data_loader functions to load, clean, and derive parameters.
    edges = clean_edges(load_edges(edge_file))
    node_dept = load_departments(dept_file)
    top20, internal_edge_counts = top20_departments(edges, node_dept)
    pair_number = R % 190
    i, j = find_pair(pair_number)

    deptA = top20[i]  # Expected: 4
    deptB = top20[j]  # Expected: 13
    num_graphs = 20 + (R % 31)  # Expected: 26
    attempts_multiplier = 5 + (R % 6)  # Expected: 7
    full_graph_attempts = attempts_multiplier * len(edges)
    seed = R  # Expected: 1928

    print(f"=== T1: PARAMETERS (R = {R}) ===")
    print(f"Nodes with department labels: {len(node_dept)}")
    print(f"Edges after cleaning: {len(edges)}")
    print("Top-20 departments (index: department ID, internal edges):")
    for rank, department in enumerate(top20):
        print(
            f"{rank:>4}: dept {department:<3} "
            f"({internal_edge_counts[department]} edges)"
        )
    print(f"Pair number: {pair_number} -> (i, j) = ({i}, {j})")
    print(f"Department A: {deptA} | Department B: {deptB}")
    print(f"Number of random networks: {num_graphs}")
    print(
        f"Swap attempts per random network: {attempts_multiplier} x "
        f"{len(edges)} = {full_graph_attempts}"
    )
    print(f"Random Seed: {seed}\n")

    # T2: Build induced subgraphs for Dept 4 and Dept 13
    edgesA, nodesA = subgraph(edges, node_dept, deptA)
    edgesB, nodesB = subgraph(edges, node_dept, deptB)
    edgesA.sort()
    edgesB.sort()

    print("=== T2: DEPARTMENT SUBGRAPHS ===")
    print(f"Dept {deptA}: {len(nodesA)} nodes, {len(edgesA)} edges")
    print(f"Dept {deptB}: {len(nodesB)} nodes, {len(edgesB)} edges\n")

    # Scale attempts by each department subgraph's edge count.
    attemptsA = attempts_multiplier * len(edgesA)
    attemptsB = attempts_multiplier * len(edgesB)

    # T4: Count all 13 triad classes in both real subgraphs
    real_countsA = count_triads(edgesA)
    real_countsB = count_triads(edgesB)

    # T5 & T6: Randomize and compute Z-scores
    rand_countsA = run_null_model(edgesA, num_graphs, attemptsA, seed)
    rand_countsB = run_null_model(edgesB, num_graphs, attemptsB, seed)

    zA = compute_z(real_countsA, rand_countsA)
    zB = compute_z(real_countsB, rand_countsB)

    # Print T4 (Real Counts) and T6 (Z-Scores) formatted tables
    print(f"=== T4 & T6: TRIAD COUNTS AND Z-SCORES (R = {R}) ===")
    header = f"{'Class':<6} | {f'Dept {deptA} Count':<13} | {f'Dept {deptA} Z':<11} | {f'Dept {deptB} Count':<13} | {f'Dept {deptB} Z':<11}"
    print(header)
    print("-" * len(header))
    for k in range(13):
        print(
            f"{k + 1:<6} | "
            f"{real_countsA[k]:<13} | "
            f"{zA[k]:<11.4f} | "
            f"{real_countsB[k]:<13} | "
            f"{zB[k]:<11.4f}"
        )

    # T7: Save grouped bar chart with R in title
    chart_path = f"motif_z_scores_R{R}.png"
    plot_z(zA, zB, f"Dept {deptA}", f"Dept {deptB}", R, chart_path)
    print(f"\n=== T7: CHART SAVED ===")
    print(f"Saved grouped bar chart to: {chart_path}")


if __name__ == "__main__":
    main()

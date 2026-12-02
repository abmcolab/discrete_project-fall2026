import math
import matplotlib.pyplot as plt


def compute_z(real_counts, random_counts_list):
    """
    Computes Z-scores for all 13 triad classes using population standard deviation.
    
    Args:
        real_counts: List of 13 ints from the real subgraph.
        random_counts_list: List of lists (each length 13) from randomized networks.
    Returns:
        List of 13 floats representing Z-scores.
    """
    num_rand = len(random_counts_list)
    if num_rand == 0:
        return [0.0] * 13

    z_scores = []
    for k in range(13):
        samples = [rc[k] for rc in random_counts_list]
        mean = sum(samples) / num_rand
        # Population variance (divide by N, not N-1)
        variance = sum((x - mean) ** 2 for x in samples) / num_rand
        std_dev = math.sqrt(variance)

        if std_dev == 0.0:
            z_scores.append(0.0)
        else:
            z_scores.append((real_counts[k] - mean) / std_dev)

    return z_scores


def plot_z(zA, zB, nameA, nameB, R, path):
    """
    Saves a grouped bar chart of Z-scores for Department A and Department B.
    
    Args:
        zA, zB: Lists of 13 floats.
        nameA, nameB: Labels for Department A and Department B.
        R: Group parameter R (included in plot title).
        path: Output file path for saving the image.
    """
    classes = list(range(1, 14))
    x_positions = list(range(len(classes)))
    width = 0.38

    fig, ax = plt.subplots(figsize=(11, 5.5))

    ax.bar([x - width / 2 for x in x_positions], zA, width=width, label=str(nameA), color="#1f4e78")
    ax.bar([x + width / 2 for x in x_positions], zB, width=width, label=str(nameB), color="#d95f02")

    # Dashed significance lines at +2 and -2
    ax.axhline(2.0, color="green", linestyle="--", linewidth=1.2, label="Motif Threshold (Z = +2)")
    ax.axhline(-2.0, color="red", linestyle="--", linewidth=1.2, label="Anti-Motif Threshold (Z = -2)")
    ax.axhline(0.0, color="black", linewidth=0.8)

    ax.set_xlabel("Triad Class (1 to 13)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Z-Score", fontsize=11, fontweight="bold")
    ax.set_title(f"Network Motif Z-Scores: {nameA} vs {nameB} (R = {R})", fontsize=13, fontweight="bold")
    ax.set_xticks(x_positions)
    ax.set_xticklabels([str(c) for c in classes])
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(frameon=True)

    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close(fig)

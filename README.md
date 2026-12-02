# Finding Network Motifs in an Email Network

CS1005 Discrete Structures @Fall 2026, Course Project

## Group members
Member 1: Abdullah Bin Mohsin | 25i-1017 | CS-B \
Member 2 (Group Leader): Ayan Rafiq | 25i-0911 | CS-B 

## Youtube link: 


## Github link:
`https://github.com/abmcolab/discrete_project-fall2026`


## About the project
We study an email network where each person is a node, and an arrow from node A to node B means "person A emailed person B". Any 3 people form a small shape, and there are 13 possible connected shapes. A **network motif** is a shape/pattern that appears clearly more often than it would in a shuffled/randomized network where every person still sends and receives the same number of emails. Counting alone is not enough, because a person who emails many people creates many shapes/patterns. So we shuffle the real network 26 times, count the shapes in each randomized network, and compute a Z-score for each shape. Z > 2 means motif and Z < -2 means anti-motif. We perform this for two departments of the SNAP email-Eu-core dataset and then compare the results.

## R and derived parameters
R: 1928 (1017 + 0911) \
Pair number: 1928 mod 190 = 28, which is (i, j) = (1, 11) \
Department A: 4 (top-20[1])\
Department B: 13 (top-20[11])\
Number of random networks: 20 + (1928 mod 31) = 26\
Swap attempts per random network: (5 + (1928 mod 6)) x no. of edges = 7 x edges \ 
Random seed: 1928 \

## How to run

1. Install Python 3.8 or newer, then run `pip install -r requirements.txt`.
2. Put the two SNAP files in the `data/` folder: `email-Eu-core.txt` and `email-Eu-core-department-labels.txt`.
3. From the main project folder, run `python src/main.py`.

It prints the parameters, department sizes, triad counts and Z-scores, and saves the grouped bar chart `motif_z_scores_R1928.png`.

## T8: How do the two departments communicate differently?
Both departments lean heavily towards two-way communication. Class 8, where two two-way pairs share a person, and class 13, where everyone communicates with everyone else, show up as motifs in both. Their Z-scores are especially high in Department 4 (31.4 and 45.4) and lower in Department 13 (7.7 and 5.5). By contrast, one-way patterns (Classes 1,2,4,and 9) are anti-motifs in both departments.The strength of these patterns differs. Department 4 is larger, with 109 people, but less dense (about 10% of all possible directed emails are present). Around 72% of its emails are two-way, compared with 35% in its randomized networks, which helps explain its very high Z-scores. Department 13 has 26 people and is much denser, with about 43% of all possible directed emails present. Although 85% of its emails are two-way, its randomized networks reach about 75%, so it's real network is closer to chance and its Z-scores are generally lower. Class 12, which has two two-way pairs and one additional one-way email, is close to chance in Department 4 (Z = 0.6) but an anti-motif in Department 13 (Z = −2.9). A few Department 13 scores, including Classes 9 and 11, fall only slightly below −2, so they should be interpreted cautiously given the department’s small size.

## Contributions
**Member 1:** T1, T2, T5, T8 \
Below is a brief description of what was done under each task...\

T1: Loaded and cleaned the data, ranked departments, derived all parameters (`src/data_loader.py`).\
T2: Built the two department subgraphs (`src/data_loader.py`). \
T5: Wrote `randomize` with the degree check and the code that makes all random networks (`src/randomize.py`). \
T8: Wrote the comparison paragraph for the two departments.\

**Member 2:** T3, T4, T6, T7 \
Below is a brief description of what was done under each task...\

T3: Wrote `triad_class` and the hand example (`src/triads.py`). \
T4: Wrote `count_triads` and the networkx check of the counts (`src/triads.py`, `src/check_counts.py`).\
T6: Wrote `compute_z` for computing Z-scores for both the departments.(`src/stats_plot.py`). \
T7: Wrote `plot_z` and made the grouped bar chart (`src/stats_plot.py`).\

## Extra Info:

- **Data:** SNAP email-Eu-core (`https://snap.stanford.edu/data/email-Eu-core.html`) and (`https://snap.stanford.edu/data/email-Eu-core.txt.gz`)
We only used the two downloaded text files. The SNAP software library is not used. The file has 25,571 lines; we removed 642 self-loops and found no repeated lines, leaving 24,929 edges. A to B and B to A are kept as different edges.
- **Swap attempts:** we used the edge count of the department being shuffled;\
  For Department 4: 7 x 1167 = 8,169 \
  For Department 13: 7 x 279 = 1,953,\
  since the null model is built for each department subgraph.\
- **Seeds:** random network number k (0 to 25) uses seed 1928 + k. Edges are sorted before shuffling, so every computer gives the same numbers.\
- **Libraries:** all classification, counting, shuffling and Z-score code is our own, using only lists, sets, dictionaries and tuples (plus the standard `random`, `math` and `itertools` modules). `matplotlib` is used only for the chart. `networkx` is used **only** in `src/check_counts.py` to check our T4 counts against `nx triadic_census`; all 13 classes matched for both departments.\
- **Reference:** Milo(2002), Network Motifs: Simple Building Blocks of Complex Networks, Science, 298(5594), 824-827. (`https://www.cs.cornell.edu/courses/cs6241/2020sp/readings/Milo-2002-motifs.pdf`)\

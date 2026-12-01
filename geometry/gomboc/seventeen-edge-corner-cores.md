# Three simultaneous corner cuts cover all 564 open seventeen-edge types

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational research note awaiting external review.

**Every remaining seventeen-edge layout has three pairwise nonadjacent corners at which exactly three edges meet.** Removing all three leaves a seven-vertex convex polyhedron and three tetrahedra with disjoint interiors. There are 33 possible seven-vertex core graphs across the remaining atlas. A set of **ten** of them suffices to represent every layout by at least one such triple of cuts, and no set of nine suffices. This is a statement about the 564 ten-vertex layouts that survive the published whole-layout exclusions. It covers every choice of geometry on each of those layouts. [Whole-layout census](small-face-seventeen.md)

| Maximum number of pairwise nonadjacent simple corners | Remaining layouts |
|---|---:|
| 3 | 136 |
| 4 | 416 |
| 5 | 12 |

### Why the pieces are actual tetrahedra

At a simple vertex $p$, with three neighbors $a,b,c$, the plane of $abc$ cuts off exactly $T_p=\operatorname{conv}(p,a,b,c)$. In the affine coordinates $p=0$, $a,b,c$ the unit vectors, the polyhedron lies in the positive orthant, and its section $x_1+x_2+x_3=1$ is exactly $abc$. Every other vertex is strictly beyond that plane. Deleting $p$ adds the triangular face $abc$. Every original edge between other vertices survives. The only new edges can be among $a,b,c$. [Single-cut proof and centroid bound](simple-corner-centroid.md)

For an independent set $S$ of simple vertices, no cut deletes another cut's three neighbors or changes its degree. Each $T_p$ lies in the retained halfspace of every other cut because all four of its vertices survive that other cut. Hence the tetrahedra have disjoint interiors. The successive cuts give exactly the convex hull of the retained vertices, in any order. With three deletions here this hull is full dimensional. The neighbors of any removed vertex span its cutting plane, which contains only those three retained vertices of the original solid, and four further retained vertices lie off that plane.

Write $g$ for the original uniform centroid, $b_p$ for the average of the four corners of $T_p$ and $\mu_p$ for its fraction of the original volume. For **every subset** $A\subseteq S$, its retained centroid is

$$g_A=\frac{g-\sum_{p\in A}\mu_p b_p}{1-\sum_{p\in A}\mu_p}.$$

The same three masses thus control eight centroids at once. For each $p\in S\setminus A$ the sharp single-corner theorem gives $p+4(g_{A\cup\{p\}}-g_A)\in T_p$. After two or three deletions the remainder has at least two strictly unstable corners about its own centroid, by the eight- and seven-vertex bounds. These simultaneous conditions couple the possible positions of the balancing corners across several smaller solids. [Seven- and eight-vertex equilibrium bounds](bounds.pdf)

### If cuts are allowed to follow one another

One can also remove corners that become simple partway through the process. Continue until reaching a tetrahedron or a graph without any simple vertex. Among the 564 open types, **474** can reach a tetrahedron. Another **89** can reach an octahedron. The sole exception to those two choices is **layout 502**, which reaches a pentagonal bipyramid. A pentagonal bipyramid has five corners around a belt and two tips, each joined to the five belt corners. Every independent triple of simple corners of 502 leaves this same seven-vertex graph. Throughout, names such as octahedron describe face connections and allow arbitrary convex realizations.

Across all 633 layouts, even those previously excluded, exactly five terminal graphs occur. The tetrahedron, the octahedron and the pentagonal bipyramid together cover the whole atlas. Layouts 0, 201 and 620 can reach only the tetrahedron, only the octahedron and only the pentagonal bipyramid, respectively. Thus three terminal types are necessary for the full atlas. These terminal reductions allow later cuts to depend on earlier ones. The ten-core result keeps all three cuts independent from the outset.

### Reproduction

The checker enumerates all triples directly from the facet lists and reconstructs each seven-vertex core twice. One calculation removes graph vertices and completes their three neighbors to a triangle. The other shortens the original face cycles and inserts the new triangular faces. Graph types are compared by exhaustive canonical labeling within refined degree classes. To find the minimum cover, select an uncovered layout and branch over every core it admits. Removing all layouts covered by that choice gives a smaller instance. Minimizing over these branches is exact because every cover must select at least one core for that layout. A second enumeration tries every sequence of simple deletions to compute all terminal graphs.

The archived input uses the published ordering of the 633 face maps. Run `python -B -S verify.py` after extraction. The output lists the ten cores and their individual coverage. The reduction supplies smaller volume partitions for subsequent proofs. It leaves the question of existence on each of the 564 layouts open. [Exact census and Python checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-corner-cores.zip) · [Construction and completeness of the input atlas](ten-vertex-templates.md)

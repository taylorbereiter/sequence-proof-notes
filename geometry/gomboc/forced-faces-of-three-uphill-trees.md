# Three uphill trees force physical faces and large tetrahedra in ten-corner solids

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. External mathematical review is pending.

In a uniform convex three-dimensional polyhedron, place the volume centroid at the origin and write $x_i$ for its ten vertices. Say $i\to j$ is uphill if $x_i\cdot(x_j-x_i)\ge0$. The following three results assume only the indicated nine comparisons. They allow any edge count, number of stable faces and distance between the volume centroid and the arithmetic mean of the corners. The comparisons may even join nonadjacent vertices. [Standalone proof, data and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-forced-root-fan-faces.zip)

| Tree, with arrows towards 0 | Forced faces and volume fractions |
|---|---|
| Two arms $0,1,2,3,4,5$ and $0,6,7,8,9$ | The tips 5 and 9 and the long arm's penultimate corner 4 form a true triangular face. Tetrahedron $0459$ holds **more than $1/5$** of the solid. |
| Arms $0,1,2,3$ with children 4 and 5 of 3, and $0,6,7,8,9$ | The three deepest corners 4, 5 and 9 form a true triangular face. Tetrahedron $0459$ holds **more than $81/100$** of the solid. |
| Arms $0,1,2,3,4$ with children 5 and 6 of 4, and $0,7,8,9$ | In every boundary triangulation coned to 0, tetrahedra $0456$ and $0569$ together hold **more than $1/3$**, counting an absent sector as zero. Corners 5 and 6 share a true edge. If the tree arrows are true edges, at least one of $456$ and $569$ is a true triangular face. |

For the first tree, a previous result proved the face under a ten-percent upper bound on the offset of the corner average and deduced a larger volume fraction under that hypothesis. The second tree's earlier unconditional lower bound was $284/483$. The new bound places the centroid strictly inside $0459$. Every barycentric coordinate of the centroid there lies strictly between $31/162$ and $25/81$, by the sharp inscribed-simplex centroid inequality. [Earlier two-arm theorem](centroid-separation.md) · [Earlier three-tip bound](deep-tetrahedron-centroid.md) · [Inscribed-simplex centroid bounds](ten-percent-centroid.md)

## From the centroid to a required physical face

Triangulate the boundary and cone the triangles of faces missing 0 to corner 0. For a base triple $T$ let $m_T$ be its volume fraction, using zero for any triple absent from the partition. Then $\sum m_T=1$ and

$$
\sum_T m_T\left(x_0+\sum_{i\in T}x_i\right)=0.
$$

There are 84 triples among the other nine corners. Declare $459$ favored for the first two trees, and $456,569$ favored for the third. To prove that the total favored mass exceeds $c$, assume it is at most $c$. Every extreme vector of that capped probability simplex either places unit mass on an outside triple, or puts $c$ on one favored triple and $1-c$ on an outside triple. Indeed, condition on each of the two groups of triples and express its conditional distribution as a convex combination of point masses. The remaining scalar total ranges from zero to $c$.

For each extreme distribution let $w_i$ be the mass of triples containing corner $i$. The certificate supplies a **single** probe $y=\sum q_ix_i$ for the whole tree. For every extreme distribution it proves

$$
y\cdot\left(x_0+\sum_iw_i x_i\right)>0 .
$$

The sum with the physical weights would be zero by the centroid equation. This proves the strict mass bound in every fan. The proof uses integer coefficients for $q_i$ and nonnegative multipliers for the nine given uphill inequalities. After subtracting a suitable multiple of each uphill comparison, twice the scalar product above is a positive definite quadratic form in the ten labels. Apply that form to each spatial coordinate and add the results. The archive checks 166, 166 and 246 positive definite integer matrices for the three common probes. It also gives proofs with $y=x_0$ at the simpler bounds $3/40$, $729/1000$ and $1/40$, respectively. [Related two-tetrahedron interpolation criterion](two-tetrahedra-in-a-root-fan.md)

When a single triple is favored, every fan must contain it. A polygonal face containing the triple and any fourth vertex could be triangulated from that vertex to avoid the triple. It is therefore an actual triangular face.

For the third tree, suppose neither favored triple is a physical triangular face. If only one occurs in any polygon, choose an avoiding triangulation there. If the two occur on different polygons, choose the avoiding triangulations independently. Thus both must be on the same polygon, which contains $4,5,6,9$. A fifth vertex there would allow a fan from it to avoid both. On the quadrilateral, if $56$ were a diagonal the other diagonal would avoid both. Hence the only other possibility is exactly the quadrilateral $4569$ in some cyclic order with $56$ as one of its sides. When the tree arrows themselves are edges, $45$ and $46$ are true edges too. A convex quadrilateral cannot have all three pairs $45,46,56$ as physical edges between its own vertices. This proves the stated alternative.

## Scope on the seventeen-edge census

The standard-Python replay enumerates all embeddings of these three true-edge trees on the frozen 551-layout atlas. An embedding fixes its uphill edges and root. Exchanging the two symmetric siblings is counted once. The table measures the face condition alone, before complementary face-tree or earlier geometric tests.

| Tree in the order above | Marked embeddings | Embeddings with a required face | Layouts retaining an embedding |
|---|---:|---:|---:|
| Five- and four-edge arms | 245,200 | 22,842 | 551 |
| Fork at depth three | 98,686 | 2,172 | 446 |
| Fork at depth four | 98,686 | 42,325 | 551 |

The sharper comparison matters here. After requiring one of the six eligible complementary face trees, the earlier angular test, the frozen 525-entry transfer catalog and the 29-source bridge comparison, all 13,739 surviving two-arm embeddings on these layouts already satisfy the face condition. For each branched tree, all 56 embeddings surviving those screens likewise satisfy it. Separate earlier full proofs exclude both branched trees in seventeen-edge complementary pairs. These calculations make **no additional whole-layout exclusions**. The new statements apply to ten-corner solids beyond those seventeen-edge screens and give volume inequalities for all of their geometric realizations. [Five-edge exclusion](five-corner-shadow-steps.md) · [Six outward steps or the Hamiltonian path](six-corner-steps-or-hamiltonian.md) · [551-layout cutoff](551-volume-portfolio.md)

Extract the archive and run **python -B -S replay.py** for the universal inequalities and the raw atlas table. The independent transfer-overlap comparison runs with **node overlap.cjs 0 1 --transfer=child-final-catalog.json**. [Download the complete archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-forced-root-fan-faces.zip)

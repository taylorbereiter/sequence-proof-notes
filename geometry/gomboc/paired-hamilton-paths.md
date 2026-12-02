# When a single route visits every face, a single path must visit every corner

Research directed by Taylor Bereiter. Proof development, computation and exact checking by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Consider the canonical complementary trees of a uniformly dense convex seventeen-edge solid with one nondegenerate stable face, one nondegenerate unstable corner and no other equilibria. Suppose the face tree follows one path from its resting face through every one of the other eight faces. The physical corner tree must then form a path through all ten corners. The unstable corner lies at least two edges from each end. The distances from the unstable corner to the two ends are among $(2,7)$, $(3,6)$ and $(4,5)$.

**Location on the resting face.** The stable face in this case is a pentagon or a hexagon. If it is a pentagon, its boundary contains the unstable corner and **both routes to the peak enter along the two edges of that pentagon meeting there**. If the unstable corner is outside the stable face, that face must be a hexagon. In this last case the two physical arm lengths are among $(2,7)$ and $(3,6)$.

A path through every vertex once is called a Hamiltonian path. Here the arrows on the physical path point inward from both ends toward the peak. On the face path all arrows point toward its end at the resting face. The theorem concerns the pair selected by taking the greatest positive radial slope at each physical corner. It applies to the layout of every nondegenerate candidate via the usual generic perturbation if an incidental derivative vanishes. [Complementary-tree construction](shadow-pair.tex) · [Five possible face trees](five-polar-trees-at-seventeen-edges.md)

## The geometry of a separate unstable corner

If the peak is outside the resting hexagon, five of its six interior angles must be strictly obtuse in a generic realization. Let $z$ be the perpendicular projection of the volume centroid into the resting plane, $d$ its distance to the rim, and $L$ its distance to the farthest hexagon vertex. Then $L>8d$.

Indeed the face-tree root has only one child. All hexagon edges except the edge across to that child therefore belong to the physical path. Those five successive edges form a single interval in the path, and the peak is outside it. They must all point in the same direction towards the peak. Each tail has an obtuse interior angle. The vector from that tail to the interior point $z$ is a positive combination of its two rim rays, and its scalar product with the uphill rim ray is negative. The only remaining edge contains the perpendicular from $z$ to the nearest rim point: no uphill edge can contain such an interior foot, and a convex polygon viewed from an interior point cannot attain its nearest boundary distance at a vertex.

The farthest rim vertex is the terminal endpoint of the five successive uphill edges. The short route from the nearest rim point to it stays on that remaining edge and turns by an angle less than $\pi/2$ around $z$. The other route has six increasing steps (a partial edge and five whole edges), and it turns by more than $3\pi/2$ because $z$ lies inside the convex hexagon. Each step turning by $\alpha$ increases the radius by a factor at least $\sec\alpha$, from the uphill dot-product inequality. Convexity of $-\log\cos\alpha$ gives $L/d>\sec^6(\pi/4)=8$. The same ratio bound holds for weak uphill comparisons on a true hexagon containing $z$ strictly inside.

## Proof and remaining research cases

The starting atlas contains 94,084 canonical assignments over 526 layouts. For each physical spanning tree the checker crosses every unused physical edge to form the complementary face tree. Exactly 1,636 surviving assignments give a nine-face path rooted at an end. They initially involved thirteen physical tree shapes. A physical tree with two edges entering its peak and exactly two leaves consists of two simple arms. The proof rules out all 240 placements with any other form or either arm of length less than two. A direct check on each remaining placement determines whether the two roots belong to the same face. [Starting ledger and pairing counts](526-layout-shape-census.md)

The finite proofs use the physical vertices, the exact homogeneous centroid and where needed the supporting plane or nearest point of the nominated stable face. Tetrahedral partitions into nonnegative masses enforce the centroid identity; the common Gram matrix enforces the same Euclidean geometry for the uphill arrows and the true faces. Positive-semidefinite multiples of the Gram matrix by each tetrahedral mass give necessary constraints. A contradiction in this relaxation rules out every realization of that marked layout. The checker validates each assignment and reconstructs the integer coefficient matrices, using both pivot orders for the positivity check. [Physical certificate methods](rare-corner-trees-at-seventeen-edges.md)

Including additional cases beyond those used for the path theorem, the archive removes **616 of the 1,636** path assignments, leaving **1,020**. Including all placements covered by certificates independent of the resting face, the exclusion list removes **623 of the original 94,084**. The following numbers count remaining marked assignments for this conditional face-tree class.

| Corner steps from the peak to the two ends | Remaining marks |
|---|---:|
| 2 and 7 | 57 |
| 3 and 6 | 512 |
| 4 and 5 | 451 |

The arithmetic uses 616 native certificates and 12,320 strictly positive definite coefficient matrices. The largest rounding charge is 3,892,417,298 out of a contradiction margin of $10^{10}$. After this test, all 526 starting layouts retain some assignment. The existence of a seventeen-edge solid with the required equilibria remains open.

## Reproduction

Extract the archive and run `python -B -S replay.py --workers 3`. The package checks the frozen starting inventory and source files, replays all geometric certificates with standard Python, and regenerates the exact list and both tree restrictions. `excluded.json.gz` contains the reusable stable-face masks by layout, physical tree and peak. [Full verification archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-paired-hamilton-paths.zip)

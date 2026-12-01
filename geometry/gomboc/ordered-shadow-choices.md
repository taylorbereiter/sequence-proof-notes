# Counting all outward choices in a seventeen-edge candidate

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Computer-assisted research note awaiting external mathematical review.

**In every qualifying seventeen-edge polyhedron, at least three distinct edges have the perpendicular projection of the volume centroid strictly between their endpoints.** Equivalently, at most fourteen true edges can go even weakly uphill from a corner. This applies in the presence of equal corner radii and zero incidental derivatives. The three edges are required in a solid with no saddle equilibria. An interior foot on an edge is also a saddle only when the solid has the required support plane there.

Here a qualifying body is convex, three-dimensional and homogeneous, with one stable face, one unstable corner and only nondegenerate equilibria. Earlier results force ten corners, nine faces, at most six sides on a face and at most six edges at a corner. [Dimensional and layout prerequisites](small-face-seventeen.md)

## All choices at the same time

Place the volume centroid at zero. A corner $x_j$ is an available parent of $x_i$ when $x_i\cdot(x_j-x_i)\ge0$. Then

$$|x_j|^2-|x_i|^2\ge |x_j-x_i|^2>0.$$

Sort all corners in nonincreasing order of radius, breaking ties arbitrarily. Label the largest zero. It is the unique unstable corner. Every other corner has some available neighbor because the incident edge directions generate its tangent cone. Every collection of available parent sets therefore has the following property. Choose one parent at each nonroot, in any combination; the resulting links form a spanning tree rooted at zero. All its rooted shapes must belong to the 46 allowed by the earlier ten-corner centroid theorem, which also applies to links between nonadjacent corners. [Proof and forty-six rooted shapes](primal-coupled-673.md)

With ten labels in radius order there are $9!$ ways to choose a lower label as the parent of every nonroot. Of these, 2,160 have one of the allowed rooted shapes. The verifier considers all nonempty choices at each corner such that *every* tree formed by those choices belongs to the list. It finds 148,025 collections. To avoid repetition it starts from the smallest available parent at each coordinate, then adds optional parents in a fixed order. When it adds a parent, it checks every new combination with the previously added choices. This procedure reaches every collection from its unique smallest tuple.

## Restoring the physical edges

Suppose at least fifteen true edges offer an uphill move. At most one end of any edge can use it. The full collection of these moves occurs in the enumeration above. Complete its undirected graph to seventeen edges. Every corner must have degree between three and six and must have at least one incident edge strictly downhill. The latter follows because the direction from the corner to the interior centroid belongs to its tangent cone and has strictly negative radial derivative. Deleting any two corners must leave the graph connected, by three-connectivity of a convex polyhedron's edge graph.

Recover the faces as induced cycles whose vertex complements are connected. To see this characterization on a convex polyhedron, a face has no chord in the edge graph. Vertices outside that face can follow increasing height above its plane to the opposite maximizing face, so they form a connected graph. Conversely an induced cycle on the boundary sphere separates it into two disks. If both contain vertices off the cycle, deleting the cycle disconnects the graph. If one contains no such vertex, absence of a chord makes that disk a single face. The checker requires nine true faces of at most six sides and two incidences at every edge. An independent implementation used planar embeddings and the full 633-layout atlas.

| Ordered completions with at least fifteen uphill edges | Number |
|---|---:|
| After degree and three-connectivity tests | 2,955 |
| After the face tests | 1,250 |
| Ruled out by radius order on a face | 156 |
| Ruled out by a forced tree using face diagonals | 1,094 |

All 1,250 have exactly fifteen uphill edges. They represent 26 distinct unlabelled physical layouts.

For the last two tests consider a face with two boundary directions from corner $x_i$ that are both weakly uphill. Every direction from $x_i$ into the face is a nonnegative combination of those two rays. Consequently **every other corner of that face is an available parent**, including corners joined by a diagonal. Its radius must also be strictly greater than $|x_i|$. The 156 failures contradict this strict order. For each of the other 1,094, the additional parents allow a tree outside the 46. The independent planar-embedding calculation gives the same split. Thus at least three edges have strictly negative derivatives at both ends. By the strictly convex quadratic for squared distance along an edge, each has its unique minimum in the edge interior.

There are at least three **distinct nonstable faces** whose nearest point lies in the interior of an edge. At any of the three feet, at least one of the two transverse inward derivatives in the incident faces is negative, since the direction toward the centroid belongs to the solid tangent cone. If both were negative the foot would be a saddle, and a zero transverse derivative would give a degenerate supporting contact. Thus the other derivative is positive. Its face attains its unique minimum at this foot, by convexity. Two different edges have different interior feet, so the resulting faces are distinct. [Nearest-point geometry](assigned-face-nearest-points.md)

## Opposite restriction on the face planes

On the polar side use one vector $q_f$ per supporting plane $q_f\cdot x=1$. A directed comparison is $q_f\cdot(q_g-q_f)\ge0$. The six permitted tree shapes give only 236 simultaneous diagrams in order of decreasing vector lengths, counting pairs of nonadjacent faces as well. Of these, 70 have eight arrows, 105 have nine, 52 have ten, and nine have eleven. A separate centroid calculation excludes all nine with eleven arrows and 45 of the 52 with ten. Thus **the eight nonroot faces together have no more than two alternatives beyond their compulsory choices**. Seven ten-arrow diagrams survive that calculation. This bound applies to any homogeneous nine-face polyhedron in the nondegenerate single-stable-face class. [Weighted proof and exact certificates](nine-face-weighted-arrow-census.md)

Reading the seven surviving diagrams gives a further restriction. If ten comparisons occur, **all branching belongs to the two faces whose supporting planes are farthest from the centroid**. In four diagrams only the last face has a choice, among three parents. In the other three, each of the last two faces has two choices. Each of the other six nonroot faces has a unique parent. Here ties may be ordered arbitrarily, since no comparison joins equal-length vectors. The seven full diagrams are in `remaining-ten.json` in the weighted proof archive. For a seventeen-edge candidate the polar bound also leaves at least seven true polar edges with strictly interior feet.

## Eight further obstructions with fourteen corner arrows

Even after restricting to fourteen outward moves, some collections are impossible for **every** homogeneous ten-corner polyhedron with a unique unstable corner. The supplement gives eight such collections, with no requirements on the edge count, the number of stable faces, or the radii order of unrelated corners. The specified comparisons may use nonadjacent corners. Each file lists ten bit masks: bit $j$ of mask $i$ requires $x_j$ to be an available parent of $x_i$. Unspecified arrows may be present.

Here is the centroid argument used in the supplement. Cone the triangulated boundary to any chosen corner $x_h$. Summing the tetrahedral centroids gives $x_h+\sum_{i\ne h}w_{hi}x_i=0$. The $w_{hi}$ sum to three and each lies in $[0,1]$, since it is a sum of fractions of total volume over triangles containing $i$. The three tested choices of $h$ must use the same matrix of scalar products $G$. Order the labels so the designated root is zero and scale its squared radius to one. For each coefficient the two matrices $w_{hi}G$ and $(1-w_{hi})G$ are positive semidefinite and sum to $G$. This gives 55 matrix blocks, and the vector centroid identity can be tested against all ten corners.

The checker imposes the required arrows, the angular inequalities for every tree selected from them, and the opposite weak inequality whenever a proposed additional arrow permits a directed cycle or an excluded tree. Integer certificates contradict the normalized root radius in all eight cases. For each positive matrix multiplier the checker verifies the pivots by exact reverse elimination. It charges padding and rounding using $|G_{ij}|\le1$ and the fact that each weight and its complement sum to one. In total 440 positive definite integer matrices pass. [Eight certificates](fourteen-arrow-obstructions.zip) · [Standalone verification script](check_fourteen_arrow_obstructions.py)

## Reproduction

Download the two original tree-proof archives and run the verifier with assertions enabled. It authenticates both archives, reads their certified survivor lists and repeats the enumeration using only the Python standard library. The original archives include the independent checks of the tree exclusions on which this calculation relies. [Nine-face archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-280-polar-shadow-trees.zip) · [Ten-corner archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip) · [Enumeration and geometry verifier](check_ordered_shadow_choices.py)

```
python -B -S check_ordered_shadow_choices.py gomboc-280-polar-shadow-trees.zip ten-vertex-673-shadow-trees.zip
python -B -S check_fourteen_arrow_obstructions.py ten-vertex-673-shadow-trees.zip
```

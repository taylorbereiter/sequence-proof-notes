# A ten-vertex uniform polyhedron with an octagonal face has two unstable corners

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Every homogeneous convex polyhedron with ten vertices and an octagonal face has at least two strictly unstable vertices about its volume centroid.** A strictly unstable vertex is one at which the plane perpendicular to the radius from the centroid touches the polyhedron only at that vertex. The result holds for every realization of all ten possible face layouts and allows degenerate equilibria elsewhere.

Together with the previous exclusion of pyramids with a base of at most nine sides, this gives a seven-corner upper bound on the size of any face of a ten-vertex uniform polyhedron with a single strictly unstable vertex. More generally, for a polyhedron with at most ten vertices, a face containing all but one or two vertices forces at least two strictly unstable vertices. [Pyramid theorem and verification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/pyramids-through-nine-sides.md)

![Four adjacency diagrams showing the possible consecutive sets of triangles incident to each of the two corners over an octagonal base.](four-octagonal-caps.png)

## Four triangulated surfaces cover every realization

Let $A,B$ be the two vertices outside the octagonal supporting plane. They share a true edge. The lower vertex has an incident edge going to a greater height if their heights differ. At equal heights the highest exposed face is precisely their segment. Each face different from the base contains at most two base vertices. A nontriangular side face must be a quadrilateral containing both exterior vertices and one rim edge. Triangulating each quadrilateral gives one triangle on each rim edge. The rim triangles at $A$ form one consecutive arc, those at $B$ the other arc. Both contain a rim edge. The two remaining triangles have the edge $AB$ in common.

Up to swapping the exterior vertices and reversing or rotating the rim, the shorter arc has length $m=1,2,3$ or $4$. At each junction one may merge the triangle on $AB$ into a neighboring rim triangle. Enumerating these choices, retaining valid three-connected graphs and checking integer coordinate examples gives the following complete list. The last column records the shorter-arc lengths available to each actual layout.

| Actual edges | Degrees of exterior vertices | Possible $m$ |
|---:|---|---|
| 17 | 3, 7 | 1, 2, 3 |
| 17 | 4, 6 | 2, 3, 4 |
| 17 | 5, 5 | 3, 4 |
| 18 | 3, 8 | 1, 2 |
| 18 | 4, 7 | 2, 3 |
| 18 | 5, 6 | 3, 4 |
| 19 | 3, 9 | 1 |
| 19 | 4, 8 | 2 |
| 19 | 5, 7 | 3 |
| 19 | 6, 6 | 4 |

For a vertex $i$ which fails to be strictly unstable, some adjacent vertex $j$ satisfies $x_i\cdot x_j\ge |x_i|^2$, with $x_i$ measured from the volume centroid. This implies $|x_j|>|x_i|$ for distinct vertices. Choosing a neighbor at each such vertex yields a rooted spanning tree if only one vertex is strictly unstable. Every true edge is retained by the triangulated surface. The four component archives enumerate all spanning trees and all roots of each triangulation. They check centroid equations, normalized tetrahedral volumes, and weak supporting inequalities using integer positive-definiteness tests. Each certificate remains valid when a drawn diagonal is inside a flat face. The exact case counts and archive digests are in `family.json`.

## Extending to smaller faces

Consider a face with $n$ corners and exactly two exterior vertices, where $3\le n<8$. Apply the same triangulation with shorter arc length $m$. Label its consecutive rim corners $0,\ldots,n-1$ so that the shorter arc reaches from $0$ to $m$ and the edge $(n-1,0)$ belongs to the longer arc. Insert a copy of $0$ between $n-1$ and $0$ on that arc. If the edge $(n-1,0)$ was in the assumed rooted tree, subdivide it in the original direction. Otherwise attach the copy as a child of $0$. Each new tree edge carries either a previous weak inequality or equality between repeated vectors. Repeat until there are eight rim labels. The combinatorial checker verifies all 163,648 one-step extensions of rooted trees for all smaller arc sizes.

The physical volume remains positive. Each old boundary triangle has its original orientation. The additional triangle on the collapsed rim edge has zero area, and triangles joining an apex to its own geometric copy have zero tetrahedral volume. Every cone decomposition therefore still accounts for the same physical solid, with the same centroid and nonnegative tetrahedral volumes. For a polygonal base triangulation with coincident consecutive corners, the added zero-area pieces leave its area unchanged. Signed affine determinant identities continue to hold for repeated vectors. All certificates use weak sign conditions and a positive squared root norm.

The embedded abstract-tree prerequisite also works with repeated labels. For each requested label, use its geometric vertex as fan apex. For the other geometric vertices choose any one representative apiece and assign zero mass to unused copies. Each weighted fan row still sums to three, its entries are between zero and one, and its vector moment equals the negative apex vector. Reattaching a parent only invokes a previously excluded tree after checking that the reattachment is itself a tree. The scalar tests and all subsequent matrix tests use weak comparisons. The same reasoning applies to the shared marked certificates, which distinguish the two exterior labels and leave every copied rim site on the base plane.

## A plane through eight vertices that cuts the interior

A section through eight true vertices can have the other two vertices on opposite sides. This gives a different class. Let $O$ be the intersection of their joining segment with the plane, and let $L$ be the octagon spanned by the eight vertices in that plane. The section is $\operatorname{conv}(L\cup\{O\})$. Every original vertex remains extreme in the section. Consequently $O$ can lie inside $L$, in the relative interior of a rim edge, or outside beyond exactly one edge. It cannot be a rim vertex, since then that vertex would lie inside the tip segment. If several consecutive edges were visible, their intermediate rim vertex would lose extremality. The same extremality prevents an outside point from extending a tangent along a rim edge past its endpoint.

In the first case the surface has the sixteen triangular faces of an octagonal bipyramid. In the second, two triangles form a single quadrilateral, producing 23 edges and 15 faces. In the third, the formerly visible rim edge is replaced by the actual edge between the two tips, giving 24 edges and 16 triangular faces. Intersecting the hull with the two halfspaces puts one pyramid over the section on each side, which gives these incidences directly. Integer examples realize all three. This family index settles the ten supporting-face layouts. The three interior-cutting layouts have no general unstable-vertex exclusion here.

## Exact replay

Download the four certificate archives from the project's release and keep them together. Extract the small index archive into a separate folder. The complete command checks the four SHA-256 values, extracts each archive separately, replays its integer proof, and checks the layout census, coordinate realizations and smaller extensions. Running it without `--full` checks the archived file identities and all combinatorial assertions.

    python -B -S e17dual_octagon_family.py --archives PATH_TO_THE_FOUR_ZIPS --full

Together the four triangulations have 45,174 spanning trees and 451,740 choices of tree and root. After the shape and depth exclusions, 23,492 symmetry classes remain. Their replays perform 827,519 exact positive-definiteness tests in addition to the embedded tree prerequisite. A rooted placement on a coarser physical layout can occur in more than one of these triangulations.

| Triangulation and standalone replay | Distinct spanning trees | Remaining symmetry classes | Exact matrix checks |
|---|---:|---:|---:|
| [1 + 7](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-cap-1-exclusion.zip) | 10,184 | 4,136 | 145,526 |
| [2 + 6](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-cap-2-exclusion.zip) | 11,339 | 6,463 | 221,849 |
| [3 + 5](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-cap-3-exclusion.zip) | 11,771 | 8,348 | 289,428 |
| [4 + 4](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-cap-4-exclusion.zip) | 11,880 | 4,545 | 170,716 |

The 16,891-byte index archive includes the four SHA-256 digests, the integer realizations, and the smaller-case extension checker. Its SHA-256 is `d0bbfeea9bb2a0f7f07a3266b17db76cb8a4aebe450ed84347b68d9a220a316a`. [Download the complete family index](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-face-family.zip)

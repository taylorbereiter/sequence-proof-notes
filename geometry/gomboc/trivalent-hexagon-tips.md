# Exactly one trivalent tip opposite a trivalent hexagon

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Consider a convex polyhedron with ten corners, seventeen edges, and a hexagonal face with precisely three edges meeting at each of its six corners. Its four exterior corners form two triangular faces joined along a common edge. Call the two corners opposite that edge the **tips**. **If the solid is uniform and has just one stable resting face, one unstable corner and no saddle, exactly one of the two tips is trivalent.** It joins just one hexagon corner. The other tip joins at least two. The resting face and the unstable corner can be anywhere on the solid.

## Where the two triangles come from

The six edges of the hexagon and the six edges leading away from its six corners account for twelve distinct edges. An edge between two corners of a convex face is one of that face's boundary edges. The five other edges therefore join pairs among the four exterior corners. Label the missing pair $u,v$ and the other two corners $a,b$. The exterior corners are affinely independent. Otherwise their convex hull would be a quadrilateral, and its diagonals could not be edges of the original solid.

Draw the five edges on the polyhedron's boundary sphere. They form three internally disjoint paths from $a$ to $b$, one direct, one through $u$, and one through $v$. The three regions they delimit have triangular, triangular and quadrilateral boundaries. All six hexagon corners, their rim and the interiors of their outgoing edges lie in the closure of the same region: the rim is connected and disjoint from the five-edge graph. The two other regions contain no new vertices or edges, so each is a single true face. The quadrilateral cannot be a true face because its four corners are affinely independent. The two true exterior faces must therefore be $abu$ and $abv$. The argument applies unchanged to any $k$-gonal face with trivalent corners, exactly four exterior corners and $2k+5$ edges.

For height $h$ perpendicular to the hexagon, increasing into the solid, these four corners obey $\min(h(u),h(v))<\max(h(a),h(b))$. Otherwise the lower of $u,v$ has no higher neighbor and therefore maximizes the linear functional on the entire solid. This last fact follows because the incident edges generate its tangent cone. Both tips would then maximize $h$. Its upper face lies wholly on exterior corners, which are affinely independent, so any two maximizing corners in this face share an edge. The missing edge $uv$ gives a contradiction. This height inequality holds for every convex realization, for any distribution of mass.

## A one-parameter reconstruction at a trivalent tip

Suppose $u$ is a trivalent tip and its unique neighbor on the hexagon is $z$. Removing $u$ cuts off precisely the tetrahedron $uabz$. Indeed, all corner vectors based at $u$ are nonnegative combinations of its three edge vectors. Every other extreme vertex has sum of coefficients strictly greater than one, since otherwise it belongs to the tetrahedron. Thus the parent has a new true triangular face $abz$. The edges $az$ and $bz$ are new because $zu$ was the only edge leaving the hexagon at $z$. The parent has nine corners and sixteen edges. Its hexagon has one four-valent corner $z$ and five trivalent corners. The other triangular cap face $abv$ persists.

Fix coordinates for such a parent. Each of the two side faces incident to $zu$ in the original solid contains one hexagon edge at $z$ and one of $a,b$. Both remain true two-dimensional faces in the parent. Their distinct planes determine the line through $z$ containing $u$. Hence every compatible restoration has the form $u=z+td$, with $d$ fixed along this line and $t>0$ on the side outside the new face. If $V$ and $g$ are the parent's volume and centroid, and $D=|\det(a-z,b-z,d)|/6$, the added tetrahedron has volume $tD$. The restored volume centroid is

$$g(t)=\frac{Vg+(tD/4)(a+b+2z+td)}{V+tD}.$$

There is an exact interval test. Choose the direction along the line that points outside the parent through $abz$. Require $u$ to be strictly inside every other parent supporting halfspace except for the two side planes containing the entire line. These are affine inequalities in $t$. Their intersection with $t>0$ is an interval, possibly empty. Within it the only strictly visible parent face is $abz$, so the convex hull adds exactly the stated tetrahedron. The two adjacent tetrahedron faces merge into the old side planes and the third one, $abu$, becomes the new cap. Conversely every restoration of this layout meets those strict conditions. For rational parent data the interval endpoints are rational or infinite. The archive verifies the parent face counts, the new edges and the unique four-valent rim corner for each allowed layout.

For five rational parent examples, choose $d$ so the original cap occurs at $t=1$. The exact restoration intervals are $(0,\infty)$ on layouts 150 and 520, $(0,27)$ on 417, and $(0,4/3)$ on 425 and 441. The checker reconstructs these intervals from all physical supporting planes and also recomputes the full volume and all three centroid coordinates at three distinct rational parameters per parent. These examples certify face layout and centroid throughout the interval formula. Their equilibrium counts are a separate question. [Source coordinates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)

## Which equilibrium assignments remain possible

An assignment specifies a path of increasing distance toward the unique unstable corner from each other corner and a resting face for the complementary face tree. The exact checker starts from the published 74,694 remaining assignments over 519 ten-corner layouts. It reconstructs which vertices and faces meet from their original cycles, then binds the newly recorded inequalities to each specified assignment. Every number used to exclude an assignment is checked with integer arithmetic. The proofs couple the solid's volume centroid to its physical edges and supporting planes. Signed volumes and displacements after cutting off trivalent corners enter the larger proofs. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip)

| Layout | Starting assignments | Ruled out here | Remaining |
|---|---:|---:|---:|
| 190 | 54 | 54 | 0 |
| 361 | 56 | 56 | 0 |
| 354 | 57 | 57 | 0 |

All three targets have exactly three corners with more than three incident edges, and these form a path with two edges. Every convex realization of a layout with zero remaining assignments is excluded. Eleven of the original 633 layouts contain an all-trivalent hexagon. Six have both tips trivalent or both tips higher-valent: 149, 361, 443, 468, 553 and 555. The starting census had already excluded five, and this proof excludes the sixth. The five remaining layouts with such a hexagon are 150, 417, 425, 441 and 520. Applied alone, the new certificates remove 167 assignments and 3 whole layouts from the starting census. That leaves 74,527 marked assignments on 516 layouts, including 147 layouts with three higher-valent corners forming a path. The global prize bounds are 17 and 278 edges. [Project results](README.md)

## Replay

Extract the archive and run `python -B -S replay.py DIRECTORY`. The three pinned archives listed in `sources.json` belong in `DIRECTORY`. Adding `--prior` also rebuilds the starting census from its previously published components. The archive contains the exact matrix certificates, the marked assignments, the counts and an illustration of three actual face layouts. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-three-high-corner-paths.zip)

The clean replay checked 15,163 positive-definite matrices across 167 certificates. The greatest rounding charge was 31,828,399 against an allowance of 10,000,000,000. The archive contains 45,771,479 bytes and has SHA-256 a98fe1379ed3e808689471cc77a5d5434060f9dc98247be60f0a59ca82634b62.

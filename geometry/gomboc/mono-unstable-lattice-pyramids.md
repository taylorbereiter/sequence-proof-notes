# A uniform pyramid with fifteen vertices and one unstable corner

Research directed by Taylor Bereiter. Construction and exact verification with OpenAI Codex. December 2, 2026. Computational research note awaiting external review.

**A homogeneous convex lattice pyramid with 15 vertices, 28 edges and 15 faces can balance unstably on precisely one corner.** It can rest stably on two faces, its fourteen-sided base and one triangular side. It has one saddle edge. These counts give upper bounds of fifteen for both the minimum number of vertices and the minimum number of faces of a homogeneous mono-unstable polyhedron. The exact minima remain open.

Regős gave uniform lattice pyramids with seventeen base sides and eighteen vertices. The present example also reduces the thirty-two edges of this project's previous mono-unstable pyramid to twenty-eight. The separate project exclusion of pyramids through nine base sides places the minimum base size for a mono-unstable pyramid between ten and fourteen, inclusive. The Gömböc prize requires a unique stable face as well. [Regős, 2025](https://doi.org/10.1556/096.2025.00142) · [Earlier 32-edge construction](opposite-32-edge-pyramids.md) · [Exclusion through nine base sides](pyramids-through-nine-sides.md)

## An integer example

Take the following fourteen consecutive base vertices in the plane $z=0$, numbered from 0.

    (2632,-1106)  (3210,267)    (3090,1710)    (2325,3093)
    (-7,4846)     (-2295,3208)  (-3060,2085)   (-3381,1003)
    (-3377,-13)   (-3106,-924)  (-2608,-1691)  (-1923,-2271)
    (-1099,-2617) (-197,-2683)

The apex, numbered 14, is $(458,-2566,20)$. The hull has volume $233905900$. Its volume centroid is $(12640371/93562360,-7715059/46781180,5)$. The stable triangle has corners 4, 5 and 14. Corner 4 is the unique unstable corner. Edge $(0,14)$ carries the saddle.

To verify the example with standard Python, extract the archive and run both commands with assertions enabled. The first uses the polygon centroid and the exact height formulas below. The second independently constructs the hull from all vertex triples, integrates its volume and first moment by tetrahedra, and tests every face, edge and corner. [Coordinates and both exact checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/fifteen-vertex-mono-unstable-pyramid.zip)

    python -B -S check_pyramid.py pyramid.json
    python -B -S audit_hull.py pyramid.json

## Varying the height

Fix any convex base polygon in $z=0$, its area centroid $g$, and the horizontal coordinates $p$ of the apex. At height $H>0$, the solid's volume centroid has horizontal coordinates $c=(3g+p)/4$ and vertical coordinate $H/4$. This follows by integrating the parallel sections of a pyramid.

A vertex $v$ is strictly unstable when $(v-C)\cdot(w-v)<0$ for all its adjacent vertices $w$, where $C$ is the spatial volume centroid. The adjacent edge directions generate the tangent cone of the solid at $v$. For a base corner $u$, the comparisons along the two base edges are independent of height. The remaining comparison, directed from $u$ to the apex, is

$$
(u-c)\cdot(p-u)-H^2/4.
$$

The comparison directed from the apex to a base corner $u$ is

$$
(p-c)\cdot(u-p)-3H^2/4.
$$

**Lowering the apex vertically can only decrease the set of strictly unstable corners.** A farthest corner from the centroid is always strictly unstable. Consequently every mono-unstable pyramid retains its unique unstable corner at every smaller positive height.

For these particular horizontal coordinates, all base corners other than 4 already have a strictly positive comparison along a base edge. Corner 4 stays unstable for every positive height. The apex becomes strictly unstable precisely when $H^2>28180586719/70171770$. In particular, every $0<H\le20$ preserves the unique unstable corner. As $H$ tends to zero, the centroid-to-base distance is $H/4$ while the greatest centroid-to-corner distance stays bounded below. Their ratio in the order greatest to least becomes arbitrarily large, already among uniform mono-unstable solids with fifteen vertices.

# A common direction narrows the two-parallel-pair case to 372 assignments

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

**If a 17-edge Gömböcedron has two pairs of parallel faces, at most 372 of the 54,780 marked assignments in the current census remain possible.** They occupy 137 of the 506 layouts. In the preceding calculation 2,044 assignments met the disjointness requirement for the two opposite pairs. The new theorem concerns solids with two parallel pairs. The minimum over all solids remains between 17 and 278 edges. [Parallel-pair classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/parallel-face-pairs.md) · [Unconditional census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-165-and-362.md)

There is also a restriction on the other five faces. Look along a line parallel to all four paired facets and orient it so that the outward normal of the resting face has positive component along the line. Exactly four faces are edge-on. In the canonical labels below, face 1 always has positive component as well. Only five sign patterns remain for the five other faces.

| Signs on faces 0, 1, 3, 5, 6 | Assignments admitting the pattern |
|---|---:|
| + + + − − | 276 |
| + + − + − | 77 |
| + + + − + | 17 |
| + + − − + | 10 |
| + + − − − | 2 |

Some assignments admit more than one pattern. The counts use the geometry and necessary equilibrium conditions. Existence remains open.

## The plane containing the two opposite pairs

Use the uniform volume centroid as origin and write the facet equations as $q_i\cdot x\le1$, with $\lVert q_0\rVert=1$. The preceding theorem leaves only $q_2=-s q_8$ and $q_4=-t q_7$, with $11/9<s<19/9$ and $1/3\le t<1$. The four polar vertices are distinct and form two antipodal pairs in the plane $H$ spanned by $q_7,q_8$. No two vertices on the same ray can both be extreme. The polar contains the origin in its interior, so its section by $H$ is a genuine convex polygon. Around that polygon the four labels must occur in the order $7,8,4,2$ or its reverse.

Test all assignments of signs $-,0,+$ to the other five vertices relative to $H$, identifying sign reversal. A section vertex is an original vertex in the plane or the crossing of a polar edge with opposite-signed endpoints. A polar face lies in a supporting plane which excludes the origin, so it meets $H$ in at most a line. Its boundary supplies zero, one or two section points. Two zero vertices in a polygon on one side of $H$ must be adjacent. The resulting intersection segments must join to form one polygonal cycle through the four special points in their alternating order. For the known resting height direction $q_0$, the positive and negative arcs of that cycle are each connected. An edge crossing whose endpoints have the same resting-height sign inherits that sign. These checks leave 1,540 assignments on 335 layouts. [Known resting-height signs](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/overhead-facets.md)

At a highest physical corner $p$, the incident polar polygon contains $-q_0/A$, where $A=-q_0\cdot p$. It contains label 6 and excludes 0. For **every** triangulation of this polygon, at least one closed triangle contains that point. Its three axial coordinates must allow the sign of $-q_0$'s axial coordinate. The previous full-height calculation leaves 23 triangle labels in the five-wall overhead orientation. For every vertex we test whether any triangulation misses every permitted triangle. This eliminates that proposed highest vertex. A shape must retain at least one. The surviving count becomes 692 assignments on 204 layouts. [Highest point on wall six](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/entire-top-on-wall-six.md) · [Triangle classification and original exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-six-two-highest-wall.zip)

## Choosing the greatest axial projection

Let $d$ be a unit normal to $H$ and choose its sign so that a vertex $q_h$ attains $M=\max_i|q_i\cdot d|$ with positive projection. There are five possible labels for $h$. The polar contains the ball of radius $1/20$, by the centered-radius bound for the original body. Thus $y=d/(20M)$ has norm at most one and $20q_h\cdot y=1$. The four paired normals have zero projection, and the remaining projections satisfy $|20q_i\cdot y|\le1$. The signs on these five remaining walls enter the matrix tests as weak inequalities. A zero projection may take either weak sign, so eliminating one such extension suffices.

The augmented matrix is the Gram matrix of $q_0,\ldots,q_8,y$. The bounds and equalities on $y$ apply to each nonnegative weighted copy from the two-pair proof. The centroid and opposition vector identities can now also be dotted with $y$. Writing $U_i=4b_i$ for the fourfold pyramid-volume fractions, the projection inequality gives

$$
3\sum_{q_i\cdot y\ge0} U_i(q_i\cdot y)\ \ge\ 2(q_h\cdot y).
$$

Indeed, the support of the facet zonotope in this direction is at least $|q_h\cdot y|/6$. The checker includes the stronger previously proved root zonotope and the usual opposition coefficient bounds. It also enumerates all weak orders of the five free coordinates, including ties. An affine function on each convex polygon is monotone along both boundary chains from a minimum to a maximum. On the full polytope each nonmaximal vertex has a strictly higher neighbor, and each nonminimal vertex has a strictly lower one. A global extreme level is one vertex, one edge or an entire facet. Applying these tests and the exact matrix contradictions leaves 372 assignments on 137 layouts. [Projection and zonotope inequalities](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/overhead-facets.md) · [Centered radius bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-radius-twenty.md)

## Reproduction

Extract the archive and run `python -I -B -S axis_replay.py` with standard Python. It authenticates the input ledger, regenerates the four counts, verifies 46 certificates and tests 8,418 integer matrices in each of two pivot orders. The archive also contains the 372 surviving labeled assignments. The sorted four-tuples have SHA-256 `a8e6529187140c07cf4d6fe4990a17a97d596f475cd3ef239a3b8b67135d1fdb`. Passing the original six-plus-two contact ZIP as a positional argument checks the 23-triangle input table against the authenticated predecessor.

The archive has 24,442,306 bytes. SHA-256 is `9ac6a6f97fcb1c40f3c3b5b0c432a2dcb92f699b84c2442e1e9211d46f574e6e`. [Download the proof and exact census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-pair-common-axis.zip)

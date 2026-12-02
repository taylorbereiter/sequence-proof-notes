# Only two possible uphill trees remain in the full two-tip region

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Fix the eight reference corners of seventeen-edge layout 0 and allow both other corners to vary through every position preserving its faces. Apply any invertible affine transformation. **At least two corners are strictly unstable throughout seven of the eight equal-volume regions for the second tip, for every permitted position of the first tip.** The earlier overlapping result raises the proven fraction to **88.3981908 percent** of the second tip's full physical placement volume. In the remaining region, a unique unstable corner would have to be atlas corner 1, with atlas corner 7 second-farthest. Only two rooted trees of uphill steps could occur. The computation does not decide whether either is attainable. [Standalone proof, source certificates and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-seven-eighths.zip)

## The two new regions

Use the coordinates and tetrahedron $K=ABCD$ defined by the five-eighths theorem. Its previous check covers the midpoint octahedron and the corner tetrahedron at $A$. This theorem adds the corner tetrahedra at $B$ and $D$. Thus only the corner at $C=(0,1,0)$ remains, and part of it is covered by the independently certified central half. Its overlap with that earlier region is $c^3/8$ of the full pocket, where $c=61207/147225$ is the reference position's barycentric weight at $C$. The exact covered proportion is $(7+c^3)/8=11283609737673059/12764525648062500$. [Region coordinates, earlier proof and volume calculation](affine-fiber-five-eighths.md)

## Keeping the direction of a collapsing edge

In chain labels, tip 0 coincides with fixed corner 8 at the excluded endpoint $t=0$. Tip 1 coincides with a different fixed neighbor at each of $B,C,D$. Within one corner tetrahedron, write the placement of tip 1 as $q=q_j+s(y-q_j)$, where $q_j$ is that collision point and $y$ varies in the opposite triangular face. For every genuine placement in the sector $s>0$. The distance-order and uphill comparisons between the colliding pair contain the factor $s$, because their edge difference is linear in $s$ and vanishes at zero. The corresponding comparisons for edge 0–8 contain the factor $t$. Dividing out these positive factors preserves every sign in the physical region and retains directional information at its boundary.

The original 80 matrices per comparison become polynomial coefficients on two intervals and a triangle. Their cubic Bernstein expansion has $4\cdot4\cdot10=160$ coefficient matrices. Discovery used degree reduction on the Bernstein coefficients. The independent archived implementation samples at strictly positive ratio and height coordinates, divides there, and reconstructs the polynomial by rational interpolation and polarization. Positive definiteness is checked with integer arithmetic. All subdivision interfaces inside the original open physical pocket are covered.

## Two tree exclusions hold for every choice of the eight corners

Use original atlas labels here. For each surviving tree, the farthest and second-farthest vertices determine additional distance comparisons. If replacing one parent by another vertex would make an excluded rooted shape, the proposed replacement cannot be an uphill step. The reason is that the replacement would give a tree satisfying all nine uphill inequalities on the same physical solid. The verifier checks every such exclusion against the published classification of 673 impossible ten-vertex tree shapes. [Exact classification and source data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip)

Two previous centroid certificates for individual rooted shapes and facet triangulations transfer to atlas trees **32049 and 48433**, both with root 1. They hold without fixing any coordinates or specifying a second-farthest vertex. The checker independently tests the original 74 and 82 triangle matrices and constructs a covered triangulation of each facet outside the root. These two transfers close the last placements at $B$ and $D$. For this step the atlas integer specifies the nine tree edges using the order of first occurrence around the published facet cycles. [Earlier labeled fan certificate method](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-labeled-fan-transfer.zip)

At $C$, the only remaining atlas trees have codes **95537 and 124209**. In both, the paths $9\to0\to8\to2\to6\to4\to3\to1$ and $7\to1$ point uphill. The remaining corner 5 must step to 4 in the first tree, or to 6 in the second. These are necessary configurations for the specified eight-corner core. Other physical realizations of this seventeen-edge layout remain open.

### Why the tetrahedron-volume tests cannot close the remaining sector

Throughout the entire midpoint sector at $C$, for every placement of the other moving corner, **every inscribed tetrahedron holds less than 71% of the solid, and each simple-corner tetrahedron holds less than 45%**. This applies also after every invertible affine transformation. Thus the published thresholds of ten elevenths and three quarters cannot rule out any of the remaining parameter values.

Indeed each signed corner-quadruple determinant is affine separately in the ratio $t$ and the opposite tip coordinates $q$, since each tip affects just one row. The total volume has the same interpolation property by the fixed positively oriented tetrahedral partition and is positive even at the tested endpoints. Both signs of every determinant divided by total volume are therefore bounded above by their largest endpoint ratio, using the nonnegative product interpolation weights multiplied by the endpoint volumes. The largest inscribed tetrahedron can be chosen among vertex quadruples, by maximizing the absolute determinant over each argument in turn. The checker measures all 210 quadruples at the eight endpoints of the interval-times-tetrahedron sector. The largest ratio is $24932535369525/35554289979337$ for a tetrahedron and $15977967767325/35554289979337$ for a simple-corner tetrahedron. These are endpoint suprema for the sector closure.

Place the supplemental checker in the extracted seven-eighths archive and run `python -B -S check_remaining_sector_volumes.py gomboc-chain19-geometry.zip`. [Supplemental checker](check_remaining_sector_volumes.py) · [General tetrahedron threshold](one-eleventh-outside.md) · [Simple-corner threshold](simple-corner-three-quarters.md)

Extract the archive and run the following command to verify every dependency and the two-tip calculation using the Python standard library.

~~~console
python -B -S affine-fiber-seven-check.py gomboc-chain19-geometry.zip ten-vertex-673-shadow-trees.zip affine-fiber-five-certificate.json --full
~~~

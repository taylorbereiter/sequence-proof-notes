# Exact volume coordinates for all 549 remaining seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** For each of the 549 labeled ten-corner layouts at the stated census cutoff, every full-dimensional convex realization, up to invertible affine transformation, has a unique description by **six positive tetrahedron-volume ratios and five further real coordinates**. The map from coordinates to corners and its inverse are rational on the admissible open set. The archive provides one chart per layout. Seventeen different minimum-size tetrahedral templates suffice for the reconstruction rule below, and seventeen are necessary for that rule. [Census cutoff](axial-fan-exceptions.md) · [Standalone charts, integer examples and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)

Thus one can prescribe the six ratios independently in a neighborhood of any genuine realization, even as the five other coordinates stay fixed. The charts describe continuously variable solids, including those with irregular face shapes. Determining which of them can have just one stable face and one unstable corner remains open. [Earlier chart for 172 layouts](chain19-coordinates.md)

## Building the ten corners

In **466 layouts**, seven tetrahedra with original corners give a minimum partition of the solid in every convex realization. In the other **83**, the minimum partition has eight cells. The cells joined along their internal triangles form a tree in the first case and a connected graph with one cycle in the second. For an eight-cell chart omit one marked cell from the cycle while constructing the corners. Its four corners will all be recovered. The checker verifies each partition and its vertex labeling against the earlier geometric enumeration. [Geometric partition theorem](optimal-volume-templates.md)

Start with one tetrahedron in a fixed affine frame. Each of six steps attaches a specified cell across a triangle $abc$ of a specified earlier cell. The new cell introduces one fresh corner $v$ opposite the earlier corner $u$. Let $s$ be its volume divided by the volume of that earlier cell. Since $u,v$ are on opposite sides of the shared triangle plane, the intersection of their segment with that plane is

$$
z=\frac{v+su}{1+s},\qquad v=(1+s)z-su.
$$

Use the three affine barycentric coordinates of $z$ in the plane $abc$, summing to one. For a triangle on the cycle, the intersection can lie outside the triangle. The construction allows signed coordinates.

A physical face through $v$ whose plane is already fixed by three older corners has a known affine equation $L=0$. In the chosen orders every such face contains exactly two corners of $abc$, say $a,b$. Then it fixes precisely the coefficient at $c$:

$$
z_c=\frac{sL(u)}{(1+s)L(c)}.
$$

The corner $c$ is outside the supporting plane, so $L(c)$ is nonzero. The coefficient is zero if $u$ also lies on that physical face. Each step introduces at most two such face equations, and they fix different coefficients. If there are $k$ equations, specify $2-k$ of the remaining coordinates freely and recover the last by summing to one.

Every physical coplanarity equation is imposed this way. A polygon with $n$ corners contributes one when each of its fourth and later corners is introduced. Three distinct extreme corners cannot be collinear. The nine face sizes sum to 34, so their total number of equations is $34-3\cdot9=7$. The six steps therefore use $2\cdot6-7=5$ free coefficients in addition to their six ratios. Across the complete atlas the checker finds 524 steps with zero active face equations, 1,697 with one and 1,073 with two.

For the inverse map read each volume ratio from the current corner coordinates, compute $z$, and retain its specified free barycentric coordinates. These operations recover the original parameters, including at bodies with extra coplanar quadruples outside their supporting faces. Fixing the initial affine frame removes translation and the general linear coordinate change. To use the chart for Euclidean equilibria one must keep the physical metric, or restore an arbitrary positive definite metric on the normalized coordinates. A common length scale has no effect on equilibrium counts.

## Which parameters describe a convex realization?

The admissible set is open. At a genuine realization the ratios are positive, all construction denominators are nonzero, each face has the required strictly convex cyclic order, and all vertices outside that face lie strictly on its inward side. These conditions persist under small parameter changes. The face equalities already hold identically in the construction. Full face and edge support gives the prescribed labeled hull. The supplied checker also tests signed placement at every cell interface and compares the partition volume and centroid with an independent integration over the true boundary.

In the seven-cell case, the six ratios on the cell tree determine the seven volume fractions: multiply ratios along paths starting at the initial cell and divide all seven weights by their sum. In the eight-cell case they determine the seven *selected* volumes up to their common scale. The four reconstructed corners determine the missing cell's signed determinant. Its volume enters the whole-body normalization and the true volume centroid. No arbitrary prescription of all eight fractions follows from the chart.

A concrete check explains why validation is needed. In layout 202, set every selected ratio and each free coordinate to one in the supplied chart. Every selected cell then has absolute determinant one. The omitted cell has determinant $17/2$ in the fixed order. In the valid integer reference realization, normalized to the same starting tetrahedron, that determinant is $-208/8077$. The artificial parameter choice inverts the omitted cell. Positive selected ratios alone would accept it.

## Why seventeen templates are necessary for this construction

The minimum is taken over minimum tetrahedral partitions and the stated rule that each active physical face fixes a distinct coordinate on the shared triangle. Fourteen seven-cell templates suffice. The earlier rational lower certificate puts a total weight of $215/16>13$ on these layouts with at most one unit covered by any template, so fourteen are necessary.

For the 83 eight-cell layouts, templates 109, 136 and 96 supply charts. Scanning the complete partition inventory shows that **109 and 136 are the only pair** that could cover all 83 even before checking construction orders. Layout 496 admits no partition of type 109. Its two labeled partitions of type 136 both fail the rule. A separate backwards enumeration tests every possible starting cell and omission on both. Type 96 supplies a valid chart on 496. Therefore three eight-cell templates are necessary. The total is $14+3=17$. The previously established minimum of sixteen for unadorned volume partitions continues to hold. [Volume partitions for the 549 layouts](axial-fan-exceptions.md)

## Replaying and using the charts

Extract the archive and run **python -B -S replay.py --full**. The program uses standard Python. It regenerates the minimum-partition inventory, verifies the template lower bound, and encodes and decodes one exact integer realization of each layout in both its original and normalized affine frames. It independently reconstructs all 549 convex hulls and recomputes the centroid in two ways. The shorter **python -B -S replay.py** verifies the supplied charts and all 3,294 attachment steps against the frozen atlas.

The data contain the labeled cell sets, their construction order, the template binding and the integer witness for each layout. The functions `chart_steps`, `encode`, `decode` and `validate` in `replay.py` expose the reconstruction. [Download the complete package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)

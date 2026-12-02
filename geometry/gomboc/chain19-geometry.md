# On 172 seventeen-edge layouts every inscribed tetrahedron can occupy less than half the solid

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Result.** Each of the 172 remaining seventeen-edge layouts that admit tetrahedral template 19 has an explicit, full-dimensional convex realization in which **every inscribed tetrahedron has less than half the volume of the solid**. On 141 of those layouts, the supplied realization puts every inscribed tetrahedron below **two-fifths**. The vertices of the tetrahedron can be chosen anywhere in the solid. The archive supplies integer coordinates for every example. [Coordinates, exact checker and template census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain19-geometry.zip)

This identifies a limit of two equilibrium tests. A uniform solid with one strictly stable face and one strictly unstable corner must place less than $10/11$ of its volume in any tetrahedron and less than $3/4$ in the tetrahedron cut off by any three-edge corner. **All 172 layouts pass both volume conditions simultaneously**, even if all tetrahedra and all three-edge corners are tested. In the displayed coordinates each witness has between two and seven strictly unstable corners about its uniform volume centroid. Equilibrium information or additional geometric conditions are therefore needed to decide these layouts. [Universal tetrahedron bound](one-eleventh-outside.md) · [Three-edge corner bound](simple-corner-three-quarters.md)

## A projective argument for the pieces of a partition

Suppose a full-dimensional convex polyhedron is partitioned into at least three positive-volume tetrahedra. Assume two different cells each have a vertex which is an exposed corner of the solid and belongs to no other cell. Within the projective images of *every* starting realization, there is a realization in which **each cell has less than half the volume**. There is also a realization in which the two specified cells have equal volume, each below half. The two realizations may differ.

For the proof choose an interior point $c$ and a positive affine function $f$ on the solid. The map

$$
x\longmapsto \frac{x-c}{f(x)}
$$

is projective and invertible on this affine chart. Its homogeneous matrix sends $(x,1)$ to $(x-c,f(x))$ and has determinant $f(c)>0$. Straight segments, the face incidences and the subdivision are preserved. The image of each tetrahedron on vertices $x_1,\ldots,x_4$ has volume

$$
\frac{f(c)\,V(x_1x_2x_3x_4)}{f(x_1)f(x_2)f(x_3)f(x_4)}.
$$

Choose an affine function $L$ which vanishes at the first exclusive vertex and is strictly positive on all other vertices. For $f=\epsilon+L$ its cell's fraction tends to one as $\epsilon$ decreases to zero. Only that cell has a vanishing denominator factor. Do the same for the other exclusive vertex. Choose positive $\epsilon$ at both ends so the respective cells are unique largest. Interpolating the two positive denominators gives a continuous path of realizations. A unique largest cell would be locally constant in its index along this path, so somewhere at least two cells tie for largest. The other cells have positive total volume, making both largest fractions strictly smaller than $1/2$. The difference of the two specified terminal volumes also changes sign, yielding the equal-terminal assertion.

In template 19 the seven tetrahedra form the following chain, with successive cells sharing a triangle.

```
0248   2489   4789   6789   5679   3569   1359
```

Corners 0 and 1 are exclusive to the first and last cells. The argument also applies to any seven-cell subdivision of a convex ten-corner solid using original vertices. Its graph of tetrahedra joined along internal triangles is a tree. Each leaf cell has an exclusive corner. To see this, the tetrahedra containing its opposite corner form a connected set across faces containing that corner, while the leaf's only internal face omits it. The statement about cell fractions by itself gives no bound on a tetrahedron that cuts across cells. [Structure of minimum tetrahedral partitions](optimal-volume-templates.md)

## Verifying the stronger all-tetrahedra statement

The 172 coordinate records give the stronger result directly. For each witness, the checker reconstructs every supporting face by testing every plane through three corners, verifies the cyclic edges of each face, and matches the resulting face list to its atlas label. It measures the total volume independently by coning a triangulated surface to one corner. It checks that the seven listed cells have positive volumes adding to that total.

The absolute determinant for a tetrahedron's volume is convex in any one vertex with the other three fixed. Replacing that vertex by a corner attaining the maximum cannot decrease the volume. Repeating this four times shows that checking the $\binom{10}{4}=210$ corner quadruples suffices for all inscribed tetrahedra. Across all 172 examples the largest measured fraction is $226733535/453794041<1/2$. Every comparison uses integers.

The projective search used integer seeds for individual layouts and positive affine denominators derived from their true supporting planes. The archived witnesses are the resulting coordinates, rescaled independently on the three axes to shorten the integer data. The exact checks rely only on these displayed coordinates. The full replay also regenerates the 172 atlas identifications from the earlier volume-template census. [Atlas construction and affine realizations](affine-peak-atlas.md) · [Volume-template census](551-volume-portfolio.md)

Extract the archive and run **python -B -S replay.py --full** with standard Python. It checks all 36,120 vertex tetrahedra and regenerates the full template membership. The shorter **python -B -S replay.py** checks the coordinates against the frozen atlas. [Download the standalone proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain19-geometry.zip)

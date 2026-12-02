# Two exceptional seventeen-edge layouts and a common fan around an interior edge

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. Computational preprint awaiting external mathematical review.

**Neither layout 512 nor layout 589 admits a uniformly dense, convex seventeen-edge solid with exactly one nondegenerate stable face and one nondegenerate unstable corner and no other equilibria.** The project inventory therefore leaves 549 of the 633 original ten-vertex layouts. Its sharp minimum number of templates for optimal subdivisions into tetrahedra drops from seventeen to sixteen.

## The two layouts

Consider a full-dimensional convex polyhedron of uniform density with exactly one stable equilibrium face and one unstable equilibrium corner, both nondegenerate, about its volume centroid. Previously verified exclusions force any seventeen-edge example to have ten vertices and nine faces. The atlas of their face maps contains 633 entries. The previous inventory leaves 551 possible layouts.

Two of those layouts, 512 and 589, play a special role. Of the 551 layouts, 466 admit a subdivision into seven tetrahedra with all vertices drawn from the solid's corners. The other 85 require eight tetrahedra. Among all 15,051 unordered pairs of the 174 eight-tetrahedron templates, one pair, numbered 109 and 136, reaches 83 of the 85 layouts. Every other pair reaches fewer. Its two exceptions are precisely 512 and 589. They both admit template 92.

| Layout | True spanning trees | Rooted placements after the prior geometric screens | Remaining stable-face choices | Classes under graph symmetries |
|---|---:|---:|---:|---:|
| 512 | 5,374 | 1,897 | 5,241 | 1,897 |
| 589 | 5,790 | 1,918 | 5,478 | 959 |

Each rooted placement specifies an unstable corner and a spanning tree of actual edges pointing uphill to that corner. The complement of such a tree in the planar dual is a face tree, with a choice of stable root. The underlying complementary-tree theorem applies to a nondegenerate body with just these two equilibria, after a generic perturbation preserving its contacts if required. The checker replays all upstream tree-shape, angle and face-fan tests. It independently enumerates the two physical edge sets and every possible root and checks the projection onto the symmetry classes of each map. [Complementary trees](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shadow-pair.tex) · [Previous volume-template inventory](https://github.com/taylorbereiter/sequence-proof-notes/blob/2b0e7c14d16b5dac6f08ded7102eb10002fd7da5/geometry/gomboc/551-volume-portfolio.md)

## Geometry of the common fan

Template 92 has eight positive tetrahedra. Six encircle the interior edge between corners 8 and 9. In order, their outer edges connect corners 2, 3, 5, 7, 6, 4 and back to 2. The two other tetrahedra attach along separating triangular sections. A positive template on a physical face layout comes from successively removing three-valent corners and triangulating the remaining hull between its noncofacial poles. The verifier checks a ten-vertex bijection for every use of the template and checks that all nine marked uphill edges are actual physical edges.

Take the hull after peeling the two end tetrahedra. Its interior edge projects to the center of the ring under a projection parallel to that edge. The six rays to its ring vertices go around the center once. Consecutive rays always make a positive angle less than a half-turn since each original cell has positive volume. If a consecutive run of rays spans at most a half-turn, the cells in that run fill the intersection of the convex core with the corresponding angular wedge about the interior edge. The intersection is convex, so its boundary triangles may be coned to any vertex of that sector. With the unaltered cells elsewhere, this gives more partitions of the same solid. Extra tetrahedra can have zero volume.

Here is how to determine which axes of the fan give such sectors. With oriented poles $a,b$, the signed determinant of $a,b,r_i,r_j$ gives the orientation of two ring rays in the transverse plane. A supporting physical face carrying three of these vertices fixes that sign when the fourth lies off the face. It cannot contain all four, since the open segment between the poles lies inside the body. A face of the peeled core also supplies a sector between any two consecutive genuine spokes at the same pole. These visible edges can be checked by actually removing the other three-valent vertices. Shorter angular intervals within a certified sector are also convex.

For remaining uncertain rays, the checker enumerates the possible orders of the rays and their antipodes. Put the first ray at angle zero and split the other rays into the ones before and after its antipode. Subtract a half-turn from the latter. Each side is an ordered list, so every possible interleaving of the two lists must be included, retaining positive consecutive gaps smaller than a half-turn. This gives 26 generic patterns for the six rays. A perturbation of just the angles orders exact antipodal ties while preserving all the strictly forced inequalities. Every sign used on such a branch is weak, so the unperturbed configuration satisfies that branch. The branch cover is checked separately under the physical incidence data of every proposed transfer.

For example, the common mask 10832005 with root 8 has a proof in four angular cases. Its four rounded matrix charges are 2,272, 2,373, 5,370,647,256 and 9,725,907,428, each below the allowed denominator of ten billion. Its 408 integer matrix blocks exclude 41 distinct physical rooted placements on 28 layouts when using the complete set of template-92 embeddings from the preceding 551-layout inventory. Each of the 41 claims excludes that marked uphill tree. A complete-layout certificate must cover every permissible rooted tree of that layout.

## Exact volume arguments

For each accepted partition, the physical tetrahedra have volume fractions $w_T\\ge0$ summing to one. Write $G$ for the Gram matrix of the corner vectors about the volume centroid, scaled so the marked peak has unit squared radius. Each $w_TG$ is positive semidefinite. The sum of these matrices is $G$. The volume centroid of a tetrahedron is the arithmetic mean of its four vertices, so every partition supplies additional linear identities $\sum_T w_T\sum_{i\in T}G_{ij}=0$ for each corner $j$. The alternating determinant identities for every available five-vertex circuit add affine relations between the same weighted matrices. The verifier attaches an asserted coplanarity only to embeddings where a true face contains the four named vertices. Several unbranched proofs use convex cells separated by bridge sections, and direct physical-face proofs can use more information specific to their supported layout. [Bridge sections and volume identities](https://github.com/taylorbereiter/sequence-proof-notes/blob/2b0e7c14d16b5dac6f08ded7102eb10002fd7da5/geometry/gomboc/layout-automorphisms.md)

Two depth-dependent volume certificates use an additional restriction. If replacing one parent by another corner produces a tree with no path of five uphill steps, the proposed new edge cannot point uphill. This gives a weak reverse scalar-product inequality, which can be multiplied by every nonnegative physical tetrahedron mass. The verifier replays the underlying ten-corner depth theorem and reconstructs each single-parent replacement. The separate capped-fan archive supplies an overlapping verification of 34 target rooted positions. [Five-step theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/ten-corner-depth-five.md)

The numerical search proposes integer coefficients. For each archived proof the standard-library replayer reconstructs the matrix combination, tests positive definiteness by integer elimination, and bounds its rounding error strictly below the positive normalized root term. This is a contradiction for every physical realization satisfying those assumptions. The generic program for a portable proof also verifies every native vertex permutation, physical edge, true face flat, valid positive initial partition and angular word required for its claimed scope.

The archive contains 2,467 distinct geometric proofs. Of these, 2,196 use common convex patches and 123 use convex sectors without an angular case split. Two further sector proofs use the five-step route bound, 74 cover multiple angular cases, and 72 use the full native layout. The shared proofs cover 1,838 of the required classes on layout 512 and 946 on layout 589. Native proofs cover the other 59 and 13. Across all 61 applicable layouts, the shared proofs certify 55,853 distinctly marked rooted placements, including any that earlier screens also exclude. The two fully covered layouts are 512 and 589.

The inventory now contains 549 layouts. Of these, 466 have seven-cell minimum partitions and require fourteen templates in total. Two templates cover the remaining 83 eight-cell layouts, and no one template covers all 83. The exact minimum number of optimal-volume templates is sixteen. Existence of a seventeen-edge example remains open. The project's unrestricted edge interval is still 17 through 278.

## Reproduction

In the extracted certificate folder run `python -B -S e17dual_axial_whole_check.py 4` with assertions enabled. The optional argument is the number of arithmetic workers. The replayer regenerates the full graph atlas, audits the upstream shape catalogs, compares the portfolio to the pinned earlier 551-layout result, covers every surviving class on each target, and checks each geometric certificate. [Complete certificate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-axial-fan-exceptions.zip)

A fresh extraction reproduced all 2,467 geometric proofs and checked 252,202 positive-definite integer matrices. The largest error charge was 9,725,907,428 out of 10,000,000,000. The archive contains 275,655,403 bytes and has SHA-256 `254f94b9e82b5877fe94418c14d9d754215b7ebff5fbe9d2dfe71c74a0536f91`.

| Triangles | Quadrilaterals | Pentagons | Hexagons | Remaining layouts |
|---:|---:|---:|---:|---:|
| 5 | 1 | 3 | 0 | 63 |
| 4 | 4 | 0 | 1 | 68 |
| 3 | 5 | 1 | 0 | 101 |
| 5 | 2 | 1 | 1 | 122 |
| 4 | 3 | 2 | 0 | 195 |

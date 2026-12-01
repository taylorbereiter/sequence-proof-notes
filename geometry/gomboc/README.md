# Bounds on mono-monostatic polyhedra

The project has verified that the least edge count is **between 17 and 278, inclusive**. The 278-edge solid has 128 faces, 152 vertices, one stable face, one unstable vertex and zero saddle edges about its uniform volume centroid. A local change to a 279-edge predecessor allowed two neighboring corners to be merged while preserving both equilibria. The construction descends from Tancredi Schettini Gherardini's original example. The exact minimum remains open and external mathematical review is pending. [Coordinates and both verifiers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip) · [279-edge predecessor](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-279-edge-certificate.zip). [Two views of the solid](E278.png)

A seventeen-edge example must have **4.775 < R/r < 20.5** about its true center of mass. If its ratio is at most 4.8, the only remaining arrangement of face shadows is a nine-face path with the stable face two steps from an end. This retains 654,962 of the 12,047,135 paired tree placements in the earlier fixed screen. The restriction applies within that radius range. [Proof and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-cap-coverage-and-centroid.zip)

Four further ten-vertex, seventeen-edge heptagonal maps have been excluded. Together with the earlier ten exclusions on this side, 619 of the 633 maps remain. The other seventeen-edge branch with nine vertices has already been exhausted. [Map 82](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-82-exclusion.zip) · [Map 176](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-176-exclusion.zip) · [Map 182](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-182-exclusion.zip) · [Map 185](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-185-exclusion.zip).

A height restriction applies on at least one facet of every ten-vertex map in the 633-map atlas. If deleting an exterior vertex separates the exterior graph into pieces, at most one piece can rise to its height. [Proof and complete census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/facet-exterior-articulation-heights.zip) · [Oriented-volume signs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/heptagonal-oriented-volume-sign-census.zip) · [Apex height comparisons](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/heptagonal-apex-height-exclusions.zip).

A separate construction has **299 edges** with every face having at most seven sides and at most seven edges meeting at any corner. [Restricted construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-299-edge-bounded-degree-certificate.zip) · [Exact deformations of the unrestricted 278-edge example](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-centered-radius-affine-variation.zip).

[Sphere coverage and the centroid](cap-centroid-path.md) · [Localized affine deformations](centered-radius-affine-variation.md) · [Covariance bounds](affine-spectral-covariance.md) · [Strictness and exact covariance checks](covariance-strictness.md).

Every homogeneous convex three-dimensional polyhedron with nine vertices and nine faces has at least two strictly unstable vertices. This excludes the last possibility for a sixteen-edge solid in the prize class. The computer-assisted proof regenerated all 296 possible patterns and checked the certificate for every one. [Lower-bound paper](seventeen-edges.pdf) · [Complete proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-lower-bound.zip) · [Verified counts](sixteen-edge-exhaustion.json).

The **285-edge solid** has 130 faces and 157 vertices. Two exact checks found one stable face, one unstable corner and zero saddle edges. The two overlapping corner mergers that separately produced 286 edges could be combined after a further change to one diagonal in the polar. [Two views](E285.png) · [Reproducible 285-edge construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-285-edge-certificate.zip)

The **286-edge solid** has 130 faces and 158 vertices. Relative to its uniform volume centroid, exactly one face is stable, one corner is unstable, and no edge is a saddle. Two different corner mergers on the 287-edge parent achieved this count after the same change of a diagonal in its polar. One resulting solid has a ten-sided face and the other has none. [Two views](E286.png) · [First specimen and both verification programs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-286-edge-certificate.zip) · [Both specimens and exact face counts](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-286-second-model.zip)

The **287-edge solid** has 130 faces and 159 vertices. Two programs verify its equilibrium counts about the uniform volume centroid. It has one stable face, one unstable vertex and zero saddle edges. The construction descends from Tancredi Schettini Gherardini's homogeneous polyhedron. On a 290-edge intermediate, two separate corner mergers each worked after the same diagonal change in the polar. The resulting 289-edge solids had different face patterns. Combining the mergers gave 288 edges. A third merger identified on the 290-edge solid still worked on the 288-edge descendant, giving the specimen pictured here. Each stage required adjusting the geometry. [Two views](E287.png) · [287-edge solid and both checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-287-edge-certificate.zip) · [Both 289-edge branches and the 288-edge solid](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-288-edge-certificate.zip) · [290-edge checkpoint](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-290-edge-certificate-revised.zip) · [Original construction](https://arxiv.org/abs/2609.07827).

## Which seventeen-edge shapes remain possible?

The nine-vertex proof covers **all 633 face patterns** with seventeen edges. Every uniform-density realization of every one has at least two strictly unstable corners. Two can be attained on each pattern by an affine deformation, so the sharp minimum in each is exactly two. Four whole-surface proofs cover 327 patterns, with overlaps. The remaining 306 use 3,213 distinct certificates covering 68,310 labeled tree assignments. Combined with the previous result for at most sixteen edges, every nine-vertex homogeneous polyhedron with a single strictly unstable vertex needs at least eighteen edges and eleven faces. Any seventeen-edge prize candidate must now have **ten vertices and nine faces**. [Complete nine-vertex archive and standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip) · [Earlier proof for at most sixteen edges](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/nine-vertex-ten-face-necessity.zip) · [550-pattern checkpoint](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-550-supplement.zip).

On the ten-vertex side, every one of the 633 types can be divided into triangles to match one of **two** fixed templates. Two specific types have incompatible triangulations, so two templates are necessary. This settles the combinatorial reduction. The equilibrium question for this branch remains open. [Illustrated proof](ten-vertex-templates.md) · [Templates, atlas, all 633 matches and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-vertex-two-templates.zip).

If one largest face must remain intact, the exact minimum is **21 templates**. The three octagonal maps all share one template that preserves the entire octagon. This lets a geometric proof on that template retain the fact that all eight vertices lie in one plane. [Construction and proof of minimality](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-face-preserving-templates.zip)

Every 17-edge solid in the prize class must have **at most seven sides on each face and at most seven edges at each corner**. Exactly three types have an octagonal face. They all share a triangulation of the surface outside the octagon. Exact checks cover their 41,526 remaining rooted primal tree placements and all 131,846 compatible primal/polar pairs. To exclude eight edges at a corner, combinatorial duality identifies the three corresponding nine-vertex types. Each admits the earlier two-fan proof on the original homogeneous solid. [First octagonal type](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-octagonal-map-exclusion.zip) · [Remaining two octagonal types](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-octagonal-187-188-exclusion.zip) · [Nine-vertex two-fan proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/octagonal-two-fan-exclusion.zip).

On the ten-vertex branch the maximum number of edges at a corner falls to **six**. Types 149 and 175 were the last seven-valent candidates after the octagonal proof. The checker excludes every remaining tree placement on their original surfaces. On the nine-vertex branch, the three types with a face of seven or more sides were already in the 347-type proof. A separate calculation classifies the generic vertex configurations of types 149 and 175, yielding 112 and 16 possible sign patterns for the oriented tetrahedra. [Seven-valent corner exclusions](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-seven-valent-vertex-exclusion.zip) · [All 128 generic arrangements](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seven-valent-generic-order-types.zip).

Another ten-vertex type, atlas index 180, has been excluded at seventeen edges. Its seven-sided face leaves three other vertices forming a path. All its convex realizations are covered, including every choice of edge lengths compatible with the face pattern. [Full type exclusion and exact certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-180-exclusion.zip).

A second heptagonal type, atlas index 452, has also been ruled out. Its three vertices outside the seven-sided face form a triangle. Together the two heptagonal proofs for types 180 and 452 left **626 of 633** ten-vertex types outside the seven whole-type exclusions recorded here. One separate proof covers six possible parents of a tree vertex and transfers to 68 rooted placements across eleven types. [Type 452 and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-452-exclusion.zip) · [Six-parent proof and transfers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/six-shadow-parents-one-certificate.zip).

**If a 17-edge prize candidate has a seven-sided face, the other three corners must form a path.** They have exactly two edges between them, and eight edges join them to the seven-sided face. All four arrangements in which the three corners form a triangle are excluded for every compatible geometry. The atlas has 30 layouts with a seven-sided face. Twenty-six have an exterior path, including type 180, which is separately excluded. [Classification and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/heptagonal-triangular-cap-classification.zip) · [Type 179](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-179-exclusion.zip) · [Type 453](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-453-exclusion.zip). [Diagram of the two arrangements](heptagonal-caps.png)

On the second heptagonal triangulation template, three specified choices of root and parent rule out a total of 10,048 rooted tree completions. The geometric claim is conditional on those choices. [Local conditions and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/heptagonal-local-shadow-parent-exclusions.zip).

Another path arrangement, atlas type 48, is excluded. In this type the three exterior corners of the seven-sided face also lie on a five-sided face. The proof covers all 18,539 surviving rooted vertex-tree placements on this face lattice. [Exact type-48 proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-48-exclusion.zip).

For any homogeneous ten-vertex polyhedron with a single unstable vertex, **588 of the 719** abstract rooted shadow trees are impossible. On the seventeen-edge branch, the reusable triangle certificates rule out 38,290,988 of an initial 53,700,660 labeled pairs of primal and polar trees. Projecting on the root and then on its first child, when unique, rules out another 550,659 pairs on this branch. These counts describe possible tree placements, which can share an underlying face pattern. [Abstract tree theorem](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-588-shadow-trees.zip) · [Transfer archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-labeled-fan-transfer.zip) · [Root projection](shadow-disk.md) · [First-child projection](child-projection.md)

A common separating direction excludes **253 of 286** abstract nine-vertex polar tree shapes, including nine beyond the previous 244. On the ten-vertex branch this brings the fixed tree-pair screen from 14,859,013 down to 12,047,135 possibilities across all 633 maps. These counts precede the separate whole-map exclusions. [Proof and distinction between tree choices](polar-253.md) · [Exact tree certificates and per-map replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-253-polar-shadow-trees.zip).

A seventeen-edge prize candidate must have a centered outer radius **more than 4.5** times its centered inner radius, and the ratio is below 20.5. A separate consequence of the sphere-coverage argument is that every prize-class solid with ratio at most 1.0446 has **at least 676 edges**. This includes sufficiently close approximations of the project's smooth quartic. [Proof and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-spherical-cap-radius-bounds.zip). [Area argument](sky-coverage.md)

The certified 278-edge solid has a centered radius ratio in **[3.077693, 3.077694)**. Reaching the 17-edge range would require an increase of more than 46 percent in this ratio. The measurement integrates the homogeneous volume centroid and compares all supporting planes and all vertices. [Exact measurement script](measure_centered_radii.py) uses the archived coordinates.

The first four-specimen radius series keeps 278 edges and both equilibria while increasing the centered radius ratio from approximately 3.07769 to 3.10751. One step is an exactly volume-preserving linear transformation. Later steps change a diagonal and adjust the geometry. [Four solids, rational radius intervals and both checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-centered-radius-series.zip).

Removing a corner and recomputing the centroid reveals a further restriction. On every one of the 628 types in the initial deletion census, at least seven corners must give a nine-vertex solid with at least two unstable corners when individually removed. On 568 types this holds for all ten corners. Of 11,989,275 labeled tree pairs in the earlier screen after the five whole-map exclusions, 11,389,298 have a removable corner of degree three that is also a nonroot leaf of the vertex tree. Each such leaf supplies an inequality involving the centroid of its removed tetrahedron. [Geometric proof and deletion census](corner-deletion.md) · [Per-map count and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-removable-leaf-screen.zip)

Six additional types of nine-corner, eighteen-edge bodies produced by deletions each require at least two unstable corners. These certificates cover all possible completions for three further choices of a corner to remove. At the 626-type checkpoint, all ten individual removals have this guarantee on 569 types, nine removals on 48, eight on seven, and seven on two. [Six type proofs and updated deletion census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-six-exceptional-18-edge-types.zip).

## Controlling face sizes and corner degrees

Every homogeneous convex polyhedron in the nondegenerate prize class can be approximated arbitrarily closely by one in the same class whose faces have at most four sides and whose vertices have degree at most six. Applied to the 130-face construction, the proof gives a solid with at most 573 edges under both restrictions. The proof keeps track of the original stable foot while replacing large polygon faces by quadrilaterals and triangles. [Approximation theorem and edge count](bounded-face-refinement.md) Further variants allow four-sided faces with vertex degree at most five, or entirely triangular faces with vertex degree at most seven. Both can put the unstable corner off the stable face.

Twenty certified examples with 284 through 291 edges all had the unstable corner on the stable face. A cut through the midpoints of two edges of the stable face separates them in a 289-edge example. Another specimen has 305 edges with at most seven sides per face and seven edges per corner. A 313-edge specimen simultaneously has those bounds and separated equilibria. [Four constrained solids, starting solid, and exact construction histories](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-bounded-degrees-and-separated-equilibria-combined.zip) · [Diagram of the cut](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-face-ear.png) · [The 20 comparison models](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-284-to-291-alternative-models.zip).

When two faces together contain every vertex, the normalized face normals obey a separation inequality determined by the depth of the vertex tree. The proof gives a sharp bound on the weighted mean squared radius for any rooted shadow tree of a given depth. One marked-tree certificate excludes 445 orientations across 70 ten-vertex types with such a covering pair. On three heptagonal types it removes 40 labeled tree pairs. [Variance theorem and covering-facet census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/shadow-tree-variance-and-covering-facets.zip) · [Exact marked-tree theorem and all 445 placements](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/covering-facets-445-polar-orientations.zip)

A separate bound uses the uniform volume density of a ten-vertex solid. After normalizing its largest vertex radius to one, a triangulation from that vertex gives centroid weights for which the weighted mean squared vertex radius is strictly below 7/10 whenever there is a rooted shadow tree. [Proof and exact scalar checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-centroid-variance.zip).

## A sharp limit on one method of balancing faces

The single-tetrahedron shadow test on the 95 ten-vertex trees with a unique first child left by the earlier classifier has a complete answer. Of 7,980 vector configurations specified by a tree and a triple, 7,521 are impossible and 459 have explicit rational realizations in the relaxed model. Testing those 459 against actual polyhedra requires more geometric information. Three maps have a vertex incident with all but two faces, forcing a common linear relation between the opposition coefficients on those two faces. [Exact vector classification](child-tree-limit.md) · [Two missing facets](two-missing-facets.md)

Normalize each outward face normal so its supporting plane has equation `r · x = 1`, with the volume centroid at the origin. For any chosen normal, its negative can be represented by nonnegative weights on the other normals summing to three. The least universal cap on each weight is approximately **1.1097905767**. A truncated tetrahedron forces this value even when all the weights can be chosen freely. Further improvements for the prize class would have to use some additional property of those solids. [Proof](sharp-polar-coefficients.pdf) · [Exact algebra checks](sharp_polar_coefficients.py) · [Proof package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-sharp-polar-coefficients.zip).

A pyramid over a trapezoid gives a separate restriction on the sum of two weights. The base weight is exactly one when the chosen face is a side. The sharp planar coefficient bounds the remaining side weights and gives a forced pair sum of approximately 2.07179677 in one explicit pyramid. [Pyramid and planar proof](pyramid-pair-weights.md).

Even the single seventeen-edge type 186 forces the full universal single-coefficient cap in the limit over its realizations. With the source restricted to be the uniquely farthest normalized face normal, one explicit realization forces a single weight above 1.1. A different realization forces the sum of a particular pair above 2.1. These limits concern the coefficient method for general realizations of that type. [Single-weight proof](polar-fan-single.md) · [Pair-weight proof](polar-pair-prism.md)

## The sixteen-edge proof

Three triangulated families account for 224 distinct patterns. Three direct proofs account for three further patterns. On the remaining 69, the checker placed the admissible rooted trees on the original patterns in every possible way. It verified all 8,054 assignments with 1,139 exact certificates. Those certificates use 69,139 positive definite matrices. A separate sharp result shows that two unstable vertices are attainable for the nine-vertex octagonal two-fan triangulation. [Complete proof](seventeen-edges.pdf) · [Two-fan proof and attaining example](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/octagonal-two-fan-exclusion.zip).

## Earlier sixteen-edge results

Three boundary triangulations and eight direct proofs together exclude **227 of 296** sixteen-edge patterns. The triangulations are those of a heptagonal bipyramid, two octahedra joined along one face, and a triangular prism capped by pyramids on its three rectangular sides. They occur in 47, 103 and 151 patterns respectively, with overlaps. The last two theorems cover 238 and 334 distinct tree assignments. They allow adjacent triangles to lie in the same flat face. [All excluded map IDs](sixteen-edge-families.json) · [Two-octahedra proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/two-octahedra-exclusion.zip) · [Capped-prism proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/triaugmented-prism-exclusion.zip) · [Direct proof for pattern 119](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/sixteen-edge-pattern-119.zip).

Any 16-edge solution would have nine vertices and nine faces. Three of the possible edge patterns, including the pyramid over a convex octagon, force at least two strictly unstable vertices in every uniform-density convex realization. The signed-volume proof covers 111 distinct tree labelings. [Preprint](solid-moment-exclusions.pdf) · [Exact replay and prerequisite proofs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/sixteen-edge-type-exclusions.zip).

A projection proof excludes all 47 patterns whose faces can be triangulated as a heptagonal bipyramid. Direct proofs also exclude four more named patterns (165, 271, 283 and 286). Pattern 165 belongs to both families. Together with the three in the original paper, this gives **53 distinct exclusions out of 296**. [Bipyramid paper](heptagonal-bipyramid.pdf) · [Bipyramid replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/heptagonal-bipyramid-exclusion.zip) · [Patterns 165 and 271](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/sixteen-edge-patterns-165-271.zip) · [Patterns 283 and 286](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/sixteen-edge-patterns-283-286.zip).

A fixed choice of balance inequalities can survive subdivision of several different face patterns. Among the 243 open patterns following the first 53 exclusions, 89 exact proofs eliminate 5,601 of 31,108 labeled configurations, spread across 167 patterns. The checker also verifies that 1,124 labeled triangulations suffice to cover all 31,108 configurations. Closing a pattern requires eliminating every one of its configurations. [Proofs, data and standalone checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/sixteen-edge-labeled-refinements.zip).

A limiting argument lets determinant signs proved for strictly triangular polyhedra apply when adjacent triangles lie in the same flat face. Two algorithms independently derive 794 additional signs across 49 of the 50 nine-vertex triangular patterns, and 3,026 across 294 of the 296 sixteen-edge patterns with their original face cycles. [Geometric argument, examples and exact sign checks](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.1/gomboc-refinement-signs.zip).

Every nine-vertex homogeneous convex polyhedron with one strictly unstable vertex has trivial Euclidean symmetry, regardless of the number of stable faces. [Symmetry proof and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.11.30.20/nine-vertex-trivial-symmetry.zip).

Exactly three of the 286 rooted trees on nine vertices survive the necessary conditions proved so far. Each requires a particular triangular face, and a second face that connects to it. The certificate package includes the source manuscripts, two papers, and an exact replay of 403,306 matrix tests. [Triangular-face theorem](nine-vertex-triangle.pdf) · [Second face](terminal-link.pdf) · [Full certificate](nine-vertex-two-facets.zip). A separate bound shows each removable leaf of a nine-vertex shadow tree accounts for more than 1/14,577 of the volume. [Proof and certificate](leaf-volume.zip).

## How rotational symmetry limits edge count

A rotation of order n ≥ 2 requires at least 10n edges. A half-turn requires 20 edges, and a 13-fold rotation requires 338. Along any sequence of increasing rotation orders the lower limit of the edge count divided by n² is at least π. [Paper](rotation-orbits.pdf) · [Source](rotation-orbits.tex) · [Rational scalar checker](four_ring_check.py).

## A quartic for a self-righting solid

Take the points where 7(x²+y²+z²−11)(1+z²)−x(z²−1)−2yz is at most zero. The resulting uniform-density solid has exactly one stable resting point and one unstable balance point. Four is the least possible degree when one polynomial inequality defines the whole solid. This answers the degree part of a question Roland Bacher asked in 2011. The optimal coefficient size remains open. [Preprint](quartic.pdf) · [Source](quartic.tex) · [Original question](https://mathoverflow.net/q/60842).

## How much volume a tetrahedron can occupy

When the polyhedron has just one unstable corner, each tetrahedron in a triangulation coned from that corner occupies less than 15/16 of the total volume. For the prize class the outer radius is at most 27 times the inner radius when both are measured from the volume centroid. The tetrahedral proof uses 32 rational matrices. An additional 536 matrices bound how much volume can meet a prescribed pair of vertices in the same triangulation. Run `python replay_fan_pair.py` to check this second bound. Run `python replay_shifted_barrier.py` in this directory to check all their principal minors with Python’s standard library. [Preprint](fan-volume.pdf) · [Exact certificate](shifted-1-16.json).

## A weighting for every combinatorial type except the tetrahedron

Almádi, Dawson, Domokos and Regős conjectured that for every such pattern of faces, edges and vertices one can choose a geometry and an interior mass center with exactly one stable and one unstable equilibrium. The preprint proves this by constructing the patterns from pyramids and showing that each of two elementary changes preserves the balance counts. Run `python verify_wheel.py` for the exact starting example from the original paper. [Preprint](all-types.pdf) · [LaTeX](all-types.tex) · [Original conjecture](https://doi.org/10.1007/s00283-023-10294-2).

The extended paper applies the graph splitter theorem to the homogeneous problem. For each achievable pair of stable and unstable counts, finitely many minimal graph minors characterize which polyhedral graphs admit a realizing uniform-density solid. [Extended paper](all-types-minors.pdf).

## Additional geometry

We give smooth and polyhedral uniform-density examples that coincide with the negative of their polar about their own centroid. Another paper proves that every geometric prism of uniform density has at least two stable faces and two unstable vertices. A third relates the vertex and face balance tests through two complementary spanning trees. A separate 14-vertex example with 27 edges has two stable faces and one unstable vertex. [Self-polar bodies](selfpolar.pdf) · [Prisms](prisms.pdf) · [Complementary trees](shadow-pair.pdf) · [14-vertex data](binary14.json) · [Exact check](binary14-allpairs.json).

Research directed and released by [@taylorbereiter](https://github.com/taylorbereiter) with OpenAI Codex. The arguments, programs, and internal checks were AI-assisted. External mathematical review is pending. The exact prize minimum remains open. [Read the preprint](bounds.pdf).

## Constant width

A related smooth body has width two in every direction and exactly one stable and one unstable equilibrium. Its analytic formula allows an explicit amplitude of one millionth. The paper proves the assertion about its own volume centroid and classifies all possible equilibrium counts in the positive-curvature Morse class. This answers the existence question Peter Heinig asked in 2018. [Preprint](constant-width.pdf) · [Source](constant-width.tex) · [Numerical evaluator](constant_width.py) · [Original question](https://mathoverflow.net/q/294342).

## Reproduce the current edge bounds

Run these commands in this directory with assertions enabled. The two face-bound programs use only the Python standard library. The all-pairs verifier uses NumPy for NPZ loading, clips every intersection line against every plane with integer arithmetic, and computes the volume centroid exactly. The other solid verifier uses NumPy and SciPy.

~~~sh
python replay_eight_faces.py
python audit_polar_union.py
python all_pairs_verify.py E288.json
python general_verify.py E288.json
python verify_shadow_pair.py E288.json
~~~

The face certificate covers 115 rooted trees with two disjoint files. The input digest for the earlier 149-face construction is `3f167970e7b8ea0851dd0c3e61426f1ccb8c6fa85644650c0cfa0ffd7a96e019`, computed over normal and offset array bytes. The polyhedral example descends from Tancredi Schettini Gherardini's published, MIT-licensed construction. [All-pairs report](F149-all-pairs.json) · [Hull-based report](F149-general.json) · [Source license](LICENSE-source.txt).

In a separate construction a homogeneous pyramid with 15 vertices has one unstable vertex, two stable faces and one saddle edge. Run `python verify_pyramid.py` to check its integer coordinates. [Pyramid example](mono15.pdf) · [Coordinates](mono15.json) · [General pyramid obstruction](pyramids.pdf).

## Earlier bounds and their certificates

The seven- and eight-vertex certificates contain integer multipliers and recursive covers of a weight polytope. Each can be verified with Python's standard library. Run these commands in this directory with Python 3.10 or later.

~~~sh
python verify.py cover7_16.json 7 16
python verify.py hybrid8_16.json 8 16
python replay_alternate.py cover7_16.json 7
python replay_alternate.py hybrid8_16.json 8
~~~

The checkers independently generate all abstract rooted trees. Both test 1,944 matrices on 48 trees for seven vertices and 74,496 matrices on 115 trees for eight. The paper explains why positivity excludes the corresponding geometric realizations. The earlier exclusion through six vertices and the vertex-shadow approach are due to Bozóki, Domokos, Papp and Regős. Their discussion explicitly left the seven-vertex case unresolved. [Earlier paper, section 6](https://arxiv.org/html/2401.17906v2#S6).

The polar argument also proves a lower bound of seven facets for a homogeneous mono-stable three-polytope. At 14 edges only eight combinatorial types remain. The standard-library checks for the facet obstruction and the complete graph enumeration are

~~~sh
python check_opposition.py opposition6.json 6
python atlas14_exact.py atlas14.json
~~~

## Construction

The array file contains the complete half-space description of one rational solid. Interpret each binary64 entry as an exact dyadic rational. The SHA-256 over the contiguous little-endian bytes of the normals followed by the offsets is

~~~text
6042f91e6635d3811d6d4e2e17ede8a28642e791bac0b5ba95026dad632fd9c7
~~~

Run the independent integer checker with NumPy and SciPy installed.

~~~sh
python integer_verify.py F318.npz --json my-integer-certificate.json
~~~

The expected counts, in face, edge, vertex order, are 318, 948 and 632. In stable, saddle, unstable order they are 1, 0 and 1. The checker verifies incidence, integrates to enclose the homogeneous volume centroid, and checks all local equilibrium comparisons on that enclosure. Qhull proposes the initial triangle list. Integer inequalities verify that list. Different valid orderings may change index order in intermediate files.

Tancredi Schettini Gherardini published the 56,946-face starting example and the original verifier. His MIT license accompanies the derived half-space data. We removed supporting planes, adjusted the offsets to control the centroid, and checked the smaller polyhedron from its defining data. [Source article](https://arxiv.org/abs/2609.07827) · [Pinned source and original verifier](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce).

To replay the original verifier independently, install NumPy, SciPy and gmpy2, clone the linked upstream project at the pinned commit, and run the following helper. It uses a new local directory for all checkpoints and binds the final report to the expected hash and signature.

~~~sh
python replay_upstream.py /path/to/certified_gomboc --witness F318
~~~

The reports for the 318-face witness are [the integer checker result](F318-integer.json) and [the upstream result](F318-upstream.json). The earlier 4,474-face release remains reproducible with the F4474 file and the same two verification commands. The prize is described in section 4.4 of the original problem paper. [Domokos and coauthors](https://arxiv.org/abs/1810.05382).

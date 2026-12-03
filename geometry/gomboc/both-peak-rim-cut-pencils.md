# All single cuts through either distinguished edge of the 278-edge solid

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

On the verified homogeneous 278-edge example, the unique unstable corner belongs to the unique stable face. Exactly two true edges of this face meet that corner. **Every single plane cut through either entire edge that saves at least one edge fails to preserve exactly one stable and one unstable equilibrium.** The statement covers both choices of retained halfspace, every tilt angle and any number of discarded original corners. The center of mass is recomputed for the uniform retained solid.

The exact input has 152 vertices and 128 faces. On the vertex numbering obtained by sorting canonical homogeneous coordinates, its unstable vertex is 129, the stable face is 0, and its two neighbors on that face are 58 and 87. The checker independently recomputes both equilibrium labels and both boundary edges.

| Fixed edge | Edge-saving directions through any third old corner | Edge-saving open angle intervals | Intervals settled by equilibrium calculations | Intervals settled by width |
|---|---:|---:|---:|---:|
| 129–58 | 223 | 222 | 220 | 2 |
| 129–87 | 256 | 253 | 251 | 2 |

The pinned cuts reach as low as 74 edges for the first pencil and six for the second. Every pinned case has at least two strict unstable corners. The only plane that contains both distinguished edges is their original supporting face, so the full-dimensional crossing cuts from the two pencils are disjoint. The project's overall minimum-edge question remains open.

## All directions in each pencil

Project along a fixed true edge. Its image is a polygon vertex, with all other projected original points inside the closed wedge between its two adjacent supporting lines. Its angle is strictly less than a half turn. Every full-dimensional crossing cut must pass into this wedge. Its sign pattern can change only when its projected line passes through the projection of another old vertex. Every event is recovered exactly from a three-point plane, including cases where several corners tie. The two bounding original face planes supply the endpoints.

Choose the orientation which leaves a third vertex of the stable face on the same fixed side. As the line turns from one bounding ray to the other, the positive vertex sets are strictly nested across distinct events. The verifier sorts by their size and checks strict inclusion. Normals consistently oriented in this interval span less than a half turn. Positive linear combinations of consecutive bounding rows therefore sweep the whole intervening interval. Reversing signs gives the other retained halfspace. Every open interval is either entirely edge-saving or entirely ineligible, as its incidence signs are constant. A nontrivial plane-section creates one new vertex for each strictly crossed old edge and one new facet. Each old facet survives exactly when it contains a strictly retained corner. Euler's formula then gives the edge count.

## True centroid and equilibrium

For each invariant sign pattern the removed volume and all three first moments are summed over tetrahedra joining a point of the fixed edge to triangles of the original faces. On clipping such a triangle with a single separated corner, the two edge interpolation parameters multiply to give the area fraction of that corner triangle. With two removed corners the retained corner triangle is subtracted from the whole. The sum of the four vertex positions gives four times each tetrahedron's centroid. Integer, outward-rounded interval bounds for volume, centroid and each comparison are recomputed on each angular interval and, when necessary, smaller intervals. Intersection parameters are ratios of affine functions with denominator of fixed sign; their full value ranges on each parameter segment are bounded by the two endpoint values. The verifier also allows a vanishing numerator and denominator at a common endpoint by using the other endpoint's range.

A face is strictly stable when the perpendicular foot is in its relative interior. An old corner is strictly unstable when all incident edge directions decrease squared distance strictly. The same tests apply to the new facet and newly created corners using their actual adjacencies. The verifier can also detect two disjoint terminal components in the graph of permitted uphill steps, either on the original or polar boundary. At a nonterminal corner there is a nonnegative initial derivative along an incident edge, which strictly increases the squared radius over that edge; thus two disjoint terminal groups imply two actual extrema. On the polar, these extrema correspond to stable facets of the physical solid. The exposed edge and its cut survive along the full open intervals; each isolated event uses its own exact incidence pattern.

## The four thin endpoint intervals

The fixed original supporting facet at an endpoint remains whole throughout its adjacent thin-side interval. Write the row as `(1−t)P+tQ` for `0 < t < 1`, with `P = 0` on this retained facet and `P > 0` at all other original vertices. Every new crossing lies on an original edge from a vertex i on this facet to a vertex j outside, with `Q(i) < 0` and `Q(j) ≥ 0`. Its unnormalized height measured by P is

    P(j) t (−Q(i)) / ((1−t)P(j) + t(Q(j)−Q(i))).

This is increasing. Its maximum at t = 1, divided by the length of the normal of P, gives a slab-width bound for all new and old retained corners together. The diameter of the unchanged facet gives a uniform lower bound for the solid's diameter. On the first and last thin intervals of edge 129–58 the resulting diameter-to-width ratios exceed 627 and 38 respectively. Those for edge 129–87 exceed 907 and 84. All four contradict the necessary bound `D/w < 9` for a homogeneous convex polyhedron with a unique stable and unstable equilibrium. [Diameter and width theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/diameter-width-nine.md)

Extract the archive into an empty directory and run `python -I -B -S replay_pencils.py` using standard Python. This recomputes the exact coordinates and starting equilibria, classifies all directions, checks all interval enclosures and confirms all four width inequalities. Coordinates and full case ledgers are included. The polyhedron descends from Tancredi Schettini Gherardini's MIT-licensed construction. The upstream license accompanies the archive. [Original construction and source](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

[Download the exact cutting-plane checker, inputs and case ledgers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-both-peak-rim-cut-pencils.zip)
